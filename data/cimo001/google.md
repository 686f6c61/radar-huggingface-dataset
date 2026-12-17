# cimo001/google

## Resumen

`cimo001/google` es un repositorio de Hugging Face que distribuye una exportación a ONNX de `embeddinggemma-300m`, un modelo de embeddings de texto de la familia Gemma de Google. El autor del repositorio es el usuario `cimo001`, que actúa como empaquetador de la conversión, no como desarrollador del modelo base. El repositorio incluye los pesos en formato ONNX (estructura y datos separados), scripts de ejemplo en Python y el tokenizador SentencePiece nativo.

El modelo resuelve la tarea de `sentence-similarity` (similitud semántica entre frases) generando embeddings densos de 768 dimensiones. Su relevancia radica en que ofrece una alternativa de inferencia sin dependencias de `transformers` ni `tokenizers`, usando directamente `onnxruntime` y SentencePiece, lo que facilita despliegues ligeros en entornos con restricciones de dependencias. El tamaño del repositorio es de 1,5 GB, correspondiente a los pesos en precisión FP32.

La información disponible es limitada: la model card no detalla arquitectura interna, datos de entrenamiento, número de parámetros exacto ni resultados de benchmarks. Los datos que se presentan a continuación se extraen exclusivamente de la model card y de los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings de la familia Gemma, exportado a ONNX) |
| Parametros totales | no disponible (el nombre del modelo, `embeddinggemma-300m`, sugiere ~300M, no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (unica precision distribuida en el repo) |
| Idiomas soportados | multilingue |
| Licencia | gemma |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx_data`) |
| Dimension del embedding | 768 |
| Libreria | onnx |
| Pipeline | sentence-similarity |
| Tamano del repo | 1,5 GB |
| Modelo base | google |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo ni los datos de entrenamiento. Se indica unicamente que el modelo base es `google` y que la tarea es `sentence-similarity`, con una salida denominada `sentence_embedding` de 768 dimensiones. El nombre `embeddinggemma-300m` sugiere que se trata de una variante de la familia Gemma de Google orientada a embeddings, pero no se confirma en la documentación disponible el número exacto de parámetros, la profundidad de capas, el mecanismo de atención ni el número de tokens de entrenamiento.

El repositorio aporta detalles de implementación relevantes para la inferencia: el tokenizador se usa directamente desde `tokenizer.model` (SentencePiece) con los identificadores nativos `bos_id`, `eos_id` y `pad_id`; el formato de entrada es `[bos] text [eos]` con padding por lote hasta la secuencia más larga; y se recomienda normalizar la entrada con NFKC para obtener puntuaciones multilingües consistentes. Se definen prefijos de prompt según el modo: para documentos, `title: none | text: {text}`; para consultas, `task: search result | query: {text}`. No se menciona el uso de RLHF, DPO ni técnicas de alineación.

## Capacidades

- Generación de embeddings de texto de 768 dimensiones para similitud semántica.
- Soporte multilingüe, con ejemplos en inglés y japonés en la model card.
- Inferencia mediante `onnxruntime` (con opción de GPU vía `onnxruntime-gpu`), sin dependencias de `transformers` ni `tokenizers`.
- Tokenización nativa con SentencePiece a partir de `tokenizer.model`.
- Procesamiento por lotes con padding dinámico hasta la secuencia más larga del lote.
- Cálculo de similitud por coseno incluido en el script de ejemplo.
- Prefijos de prompt diferenciados para consulta y documento, orientados a tareas de recuperación.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica en bases documentales: el modelo genera embeddings de 768 dimensiones que permiten indexar documentos con el prefijo `title: none | text: {text}` y consultar con `task: search result | query: {text}`, facilitando la recuperación por similitud coseno en un motor vectorial.
- Sistemas de preguntas y respuestas sobre corpus propios (RAG): al no depender de `transformers`, puede integrarse en servicios ligeros que solo requieran `onnxruntime` y SentencePiece, reduciendo el tamaño de la imagen de contenedor.
- Deduplicación y agrupación de textos: la similitud coseno entre embeddings permite detectar documentos duplicados o agrupar noticias y tickets por temática en pipelines de procesamiento por lotes.
- Clasificación zero-shot por prototipos: comparando el embedding de un texto con embeddings de etiquetas predefinidas se pueden asignar categorías sin entrenamiento adicional.
- Moderación y filtrado de contenido: la comparación de embeddings frente a un conjunto de referencias permite marcar textos cercanos a patrones no deseados.
- Recomendación de contenido: calcular la similitud entre la consulta o el historial del usuario y un catálogo de ítems previamente embebidos.
- Búsqueda multilingüe: gracias al soporte multilingüe y a la normalización NFKC recomendada, se pueden comparar consultas en un idioma con documentos en otro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente incluye un ejemplo cualitativo de similitud coseno con tres textos: `0.600231` para una descripción del panda gigante en inglés, `0.153004` para `hi` y `0.554038` para la misma descripción en japonés. Estos valores ilustran el comportamiento esperado (mayor similitud entre textos relacionados semánticamente, incluso en idiomas distintos), pero no constituyen una evaluación de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: no disponible de forma explícita; el repositorio ocupa 1,5 GB, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos, más el overhead de `onnxruntime`.
- GPU recomendadas: no disponible. La model card menciona `onnxruntime-gpu` para ejecución en GPU, sin especificar modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; el tamaño de 1,5 GB en FP32 sugiere que podría caber en GPUs de consumo con suficiente VRAM, pero no hay datos oficiales.
- Opciones de despliegue: `onnxruntime` (CPU) y `onnxruntime-gpu` (GPU), con scripts `src/helper.py` y `src/example.py` para construir la sesión y ejecutar el pipeline completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas como otros modelos de embeddings multilingües. Los únicos datos objetivos disponibles son la dimensión del embedding (768), el formato ONNX, la licencia Gemma y el soporte multilingüe.

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Formato |
|---|---|---|---|---|---|
| cimo001/google (embeddinggemma-300m) | no disponible (~300M según nombre) | no disponible | 768 | gemma | ONNX |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones de contexto o idioma más allá de la etiqueta `multilingual`.
- No se especifica la longitud máxima de secuencia soportada, lo que impide planificar el truncamiento en producción.
- La licencia `gemma` impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia Gemma antes de desplegar el modelo en productos.
- El repositorio es una exportación de terceros (`cimo001`) del modelo base de Google; no hay garantía de que la conversión a ONNX preserve exactamente el comportamiento del modelo original.
- La model card recomienda normalizar con NFKC para obtener puntuaciones multilingües consistentes; omitir este paso puede degradar la calidad de los embeddings.
- Los prefijos de prompt (`title: none | text: ...` y `task: search result | query: ...`) son específicos del modo de uso; usarlos de forma incorrecta puede afectar la similitud.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No hay información sobre el rendimiento en tareas de recuperación, clasificación o clustering, ni sobre latencia en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cimo001/google
- Script de ejemplo: `embeddinggemma-300m/src/example.py` (dentro del repositorio)
- Script auxiliar: `src/helper.py` (dentro del repositorio)
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados a este repositorio.
