# Jackjjack1/bench-tunnel

## Resumen

`Jackjjack1/bench-tunnel` no es un modelo de inteligencia artificial. El repositorio de Hugging Face contiene un script de aprovisionamiento (`bench-tunnel.sh`) que configura un Mac para trabajo remoto sobre SSH a través de Tailscale, orientado a flujos de trabajo dirigidos por agentes. El autor lo publica bajo el espacio de nombres Jackjjack1 y lo describe como una utilidad para "preparar un banco de trabajo" (bench) accesible desde un agente conversacional.

El contenido es puramente operativo: instala Xcode Command Line Tools, Homebrew, Tailscale, activa Remote Login, genera un par de claves ed25519, instala tmux y crea una estructura de directorios `~/bench/{in,done,out,logs,src}` con un script `courier.sh` que recoge trabajos `*.sh` de `in/` y deja resultados en `out/`. No hay pesos, tokenizador, configuración de arquitectura ni artefactos de inferencia.

Por tanto, esta ficha documenta la ausencia de un modelo: no se puede evaluar arquitectura, contexto, licencia ni rendimiento porque no existen. Cualquier uso en producción debería tratarse como una herramienta de automatización de infraestructura, no como un modelo de lenguaje, y requiere revisión de seguridad antes de ejecutarla, dado que descarga y ejecuta código remoto con `curl | bash`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un script de shell) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio contiene un script `.sh`, no pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El artefacto es un script Bash que orquesta instalaciones del sistema en macOS: Xcode Command Line Tools, Homebrew, Tailscale (cask), Remote Login mediante `systemsetup -setremotelogin on` y la etiqueta launchd de sshd para macOS 15 o superior, con retroceso a la etiqueta de macOS 14 y anteriores. Además genera una clave ed25519 en `~/.ssh/id_ed25519`, la registra en `authorized_keys`, instala tmux y crea el árbol `~/bench/{in,done,out,logs,src}`.

La "innovación" técnica, si se puede llamar así, es el patrón de courier: `~/bench/courier.sh` vigila `~/bench/in/` para ejecutar trabajos `*.sh` y depositar los resultados en `~/bench/out/`. No hay datos de entrenamiento, tokens, RLHF, DPO ni mecanismos de atención. El script finaliza con `tailscale up` e imprime IP, usuario y la línea exacta que el usuario debe pegar de vuelta en el chat.

## Capacidades

- No genera texto, código, matemáticas ni visión: no es un modelo generativo.
- No soporta tool calling ni function calling en el sentido de un LLM; la "herramienta" es el propio script.
- No implementa razonamiento multi-paso ni agentes autónomos; el agente que lo invoca es externo (el chat de ML Intern).
- Aprovisiona un Mac para acceso SSH remoto sobre Tailscale.
- Instala y configura dependencias de desarrollo (Xcode CLT, Homebrew, tmux).
- Configura autenticación por clave ed25519 sin passphrase indicada.
- Crea un mecanismo de cola de trabajos basado en ficheros (`in/`, `out/`, `done/`, `logs/`, `src/`).

## Casos de uso

- Preparación de un Mac de laboratorio para acceso remoto: el script activa Remote Login y Tailscale, de modo que un agente o un operador pueda conectarse por SSH sin configuración manual.
- Automatización de tareas por lotes en macOS: el patrón courier permite depositar scripts en `~/bench/in/` y recoger resultados en `~/bench/out/`, útil para ejecutar benchmarks o compilaciones de forma desatendida.
- Entornos de desarrollo reproducibles: la instalación de Xcode CLT, Homebrew y tmux deja una base homogénea para proyectos que requieren toolchain de Apple.
- Integración con agentes conversacionales: el flujo de pegar la línea `IP=... / USER=...` en el chat está diseñado para que un agente continúe la sesión sobre la máquina provisionada.
- Acceso remoto seguro entre dispositivos: Tailscale proporciona una red privada WireGuard, lo que evita exponer SSH a Internet abierto.
- Recolección de logs y artefactos: los directorios `logs/` y `out/` facilitan la recuperación de evidencias tras ejecuciones automáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de latencia, throughput ni evaluaciones de calidad, porque no es un modelo.

## Requisitos de hardware

- No requiere VRAM ni GPU: es un script de aprovisionamiento para macOS.
- Requisitos reales: un Mac con macOS (se mencionan rutas específicas para macOS 15+ y 14 o anterior), conexión a Internet y permisos de administrador para `systemsetup` y para instalar casks de Homebrew.
- No cabe ni deja de caber en GPU consumer: la pregunta no aplica.
- Opciones de despliegue: ejecución directa mediante `bash <(curl -fsSL https://huggingface.co/Jackjjack1/bench-tunnel/resolve/main/bench-tunnel.sh)`.
- Latencia y throughput: no disponibles; dependen del tiempo de instalación de Xcode CLT, Homebrew y Tailscale en la máquina destino.

## Comparativa con modelos similares

| Herramienta | Tipo | Requisitos | Licencia | Disponibilidad |
|---|---|---|---|---|
| bench-tunnel | Script de aprovisionamiento macOS | macOS, admin, Internet | no disponible | Hugging Face (Jackjjack1) |
| Ansible playbooks | Gestión de configuración | Linux/macOS, Python | GPL-3.0 (Ansible) | Público |
| Tailscale SSH | Acceso remoto gestionado | Cliente Tailscale | Propietaria/BSD (cliente) | Público |

No hay modelos de IA comparables porque el artefacto no es un modelo.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse como LLM ni usarse para generación de texto.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Ejecución de código remoto: el comando `curl | bash` descarga y ejecuta un script sin verificación de integridad ni firma; riesgo de suministro si el repositorio se modifica.
- Genera una clave ed25519 sin passphrase indicada en la model card, lo que puede debilitar la seguridad si la máquina se compromete.
- Activa Remote Login y Tailscale, ampliando la superficie de ataque de la máquina si no se revisan las ACL de Tailscale.
- No hay idiomas, sesgos ni alucinaciones que evaluar; las advertencias son de seguridad operacional, no de calidad de modelo.
- Fechas de creación y actualización del repositorio (2026) no verificables contra fuentes independientes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Jackjjack1/bench-tunnel
- Script principal: https://huggingface.co/Jackjjack1/bench-tunnel/resolve/main/bench-tunnel.sh
- Tailscale: https://tailscale.com
- Homebrew: https://brew.sh
- Documentación de Remote Login en macOS: https://support.apple.com/guide/mac-help/mchlp1066/mac
