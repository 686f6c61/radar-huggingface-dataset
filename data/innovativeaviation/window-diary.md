# innovativeaviation/window-diary

## Resumen

Window Diary es un componente de memoria compartida para Claude Code, no un modelo de lenguaje. Lo publica el usuario innovativeaviation en Hugging Face bajo licencia MIT y consiste en un unico script de Python (solo biblioteca estandar) que mantiene un diario append-only en texto plano, sincronizado entre distintas maquinas a traves de SSH. Resuelve un problema operativo concreto: cuando se abren varias ventanas de Claude Code en paralelo (en local, en un portatil y en un servidor remoto), ninguna sabe que estan haciendo las otras, y el desarrollador acaba haciendo de mensajero entre ellas.

El mecanismo es deliberadamente simple: un hook `SessionStart` lee las ultimas lineas del diario al arrancar, al reanudar, tras `/clear` y tras la compactacion de contexto, e inyecta ese bloque en el contexto de la ventana; una skill indica al agente cuando merece la pena anadir una linea (decisiones, handoffs, ficheros movidos, despliegues) y que nunca debe escribirse. No hay servidor, ni cuenta, ni telemetria, ni llamadas a modelos: solo ficheros en las maquinas del usuario y su propio SSH.

Es relevante ahora porque el uso de agentes de codigo en multiples sesiones concurrentes es cada vez mas comun y la coordinacion entre ventanas es un punto debil de las herramientas actuales. Window Diary ofrece una solucion minima, auditable y sin dependencias externas para ese problema, aunque no es un modelo entrenado ni publica pesos, arquitectura ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; es un script de Python (un unico fichero, biblioteca estandar) con un hook `SessionStart` y una skill para Claude Code |
| Parametros totales | No aplica (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica al componente; el hook lee por defecto las ultimas 25 lineas del diario y las inyecta en el contexto de la ventana |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (el diario es texto libre; la documentacion esta en ingles) |
| Licencia | MIT |
| Formato de pesos | No aplica; el artefacto distribuido es codigo Python (`window_diary.py`, `install.py`, `SKILL.md`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal. El sistema se compone de tres piezas: un hub (cualquier maquina elegida por el usuario, como un escritorio, un servidor casero o un VPS) que guarda `~/.claude/window-diary/diary.log`; un cliente Python que lee y escribe ese fichero, en local si la ventana corre en el hub o por SSH si corre en otra maquina usando los hosts ya definidos en `~/.ssh/config`; y una integracion con Claude Code formada por un hook `SessionStart` y una skill.

El diseno incluye varios detalles de robustez destacables. Si el hub no es accesible, las lineas se encolan localmente y se entregan en la siguiente escritura, mientras que las lecturas caen a la ultima copia disponible marcada como posiblemente obsoleta. La cola y la copia se mantienen por hub, de modo que las lineas pendientes de un hub nunca se envian a otro distinto. El instalador copia el script y la skill, escribe `config.json`, anade un unico hook a `~/.claude/settings.json` tras crear una copia de seguridad con marca temporal, no duplica el hook si se ejecuta de nuevo, respeta los symlinks de dotfiles y se detiene sin escribir nada si el JSON de settings no es valido o la estructura de `hooks` no es la esperada. Tampoco sobrescribe un `SKILL.md` que no haya instalado el mismo, y `--uninstall` solo elimina su propia copia si no ha sido modificada.

## Capacidades

- Memoria compartida entre ventanas de Claude Code en una misma maquina o en varias, con un diario append-only en texto plano.
- Inyeccion automatica de contexto al inicio de sesion, al reanudar, tras `/clear` y tras la compactacion de contexto, mediante un hook `SessionStart`.
- Etiquetado de cada entrada con `machine/project/session`, de modo que las lineas son atribuibles a una ventana concreta.
- Sincronizacion entre maquinas por SSH sin servidor, sin cuenta y sin telemetria.
- Cola local con reintento cuando el hub esta caido y lectura degradada a la ultima copia conocida, marcada como posiblemente obsoleta.
- Skill que define cuando escribir una linea y que contenido debe evitarse.
- Instalacion como plugin de Claude Code (`/plugin marketplace add` y `/plugin install`) o mediante `install.py`.
- Comandos de linea de ordenes: `write`, `read`, `status` y `flush`.
- Sin llamadas a modelos ni dependencias externas: solo Python 3.8 o superior y la biblioteca estandar.

## Casos de uso

- Coordinacion de varias ventanas de Claude Code en un mismo proyecto: una ventana que arregla un bug y otra que prepara un despliegue leen al arrancar las ultimas lineas del diario y saben que la otra ya hizo push de un commit o aplico una migracion, evitando trabajo duplicado y conflictos.
- Trabajo distribuido entre portatil y servidor: la ventana del servidor anota que hay una copia al NAS en curso y que no se debe mover `/archive`; la ventana del portatil lo ve al iniciar y no interfiere en esa ruta.
- Handoffs entre agentes: una ventana anota que ha pedido a un agente revisor que compruebe un PR y que espera respuesta; otra ventana puede retomar el hilo sabiendo el estado exacto.
- Registro operativo ligero de despliegues y cambios: cada push, migracion o rotacion de credenciales queda como una linea con marca temporal y zona horaria, consultable con `read 50` sin depender de herramientas de observabilidad.
- Entornos con conectividad intermitente: si el hub esta caido, las lineas se encolan y se entregan en la siguiente escritura; util en servidores remotos o portatiles que alternan entre redes.
- Equipos o usuarios que exigen ausencia de servicios de terceros: al no haber servidor, cuenta ni telemetria y usar solo SSH propio, encaja en entornos con requisitos estrictos de privacidad o cumplimiento.
- Depuracion de sesiones largas: tras una compactacion de contexto, el hook vuelve a inyectar las ultimas lineas del diario, de modo que la ventana recupera el estado de coordinacion aunque haya perdido el historial detallado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de lenguaje, no aplican metricas como MMLU, HumanEval o GSM8K. La unica referencia de rendimiento en la documentacion es funcional: el hook lee por defecto las ultimas 25 lineas del diario, y `read` acepta un numero de lineas como argumento (por ejemplo, `read 50`).

## Requisitos de hardware

- VRAM: no aplica; no se ejecuta ningun modelo neuronal.
- CPU y memoria: minimos, un script de Python 3.8 o superior con biblioteca estandar. Python viene con Linux y, en macOS, con las Command Line Tools (`xcode-select --install`).
- GPU: no se requiere ninguna.
- Almacenamiento: un fichero de log de texto plano (`~/.claude/window-diary/diary.log`) mas la configuracion y la cola local; el tamano depende del numero de entradas.
- Red: SSH sin contrasena desde cada maquina hacia el hub (claves o agente) cuando se usa en modo multi-maquina; en modo local no requiere red.
- Despliegue: como plugin de Claude Code o mediante `install.py`; el hub necesita el script en la ruta indicada por `remote_command` (por defecto `~/.claude/window-diary/window_diary.py`).
- Latencia y throughput: no disponibles; la unica operacion remota es una lectura o escritura de un fichero de texto por SSH.

## Comparativa con modelos similares

| Aspecto | Window Diary | Servidor de memoria tipo MCP | Notas manuales compartidas |
|---|---|---|---|
| Naturaleza | Script Python + hook y skill de Claude Code | Servicio con protocolo MCP | Documento o wiki mantenido a mano |
| Infraestructura | Ninguna; SSH a una maquina propia | Requiere proceso servidor y, a menudo, base de datos | Ninguna o la del wiki |
| Sincronizacion multi-maquina | Si, por SSH | Si, segun implementacion | Depende de la herramienta |
| Inyeccion automatica en contexto | Si, via hook `SessionStart` | Si, via llamadas a herramientas | No |
| Dependencias | Solo biblioteca estandar de Python | Habitualmente varias | No aplica |
| Privacidad | Sin cuenta, sin telemetria, sin llamadas a modelos | Variable | Variable |
| Licencia | MIT | Variable | Variable |

No se dispone de datos comparativos de rendimiento ni de otros proyectos concretos en la informacion proporcionada; la tabla anterior contrasta enfoques generales, no implementaciones verificadas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no debe evaluarse como tal. Cualquier expectativa de inferencia es incorrecta.
- El diario es texto libre: la calidad de la informacion depende de que el agente escriba entradas utiles y concisas; la skill orienta, pero no garantiza el contenido.
- El crecimiento del log es append-only y no se describe mecanismo de rotacion, compactacion ni purga; en uso intensivo el fichero puede crecer sin limite.
- Las lecturas pueden devolver una copia obsoleta si el hub es inaccesible; la propia documentacion advierte de que esa copia se marca como posiblemente obsoleta, pero el consumidor debe tenerlo en cuenta.
- La cola de escritura es por hub: si se cambia de hub, las lineas pendientes del anterior no se envian al nuevo hasta volver a el y ejecutar `flush`.
- El modo multi-maquina exige SSH sin contrasena desde cada maquina al hub; es un requisito de configuracion y una superficie de seguridad a gestionar por el usuario.
- El instalador modifica `~/.claude/settings.json`; aunque crea copia de seguridad y valida el JSON, conviene revisar el resultado en entornos con configuracion gestionada.
- La documentacion disponible esta en ingles y no se declaran idiomas soportados para el contenido del diario.
- No hay informacion sobre pruebas, cobertura, versionado de releases ni mantenimiento a largo plazo; el repositorio figura con 0 descargas y 0 likes en Hugging Face.
- La licencia MIT permite uso comercial y modificacion, pero no incluye garantia alguna.

## Enlaces

- Hugging Face: https://huggingface.co/innovativeaviation/window-diary
- Repositorio del plugin (referenciado en la model card para `/plugin marketplace add`): https://github.com/GIANLUIGI67/window-diary
