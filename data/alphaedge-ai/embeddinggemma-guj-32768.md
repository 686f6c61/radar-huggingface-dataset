# alphaedge-ai/embeddinggemma-guj-32768

## Resumen

`embeddinggemma-guj-32768` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m` y publicado por el usuario `alphaedge-ai`. Se ha obtenido aplicando la técnica de *trimming* de vocabulario para reducir el tokenizador original de 262.144 tokens a 32.768, lo que disminuye el número de parámetros del modelo de 307.581.696 a 131.420.928 (un 57,27 % menos) y reduce el tamaño del repositorio a 0,5 GB.

El modelo está especializado en gujarati (`gu`) y se distribuye con la librería `sentence-transformers` en formato `safetensors`, con pipeline `sentence-similarity`. La reducción de vocabulario se ha orientado mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, de modo que el tokenizador resultante cubre mejor el idioma objetivo con un coste computacional y de almacenamiento sensiblemente menor.

Es relevante porque permite desplegar búsqueda semántica y recuperación en gujarati en entornos con recursos limitados, manteniendo la arquitectura y el pipeline de EmbeddingGemma pero con menos de la mitad de los parámetros. El modelo no está afiliado ni respaldado por Google y su uso se rige por los Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo `gemma3_text` (encoder de embeddings de frases) |
| Parametros totales | 131.420.928 (según la model card); 126.702.336 según metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; el repo ocupa 0,5 GB) |
| Idiomas soportados | gujarati (`gu`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | `safetensors` |
| Libreria | `sentence-transformers` |
| Pipeline | `sentence-similarity` |
| Modelo base | `google/embeddinggemma-300m` (relación: `quantized`) |
| Vocabulario | 32.768 tokens (frente a 262.144 del original, -87,50 %) |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder de embeddings de frases basado en la arquitectura `gemma3_text`. La modificación aplicada es el *trimming* de vocabulario: se reduce el tokenizador de 262.144 a 32.768 tokens, lo que elimina las filas correspondientes de la matriz de embeddings de entrada y de la capa de salida y reduce los parámetros totales en un 57,27 %. No se indica que se haya realizado un reentrenamiento completo posterior, sino una adaptación del vocabulario orientada al gujarati.

La selección del vocabulario reducido se realizó mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, según indica la model card. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset original de EmbeddingGemma ni sobre si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del propio procedimiento de trimming descrito en el blog de Hugging Face referenciado.

## Capacidades

- Generación de embeddings de frases y documentos en gujarati mediante `encode_query` y `encode_document`.
- Cálculo de similitud semántica entre consultas y documentos para ranking y recuperación.
- Integración directa con `sentence-transformers` y con `text-embeddings-inference` (el tag `text-embeddings-inference` y `endpoints_compatible` está presente).
- Uso como modelo de recuperación en pipelines RAG y búsqueda semántica.
- Soporte de la API `model.similarity(query_embeddings, document_embeddings)` para obtener matrices de similitud.
- Capacidad multilingüe: limitada al idioma declarado (`gu`); no se documentan otros idiomas.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni agentes, ya que es un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en gujarati: indexar documentos en gujarati con `encode_document` y consultar con `encode_query` para recuperar los fragmentos más relevantes por similitud coseno.
- RAG sobre corpus en gujarati: usar los embeddings como etapa de recuperación antes de pasar los documentos a un LLM generador, aprovechando el tamaño reducido del modelo (0,5 GB) para desplegarlo junto al generador.
- Clasificación y clustering de textos en gujarati: agrupar noticias, reseñas o tickets por similitud de embeddings sin necesidad de un modelo de 300M parámetros.
- Deduplicación de contenido en gujarati: comparar embeddings de documentos para detectar duplicados o casi duplicados en pipelines de ingesta.
- Sistemas de recomendación basados en contenido: representar ítems y consultas del usuario en el mismo espacio vectorial para sugerir contenido relacionado en gujarati.
- Evaluación de calidad de traducción o parafraseo: medir la similitud semántica entre un texto original y su traducción o paráfrasis en gujarati.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB y tener 131M parámetros, puede servirse en CPU o en GPU de gama baja mediante `text-embeddings-inference` o `sentence-transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 131M parámetros en `safetensors` (repo de 0,5 GB), la inferencia en precisión completa requiere aproximadamente 0,5-1 GB de VRAM; en cuantización de 8 bits o 4 bits sería aún menor, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también GPU de datacenter (A100, H100) para servir en lote a gran escala.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (tags `text-embeddings-inference` y `endpoints_compatible`), y cualquier runtime compatible con `safetensors`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-guj-32768` | 131.420.928 | 32.768 | gu | Gemma Terms of Use | no disponible |
| `google/embeddinggemma-300m` | 307.581.696 | 262.144 | multilingüe | Gemma Terms of Use | no disponible |
| Otros modelos de embeddings para gujarati | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa principal es frente al modelo base `google/embeddinggemma-300m`: el modelo trimmed reduce parámetros un 57,27 % y vocabulario un 87,50 %, a cambio de especializarse en gujarati y perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo está especializado en gujarati (`gu`); su rendimiento en otros idiomas no está documentado y probablemente sea degradado tras el trimming de vocabulario.
- No se han publicado benchmarks que validen la pérdida de calidad respecto al modelo base tras la reducción de vocabulario.
- La licencia Gemma Terms of Use impone restricciones y obligaciones específicas para uso comercial; es necesario revisar los términos antes de desplegar en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- Al ser un modelo de embeddings, no genera texto ni razona; no debe usarse para tareas generativas.
- No se documenta la longitud de contexto soportada, lo que limita la planificación de pipelines con documentos largos.
- El número de parámetros difiere entre la model card (131.420.928) y los metadatos del Hub (126.702.336); conviene verificar los pesos reales antes de dimensionar infraestructura.
- Riesgo de sesgos y alucinaciones: no disponible en la información proporcionada; al ser un encoder, el riesgo de alucinación se traslada a la etapa de recuperación (falsos positivos por similitud).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-guj-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
