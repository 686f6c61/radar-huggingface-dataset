# alphaedge-ai/embeddinggemma-afr-16384

## Resumen

embeddinggemma-afr-16384 es un modelo de embeddings de texto derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y especializado en afrikáans mediante reducción de vocabulario (trimming). El proceso recorta el vocabulario original de 262.144 tokens a 16.384 tokens (-93,75 %), lo que reduce el tamaño del modelo un 61,36 %: pasa de 307.581.696 a 118.838.016 parámetros. El resultado es un modelo de 0,5 GB de repositorio, utilizable con sentence-transformers en tareas de similitud semántica.

La relevancia de este modelo radica en que demuestra una técnica práctica para desplegar embeddings multilingües en entornos con recursos limitados: al eliminar los tokens de idiomas no necesarios para el caso de uso, se reduce el tamaño y se acelera la inferencia sin cambiar la arquitectura subyacente. Es un modelo de embeddings (no generativo) pensado para búsqueda semántica, recuperación de documentos y clustering en afrikáans.

El modelo se apoya en la arquitectura gemma3_text del modelo base, con 114.119.424 parámetros en los pesos según los metadatos del Hub, y se distribuye bajo licencia Gemma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text, derivado de google/embeddinggemma-300m) |
| Parámetros totales | 118.838.016 (según model card); 114.119.424 según metadatos del Hub |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el tag indica versión cuantizada del modelo base) |
| Idiomas soportados | afrikáans (af) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una versión "trimmed" de google/embeddinggemma-300m. La técnica de trimming consiste en reducir el vocabulario del tokenizador y, en consecuencia, las filas correspondientes de la matriz de embeddings, eliminando los tokens menos relevantes para el idioma objetivo. En este caso, el vocabulario se reduce de 262.144 a 16.384 tokens, y el total de parámetros cae de 307.581.696 a 118.838.016. La arquitectura subyacente es la del modelo base (gemma3_text), sin cambios estructurales más allá del recorte del vocabulario.

Para el proceso de minería de tokens se utilizaron 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming. No se dispone de información sobre el número total de tokens de entrenamiento original del modelo base, la composición completa del dataset ni si hubo fases de RLHF o DPO; el modelo es un modelo de embeddings, por lo que no se aplica el ajuste generativo típico. La model card no detalla innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings de texto para similitud semántica (pipeline sentence-similarity).
- Codificación separada de consultas y documentos mediante `encode_query` y `encode_document`.
- Cálculo de similitudes y ranking entre consultas y fragmentos de documento.
- Especialización en afrikáans para tareas de recuperación y comparación semántica.
- Compatible con text-embeddings-inference y endpoints compatibles del Hub.
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales (visión, audio).

## Casos de uso

- Búsqueda semántica en afrikáans: el modelo permite indexar documentos en afrikáans y recuperar los fragmentos más relevantes para una consulta, usando los métodos `encode_query` y `encode_document` de sentence-transformers. Su tamaño reducido (0,5 GB) facilita el despliegue en servidores modestos.
- Clustering y deduplicación de contenido: al generar embeddings de 16.384 tokens de vocabulario y tamaño compacto, se pueden agrupar noticias o documentos en afrikáans por similitud semántica para detectar duplicados o organizar corpus.
- Sistemas de recomendación de contenido: el modelo puede puntuar la similitud entre el perfil o historial de un usuario y artículos en afrikáans, ordenando resultados por afinidad semántica.
- RAG ligero en entornos con recursos limitados: al ser un 61,36 % más pequeño que el modelo base, es adecuado para pipelines de recuperación aumentada en dispositivos con poca memoria, siempre que el corpus esté en afrikáans.
- Moderación y clasificación de texto: los embeddings permiten clasificar mensajes o comentarios en afrikáans por proximidad a ejemplos etiquetados, sin necesidad de un modelo generativo.
- Análisis de corpus lingüísticos: investigadores que trabajan con afrikáans pueden usar el modelo para medir similitud entre textos, detectar temas o construir índices semánticos sobre conjuntos de datos de fineweb-2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de evaluación (MTEB, MMLU u otros) ni comparaciones numéricas de rendimiento frente al modelo base o a alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 118,8 millones de parámetros en safetensors (0,5 GB de repositorio), la inferencia en fp32 requiere aproximadamente 0,5 GB de memoria para los pesos, más el overhead de activaciones.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU, aunque no se documentan cifras concretas.
- Cabe en GPU consumer: sí, por el tamaño reducido (0,5 GB de repo), aunque no se especifican modelos concretos ni requisitos mínimos.
- Opciones de despliegue: sentence-transformers (librería indicada), text-embeddings-inference y endpoints compatibles del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-afr-16384 | 118.838.016 | 16.384 | afrikáans | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | multilingüe | gemma | Hugging Face |
| Otros modelos de embeddings para afrikáans | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación principal es con su modelo base: el trimmed reduce parámetros un 61,36 % y vocabulario un 93,75 %, a costa de perder cobertura multilingüe y quedarse solo en afrikáans. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en afrikáans; no debe usarse para otros idiomas, ya que el vocabulario recortado elimina tokens de otras lenguas.
- No es un modelo generativo: no produce texto, código ni razonamiento; solo genera embeddings.
- Riesgo de alucinación no aplica en el sentido generativo, pero la calidad de los embeddings depende de la cobertura del vocabulario recortado y puede degradarse en dominios muy específicos.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de desplegar en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- No se documentan sesgos conocidos ni evaluaciones de robustez; el proceso de trimming puede introducir sesgos al eliminar tokens poco frecuentes en el corpus de minería.
- No hay información sobre longitud de contexto ni sobre el comportamiento en textos largos.
- El número de descargas (30) y likes (0) es bajo, lo que sugiere poca validación comunitaria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-afr-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
