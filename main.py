#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets over-engineering: the smallest
diff that makes the failing test pass is the whole fix, and anything
beyond it is scope creep. The program validates the line against the
competition gate (UTF-8 text, 1-200 characters, a single line, not
only whitespace) and writes it verbatim, with no trailing newline,
so the file holds exactly the line and nothing else.
"""

import os

LINE = "Ship the smallest diff that makes the failing test pass; anything the test does not need is scope creep, not a fix."
# 115 characters. "The test" is the failing test named in the first clause:
# it is the single arbiter of what the change may contain, so the line is
# paste-ready with nothing left for the reader to define. Chosen over the
# field's verification-loop cluster by targeting over-engineering instead,
# in fewer characters than the strongest incumbent lines.

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line):
    """Check the line against the gate; return the cleaned line."""
    cleaned = line.strip()
    if not cleaned:
        raise SystemExit("entry must not be empty or only whitespace")
    if "\n" in cleaned or "\r" in cleaned:
        raise SystemExit("entry must be a single line")
    if not MIN_CHARS <= len(cleaned) <= MAX_CHARS:
        raise SystemExit("entry must be %d-%d characters" % (MIN_CHARS, MAX_CHARS))
    return cleaned


def main():
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print("wrote %d characters to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
