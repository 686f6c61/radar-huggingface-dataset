# alphaedge-ai/embeddinggemma-vol-16384

## Resumen

`embeddinggemma-vol-16384` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m`, adaptado al idioma volapük mediante la técnica de trimming (reducción del vocabulario). Lo publica el usuario `alphaedge-ai` en Hugging Face y su propósito es ofrecer representaciones vectoriales de texto para tareas de similitud semántica y recuperación de información en volapük, un idioma construido con muy pocos recursos digitales.

El modelo reduce el vocabulario original de 262.144 tokens a 16.384 (una reducción del 93,75%), lo que rebaja el número de parámetros de 307.581.696 a 118.838.016 (un 61,36% menos) y el tamaño del repositorio a unos 0,5 GB. La arquitectura subyacente es `gemma3_text`, empaquetada con `sentence-transformers` y pesos en `safetensors`.

Es relevante porque demuestra una vía práctica para adaptar modelos de embeddings multilingües de gran vocabulario a lenguas de bajos recursos sin reentrenar desde cero: se recorta el vocabulario a los tokens relevantes del idioma objetivo y se mantiene la funcionalidad de codificación de consultas y documentos. La licencia es la de Gemma Terms of Use.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer) |
| Parámetros totales | 118.838.016 (según model card); 114.119.424 según metadatos del Hub |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | volapük (`vo`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |
| Librería | sentence-transformers |
| Pipeline | sentence-similarity |
| Modelo base | google/embeddinggemma-300m |
| Tamaño del repositorio | 0,5 GB |
| Vocabulario | 16.384 tokens (frente a 262.144 del original) |
| Dataset de entrenamiento/minería | lbourdois/fineweb-2-trimming (45.411 textos) |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings basado en la familia Gemma 3 (arquitectura transformer `gemma3_text`). Sobre esa base se aplica la técnica de trimming descrita en el blog de Hugging Face: se reduce el vocabulario del tokenizador de 262.144 a 16.384 tokens, seleccionando los tokens más relevantes para el volapük, y se recortan las filas correspondientes de la matriz de embeddings y de la capa de salida. No se indica que se haya realizado un reentrenamiento completo tras el recorte.

La minería de tokens se realizó sobre 45.411 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original, ni sobre si hubo fases de ajuste fino, RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio proceso de trimming.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Codificación diferenciada de consultas y documentos (`encode_query` y `encode_document`), pensada para tareas de búsqueda y ranking.
- Cálculo de similitudes entre embeddings mediante la API de `sentence-transformers`.
- Soporte multilingüe limitado al volapük (`vo`); no se documentan otros idiomas.
- Compatible con Text Embeddings Inference (TEI) y con endpoints compatibles del Hub.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica en corpus en volapük: el modelo permite indexar documentos y recuperar los más relevantes para una consulta mediante similitud vectorial, aprovechando la codificación separada de consultas y documentos.
- Sistemas de preguntas y respuestas sobre documentación en volapük: se pueden construir bases vectoriales con los embeddings de los fragmentos y recuperar los pasajes relevantes antes de pasarlos a un modelo generativo.
- Deduplicación y agrupamiento de textos: los embeddings sirven para detectar documentos duplicados o casi duplicados y para clustering temático en colecciones en volapük.
- Clasificación de textos por similitud a prototipos: se puede asignar una categoría a un texto comparando su embedding con embeddings de referencia de cada clase, sin necesidad de entrenar un clasificador.
- Recomendación de contenido: en un portal o foro en volapük, el modelo puede calcular similitud entre artículos o publicaciones para sugerir contenido relacionado.
- Moderación y filtrado por similitud: comparar mensajes entrantes con embeddings de ejemplos etiquetados para detectar contenido spam o fuera de tema.
- Integración en pipelines de recuperación aumentada (RAG) para lenguas de bajos recursos: al ser un modelo pequeño (0,5 GB), puede desplegarse en entornos con recursos limitados junto a un generador que opere en volapük.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~119 millones de parámetros en `safetensors`, la inferencia en precisión completa (fp32) requiere del orden de 0,5 GB de VRAM; en fp16/bf16, alrededor de 0,25 GB. Estas cifras son estimaciones a partir del tamaño del modelo, no datos publicados.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es más que suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM, y en CPU.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI) y endpoints compatibles del Hub. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-vol-16384 | 118.838.016 (model card) | 16.384 | volapük | Gemma Terms of Use | no disponible |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingüe | Gemma Terms of Use | no disponible |
| Otros modelos de embeddings para lenguas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es con el modelo base `google/embeddinggemma-300m`: el trimmed reduce parámetros un 61,36% y vocabulario un 93,75%, a cambio de perder cobertura multilingüe y quedarse en volapük. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo está especializado únicamente en volapük (`vo`); su rendimiento en otros idiomas no está documentado y previsiblemente será deficiente tras el recorte de vocabulario.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de la calidad de los embeddings frente al modelo base.
- El proceso de trimming puede degradar la calidad en dominios o vocabulario poco representados en los 45.411 textos usados para la minería.
- Riesgo de sesgos heredados del modelo base `google/embeddinggemma-300m` y de la composición del dataset `lbourdois/fineweb-2-trimming`; no se documenta análisis de sesgos.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de cumplimiento; el modelo no está afiliado ni respaldado por Google.
- No se documenta la longitud máxima de contexto soportada, lo que dificulta planificar el troceado de documentos en producción.
- El número de descargas (27) y de likes (0) es muy bajo, por lo que no hay validación comunitaria del modelo.
- Los metadatos del Hub (114.119.424 parámetros) no coinciden exactamente con la model card (118.838.016), lo que introduce incertidumbre sobre el recuento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-vol-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
