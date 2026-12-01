"""Release Notes From Real Life — one-line changelog entry writer.

Writes exactly one changelog line to ``entry.txt`` inside the output
directory named by the MAKEFUN_OUTPUT_DIR environment variable.
Standard library only; deterministic; no network, no model calls,
no clock, no randomness. Never writes into the repository itself.
"""

import os
import sys

ENTRY = (
    "v1.9.2 \u2014 Returned Sinta's Tupperware after eleven months. "
    '"Keep it," she said. The rendang inside is older than the apology.'
)
MIN_CHARS = 1
MAX_CHARS = 160
OUTPUT_FILENAME = "entry.txt"


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set; refusing to write anywhere")
    if not isinstance(output_dir, str) or not output_dir.strip():
        return fail("MAKEFUN_OUTPUT_DIR is blank; refusing to write anywhere")
    if not os.path.isdir(output_dir):
        return fail(
            "MAKEFUN_OUTPUT_DIR %r is not an existing directory" % output_dir
        )
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError:
        return fail("entry text is not valid UTF-8")
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        return fail(
            "entry is %d characters; gate requires %d-%d"
            % (len(ENTRY), MIN_CHARS, MAX_CHARS)
        )
    if not ENTRY.strip():
        return fail("entry is only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        return fail("entry must be a single line")
    path = os.path.join(output_dir, OUTPUT_FILENAME)
    try:
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        return fail("could not write %s: %s" % (path, exc))
    try:
        with open(path, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        return fail("could not read back %s: %s" % (path, exc))
    if written != ENTRY.encode("utf-8"):
        return fail("read-back mismatch: file bytes differ from entry text")
    print("wrote %d characters to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
