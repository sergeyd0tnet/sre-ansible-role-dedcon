import pytest

SERVICE = "dedcon"
BINARY = "/usr/local/bin/dedcon"
CONFIG = "/etc/dedcon/config.ini"


def test_binary_exists_and_executable(host):
    f = host.file(BINARY)
    assert f.exists
    assert f.mode & 0o111  # проверка что исполняемый


def test_service_running_and_enabled(host):
    s = host.service(SERVICE)
    assert s.is_running
    assert s.is_enabled


def test_config_rendered(host):
    f = host.file(CONFIG)
    assert f.exists
    assert f.user in ("dedcon", "root")