# alphaedge-ai/embeddinggemma-gla-16384

## Resumen

`embeddinggemma-gla-16384` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m`, publicado por el usuario `alphaedge-ai` en Hugging Face. Se trata de una version "trimmed" (podada) del modelo original, optimizada especificamente para el idioma gaélico escoces (codigo `gd`), mediante la reduccion del vocabulario del tokenizador de 262.144 a 16.384 tokens. El resultado es un modelo un 61,36% mas pequeno en numero de parametros (118.838.016 frente a 307.581.696) y con un vocabulario un 93,75% menor.

El modelo conserva la arquitectura `gemma3_text` del original y se distribuye en formato `safetensors` bajo la libreria `sentence-transformers`, con pipeline `sentence-similarity`. Su proposito es generar representaciones vectoriales de textos en gaélico escoces para tareas de similitud semantica, recuperacion de informacion y busqueda vectorial. Es relevante porque demuestra una tecnica de compresion de vocabulario (trimming) aplicada a un modelo de embeddings multilingue para adaptarlo a un idioma de bajos recursos, reduciendo el coste computacional y de almacenamiento sin cambiar la arquitectura subyacente.

El modelo tiene 27 descargas y 0 likes en el momento de la consulta, y su repo ocupa 0,5 GB. La fecha de creacion es 2025-12-04 y la ultima actualizacion 2026-12-14.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder para embeddings) |
| Parametros totales | 118.838.016 (segun model card); 114.119.424 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base tiene relacion `quantized` en los tags) |
| Idiomas soportados | gaélico escoces (`gd`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings basado en la arquitectura `gemma3_text`. La modificacion principal es la reduccion del vocabulario del tokenizador de 262.144 a 16.384 tokens mediante la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". Esta poda reduce el numero de parametros de 307.581.696 a 118.838.016 (un 61,36% menos) y el tamano del vocabulario un 93,75%.

Para determinar que tokens conservar se utilizo un proceso de minado sobre 195.647 textos del dataset `lbourdois/fineweb-2-trimming`, orientado al gaélico escoces. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del propio trimming. El modelo base `google/embeddinggemma-300m` esta documentado en el paper arXiv:2509.20354 ("EmbeddingGemma: Powerful and Lightweight Text Representations").

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica.
- Soporte de `encode_query` y `encode_document` mediante la libreria `sentence-transformers`.
- Calculo de similitudes y ranking entre consultas y documentos.
- Especializado en gaélico escoces (`gd`).
- Compatible con `text-embeddings-inference` y endpoints compatibles del Hub.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, al tratarse de un modelo de embeddings.

## Casos de uso

- Busqueda semantica en gaélico escoces: el modelo genera embeddings de consultas y documentos en `gd` para recuperar los fragmentos mas relevantes de un corpus, usando `encode_query` y `encode_document` y el calculo de similitud.
- Sistemas de recomendacion de contenido en gaélico: permite agrupar y rankear articulos, noticias o entradas de blog por similitud tematica a partir de sus representaciones vectoriales.
- Clasificacion y clustering de textos en gaélico: los embeddings sirven como entrada para algoritmos de clustering o clasificadores ligeros sobre corpus en este idioma.
- Deduplicacion de documentos: comparar embeddings de documentos para detectar duplicados o casi duplicados en un corpus en gaélico escoces.
- Recuperacion aumentada (RAG) para idiomas de bajos recursos: integrar el modelo en una base vectorial para alimentar un LLM con contexto recuperado en gaélico, aprovechando su tamano reducido (0,5 GB de repo).
- Despliegue en entornos con recursos limitados: al ser un 61,36% mas pequeno que el original, es adecuado para servir embeddings en CPU o GPUs modestas mediante `text-embeddings-inference` o `sentence-transformers`.
- Filtrado y moderacion de contenido: usar la similitud entre textos y un conjunto de referencia para detectar contenido relacionado en gaélico escoces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118,8 M de parametros en safetensors (repo de 0,5 GB), la inferencia en precision completa requiere aproximadamente 0,5 GB de memoria, y menos con cuantizacion.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superiores) deberia ser suficiente, aunque no se documenta.
- Cabe en consumer GPU: si, por el tamano reducido del modelo (0,5 GB de repo), aunque no se especifican modelos concretos.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` y endpoints compatibles del Hub (segun los tags). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-gla-16384 | 118.838.016 | 16.384 | gd | Gemma Terms of Use | no disponible |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingue | Gemma Terms of Use | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos comparables en la informacion proporcionada. La unica comparativa documentada es frente al modelo base del que deriva, con las reducciones de vocabulario (93,75%) y parametros (61,36%) indicadas.

## Limitaciones y advertencias

- El modelo esta especializado unicamente en gaélico escoces (`gd`); su rendimiento en otros idiomas no esta documentado y previsiblemente sera degradado tras la poda del vocabulario.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de embeddings, pero la calidad de las representaciones puede degradarse en dominios o vocabulario no cubiertos por el minado.
- No se han publicado benchmarks que validen la calidad de los embeddings tras el trimming; se desconoce la perdida de rendimiento frente al modelo original.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribucion; el modelo no esta afiliado ni respaldado por Google.
- El modelo base tiene el tag `quantized`, lo que sugiere que parte de una version cuantizada; no se detalla el esquema de cuantizacion.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de despliegues con textos largos.
- El numero de parametros difiere entre la model card (118.838.016) y los metadatos del Hub (114.119.424); conviene verificar cual es el valor real en produccion.
- El modelo tiene muy poca traccion (27 descargas, 0 likes), por lo que no hay evidencia comunitaria de su calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-gla-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
