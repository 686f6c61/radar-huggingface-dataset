# alphaedge-ai/embeddinggemma-tgl-16384

## Resumen

`embeddinggemma-tgl-16384` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m`, publicado por `alphaedge-ai` y optimizado específicamente para tagalo (tl) mediante una reducción drástica del vocabulario (técnica de *trimming*). El vocabulario pasa de 262.144 a 16.384 tokens (reducción del 93,75 %) y el número de parámetros baja de 307.581.696 a 118.838.016 (61,36 % menos), lo que reduce el tamaño del repositorio a unos 0,5 GB.

El modelo conserva el pipeline `sentence-similarity` y la arquitectura `gemma3_text` del modelo base, por lo que se usa con `sentence-transformers` para generar embeddings de consultas y documentos en tagalo. Su relevancia radica en que permite desplegar búsqueda semántica y recuperación de información en tagalo con un modelo mucho más ligero que el original, manteniendo el formato de salida compatible con `text-embeddings-inference` y endpoints.

El modelo tiene un uso muy nicho (22 descargas, 0 likes en el momento de la consulta) y está pensado para aplicaciones de recuperación semántica en tagalo, no para generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer encoder, derivado de google/embeddinggemma-300m) |
| Parametros totales | 118.838.016 (modelo recortado); 307.581.696 en el modelo original |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos safetensors; el modelo base se distribuye en cuantizaciones, pero no se detallan aqui) |
| Idiomas soportados | tl (tagalo) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una versión recortada del encoder `gemma3_text` de `google/embeddinggemma-300m`. La técnica de *trimming* reduce el vocabulario de 262.144 a 16.384 tokens, eliminando los tokens menos relevantes para el tagalo y ajustando las matrices de embedding correspondientes. Esto reduce el número de parámetros en un 61,36 % y el tamaño en disco a unos 0,5 GB.

La selección de tokens se realizó mediante minería sobre el dataset `lbourdois/fineweb-2-trimming`, usando 110.351 textos para determinar qué tokens del vocabulario original conservar. No se especifica en la información disponible si hubo un reentrenamiento posterior del encoder ni cuántos tokens de entrenamiento se emplearon. El modelo base `embeddinggemma-300m` se describe en el paper arXiv:2509.20354 (*EmbeddingGemma: Powerful and Lightweight Text Representations*), pero los detalles de entrenamiento del modelo recortado no se detallan en la model card.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica (`sentence-similarity`).
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), con cálculo de similitudes para ranking.
- Recuperación de información y búsqueda semántica en tagalo.
- Compatible con `text-embeddings-inference` y endpoints.
- No es un modelo generativo: no produce texto, no hace razonamiento, no soporta tool calling ni agentes.
- Capacidad multilingüe limitada al tagalo (idioma declarado: tl).

## Casos de uso

- Búsqueda semántica en tagalo: indexar documentos en tagalo y recuperar los más relevantes para una consulta mediante similitud de embeddings, usando `encode_query` y `encode_document`.
- Atención al cliente en tagalo: emparejar preguntas de usuarios con respuestas o artículos de la base de conocimiento previamente embebidos.
- Deduplicación de contenidos: detectar documentos o fragmentos casi idénticos en un corpus en tagalo comparando similitudes de embeddings.
- Clasificación y clustering de textos: agrupar noticias, reseñas o comentarios en tagalo por similitud semántica sin necesidad de un modelo generativo.
- RAG ligero en tagalo: usar el modelo como componente de recuperación en un pipeline RAG donde el generador sea otro modelo; su tamaño reducido (0,5 GB) facilita el despliegue en entornos con recursos limitados.
- Filtrado de contenido: puntuar la relevancia de fragmentos en tagalo frente a una consulta para descartar ruido antes de pasarlos a un modelo mayor.
- Despliegue en edge o entornos con poca memoria: al ser un 61,36 % más pequeño que el original, cabe en instancias pequeñas y en GPUs consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 118.838.016 parámetros en safetensors; en fp32 ocuparía aproximadamente 0,48 GB de pesos, y en fp16/bf16 unos 0,24 GB. Con overhead de activaciones, cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100); también funciona en CPU.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (el modelo está marcado como `endpoints_compatible`), y servidores de embeddings compatibles con el formato de sentence-transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-tgl-16384 | 118.838.016 | no disponible | tl | gemma | Versión recortada del base, 61,36 % más pequeña |
| google/embeddinggemma-300m | 307.581.696 | no disponible | multilingüe (no detallado) | gemma | Modelo base original, vocabulario de 262.144 tokens |
| Otros modelos de embeddings para tagalo | no disponible | no disponible | tl | no disponible | No se dispone de datos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de un modelo entrenado con datos web, puede heredar sesgos del corpus original.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los rankings de similitud pueden ser erróneos si el corpus de minería no representa bien el dominio de uso.
- Limitaciones de contexto o idioma: el modelo está optimizado únicamente para tagalo (tl); su rendimiento en otros idiomas no está garantizado y probablemente sea degradado tras el recorte de vocabulario. La longitud máxima de contexto no se especifica.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no está afiliado ni respaldado por Google.
- Caveats para producción: el recorte de vocabulario puede degradar la calidad en dominios con vocabulario especializado no representado en los 110.351 textos de minería; se recomienda validar el rendimiento en el corpus objetivo antes de desplegar. El modelo tiene muy poca tracción (22 descargas, 0 likes), por lo que conviene evaluar su calidad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-tgl-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
