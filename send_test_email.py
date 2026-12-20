"""Send one short email using the same settings and code as the weekly job."""

import logging
import os
import sys

from notify import _send_resend


def main() -> int:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(name)s: %(message)s")
    recipient = os.environ.get("BOOK_RECIPIENT", "").strip("'\" ")
    sent = _send_resend(recipient, "[Books] Test email",
                        "Email delivery from the newreleases repo is working.")
    return 0 if sent else 1


if __name__ == "__main__":
    sys.exit(main())
