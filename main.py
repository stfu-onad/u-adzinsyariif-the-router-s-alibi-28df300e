#!/usr/bin/env python3
"""The Router's Alibi.

Writes one line to /output/entry.txt, in the voice of a WiFi router
explaining why it dropped the connection: the microwave declared war
on the 2.4GHz channel.
"""

import os

LINE = (
    "I did not drop you \u2014 your microwave declared war on my 2.4GHz "
    "channel and I chose peace."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # The file is the alibi and nothing else: no trailing newline.
        f.write(LINE)


if __name__ == "__main__":
    main()
