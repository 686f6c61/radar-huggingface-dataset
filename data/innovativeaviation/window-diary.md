# innovativeaviation/window-diary

## Resumen

Window Diary es un plugin y utilidad de línea de comandos para Claude Code que proporciona una memoria compartida entre todas las ventanas de Claude Code abiertas en una o varias máquinas. El problema que resuelve es la falta de coordinación entre sesiones: cuando un desarrollador abre varias ventanas (una para arreglar un bug, otra para desplegar, otra en un servidor remoto), ninguna sabe lo que han hecho las demás, y el usuario acaba actuando de intermediario. Window Diary sustituye esa coordinación manual por un diario append-only en texto plano.

Técnicamente no es un modelo de lenguaje: es una herramienta escrita en un único archivo Python (solo biblioteca estándar, requiere Python 3.8 o superior) que sincroniza un archivo `diary.log` alojado en una máquina "hub" elegida por el usuario, al que las demás máquinas acceden por SSH usando los hosts ya configurados en `~/.ssh/config`. No hay servidor propio, ni cuenta, ni telemetría, ni llamadas a modelos.

Su relevancia ahora es práctica: encaja en el ecosistema de agentes de Claude Code mediante un hook `SessionStart` (que inyecta las últimas 25 líneas del diario en el contexto al arrancar, reanudar, ejecutar `/clear` o compactar contexto) y una skill que indica al agente cuándo merece la pena escribir una línea. Publicado el 23 de diciembre de 2026 bajo licencia MIT, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; herramienta CLI/plugin en Python (un único archivo, biblioteca estándar) |
| Parametros totales | No aplica |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica al modelo; el hook inyecta las últimas 25 líneas del diario en el contexto de Claude Code |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (la documentación está en inglés) |
| Licencia | MIT |
| Formato de pesos | No aplica; distribución como repositorio con `window_diary.py`, `install.py`, skill `SKILL.md` y manifiesto de plugin `.claude-plugin` |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos. La arquitectura de la herramienta se organiza en torno a tres piezas: un diario append-only (`~/.claude/window-diary/diary.log`) en la máquina hub; un mecanismo de lectura/escritura remota por SSH desde el resto de máquinas, con cola local cuando el hub no es alcanzable y copia local de respaldo para lecturas marcadas como potencialmente obsoletas; y una integración con Claude Code compuesta por un hook `SessionStart` y una skill.

El hook se ejecuta al inicio de sesión, al reanudar, tras `/clear` y tras la compactación de contexto, e imprime la etiqueta de ventana (`máquina/proyecto/sesión`), el comando exacto para escribir una línea y las últimas líneas del diario. La skill define qué se considera una línea digna de registro (decisiones, handoffs, archivos movidos, despliegues, trabajo a medias) y qué no debe escribirse nunca. Las colas y copias se mantienen por hub, de modo que las líneas pendientes de un hub no se envían jamás a otro distinto.

El instalador copia el script a `~/.claude/window-diary/`, escribe `config.json`, instala la skill en `~/.claude/skills/window-diary/SKILL.md` sin sobrescribir archivos que no haya creado él mismo (registra ruta y huella de su copia, y `--uninstall` solo borra esa copia si no ha sido modificada) y añade un único hook `SessionStart` a `~/.claude/settings.json` tras crear una copia de seguridad `settings.json.bak-window-diary-<time>`. Si el JSON no es válido o la estructura de `hooks` no es la esperada, el instalador aborta antes de escribir. Es idempotente y respeta enlaces simbólicos y permisos.

## Capacidades

- Memoria compartida append-only entre múltiples ventanas de Claude Code, en una o varias máquinas.
- Sincronización remota por SSH usando los alias existentes en `~/.ssh/config`, sin contraseña interactiva (claves o agente SSH).
- Cola local con entrega diferida cuando el hub está caído; lectura con respaldo local marcado como posiblemente obsoleto.
- Aislamiento de colas por hub: las líneas pendientes de un hub nunca se envían a otro.
- Hook `SessionStart` que inyecta contexto al arrancar, reanudar, tras `/clear` y tras compactación de contexto.
- Skill que guía al agente sobre cuándo registrar una línea y qué contenido está prohibido.
- Comandos CLI: `write`, `read <n>`, `status`, `flush` y `configure --hub-host --machine`.
- Instalación como plugin de Claude Code vía marketplace (`/plugin marketplace add GIANLUIGI67/window-diary` y `/plugin install window-diary@window-diary`) o con `python3 install.py`, incluido modo `--hub-host` y `--machine`.
- Ejecución sin instalación mediante `claude --plugin-dir /path/to/window-diary`.
- Sin servidor, sin cuenta, sin telemetría y sin llamadas a modelos.
- Detección de doble ejecución cuando plugin e instalador conviven: el hook imprime el bloque una sola vez por inicio de sesión.

## Casos de uso

- Coordinación de ventanas en una sola máquina: con varias ventanas de Claude Code trabajando en paralelo sobre el mismo repositorio, cada una lee al arrancar las últimas 25 líneas del diario y sabe qué decisiones ha tomado la otra, evitando acciones duplicadas o contradictorias.
- Trabajo distribuido entre portátil y servidor: una ventana en el portátil registra "Pushed main 8cf4897: fixes login redirect; migration 0042 applied" y una ventana en el servidor lo ve al reanudar, sin que el usuario tenga que copiar mensajes entre terminales.
- Handoffs entre sesiones: antes de cerrar una ventana que deja trabajo a medias, se escribe una línea con el estado; la siguiente sesión que arranca en el mismo proyecto recibe ese contexto automáticamente vía hook.
- Coordinación de operaciones largas: tareas como una copia de 16,5 GB con ETA de horas se anotan con el aviso de "no mover /archive", de modo que otra ventana evita tocar el directorio afectado.
- Registro de decisiones técnicas en equipos pequeños: el diario append-only funciona como bitácora ligera de despliegues, migraciones y cambios de credenciales (por ejemplo, un rotado de contraseña de staging) consultable con `read 50`.
- Supervisión de subagentes: anotar que se ha pedido a un agente revisor que compruebe un PR y que se espera respuesta permite que otra ventana no repita la petición ni adelante trabajo dependiente.
- Entornos sin infraestructura dedicada: al no requerir servidor ni cuenta y funcionar con SSH y Python 3.8, encaja en estaciones de trabajo personales, homelabs y VPS modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU ni VRAM: es una herramienta de línea de comandos en Python.
- Requiere Claude Code y Python 3.8 o superior (presente en Linux; en macOS con Command Line Tools mediante `xcode-select --install`).
- Para uso multimáquina, requiere SSH sin contraseña interactiva desde cada máquina al hub (claves o agente SSH).
- Cualquier máquina puede actuar como hub (escritorio, servidor doméstico, VPS); el hub solo necesita el script en la ruta indicada por `remote_command`, por defecto `~/.claude/window-diary/window_diary.py`.
- Sin dependencias externas: solo biblioteca estándar de Python.
- Latencia y throughput: no disponibles; la operación dominante es una lectura o escritura de una línea de log, local en el hub y por SSH en el resto de máquinas.

## Comparativa con modelos similares

| Herramienta | Tipo | Requiere servidor o cuenta | Transporte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Window Diary | Plugin/CLI de memoria compartida para Claude Code | No | Archivo en hub + SSH | MIT | Repo en Hugging Face; plugin vía marketplace de Claude Code |
| Herramientas de memoria de agentes basadas en servicios gestionados | Memoria de agentes | Sí | API HTTP | No disponible | No disponible (no se proporcionan referencias) |
| Archivos de contexto por proyecto (`CLAUDE.md`, notas manuales) | Alternativa manual | No | Sistema de archivos local | No disponible | Integrado en Claude Code, sin sincronización entre máquinas |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un sistema de recuperación semántica: la memoria es un log de texto plano de una línea por evento, sin indexado ni búsqueda semántica.
- La ventana de contexto inyectada se limita a las últimas 25 líneas del diario; el historial más antiguo requiere consulta manual con `read`.
- La sincronización depende de SSH operativo y sin contraseña interactiva; si el hub es inalcanzable, las escrituras quedan en cola local y las lecturas usan una copia posiblemente obsoleta.
- Al cambiar de hub, las líneas pendientes del hub anterior no se envían al nuevo; hay que volver a apuntar al hub antiguo y ejecutar `flush` para entregarlas.
- Riesgo de fuga de información sensible en el diario: la documentación cita ejemplos como contraseñas rotadas; la skill define qué no debe escribirse, pero la responsabilidad recae en el agente y en el usuario.
- El instalador modifica `~/.claude/settings.json`; aborta si el JSON no es válido o la estructura de `hooks` no es la esperada, pero conviene revisar la copia de seguridad generada.
- Licencia MIT: permite uso comercial y modificación con atribución; no se identifican restricciones adicionales en la información disponible.
- Idiomas soportados no disponibles; la documentación está redactada en inglés.
- Metadatos del repositorio incompletos: sin pipeline, sin idiomas declarados, 0 descargas y 0 likes, lo que limita la validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/innovativeaviation/window-diary
- Repositorio del marketplace de plugins referenciado en la instalación: https://github.com/GIANLUIGI67/window-diary
- Documentación de Claude Code (plugins, hooks y skills): no disponible en la información proporcionada
