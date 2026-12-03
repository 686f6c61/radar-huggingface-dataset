# jafrilalam/bohuswar-embed

## Resumen
Bohuswar Embed (বহুস্বর) es un modelo de embeddings de frases para bengalí, desarrollado por el usuario jafrilalam, que resuelve el problema de la búsqueda semántica cuando el usuario escribe en dialectos regionales o en bengalí romanizado (banglish) y los documentos están en bengalí estándar. Se trata de un fine-tuning completo de Qwen/Qwen3-Embedding-0.6B sobre pares de frases dialecto-estándar, con 595.776.512 parámetros y licencia Apache 2.0.

El modelo cubre cinco dialectos (Chittagonian, Sylheti, Noakhali, Barishal y Mymensingh), tanto en escritura bengalí como en transliteración latina, y está pensado para el paso de recuperación de sistemas RAG, atención al cliente y limpieza de datasets. Según la model card, mejora el MRR@10 de 0.467 del modelo base a 0.979 en el conjunto de test, con un intervalo de confianza del 95% de +0.41 a +0.47 sobre la pipeline base.

Es relevante porque la mayoría de modelos multilingües rinden mal con dialectos bengalíes y especialmente con texto romanizado: el modelo base Qwen3-Embedding-0.6B cae a 0.210-0.251 de MRR@10 en consultas romanizadas, frente a 0.969-0.983 del modelo ajustado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning de Qwen/Qwen3-Embedding-0.6B) |
| Parametros totales | 595.776.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, compatible con text-embeddings-inference) |
| Idiomas soportados | bn (bengalí: estándar, dialectos Chittagonian, Sylheti, Noakhali, Barishal, Mymensingh; escritura bengalí y romanizada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-Embedding-0.6B, un encoder transformer de 0.6B parámetros, y se somete a un fine-tuning completo (no LoRA) sobre pares de frases dialecto-estándar. Los datos provienen del corpus paralelo Vashantor, con 15.923 pares de entrenamiento de Barishal, Chittagong, Noakhali y Sylhet, en escritura bengalí y romanizada. El split se hizo por significado, de modo que ninguna frase estándar aparece simultáneamente en train y test; Mymensingh se excluyó por completo del entrenamiento para evaluar la generalización a dialectos no vistos.

El entrenamiento usa CachedMultipleNegativesRankingLoss con negativos in-batch y 3 negativos duros por par, minados de los rangos 10 a 30 del modelo base, con un sampler que evita duplicados en el batch. Se realizó 1 época con learning rate 1e-5, batch size 32, max length 192, optimizador Adafactor, precisión fp16 y semilla 42, en una única NVIDIA T4 durante aproximadamente 2,5 horas. El preprocesado incluye normalización Unicode NFC, unificación de khanda-ta y eliminación de caracteres de ancho cero (manteniendo ZWJ/ZWNJ), sin alterar la ortografía dialectal.

## Capacidades
- Generación de embeddings de frases para similitud semántica y recuperación de información (pipeline sentence-similarity).
- Búsqueda cross-dialecto: consultas en Chittagonian, Sylheti, Noakhali, Barishal o Mymensingh contra documentos en bengalí estándar.
- Manejo de bengalí romanizado (banglish): empareja texto latino como "tomar abbu kemon ache" con "তোমার আব্বু কেমন আছে?".
- Detección de near-duplicates y agrupación de mensajes de usuario entre dialectos.
- Paso de retrieval en pipelines RAG con documentos en bengalí estándar.
- Soporte de prompt de consulta guardado (`prompt_name="query"`) para asimetría query/documento.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No es un modelo de traducción: no convierte dialecto en estándar, solo aproxima significados en el espacio vectorial.

## Casos de uso
- Atención al cliente en una helpline: el usuario escribe en su dialecto o en banglish y el sistema recupera la respuesta correcta de una FAQ en bengalí estándar, gracias a la ventana de 192 tokens y al prompt de consulta específico.
- Portal de servicios gubernamentales: búsqueda sobre documentación oficial en bengalí estándar con consultas ciudadanas en dialectos regionales, sin necesidad de traducción previa.
- RAG sobre archivo de noticias: indexar artículos en bengalí estándar y recuperar pasajes relevantes ante consultas en Sylheti o Chittagonian, con pasajes cortos de 1 a 3 frases por la longitud de entrenamiento.
- Limpieza de datasets: agrupar mensajes de usuario con el mismo significado entre dialectos para deduplicar o etiquetar corpus conversacionales.
- Moderación de contenido: detectar mensajes near-duplicate o reformulaciones dialectales de un mismo texto para agrupar reportes.
- Búsqueda interna en empresas con plantilla multirregional: empleados que escriben en banglish encuentran políticas internas redactadas en bengalí estándar.
- Evaluación de similitud semántica en bengalí: construir pares de frases equivalentes para validar otros sistemas de NLP en la lengua.

## Benchmarks y rendimiento
Tarea: para cada consulta dialectal, encontrar su frase estándar entre 2.507 candidatas. MRR@10 en test (unas 250 consultas por fila):

| Dialecto | Escritura | Qwen3-Embedding-0.6B base | Bohuswar Embed |
|---|---|---|---|
| Barishal | Bengalí | 0.767 | 0.980 |
| Barishal | Romanizado | 0.219 | 0.977 |
| Chittagong | Bengalí | 0.544 | 0.974 |
| Chittagong | Romanizado | 0.210 | 0.969 |
| Noakhali | Bengalí | 0.751 | 0.985 |
| Noakhali | Romanizado | 0.225 | 0.983 |
| Sylhet | Bengalí | 0.772 | 0.988 |
| Sylhet | Romanizado | 0.251 | 0.979 |
| Mymensingh (no visto) | Bengalí | 0.909 | 0.995 |
| Mymensingh (no visto) | Romanizado | 0.321 | 0.992 |

Resumen global:

| Sistema | Test R@1 | Test MRR@10 | MRR@10 dialecto no visto |
|---|---|---|---|
| BM25 | 0.267 | 0.301 | 0.439 |
| Qwen3-Embedding-0.6B base | 0.404 | 0.467 | 0.617 |
| Qwen3 base + bge-reranker-v2-m3 | 0.477 | 0.537 | 0.668 |
| Bohuswar Embed | 0.966 | 0.979 | 0.994 |
| Bohuswar Embed + Bohuswar Reranker | 0.968 | 0.980 | 0.991 |

El cluster bootstrap sobre significados (2.000 remuestreos) da una mejora de MRR@10 de +0.44 sobre la pipeline base, con intervalo del 95% de 0.41 a 0.47. La mayoría de errores restantes colocan la frase correcta en el rango 2, a menudo por frases estándar casi duplicadas en el corpus.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp16 para los 595M parámetros, más overhead de activaciones; en la práctica cabe holgadamente en GPUs de 4 GB o más.
- GPU recomendadas: NVIDIA T4 (usada en el entrenamiento), RTX 3060/4060, RTX 4090, A100 o H100 para alto throughput; cualquier GPU con al menos 4 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para volúmenes moderados.
- Opciones de despliegue: sentence-transformers (referencia), text-embeddings-inference (etiqueta endpoints_compatible), Hugging Face Inference Endpoints, y cualquier servidor compatible con modelos sentence-transformers.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento en una T4 durante 2,5 horas sugiere un coste de inferencia bajo, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MRR@10 test (dialecto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bohuswar Embed | 595M | 192 tokens | 0.979 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-0.6B | 595M | mayor (no especificado en la info) | 0.467 | Apache 2.0 | Hugging Face |
| BM25 (baseline léxico) | no aplica | no aplica | 0.301 | no aplica | no aplica |
| Qwen3 base + bge-reranker-v2-m3 | 595M + reranker | no disponible | 0.537 | Apache 2.0 (Qwen3) | Hugging Face |

Bohuswar Embed supera claramente al modelo base y a la combinación con reranker genérico en la tarea dialecto-estándar, especialmente en consultas romanizadas, donde el modelo base cae por debajo de 0.25 de MRR@10.

## Limitaciones y advertencias
- Entrenado y evaluado solo con frases cortas y conversacionales de un único dataset; el rendimiento en pasajes largos o consultas de búsqueda reales será inferior y no se ha medido.
- Cubre cinco dialectos; otros como Rangpur, Rajshahi o Khulna no se han probado.
- Mymensingh es cercano al bengalí estándar, por lo que la puntuación en escritura bengalí es una prueba suave; la evidencia fuerte es el resultado romanizado (0.321 a 0.992).
- Puede confundir formas pronominales y de cortesía (তুই / তুমি, তারা / তিনি) y palabras dialectales poco frecuentes.
- No se ha comprobado el rendimiento en recuperación bengalí estándar a bengalí estándar tras el fine-tuning.
- Los resultados provienen de una única ejecución de entrenamiento.
- No es un modelo de traducción: no transforma dialecto en estándar, solo aproxima significados.
- Añadir BM25 con rank fusion empeora los resultados según la model card, porque BM25 no empareja consultas romanizadas con texto en escritura bengalí.
- Revisar los términos de licencia del corpus Vashantor antes de cualquier uso comercial, aunque el modelo se distribuye con Apache 2.0.
- Aplicar normalización Unicode NFC a consultas y documentos antes de codificar; dividir documentos largos en pasajes de 1 a 3 frases.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jafrilalam/bohuswar-embed
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Reranker companion: https://huggingface.co/jafrilalam/bohuswar-reranker
- Corpus Vashantor: https://data.mendeley.com/datasets/bj5jgk878b
