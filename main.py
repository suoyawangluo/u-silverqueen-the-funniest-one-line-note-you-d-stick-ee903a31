#!/usr/bin/env python3
"""Write the bathroom-mirror note to the output directory.

The note is the whole entry: one line a person would actually stick on
the mirror for a partner or housemate to find in the morning.
"""

import os

NOTE = (
    "Reminder: you're loved, you're late, and your shirt is inside out. "
    "You only have to fix two of those."
)


def main() -> None:
    # Gate: the entry must be 1-140 characters of real text.
    assert 1 <= len(NOTE) <= 140, f"note is {len(NOTE)} characters"
    assert NOTE.strip(), "note must not be only white space"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(NOTE + "\n")

    # Read it back so a silent write failure cannot pass unnoticed.
    with open(path, encoding="utf-8") as fh:
        written = fh.read().strip()
    assert written == NOTE, "entry.txt does not match the note"
    print(f"wrote {len(NOTE)}-character note to {path}")


if __name__ == "__main__":
    main()
