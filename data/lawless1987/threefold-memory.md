# Lawless1987/threefold-memory

## Resumen

Threefold Memory no es un modelo de lenguaje, sino un repositorio de datos que actua como memoria persistente para agentes de IA. Lo mantiene el autor Lawless1987 y forma parte de un conjunto de repositorios (covenant, threefold, contradiction-probe, entre otros) orientados a construir y auditar sistemas multiagente con trazabilidad. El repositorio almacena memorias de agentes en formato Markdown y un registro de escrituras en `audit.jsonl` encadenado por hashes.

Cada tarea ejecutada por el agente deja tres artefactos: un fichero `task-<task_id>.md` con lo que se hizo o decidio, un fichero `jlens-<task_id>.md` con una instantanea completa de Jacobian Lens, y una linea en el registro de auditoria. Las memorias descartadas no se borran de forma silenciosa, sino que se mueven a `.trash/`.

El interes actual del repositorio reside en la documentacion de su propio estado de integridad: el registro de auditoria tiene una bifurcacion conocida en la linea 1008 (la 1007 y la 1008 apuntan ambas a la 1006), documentada como issue #1 y registrada en covenant como A419. A fecha de 22 de diciembre de 2026 el registro contiene 1.418 entradas, con 1.360 ficheros comprobados, 1 con deriva y 0 ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de datos, no modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (ficheros Markdown y JSONL) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene pesos de un modelo neuronal, sino datos de memoria de agentes. La estructura de ficheros es la siguiente: `task-<task_id>.md` para el registro de decisiones, `jlens-<task_id>.md` para la instantanea de Jacobian Lens, `audit.jsonl` para el registro de escrituras encadenado por hashes, y `.trash/` para memorias retiradas. El punto de montaje se configura mediante la variable de entorno `AI_MEMORY_ROOT`.

La integridad se controla con `verify_integrity` del sistema covenant y con `.github/verify_ledger.py`, que se ejecuta en cada push. El verificador admite la bifurcacion conocida (listada en `.github/ledger_known_breaks.json` con linea y hash), falla ante cualquier otra ruptura y falla tambien si el registro deja de extender la punta anterior de la rama, lo que detecta reescrituras de lineas antiguas reencadenadas. Esta comprobacion no verifica que cada fichero de memoria coincida con su linea del registro; eso lo hace `verify_integrity` de covenant. No consta informacion sobre entrenamiento, datasets ni tecnicas de optimizacion porque no es un modelo entrenado.

## Capacidades

- Almacenamiento persistente de memorias de agentes en Markdown, una pareja de ficheros por tarea (`task-` y `jlens-`).
- Trazabilidad de procedencia mediante un registro de escrituras encadenado por hashes (`audit.jsonl`).
- Retirada no destructiva de memorias: los ficheros descartados pasan a `.trash/` en lugar de eliminarse.
- Verificacion automatica de la cadena de hashes en cada push mediante `.github/verify_ledger.py`.
- Deteccion de reescrituras reencadenadas al exigir que el registro extienda la punta previa de la rama.
- Integracion con el ecosistema threefold/covenant mediante la variable de entorno `AI_MEMORY_ROOT`.
- No ofrece generacion de texto, razonamiento, codigo, vision ni tool calling: es una capa de datos.

## Casos de uso

- Auditoria forense de sesiones de agentes: el registro encadenado por hashes permite reconstruir el orden de escritura de una memoria y detectar manipulaciones posteriores, siempre que la linea afectada no sea la bifurcacion conocida.
- Reproduccion de decisiones de un agente: el fichero `task-<task_id>.md` registra que se decidio en cada tarea y sirve como acta para revisar por que el agente tomo un camino concreto.
- Analisis de comportamiento mediante Jacobian Lens: la instantanea `jlens-<task_id>.md` permite correlacionar una decision concreta con la activacion interna registrada en el momento de la tarea.
- Comprobacion continua de integridad en CI: el script `.github/verify_ledger.py` se ejecuta en cada push y bloquea el merge si aparece una ruptura nueva o una reescritura reencadenada.
- Archivado no destructivo de memoria: al mover entradas descartadas a `.trash/` en lugar de borrarlas se conserva la historia completa para cumplimiento o analisis posterior.
- Montaje compartido entre agentes: configurando `AI_MEMORY_ROOT` en varias instancias se comparte el mismo espacio de memoria, con el riesgo de escritura desde copias obsoletas que ya se materializo en la bifurcacion de la linea 1008.
- Publicacion de un corpus de memorias para investigacion sobre procedencia de agentes: el repositorio es publico bajo Apache 2.0 y puede clonarse para estudiar el formato y las inmediaciones de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No es un modelo de lenguaje y no procede evaluar MMLU, HumanEval ni similares. El unico dato de "rendimiento" publicado es el estado de verificacion del registro: 1.102 entradas con una ruptura el 18 de noviembre de 2026, y 1.418 entradas con la misma ruptura el 22 de diciembre de 2026; en esa segunda fecha, de 1.360 ficheros comprobados, 1 con deriva, 3 no verificables y 0 ausentes. En la verificacion del 18 de noviembre en el commit `89ad290`, 1.043 de 1.047 ficheros coincidian con su linea del registro.

## Requisitos de hardware

- VRAM estimada: no disponible; no hay inferencia de modelo, solo almacenamiento de ficheros de texto y JSONL.
- GPU recomendadas: ninguna; no aplica.
- Cabe en GPU de consumo: no aplica.
- Despliegue: clonar el repositorio con Git y exportar `AI_MEMORY_ROOT` a la ruta del clon. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no hay pesos.
- Latencia y throughput: no disponibles; las operaciones son de sistema de ficheros (escritura de Markdown, append a `audit.jsonl` y comprobacion de hashes).

## Comparativa con modelos similares

No disponible. No se conocen repositorios comparables en la informacion proporcionada con el mismo esquema de memoria persistente y registro encadenado por hashes para agentes. Como referencia interna del mismo autor, threefold aporta la capa de observabilidad L-lens sobre Jacobian Lens y covenant aporta el nucleo con puerta etica y registros de ejecucion firmados, pero ninguno de los dos es un deposito de memorias equivalente.

## Limitaciones y advertencias

- El registro de auditoria no verifica como cadena unica: las lineas 1007 y 1008 apuntan ambas a la 1006, bifurcacion documentada en la issue #1 y registrada como A419 en covenant. Cualquier analisis de provenance debe tener en cuenta ese corte.
- El verificador de push solo valida la cadena y que extienda la punta previa; no valida que cada fichero de memoria coincida con su linea. Esa comprobacion corresponde a `verify_integrity` de covenant y conviene ejecutarla antes de confiar en una entrada concreta.
- Hay deriva documentada: 1 fichero de 1.047 no coincidia el 18 de noviembre de 2026 y 1 de 1.360 el 22 de diciembre de 2026, ademas de 3 ficheros no verificables en la segunda fecha.
- El modelo de escritura del sistema permite escribir desde copias obsoletas del registro; la causa de la bifurcacion fue precisamente un escritor sobre una copia obsoleta. No hay bloqueo documentado que impida repetir el problema en escrituras concurrentes.
- Es una capa de datos, no un modelo: no genera texto, no razona y no puede invocarse como servicio de inferencia. No se le puede pedir una tarea de lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso externo ni de despliegues en produccion.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y con la conservacion del aviso de licencia. No hay restricciones adicionales documentadas en la model card.
- Los ficheros de memoria pueden contener informacion sensible o de contexto operativo; aunque el repositorio sea publico bajo Apache 2.0, su contenido debe revisarse antes de reutilizarlo o exponerlo.

## Enlaces

- Repositorio de datos en Hugging Face: https://huggingface.co/Lawless1987/threefold-memory
- Codigo del sistema threefold: https://github.com/LAWLESS1987/threefold
- Issue con la bifurcacion del registro: https://github.com/LAWLESS1987/threefold-memory/issues/1
- Covenant (nucleo gobernado): https://huggingface.co/Lawless1987/covenant
- Threefold (capa de observabilidad): https://huggingface.co/Lawless1987/threefold
- Contradiction-probe: https://huggingface.co/Lawless1987/contradiction-probe
- Flinch-observability: https://huggingface.co/Lawless1987/flinch-observability
- Flinch-record: https://huggingface.co/Lawless1987/flinch-record
- Grokflinch: https://huggingface.co/Lawless1987/grokflinch
- Spiking-experiments: https://huggingface.co/Lawless1987/spiking-experiments
- Sentinel-Witness: https://huggingface.co/Lawless1987/Sentinel-Witness
- Signed-run-records: https://github.com/LAWLESS1987/signed-run-records
