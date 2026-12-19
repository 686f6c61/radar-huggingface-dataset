# jrubiosainz/hill-d18-s4-s3-6b4cc14d-20261218-sealed

## Resumen

`hill-d18-s4-s3-6b4cc14d-20261218-sealed` es una política de control para robótica (pipeline `robotics`) publicada por el usuario jrubiosainz dentro del ecosistema Microduck, orientada a la tarea de arena `hill-climb-1m5`. El artefacto principal es un grafo ONNX (`policy.onnx`) que actúa como política de locomoción, no un modelo de lenguaje: no hay tokenizador, ni contexto textual, ni generación de texto. Su relevancia es acotada y de nicho: sirve como registro reproducible de una política derivada por fusión de varios modelos base de la misma familia.

El modelo se obtiene por *merge* de cuatro políticas previas (`microduck-hill-climb-1m5-hv3x-678af340`, `microduck-hill-quicksilver-v3`, `microduck-hill-1m5` y `microduck-hill-remix-leader3`) y conserva el grafo y el mecanismo de *fallback* de su padre inmediato. La model card es explícita: la evaluación es **solo en simulación y en muestra** sobre los cinco arranques oficiales, con un tiempo medio de 0,735 s y velocidad de comando seleccionada de 0,15 m/s. No es un resultado de leaderboard ni una validación de generalización.

El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 *likes* en el momento de la consulta, y la fecha de creación es 2026-12-18. Se trata, por tanto, de un artefacto de trazabilidad experimental más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX de política de control; no se detalla la topología interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |
| Libreria | microduck |
| Pipeline | robotics |
| Tarea / evento | hill-climb-1m5 (Microduck Arena) |
| Velocidad de comando | 0,15 m/s |
| SHA-256 de `policy.onnx` | `6b4cc14d80a91af2b21a49efca50c1ed6c799955d1a2c202bdc26716516a8608` |
| Modelos base (merge) | 4 políticas Microduck Hill (ver enlaces) |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna más allá de que el artefacto es un grafo ONNX consumido por la librería `microduck` y etiquetado como `microduck-policy`. El modelo no se entrena desde cero en esta ficha: es el resultado de una fusión (*merge*) de cuatro políticas base, con el padre inmediato `jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340` en el commit `8e3e56c725125d3bad501e30f5620e1dd9888cce` (SHA-256 de política `678af34027a9a230e8324e3e67e90d51e18676b4958776c79b9b11ef251abff2`). El candidato retiene el grafo y el *fallback* del padre.

La procedencia por semilla está documentada de forma granular. Las semillas 1, 2 y 5 permanecen sin cambios respecto al padre HV3x. La semilla 3 proviene de la fuente propia `s3W03` y la semilla 4 de `s4H31`; en ambas se preservan las acciones históricas de cabeza y cuello, y el prefijo de acciones K26 se verificó contra HV3x. La reproducción utilizó 62 filas, excluyendo las filas 62-63. No se documentan volúmenes de datos de entrenamiento, composición del dataset ni uso de RLHF o DPO, porque el objeto no es un modelo generativo.

La verificación es un punto destacable del artefacto: la evaluación oficial se repitió en dos procesos ARM64 independientes y dos procesos x86-64 independientes, con acuerdo en los tiempos por semilla y cero avisos. Se incluye un recibo x86 sin modificar (`x86-replay-receipt.json`) y un paquete delta separado con recibo ARM, verificado contra la misma política y los mismos hashes de acciones por semilla. No se ha ejecutado ningún verificador de elegibilidad y la card no reclama aceptación ni posición en ranking.

## Capacidades

- Control de locomoción en simulación para la tarea `hill-climb-1m5` de Microduck Arena, con comando de velocidad de 0,15 m/s.
- Ejecución determinista y reproducible: cuatro ejecuciones independientes (2 ARM64, 2 x86-64) coinciden en tiempos por semilla con cero avisos.
- Fusión de políticas: incorpora linaje de cuatro modelos base y conserva el grafo y el *fallback* del padre inmediato.
- Trazabilidad criptográfica: hash SHA-256 del artefacto ONNX, hashes de arrays y de raíz por semilla, y recibos de reproducción adjuntos.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni *tool calling*: no es un modelo de lenguaje.
- No hay soporte multilingüe ni modo *thinking*: no aplica.
- Uso declarado exclusivamente en simulación; la propia card prohíbe su uso en un robot físico.

## Casos de uso

- Reproducción de experimentos en Microduck Arena: el artefacto permite replicar la evaluación oficial en ARM64 y x86-64 con hashes verificables, lo que resulta adecuado para auditar resultados de políticas derivadas por merge.
- Control de agente simulado en la tarea `hill-climb-1m5`: la política puede cargarse como grafo ONNX en el entorno de simulación para ejecutar los cinco arranques oficiales a 0,15 m/s.
- Línea base para comparación de políticas: al conservar el grafo y el *fallback* de HV3x y documentar la procedencia por semilla, sirve como referencia controlada frente a nuevas variantes de la familia Hill.
- Análisis de linaje y atribución de modelos: los hashes de arrays y raíz por semilla permiten rastrear qué componente de la fusión aporta cada semilla (por ejemplo, `s3W03` para la semilla 3 y `s4H31` para la semilla 4).
- Integración en pipelines de verificación continua: el recibo x86 y el paquete delta ARM encajan en un *checker* automatizado que valide hashes de política y de acciones antes de aceptar un candidato.
- Estudio de metodología de merge en robótica: documenta un caso concreto de combinación de cuatro políticas con verificación cruzada de prefijos de acción K26 frente al padre HV3x.
- Docencia o divulgación sobre reproducibilidad en IA: ejemplo de ficha con hashes, recibos y exclusiones explícitas (filas 62-63) para ilustrar buenas prácticas de trazabilidad.

## Benchmarks y rendimiento

La model card incluye una evaluación en simulación sobre los cinco arranques oficiales del evento `hill-climb-1m5`, en muestra y con velocidad de comando de 0,15 m/s:

| Semilla | Resultado | Tiempo |
|---:|---|---:|
| 1 | finish | 0,730 s |
| 2 | finish | 0,740 s |
| 3 | finish | 0,735 s |
| 4 | finish | 0,730 s |
| 5 | finish | 0,740 s |

Puntuación media: **0,735 s** (media aritmética de los cinco tiempos exactos por semilla). Se trata de una evaluación en muestra sobre los arranques oficiales, no de una medida de generalización. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no aplican al tipo de artefacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB y la card no publica número de parámetros ni tamaño del grafo ONNX.
- GPU recomendadas: no disponible. Al ser un grafo ONNX de política de control, es plausible su ejecución en CPU, pero la información proporcionada no lo confirma ni detalla aceleradores.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución vía la librería `microduck` cargando `policy.onnx`; se ha verificado en procesos ARM64 y x86-64. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. Los tiempos de 0,730-0,740 s corresponden a la finalización de la tarea por semilla en simulación, no a latencia de inferencia.
- Almacenamiento: el repositorio ocupa 0,0 GB según los metadatos de Hugging Face.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de las políticas base más allá de su condición de ancestros en el linaje, por lo que la comparativa se limita a parámetros estructurales y de licencia.

| Modelo | Rol en el linaje | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `hill-d18-s4-s3-6b4cc14d-20261218-sealed` (este) | Candidato (merge de 4) | no disponible | no aplica | 0,735 s de media en 5 semillas (en muestra) | apache-2.0 | Público en HF, 0 descargas |
| `jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340` | Padre inmediato | no disponible | no aplica | no disponible en esta ficha | no disponible | Público en HF |
| `HlibPlakhtii/microduck-hill-quicksilver-v3` | Base del merge | no disponible | no aplica | no disponible en esta ficha | apache-2.0 (según la card) | Público en HF |
| `a1rb4Ck/microduck-hill-1m5` | Base del merge | no disponible | no aplica | no disponible en esta ficha | no disponible | Público en HF |
| `rumezhak/microduck-hill-remix-leader3` | Base del merge | no disponible | no aplica | no disponible en esta ficha | no disponible | Público en HF |

## Limitaciones y advertencias

- Evaluación en muestra: los tiempos de 0,730-0,740 s corresponden a los cinco arranques oficiales y no demuestran generalización a otras condiciones iniciales.
- Solo simulación: la card prohíbe explícitamente usar esta política en un robot físico ("Do not use this policy on a physical robot").
- Sin verificación de elegibilidad: no se ha ejecutado ningún *eligibility checker*; la card no reclama aceptación en Arena ni posición en leaderboard.
- Procedencia parcial: las semillas 1, 2 y 5 son idénticas al padre HV3x; solo las semillas 3 y 4 aportan fuentes propias (`s3W03` y `s4H31`), por lo que la mejora atribuible al merge es acotada.
- Exclusión de datos: la reproducción usó 62 filas y excluyó las filas 62-63, lo que debe tenerse en cuenta al replicar.
- Riesgo de alucinación: no aplica (no es un modelo generativo).
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 en el artefacto, con avisos de atribución de los ancestros en `NOTICE` y `LICENSE` original preservado; conviene revisar dichos ficheros antes de redistribuir.
- Caveat de producción: repositorio de 0,0 GB, 0 descargas y 0 *likes*; es un artefacto experimental de trazabilidad, no una política validada para despliegue.
- Idiomas y contexto: no aplican; el artefacto no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/hill-d18-s4-s3-6b4cc14d-20261218-sealed
- Padre inmediato: https://huggingface.co/jrubiosainz/microduck-hill-climb-1m5-hv3x-678af340
- Base del merge (quicksilver v3): https://huggingface.co/HlibPlakhtii/microduck-hill-quicksilver-v3
- Base del merge (hill 1m5): https://huggingface.co/a1rb4Ck/microduck-hill-1m5
- Base del merge (remix leader3): https://huggingface.co/rumezhak/microduck-hill-remix-leader3
- Ficheros citados en la card (no enlazados): `policy.onnx`, `x86-replay-receipt.json`, `NOTICE`, `LICENSE`
