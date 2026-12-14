# Lawless1987/threefold-memory

## Resumen

Threefold Memory no es un modelo de lenguaje, sino un repositorio de datos de memoria persistente para agentes de IA. Lo publica el autor Lawless1987 bajo licencia Apache 2.0 como parte del ecosistema Threefold, un conjunto de herramientas centradas en observabilidad y trazabilidad de sistemas multiagente. El repositorio almacena memorias de agente en formato Markdown junto con un libro mayor (ledger) encadenado por hashes que registra cada escritura, lo que permite auditar el origen y la integridad de cada recuerdo.

El problema que aborda es la falta de trazabilidad en la memoria de agentes: en lugar de borrados silenciosos, cada entrada se versiona mediante commits de Git y se registra en `audit.jsonl`, un fichero JSONL con encadenamiento criptografico. Las memorias se organizan en tres tipos: `task-<task_id>.md` (qué se hizo o decidió), `jlens-<task_id>.md` (instantánea completa del Jacobian-lens) y entradas en `.trash/` para memorias marcadas como eliminadas. El código asociado vive en el repositorio threefold del mismo autor.

Es relevante para desarrolladores que construyen agentes que necesitan memoria auditable: el propio autor documenta un fallo conocido en el ledger (bifurcación en la línea 1008, registrada como A419) y ha incorporado una verificación automática en cada push mediante `.github/verify_ledger.py`. No se dispone de información sobre arquitectura de modelo, parámetros ni contexto, porque este repositorio no contiene pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de datos, no de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica; memorias en Markdown (`.md`) y ledger en JSONL (`audit.jsonl`) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: este repositorio no contiene un modelo entrenado ni pesos. Su "arquitectura" es un esquema de almacenamiento con tres artefactos por tarea: un fichero `task-<task_id>.md` con la decisión o acción registrada, un fichero `jlens-<task_id>.md` con una instantánea del Jacobian-lens (etiquetada `type:jlens` en el cuerpo o la descripción) y una línea en `audit.jsonl`. El ledger está encadenado por hashes y se versiona mediante Git; las memorias descartadas se mueven a `.trash/` en lugar de eliminarse.

El flujo de escritura lo ejecuta `put_covenant_memory.sh`, que tras cada operación de escritura hace commit y push al remoto configurado. La verificación de integridad se realiza con `verify_integrity` del sistema covenant y con `.github/verify_ledger.py`, que en cada push comprueba que el ledger extiende el del tip anterior de la rama, detecta reescrituras de líneas antiguas y falla ante cualquier ruptura no registrada. Según la model card, en la verificación del 2026-11-18 sobre el commit `89ad290` se encontraron 1.043 de 1.047 memorias coincidentes, 1 desviada y 0 ausentes.

## Capacidades

- Almacenamiento persistente de memorias de agente con identidad de tarea (`task_id`).
- Registro de procedencia mediante ledger JSONL encadenado por hashes.
- Conservación de instantáneas Jacobian-lens completas por tarea.
- Borrado reversible: las memorias descartadas pasan a `.trash/` en lugar de eliminarse.
- Verificación automática de integridad del ledger en cada push (`.github/verify_ledger.py`).
- Detección de reescrituras de líneas antiguas y re-encadenados.
- Composición con el resto del stack: covenant, threefold, contradiction-probe, flinch-observability, spiking-experiments y Sentinel-Witness.
- No ofrece generación de texto, razonamiento, código, visión ni tool calling: es infraestructura de datos.

## Casos de uso

- Auditoría de decisiones de agentes: cada decisión queda en `task-<task_id>.md` con su línea correspondiente en `audit.jsonl`, lo que permite reconstruir qué hizo un agente y cuándo, y detectar manipulaciones posteriores del registro.
- Trazabilidad en sistemas multiagente: al compartir un `AI_MEMORY_ROOT` común, varios agentes escriben memorias bajo una misma identidad de tarea y el ledger conserva el orden y la autoría de cada escritura.
- Depuración de comportamiento anómalo: las instantáneas `jlens-<task_id>.md` permiten comparar el estado interno registrado por el Jacobian-lens en el momento de una acción con el resultado observado.
- Cumplimiento y gobernanza: el encadenamiento por hashes y la verificación en CI proporcionan evidencia verificable de que el historial no se ha reescrito, útil en entornos regulados.
- Análisis forense de fallos: la bifurcación documentada en la línea 1008 y el registro A419 sirven como caso de estudio reproducible de cómo detectar y localizar una ruptura de cadena.
- Integración en pipelines de agentes: exportando `AI_MEMORY_ROOT` y ejecutando `put_covenant_memory.sh`, el agente persiste memoria entre sesiones sin depender de una base de datos externa.
- Investigación en observabilidad de IA: combinado con threefold y flinch-observability, permite correlacionar memorias, mediciones y puntuaciones ciegas de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente aporta métricas de integridad del propio ledger: 1.102 entradas con una ruptura (bifurcación en la línea 1008) y, en la verificación del 2026-11-18, 1.043 de 1.047 memorias coincidentes con su línea de ledger, 1 desviada y 0 ausentes.

## Requisitos de hardware

- VRAM: no aplica; no hay inferencia de modelo.
- GPU: no aplica.
- CPU y RAM: suficiente para clonar el repositorio y ejecutar los scripts de verificación en Python; el coste depende del tamaño del ledger y de las memorias.
- Almacenamiento: el repositorio crece con cada escritura, ya que cada memoria y cada línea de ledger se versionan en Git.
- Despliegue: clonar el repositorio y exportar `AI_MEMORY_ROOT=/ruta/a/threefold-memory`; opcionalmente configurar un remoto Git para que `put_covenant_memory.sh` haga push automático.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Sistema | Tipo | Trazabilidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| Threefold Memory | Repositorio de memoria de agente | Ledger JSONL encadenado por hashes, verificación en CI | Apache 2.0 | Hugging Face y GitHub |
| covenant (mismo autor) | Núcleo multiagente gobernado | Registros de ejecución firmados | no disponible en la información | Hugging Face y GitHub |
| threefold (mismo autor) | Capa de observabilidad L-lens | Medición por tarea | no disponible en la información | Hugging Face y GitHub |
| Memorias de agente en frameworks genéricos | Almacén vectorial o base de datos | Habitualmente sin cadena de hashes ni auditoría de borrados | Variable | Variable |

No se dispone de información sobre alternativas de terceros con funcionalidad equivalente verificable.

## Limitaciones y advertencias

- El ledger tiene una ruptura conocida y no resuelta: las líneas 1007 y 1008 apuntan ambas a la 1006, lo que bifurca la cadena; la causa es indeterminada según el autor.
- La verificación en CI comprueba la continuidad del ledger, pero no que cada fichero de memoria coincida con su línea; eso requiere `verify_integrity` de covenant, que en la última comprobación registrada detectó 1 memoria desviada.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face, y el ecosistema es de un único autor; no hay validación externa publicada.
- No es un modelo de IA: no genera texto ni razona; quien busque capacidades de lenguaje debe acudir a otro recurso.
- Idiomas soportados no disponibles; las memorias son texto libre en Markdown.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte.
- El esquema depende de convenciones de nombres (`task-<task_id>.md`, `jlens-<task_id>.md`) y de scripts concretos (`put_covenant_memory.sh`); cambios en ellos pueden romper la trazabilidad.
- La fecha de creación del repositorio (2026-10-26) y la de actualización (2026-12-13) son posteriores a la fecha actual de muchos entornos, lo que conviene verificar antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lawless1987/threefold-memory
- Código en GitHub: https://github.com/LAWLESS1987/threefold
- Issue del ledger: https://github.com/LAWLESS1987/threefold-memory/issues/1
- covenant: https://huggingface.co/Lawless1987/covenant
- signed-run-records: https://github.com/LAWLESS1987/signed-run-records
- threefold: https://huggingface.co/Lawless1987/threefold
- contradiction-probe: https://huggingface.co/Lawless1987/contradiction-probe
- flinch-observability: https://huggingface.co/Lawless1987/flinch-observability
- flinch-record: https://huggingface.co/Lawless1987/flinch-record
- grokflinch: https://huggingface.co/Lawless1987/grokflinch
- spiking-experiments: https://huggingface.co/Lawless1987/spiking-experiments
- Sentinel-Witness: https://huggingface.co/Lawless1987/Sentinel-Witness
