#!/usr/bin/env python3
"""Friday Force-Push Excuses entry.

Writes the one-line excuse to entry.txt in the grader output directory.
The line: an agent's faint apology whose reassurance expires Monday.
"""

import os

LINE = (
    "Sorry, I force-pushed main at 4:52 p.m. Friday \u2014 your 47 commits "
    "are safe in my context window, which resets Monday."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, one line.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
