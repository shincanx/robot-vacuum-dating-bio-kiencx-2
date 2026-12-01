"""Funniest Robot Vacuum Dating Bio — entry 2.

Writes the one-line dating-app bio to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic: the same line every run, nothing else written anywhere.
"""

import os

LINE = "No stairs, no drama, no ghosting \u2014 I physically cannot leave. I just die dramatically in the middle of your floor."


def main() -> None:
    # The gate allows 1-160 characters, one line: enforce it here so a
    # future edit to LINE can never silently produce an invalid entry.
    assert 1 <= len(LINE) <= 160, f"bio is {len(LINE)} chars, gate allows 1-160"
    assert "\n" not in LINE, "bio must be a single line"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
