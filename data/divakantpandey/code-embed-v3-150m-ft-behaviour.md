# divakantpandey/code-embed-v3-150m-ft-behaviour

## Resumen

code-embed-v3-150m-ft-behaviour es un modelo de embeddings de código desarrollado por Divakant Pandey como artefacto de investigación para el artículo *Does Execution-Verified Near-Miss Training Teach Code Embeddings to Prefer Working Code? A Negative Result*. Se trata de un fine-tuning de Alibaba-NLP/gte-modernbert-base (arquitectura ModernBERT, 149 millones de parámetros) sobre una mezcla de datos de replay más un 11% de pares near-miss verificados por ejecución, es decir, mutantes y reescrituras de CodeContests validados en sandbox y gemelos bug/fix de SWE-smith.

El modelo resuelve una pregunta de investigación concreta: si el entrenamiento con ejemplos casi correctos pero no funcionales enseña al embedder a preferir código que funciona. La respuesta, según el autor, es negativa: la ganancia en ExecRetrieval es pequeña y no significativa (exec@1 +0.014, McNemar p = 0.21), mientras que provoca un colapso severo en AppsRetrieval (de 57.67 a 18.87). El autor es explícito al advertir que no es un mejor embedder de código que su modelo base.

Es relevante ahora por su valor metodológico: publica resultados negativos con tests pareados, datos de entrenamiento descontaminados y todos los artefactos de reproducción, algo poco habitual en la literatura de embeddings. Para uso en producción de búsqueda de código, el autor recomienda directamente el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), CLS pooling, embeddings normalizados |
| Parametros totales | 149.014.272 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (evaluación); 512 tokens en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | en, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |
| Dimension de embedding | 768 (Matryoshka: 512, 256, 128, 64) |
| Modelo base | Alibaba-NLP/gte-modernbert-base |
| Tamano del repo | 14,3 GB |

## Arquitectura y entrenamiento

El modelo parte de gte-modernbert-base, un encoder ModernBERT con pooling CLS y embeddings normalizados de 768 dimensiones, con truncamiento Matryoshka a 512, 256, 128 y 64 dimensiones. El fine-tuning se realizó sobre 240.054 filas (11,0% near-miss), durante 14.995 pasos con batch de 16, una época y una sola fuente por batch. La pérdida empleada es cached multiple-negatives ranking con temperatura 0.015 y Matryoshka, learning rate 2e-5 y 512 tokens de entrenamiento. Los pesos maestros se mantuvieron en float32 y se usó una única semilla.

La innovación técnica del trabajo es el conjunto de datos near-miss: pares de código casi correcto frente a código correcto, verificados por ejecución en sandbox (mutantes y reescrituras de CodeContests, gemelos bug/fix de SWE-smith). Los datos de entrenamiento están descontaminados contra MTEB(Code, v1), CoIR, CoREB(v1), ExecRetrieval y CoQuIR. Existe un control de solo replay entrenado con las mismas filas de replay sin los datos near-miss, lo que permite aislar el efecto de estos últimos. Las consultas aceptan un prompt de tarea (nl2code, code2code, code2nl, text2sql), mientras que los documentos no llevan prompt.

## Capacidades

- Generación de embeddings de código y texto para búsqueda semántica y similitud (pipeline sentence-similarity).
- Recuperación natural language to code (nl2code) mediante prompt de tarea específico.
- Recuperación code to code (code2code), code to natural language (code2nl) y text to SQL (text2sql).
- Embeddings Matryoshka truncables a 512, 256, 128 y 64 dimensiones para indexación con menor coste de almacenamiento.
- Extracción de características (feature-extraction) compatible con text-embeddings-inference y endpoints compatibles.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un encoder de embeddings.

## Casos de uso

- Reproducción de resultados de investigación: ejecutar la comparación del artículo entre base, control y piloto near-miss con los mismos datos y tests pareados, gracias a la publicación de los artefactos de evaluación.
- Estudio de entrenamiento con ejemplos negativos cercanos: usar el par piloto/control para analizar cómo afectan los pares near-miss verificados por ejecución al espacio de embeddings.
- Búsqueda de código en bases internas pequeñas: indexar funciones y recuperarlas con consultas en lenguaje natural usando el prompt nl2code, aceptando que el modelo base rinde mejor en MTEB(Code).
- Recuperación de fragmentos de código similares para tareas de deduplicación o detección de clones, mediante code2code y embeddings truncados a 128 dimensiones para reducir memoria.
- Traducción de consultas a SQL en prototipos: el prompt text2sql permite recuperar esquemas y consultas de referencia en un sistema de asistencia a analistas.
- Baseline académico en experimentos de retrieval de código: servir como punto de comparación negativo frente a embedders de producción en estudios sobre sesgos de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor, misma máquina, float32 y 8.192 tokens (MTEB(Code) puntuado en float16 para los dos fine-tunes):

| Modelo | exec@1 | beats_paired | CoQuIR pairwise | MTEB(Code, v1) | AppsRetrieval |
|---|---|---|---|---|---|
| gte-modernbert-base (base) | 0.0927 | 0.0990 | 0.5528 | 71.78 | 57.67 |
| replay-only control | 0.0852 | 0.0905 | 0.5588 | 69.75 | 53.89 |
| near-miss pilot (este modelo) | 0.0990 | 0.1054 | 0.5527 | 66.02 | 18.87 |

Comparaciones pareadas piloto frente a control: exec@1 +0.014 (McNemar p = 0.21), beats_paired +0.015 (p = 0.18), CoQuIR pairwise -0.006 (bootstrap p = 0.043). El autor concluye que la ganancia en ExecRetrieval no es significativa, que los datos near-miss causan por sí solos el colapso de AppsRetrieval y que el fine-tuning sobre la mezcla de replay cuesta unos 2 puntos de MTEB(Code).

## Requisitos de hardware

- VRAM para inferencia: el modelo tiene 149 millones de parámetros; en float32 ocupa aproximadamente 0,6 GB de pesos, y en float16 alrededor de 0,3 GB. Con overhead de activaciones y batches, cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para alto throughput en servidor, A100 o H100 con text-embeddings-inference.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag endpoints_compatible), Hugging Face Inference Endpoints; el formato safetensors es compatible con los runners habituales.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB(Code, v1) | AppsRetrieval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| code-embed-v3-150m-ft-behaviour | 149 M | 8.192 | 66.02 | 18.87 | apache-2.0 | Hugging Face |
| gte-modernbert-base | 149 M | 8.192 | 71.78 | 57.67 | apache-2.0 | Hugging Face |
| code-embed-v3-150m-ft-control | 149 M | 8.192 | 69.75 | 53.89 | apache-2.0 | Hugging Face |

El propio autor recomienda el modelo base para búsqueda de código, dado que supera al piloto en MTEB(Code) y AppsRetrieval. No se dispone de comparación con embedders de código de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que este modelo no es un mejor embedder de código que su base y que se publica solo para reproducir el artículo.
- Colapso severo en AppsRetrieval (18.87 frente a 57.67 del base), atribuido por el autor a los datos near-miss.
- Pérdida de aproximadamente 2 puntos de MTEB(Code) por el fine-tuning sobre la mezcla de replay, incluso en el control.
- Una sola semilla de entrenamiento por modelo y un único modelo base estudiado, lo que limita la generalización de las conclusiones.
- Las 939 consultas de ExecRetrieval no permiten resolver diferencias de un punto, según el propio autor.
- Idiomas limitados a inglés y código; no hay soporte multilingüe declarado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de recuperaciones irrelevantes en dominios alejados del entrenamiento.
- Licencia apache-2.0 permite uso comercial, pero el rendimiento inferior al base desaconseja su uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divakantpandey/code-embed-v3-150m-ft-behaviour
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Control de solo replay: https://huggingface.co/divakantpandey/code-embed-v3-150m-ft-control
- Dataset de filas de replay: https://huggingface.co/datasets/divakantpandey/code-embed-v3-data
- Dataset de filas near-miss: https://huggingface.co/datasets/divakantpandey/code-embed-v3-synth
- Salidas de evaluación y logs: https://huggingface.co/datasets/divakantpandey/code-embed-v3-src
- Repositorio con receta y drivers de experimentos: https://github.com/divakantpandey/code-embed-v3
- Preprint (DOI): https://doi.org/10.5281/zenodo.24402953
