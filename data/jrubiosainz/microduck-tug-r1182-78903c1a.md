# jrubiosainz/microduck-tug-r1182-78903c1a

## Resumen

`jrubiosainz/microduck-tug-r1182-78903c1a` es una política de control para el entorno simulado Microduck Arena, concretamente la prueba de "Tug of War". Lo publica el usuario jrubiosainz como entrada para dicha arena, gestionada por Pollen Robotics, y está etiquetado con pipeline de robótica y librería `microduck`. Se distribuye en formato ONNX y no es un controlador para un robot físico, sino una política entrenada y evaluada exclusivamente en simulación.

Técnicamente es un *merge* derivado de hasta veinte modelos base publicados por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), con una búsqueda propia que modifica acciones cerca del final de cada combate y valida la mejora mediante repetición sobre el código de la arena. El modelo reporta una media de 169,724557 cm en cinco combates de rating, con mejoras marginales en dos de ellos.

Su relevancia es acotada: se trata de un artefacto de competición y experimentación en un benchmark de robótica simulada, útil para estudiar *merging* de políticas, búsqueda sobre trayectorias y reproducibilidad de evaluaciones, no para tareas de lenguaje o visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control en simulación, inferida con ONNX Runtime) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato nativo ONNX) |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible (las fuentes no declaran licencia salvo el trabajo de alexhegit, Apache-2.0, cuyo texto se incluye) |
| Formato de pesos | ONNX |
| Libreria | `microduck` |
| Pipeline | `robotics` |
| Tamano del repositorio | 0.0 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-28T21:45:29Z |
| Fecha de actualizacion | 2026-12-28T21:45:31Z |
| SHA-256 de la politica | `78903c1a71ee3067dd3bb5539fc24bfa10a8e408aa7f48188ca1f0e51c2ba833` |

## Arquitectura y entrenamiento

El proyecto declara únicamente que el modelo es un *remix* con trabajo propio: cada combate de rating parte del mejor resultado publicado para esa semilla y la búsqueda propia modifica unas pocas acciones cerca del final del combate, replanteando la trayectoria sobre el código de Microduck Arena y conservando el cambio solo si la puntuación mejora. Las 26 primeras acciones de cada combate quedan intactas. Los combates de copa, en cambio, los juega la red de `microduck-tug-cup8-a66-g66-centre`, que es un *fine-tuning* de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own` (construido a su vez sobre `DenRakEiw/microduck-songkran-duck-tug14`), con un ajuste menor de jrubiosainz.

No hay información sobre arquitectura interna de red (capas, tamaño de embeddings, número de parámetros), número de tokens de entrenamiento, composición de datos ni uso de RLHF o DPO. La evidencia de reproducibilidad presentada se limita a dos procesos Linux x86_64 independientes en el runner 5 de la arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) que produjeron los mismos cinco resultados y la misma traza, documentados en `x86-replay-receipt.json`.

## Capacidades

- Control de política en el entorno simulado Microduck Arena, tarea Tug of War (combates de rating y de copa).
- Inferencia mediante ONNX Runtime sobre MuJoCo, con ejecución determinista verificada en dos procesos separados.
- Exploración y búsqueda sobre acciones de final de trayectoria, conservando solo modificaciones que mejoran la puntuación en la arena.
- Reutilización de políticas base publicadas por otros autores mediante *merging* (relación `merge` sobre 20 modelos).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Competición en Microduck Arena: el modelo se envía como entrada para la prueba de Tug of War y se puntúa frente a otros bots en los combates de rating de las semillas 1 a 5 y los combates de copa.
- Estudio de *model merging* en políticas robóticas: permite comparar cómo la combinación de veinte políticas base y una búsqueda local marginal se traduce en mejoras de 0,000197 cm y 0,015754 cm en las semillas 1 y 4 respectivamente.
- Reproducibilidad de evaluaciones simuladas: sirve para probar que un pipeline basado en numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 produce resultados y trazas idénticas entre procesos, tal como recoge `x86-replay-receipt.json`.
- Validación de búsqueda de acciones de cierre: útil para investigar en qué medida los últimos pasos de un combate dominan el resultado, dado que las 26 primeras acciones no se modifican.
- Punto de partida para nuevos *remixes*: al declarar sus fuentes y revisiones en `NOTICE`, otros autores pueden partir de esta política y aplicar búsquedas adicionales.
- Análisis de procedencia y licencias en artefactos derivados: el repositorio documenta 20 fuentes, incluido el texto de la licencia Apache-2.0 de alexhegit, como caso de estudio de trazabilidad legal en modelos comunitarios.

## Benchmarks y rendimiento

Resultados reportados en el card para los combates de rating (unidad: cm):

| Combate | Resultado (cm) | Fuente | Aportación de la búsqueda |
|---|---|---|---|
| Semilla 1 | 169.71931 | alinalabaz/`tug-rating-v123` (169.71912 cm) | +0.000197 cm |
| Semilla 2 | 169.23400 | jrubiosainz/`tug-r806-21fea38e` (169.23400 cm) | sin cambios |
| Semilla 3 | 170.02007 | alinalabaz/`tug-rating-v176` (170.02007 cm) | sin cambios |
| Semilla 4 | 170.32765 | alinalabaz/`tug-rating-v157` (170.31189 cm) | +0.015754 cm |
| Semilla 5 | 169.32176 | alinalabaz/`tug-rating-v150` (169.32176 cm) | sin cambios |
| Media | 169.724557 | — | — |

No se han publicado resultados de benchmarks en la información disponible más allá de esta tabla de rating.

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio declara 0.0 GB y se distribuye en ONNX; el tamaño real de la política no se especifica).
- GPU recomendadas: no disponible; la evaluación se realizó en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin detallar hardware gráfico.
- ¿Cabe en GPU de consumo?: no disponible.
- Opciones de despliegue: ONNX Runtime; el modelo se integra en Microduck Arena (Space de Pollen Robotics) y ejecuta su entorno en MuJoCo.
- Latencia y throughput: no disponibles. Se indica únicamente el determinismo de la inferencia entre dos procesos independientes.

## Comparativa con modelos similares

| Modelo | Relación | Resultado Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1182-78903c1a` | Este modelo | Media 169.724557 cm (5 semillas) | no disponible | HF, 0 descargas |
| `alinalabaz/microduck-tug-rating-v123` | Fuente de la semilla 1 | 169.71912 cm | no disponible | HF |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Fuente de la semilla 2 | 169.23400 cm | no disponible | HF |
| `alinalabaz/microduck-tug-rating-v176` | Fuente de la semilla 3 | 170.02007 cm | no disponible | HF |

No se dispone de especificaciones de parámetros, contexto ni rendimiento de benchmarks generales para ninguno de los modelos comparables; la comparación se limita a los resultados de la tarea Tug of War.

## Limitaciones y advertencias

- El propio card advierte: "Simulation only" y "Not a controller for a real robot"; no debe desplegarse en hardware físico.
- Las mejoras aportadas por este *remix* son marginales (+0,000197 cm en la semilla 1 y +0,015754 cm en la semilla 4) y nulas en tres de las cinco semillas.
- El modelo depende de veinte fuentes externas; todas salvo el trabajo de alexhegit (Apache-2.0) declaran "no licence" y no se relicencian. Los autores no fueron consultados antes de la publicación y el card solicita que cualquier objeción se abra en un hilo de discusión.
- El repositorio tiene 0 descargas y 0 likes, y un tamaño reportado de 0.0 GB; no hay placas de benchmarks generales ni información sobre sesgos o alucinación (no aplica, al no ser un modelo de lenguaje).
- La reproducibilidad verificada se limita al entorno específico documentado (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 en Linux x86_64); no se garantiza en otras configuraciones.
- La licencia del modelo en sí figura como "no disponible"; antes de un uso comercial conviene revisar `NOTICE` y el estado legal de cada política fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1182-78903c1a
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuentes declaradas (selección):
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v123
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v176
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v157
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v150
  - https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
