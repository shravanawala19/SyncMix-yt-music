"""Direct Python launcher for SyncMix Live Crossfader (uses local files in E:\\APP PROJECT\\CrossfaderApp)."""

import os
import sys

APP_DIR = os.path.dirname(os.path.abspath(__file__))


def run() -> None:
    os.chdir(APP_DIR)
    if APP_DIR not in sys.path:
        sys.path.insert(0, APP_DIR)

    import main as crossfader_main

    crossfader_main.main()


if __name__ == "__main__":
    run()
