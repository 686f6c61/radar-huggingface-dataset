# Granis87/agent-firewall

## Resumen

`agent-firewall` es un proxy de seguridad determinista y sin dependencias externas (solo biblioteca estándar de Python 3.10+) para servidores MCP (Model Context Protocol) sobre stdio. Lo desarrolla Granis87 (repositorio GitHub de RobinALG87) y se publica en Hugging Face como `Granis87/agent-firewall` con licencia MIT. No es un modelo de lenguaje: es una infraestructura de seguridad que interpone una capa de control entre un agente de IA y las herramientas MCP que este puede invocar.

El problema que resuelve es la exposicion de herramientas no revisadas a agentes autonomos: el proxy solo publica herramientas previamente auditadas, verifica cada llamada antes de reenviarla al proceso hijo, elimina secretos de las trazas, mantiene seguimiento durable de "taint" (contaminacion) a traves de reconexiones y registra trazas de auditoria a prueba de manipulacion.

Es relevante ahora porque el protocolo MCP se esta convirtiendo en el estandar de facto para conectar agentes con herramientas locales, y no existen muchas soluciones de referencia que sean deterministas, auditables offline y con cero dependencias de terceros. La version publicada en el momento de redactar esta ficha es la candidata `v1.0.0rc3`, con CI verde en 18 de 18 jobs sobre Linux, macOS y Windows (Python 3.10 a 3.14).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA; proxy de seguridad de capa intermedia sobre stdio MCP, en Python 3.10+ |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (la documentacion esta en ingles) |
| Licencia | MIT |
| Formato de pesos | no disponible (no aplica; el paquete se distribuye por PyPI como `agent-firewall-core`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos: `agent-firewall` es software puro escrito en Python con la biblioteca estandar como unica dependencia en tiempo de ejecucion (cero dependencias externas declaradas). Funciona como un proxy stdio que envuelve un servidor MCP hijo y controla el flujo de mensajes JSON-RPC en ambos sentidos. La persistencia de politicas y del estado de taint se apoya en SQLite con modo WAL y `PRAGMA synchronous=FULL`.

Las cuatro piezas tecnicas destacadas en la model card son: (1) fijacion y verificacion de bloqueo de herramientas mediante `mcp-tools.lock.json`, con hashes SHA-256 de descriptores y `launch_sha256` sobre ejecutable, directorio de trabajo y entorno, con fallo en cerrado ante cualquier deriva; (2) puerta de politica y seguimiento durable de taint, que bloquea llamadas de exfiltracion antes de que el proceso hijo las reciba y persiste el estado entre reconexiones del proxy; (3) limpieza de secretos con `credentials_v1` y `entropy_v1` opcional, mas rechazo de caracteres de control C0/C1 (proteccion Unicode); y (4) auditoria a prueba de manipulacion con `decisions.jsonl` encadenado por hashes y `trace.jsonl` de seis campos, verificables offline por CLI y por una GitHub Action aislada (`python -I -S`).

## Capacidades

- Filtrado de herramientas MCP: solo las que aparecen en `mcp-tools.lock.json` con hash valido quedan expuestas al agente.
- Verificacion por llamada: cada invocacion se analiza antes de reenviarse al servidor MCP hijo (fail-closed).
- Seguimiento durable de taint con SQLite WAL: la lectura de datos no confiables contamina la ejecucion y persiste entre reconexiones.
- Bloqueo de exfiltracion: las llamadas sospechosas se detienen antes de alcanzar el proceso hijo.
- Limpieza de secretos: escaneo con reglas `credentials_v1` y, opcionalmente, `entropy_v1`.
- Comprobacion de caracteres de control C0/C1 (endurecimiento frente a inyecciones Unicode).
- Auditoria encadenada: `decisions.jsonl` con encadenamiento de hashes y `trace.jsonl` con seis campos.
- Verificacion offline de trazas via CLI y GitHub Action aislada (`python -I -S`).
- Puerta de release con el paquete companion `agent-evidence-core==1.0.0`.
- No dispone de generacion de texto, codigo, matematicas, vision ni capacidades linguisticas propias, porque no es un modelo.

## Casos de uso

- Proteccion de agentes locales con MCP: envolver el servidor MCP de un entorno de desarrollo para que el agente solo vea herramientas revisadas y bloquea cualquier herramienta nueva que aparezca sin hash en el lockfile.
- Prevencion de exfiltracion de datos: en asistentes con acceso a correo, calendarios o ficheros locales, el proxy bloquea llamadas salientes cuando el estado de taint esta activo, evitando que datos leidos de fuentes no confiables se reenvien a herramientas con acceso a red.
- Cumplimiento y forense: usar `decisions.jsonl` y `trace.jsonl` para reconstruir que decidio la politica en cada llamada, verificando la integridad de la cadena de hashes offline desde un portatil o un runner de CI.
- Integracion en pipelines CI/CD: la GitHub Action aislada con `python -I -S` permite ejecutar la verificacion como puerta de release sin instalar paquetes de terceros en el runner.
- Limpieza de secretos en produccion: `credentials_v1` y `entropy_v1` reducen el riesgo de que credenciales queden grabadas en las trazas de invocacion de herramientas.
- Entornos regulados con auditoria offline: despliegue en maquinas sin salida a Internet donde la verificacion de trazas y lockfiles debe realizarse localmente y de forma determinista.
- Entornos Windows/macOS/Linux heterogeneos: al no tener dependencias externas y cubrir CI las tres plataformas con Python 3.10-3.14, es adecuado para flotas heterogeneas de estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta el estado de CI (18/18 jobs en verde sobre Linux, macOS y Windows para Python 3.10-3.14), dato que no es un benchmark de rendimiento.

## Requisitos de hardware

- VRAM: no aplica, no es un modelo de IA; consume memoria del sistema segun el flujo JSON-RPC y el tamaño del log SQLite.
- CPU: cualquier CPU moderna con Python 3.10 a 3.14; sin requisito de GPU.
- Cabe en equipos consumer sin GPU; tambien en contenedores minimos y entornos CI.
- Despliegue: `python -m pip install --pre agent-firewall-core`, ejecucion como `python -m agent_firewall`, integracion como proxy stdio entre cliente MCP y servidor MCP hijo, o uso de la GitHub Action aislada (`python -I -S`).
- Latencia y throughput: no disponibles en la informacion proporcionada; el diseño determinista y sin dependencias sugiere una sobrecarga ligera, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Proyecto | Naturaleza | Dependencias | Licencia | Disponibilidad |
|---|---|---|---|---|
| agent-firewall | Proxy MCP stdio con taint durable y auditoria hash-chained | 0 (stdlib) | MIT | PyPI (`agent-firewall-core` 1.0.0rc3) y Hugging Face `Granis87/agent-firewall` |
| MnemoCore (mismo autor) | Motor de memoria SQLite bitemporal y servidor MCP local | no disponible | no disponible en la informacion | GitHub RobinALG87/MnemoCore-Persistent-Cognitive-Ai-Memory |
| agent-evidence (mismo autor) | Verificacion de trazas, grounding de claims, firma in-toto DSSE | no disponible | no disponible en la informacion | Hugging Face `Granis87/agent-evidence` y PyPI `agent-evidence-core` |

No hay comparativas publicadas con otros proxies de seguridad MCP en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo ni atiende peticiones linguisticas; es una infraestructura de seguridad.
- Version `1.0.0rc3` es candidata (pre-release en PyPI con `--pre`); puede cambiar antes de la version estable 1.0.
- El diseño fail-closed implica que cualquier cambio no registrado en `mcp-tools.lock.json` (nueva herramienta, cambio de ejecutable o de entorno) bloquea la ejecucion hasta actualizar el lockfile y revisar la herramienta.
- Dependencia estrecha del protocolo MCP: cambios no compatibles en MCP o en servidores MCP concretos pueden requerir actualizaciones del proxy.
- La deteccion de secretos (`credentials_v1`, `entropy_v1`) presenta falsos positivos y falsos negativos inherentes a cualquier escaneo por reglas y entropia.
- El taint tracking es a nivel de ejecucion y sesion; la model card no documenta garantias sobre ataques que se ejecuten por completo dentro del proceso hijo ya permitido.
- No hay informacion de sesgos ni idiomas, porque no aplica a un componente de seguridad.
- No se documenta soporte de canales distintos de stdio MCP; despliegues remotos sobre HTTP/SSE quedan fuera del ambito descrito.
- La lisencia MIT permite uso comercial sin restricciones de lacticencia, pero se debe cumplir con la atribucion y conservar el aviso de copyright.

## Enlaces

- Hugging Face: https://huggingface.co/Granis87/agent-firewall
- GitHub: https://github.com/RobinALG87/agent-firewall
- PyPI: https://pypi.org/project/agent-firewall-core/
- Repositorio relacionado MnemoCore: https://github.com/RobinALG87/MnemoCore-Persistent-Cognitive-Ai-Memory
- Paquete relacionado agent-evidence: https://huggingface.co/Granis87/agent-evidence
- PyPI agent-evidence-core: https://pypi.org/project/agent-evidence-core/
