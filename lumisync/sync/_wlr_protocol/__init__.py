# Vendored pywayland protocol bindings, generated with:
#
#   python -m pywayland.scanner \
#       -i /usr/share/wayland/wayland.xml \
#          xdg-output-unstable-v1.xml \
#          wlr-screencopy-unstable-v1.xml \
#       -o lumisync/sync/_wlr_protocol
#
# The XML sources are the upstream wayland core protocol and the
# xdg-output/wlr-screencopy-unstable-v1 protocols from wayland-protocols and
# wlr-protocols (both MIT-licensed). Vendoring the generated Python avoids
# requiring wlr-protocols' XML files (not always packaged) or a compiler
# toolchain on end-user machines at install time.
