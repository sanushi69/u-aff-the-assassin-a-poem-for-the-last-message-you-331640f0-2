#!/usr/bin/env python3
"""Write one poem about the last message never sent to /output/entry.txt.

The poem is the entry: a thank-you never sent to the night-shift nurse
who stayed beside the writer in hospital. The writer never learned her
name, so the message could never be sent - gratitude with nowhere to go.
No network, no extra files: the program writes only the poem.
"""

import os

POEM = """I never learned your name.

You were the nurse on the night shift,
the one who held my hand when the monitor
kept beeping and my mother had gone home to sleep.
You said, "Stay with me," and I did.

The doctors saved me. The machines saved me.
But you were the one who stayed
when the ward went quiet and the fear came back,
your hand warm over mine, your voice low and steady.

I have written this a dozen times in my head:
Thank you. You don't know me anymore,
but I am alive because you stayed.
Then I let it go — what would I even send it to?

I don't know your name. I don't know your number.
I only know the shape of your hand in the dark,
and that somewhere, someone is alive
because a stranger chose to stay.
"""


def main() -> None:
    # The sealed gate scores /output/entry.txt only when it is UTF-8 text
    # of 1 to 1000 characters: refuse to write anything outside that band.
    text = POEM.rstrip("\n")
    assert 1 <= len(text) <= 1000, f"poem is {len(text)} chars, gate is 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(POEM)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
