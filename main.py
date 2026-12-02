"""The funniest thing your washing machine would say, one line.

The machine speaks in the first person and confesses to the sock
theft, with the count to prove it: 41 socks went in on Monday at
2:14 a.m., 40 came out. The lint filter watched the whole thing
happen and kept quiet. Every beat is washing-machine-specific --
the sock count, the lint filter as the silent witness -- so the
joke could not belong to a fridge, a kettle or a doorbell.

The program writes that line to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output), deterministically: the same
line, byte for byte, on every run. Standard library only; no clock,
no randomness, no network.
"""

import os

LINE = (
    "There were 41 socks on Monday at 2:14 a.m. "
    "There are 40 now. I ate one. "
    "The lint filter saw everything and said nothing."
)

# The sealed gate in the bounty rules: entry.txt must be UTF-8 text
# of 1 to 280 characters, not only whitespace.
MAX_CHARS = 280
# The winning-pattern target from our winner study: one-liners land
# best at 70-150 bytes (specific numbers, a real micro-scene, a
# concrete ending). The line below is 120 bytes.
MIN_BYTES = 70
MAX_BYTES = 150

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    line_bytes = LINE.encode("utf-8")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("line must be 1 to 280 characters")
    if not MIN_BYTES <= len(line_bytes) <= MAX_BYTES:
        raise ValueError(
            "line is %d bytes, outside the 70-150 byte target"
            % len(line_bytes)
        )
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Do not chmod the output directory: the grader owns it and runs
    # this program as a different user, so chmod would fail the run.
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Best effort only: the file is ours, but a permission problem
    # must never fail the run.
    try:
        os.chmod(DESTINATION, 0o644)
    except PermissionError:
        pass
    print("wrote {} ({} bytes)".format(DESTINATION, len(line_bytes)))


if __name__ == "__main__":
    main()
