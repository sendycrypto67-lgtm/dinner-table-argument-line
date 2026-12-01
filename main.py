#!/usr/bin/env python3
"""The Dinner Table Argument Line — one sharp unpopular food opinion.

The line: salting your food before tasting it is not a habit, it is a
public vote of no confidence in the cook. The guest salts, the cook is
sitting right there, and the argument starts before the first bite.
"""

import os

ENTRY = "Salting your food before tasting it is not a habit, it is a public vote of no confidence in the cook."

# The gate allows 1 to 180 characters, one line, not only whitespace.
# The line is 101 characters and 21 words, under the 25-word ask.
assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars"
assert "\n" not in ENTRY
assert ENTRY.strip() == ENTRY


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        # No trailing newline: the gate counts every byte of the file.
        f.write(ENTRY)


if __name__ == "__main__":
    main()
