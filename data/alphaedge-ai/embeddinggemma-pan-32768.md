# alphaedge-ai/embeddinggemma-pan-32768

## Resumen

`alphaedge-ai/embeddinggemma-pan-32768` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m`, especializado en panyabí (código ISO `pa`) mediante una reducción drástica de vocabulario. El autor, `alphaedge-ai`, aplica la técnica de *trimming* descrita por Hugging Face para recortar el vocabulario original de 262.144 tokens a 32.768 tokens, lo que reduce el tamaño del modelo un 57,27 % (de 307.581.696 a 131.420.928 parámetros según la model card; los metadatos del Hub reportan 126.702.336 parámetros de pesos). El resultado es un encoder de ~127-131 M de parámetros, con tamaño de repositorio de 0,5 GB, pensado para búsqueda semántica y recuperación de información en panyabí.

El modelo se publica bajo la librería `sentence-transformers` con pesos en formato safetensors y está etiquetado como compatible con `text-embeddings-inference` y *endpoints compatible*. Su relevancia actual radica en que demuestra una vía práctica para adaptar modelos de embeddings multilingües de gran vocabulario a un idioma concreto sin reentrenar desde cero, reduciendo el coste de almacenamiento y de inferencia en producción. La minería del vocabulario se realizó sobre 26.653 textos del conjunto `lbourdois/fineweb-2-trimming`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (`gemma3_text`), derivado de `google/embeddinggemma-300m` |
| Parámetros totales | 126.702.336 (metadatos Hub); 131.420.928 según la model card del autor |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización estándar aplicable por el usuario) |
| Idiomas soportados | Panyabí (`pa`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (reducción del 87,50 % frente a los 262.144 originales) |
| Tamaño del repositorio | 0,5 GB |
| Pipeline | sentence-similarity |
| Librería | sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia Gemma 3 (`gemma3_text`) tomado de `google/embeddinggemma-300m` y sometido a un proceso de *trimming* de vocabulario. La técnica consiste en identificar los tokens del vocabulario original relevantes para el panyabí mediante minería sobre un corpus de 26.653 textos del dataset `lbourdois/fineweb-2-trimming`, y eliminar el resto de entradas del embedding de tokens y de la matriz de salida. El vocabulario pasa de 262.144 a 32.768 tokens, lo que reduce el número total de parámetros en un 57,27 % y el tamaño en disco de forma proporcional.

No se indica en la información disponible si hubo un reentrenamiento posterior al recorte, ni detalles sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni el uso de RLHF/DPO. El modelo base EmbeddingGemma se describe en el paper arXiv:2509.20354, pero la model card de esta versión recortada no aporta datos adicionales de entrenamiento propios. La innovación técnica destacable es precisamente el *trimming* como método de compresión y especialización lingüística sin reentrenamiento completo.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica (`encode_query` y `encode_document`).
- Búsqueda semántica y ranking de documentos en panyabí mediante `model.similarity`.
- Recuperación de información (RAG) con representaciones densas.
- Clustering y deduplicación de textos en panyabí.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles del Hub.
- Soporte multilingüe: limitado al panyabí según la etiqueta de idioma (`pa`); no se declaran otros idiomas.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento (es un modelo de embeddings, no generativo).

## Casos de uso

- Búsqueda semántica en panyabí: indexar un corpus de documentos en panyabí con `encode_document` y consultar con `encode_query` para recuperar los fragmentos más relevantes; el vocabulario recortado reduce el coste de almacenamiento de los embeddings y del índice.
- RAG para asistentes en panyabí: usar el modelo como recuperador denso en un pipeline de generación aumentada, pasando los fragmentos recuperados a un LLM generativo; su tamaño de ~127 M de parámetros permite desplegarlo en la misma infraestructura que el generador.
- Deduplicación de datasets en panyabí: calcular embeddings de grandes colecciones de textos y agrupar por similitud para eliminar duplicados antes de entrenar otros modelos.
- Clasificación y clustering de contenido: agrupar noticias, reseñas o tickets en panyabí por temática usando las representaciones densas sin necesidad de etiquetas.
- Moderación y filtrado de contenido: comparar textos entrantes contra una base de ejemplos etiquetados mediante similitud coseno para detectar contenido similar a casos conocidos.
- Sistemas de recomendación de contenido textual: representar ítems y perfiles de usuario en el mismo espacio de embeddings para sugerir artículos o documentos afines en panyabí.
- Búsqueda interna empresarial: desplegar el modelo con `text-embeddings-inference` detrás de un endpoint compatible para indexar documentación interna en panyabí con baja latencia y huella de memoria reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,5 GB para los pesos (131 M de parámetros); en fp16/bf16, ~0,25-0,3 GB.
- VRAM estimada en cuantización int8: ~0,13-0,15 GB; en int4, ~0,07-0,08 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU para cargas por lotes.
- Cabe en GPU consumer: sí, con amplio margen; el modelo completo ocupa menos de 1 GB en memoria.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (etiqueta `endpoints_compatible`), y conversión a GGUF/llama.cpp u ONNX no documentada pero viable por el formato safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-pan-32768` | ~127-131 M | 32.768 | Panyabí (`pa`) | Gemma Terms of Use | No disponible |
| `google/embeddinggemma-300m` (base) | 307.581.696 | 262.144 | Multilingüe | Gemma Terms of Use | No disponible |
| Otros modelos de embeddings en panyabí | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa principal es frente al modelo base: esta versión recortada reduce parámetros un 57,27 % y vocabulario un 87,50 %, a cambio de perder cobertura de idiomas distintos del panyabí. No se dispone de datos de benchmarks para comparar calidad de recuperación frente al base ni frente a alternativas.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en panyabí; su rendimiento en otros idiomas no está garantizado y probablemente sea degradado tras el recorte de vocabulario.
- No se han publicado benchmarks de calidad de recuperación; no hay evidencia cuantitativa de que el recorte no degrade la precisión frente al modelo base.
- Riesgo de alucinación no aplica directamente (es un modelo de embeddings), pero sí de recuperaciones erróneas si la similitud semántica no está bien calibrada.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de desplegar en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la propia model card.
- Los metadatos del Hub (126.702.336 parámetros) y la model card (131.420.928 parámetros) no coinciden; conviene verificar el tamaño real antes de planificar infraestructura.
- La longitud de contexto no está documentada, lo que dificulta dimensionar los fragmentos de entrada en un pipeline de RAG.
- El modelo tiene muy poca tracción (25 descargas, 0 likes) y fue creado en diciembre de 2025; no hay historial de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-pan-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
