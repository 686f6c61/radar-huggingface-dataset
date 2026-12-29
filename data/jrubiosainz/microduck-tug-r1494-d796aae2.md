# jrubiosainz/microduck-tug-r1494-d796aae2

## Resumen
`microduck-tug-r1494-d796aae2` es una política de control para robótica simulada publicada por el usuario jrubiosainz en Hugging Face. Se trata de un "remix" (merge) de 19 modelos base publicados por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz) dentro del ecosistema Microduck, y está orientada específicamente a la prueba de Tug of War de la Microduck Arena, un entorno de competición en MuJoCo. No es un modelo de lenguaje ni un controlador para un robot real: la model card lo declara explícitamente como una entrada de simulación.

Su relevancia es acotada pero concreta: se trata de una contribución de investigación abierta a una arena de políticas robóticas simuladas, con evidencia de reproducibilidad (SHA-256 de la política y recibo de replay en dos procesos Linux x86_64 independientes). El modelo aplica una búsqueda local sobre los últimos pasos de cada episodio de competición y conserva los cambios solo cuando la puntuación en el código de la Arena mejora, lo que lo convierte en un caso de estudio de optimización iterativa por merge y búsqueda sobre políticas pequeñas empaquetadas en ONNX.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control empaquetada en ONNX; familia microduck-policy) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (episodios de la Arena; ventana de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el modelo no procesa lenguaje) |
| Licencia | no disponible (los modelos base declaran licencias ausentes salvo alexhegit, Apache-2.0; este repositorio no especifica una licencia propia) |
| Formato de pesos | ONNX (librería `microduck`) |

Otros metadatos: tamaño del repositorio 0.0 GB, pipeline `robotics`, librería `microduck`, SHA-256 de la política `d796aae2ce3cb24bd720676c1e31782e175d160aaf5365db8cab9a6ebbeba96f`.

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna de la red neuronal. Se sabe que la política se ejecuta en ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1, en el runner 5 de la Arena, y que produce secuencias de acciones (los primeros 26 pasos de cada episodio permanecen sin modificar). El proceso de construcción es un merge de 19 modelos base mediante la relación `base_model_relation: merge`, combinado con una búsqueda local post-hoc: se modifican algunas acciones cerca del final de cada episodio, se reejecuta en el código de la Arena y se mantiene el cambio solo si mejora la métrica.

Los datos de entrenamiento no están disponibles. No se indica número de tokens, composición del dataset, ni uso de RLHF o DPO (no aplica al tipo de modelo). Sí existe evidencia de reproducibilidad: dos procesos Linux x86_64 separados obtuvieron los mismos cinco resultados y la misma traza, documentada en `x86-replay-receipt.json`. Los resultados por semilla son: Seed 1: 169.77596 cm (sin cambios); Seed 2: 169.23400 cm (sin cambios); Seed 3: 170.02033 cm (sin cambios); Seed 4: 170.76530 cm (mejora de 0.453413 cm); Seed 5: 169.41016 cm (mejora de 0.000006 cm). Media: 169.841151 cm. Para el resto de bouts (incluidos los de copa) se usa la red de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades
- Generación de acciones de control para la prueba Tug of War de la Microduck Arena (robótica simulada en MuJoCo).
- Reejecución determinista de episodios, verificada en dos procesos x86_64 distintos.
- Optimización local de acciones en los últimos pasos de un episodio, manteniendo mejoras medibles.
- Merge de múltiples políticas base para combinar comportamiento.
- Capacidad de participar en la competición mediante el espacio de la Arena.
- No dispone de capacidades de lenguaje, visión, audio, tool calling, agentes ni razonamiento multilingüe.

## Casos de uso
- Investigación en robótica simulada: comparar políticas pequeñas en la Microduck Arena y medir distancias en Tug of War de forma reproducible.
- Evaluación de técnicas de merge de modelos: usar los 19 modelos base listados como caso de estudio de cómo fusionar políticas y qué ganancia marginal aporta cada combinación.
- Optimización por búsqueda local: aplicar el patrón descrito (modificar pocas acciones, reejecutar y conservar solo si mejora) como baseline en experimentos de optimización de acciones.
- Reproducibilidad de experimentos: servir como entorno de validación de pipelines ONNX + MuJoCo con SHA-256 y recibos de replay.
- Docencia y divulgación: ejemplo didáctico de un flujo completo publicación, merge, verificación y competición en una arena abierta.
- Desarrollo de benchmarks de robótica: aportar una política concreta a una batería de referencia para evaluar entornos y runners alternativos (por ejemplo, comparaciones ROCm frente a x86, dado que algunos modelos base llevan el sufijo `rocm`).
- Selección de candidatos en competiciones: identificar políticas con score medio de 169.841 cm como punto de partida para mejoras iterativas.

## Benchmarks y rendimiento
Resultados publicados en la model card (métrica: distancia en cm en Tug of War de la Microduck Arena; mayor es mejor):

| Bout | Resultado (cm) | Origen / mejora |
|---|---|---|
| Seed 1 | 169.77596 | desde `alinalabaz/tug-rating-v206` (sin cambios) |
| Seed 2 | 169.23400 | desde `jrubiosainz/tug-r806-21fea38e` (sin cambios) |
| Seed 3 | 170.02033 | desde `alinalabaz/tug-rating-v205` (sin cambios) |
| Seed 4 | 170.76530 | desde `alinalabaz/tug-rating-v157` (170.31189 cm; +0.453413 cm) |
| Seed 5 | 169.41016 | desde `alinalabaz/tug-rating-v206` (169.41016 cm; +0.000006 cm) |
| Media | 169.841151 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible. El modelo se ejecuta en ONNX Runtime sobre CPU x86_64; no se reportan requisitos de GPU.
- GPU recomendadas: no disponibles; los sufijos `rocm` de varios modelos base sugieren exploración en GPUs AMD, pero no hay cifras.
- Cabe en GPU consumer: no se dispone de datos; el entorno de referencia es CPU Linux x86_64.
- Opciones de despliegue: ONNX Runtime (versión probada 1.24.4) con MuJoCo 3.10.0 y numpy 2.4.1; el espacio `pollen-robotics/microduck-arena` actúa como entorno de ejecución y evaluación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Score Tug of War (media, cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1494-d796aae2` (este) | Microduck Arena | 169.841151 | no disponible | HF |
| `alinalabaz/microduck-tug-rating-v206` | Microduck Arena | fuente de Seeds 1 y 5 (169.77596 y 169.41016) | no disponible | HF |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Microduck Arena | fuente de Seed 2 (169.23400) | no disponible | HF |
| `alinalabaz/microduck-tug-rating-v205` | Microduck Arena | fuente de Seed 3 (170.02033) | no disponible | HF |

Los modelos comparables son políticas de la misma familia Microduck producidas por otros autores y usadas como base en el merge; no hay datos de parámetros ni de contexto para comparar en esas dimensiones.

## Limitaciones y advertencias
- Solo simulación: la model card indica que no es un controlador para un robot real; no debe desplegarse en hardware físico.
- Métrica única: el rendimiento se mide únicamente en Tug of War de la Microduck Arena; la generalización a otras tareas no está evaluada.
- Optimización marginal: las mejoras sobre las fuentes son pequeñas en Seed 4 (+0.453413 cm) y prácticamente nulas en Seed 5 (+0.000006 cm); las demás semillas no superan a las políticas originales.
- Ambigüedad de licencias: los modelos base no declaran licencia (salvo alexhegit con Apache-2.0). La plataforma indica que el contenido no se relicencia y que los autores no fueron consultados previamente; podría haber restricciones para uso derivado o comercial según el criterio de cada autor.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un modelo de lenguaje), pero sí existe riesgo de sobreajuste a los entornos concretos de la Arena.
- Ausencia de información técnica: no se documenta arquitectura, número de parámetros, dataset ni requisitos computacionales, lo que dificulta reproducir el entrenamiento o evaluar costes.
- Sesgos: no se reportan sesgos; al ser una política entrenada por búsqueda y merge, puede heredar sesgos de las políticas base que no están documentados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1494-d796aae2
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base citados en la card:
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v206
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v205
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v157
  - https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/alexhegit/microduck-tug-rocm
