# alphaedge-ai/embeddinggemma-msa-16384

## Resumen

`alphaedge-ai/embeddinggemma-msa-16384` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m`, especializado en malayo (ms) mediante la técnica de *trimming* de vocabulario. El autor, alphaedge-ai, reduce el vocabulario original de 262.144 tokens a 16.384 (un 93,75% menos), lo que recorta el tamaño del modelo de 307,6 M a 118,8 M de parámetros (61,36% de reducción). El resultado es un encoder ligero pensado para tareas de similitud semántica y recuperación de información en malayo.

El modelo se publica bajo la librería `sentence-transformers`, con pesos en `safetensors` y compatibilidad con `text-embeddings-inference` y endpoints del Hub. Su relevancia radica en que permite desplegar búsqueda semántica en malayo con una huella de memoria muy inferior a la del modelo base, manteniendo la arquitectura `gemma3_text` del original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (`gemma3_text`), derivado de EmbeddingGemma |
| Parámetros totales | 118.838.016 (según model card); 114.119.424 según metadatos del Hub |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización no especificada) |
| Idiomas soportados | Malayo (`ms`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0,5 GB |
| Pipeline | sentence-similarity |
| Modelo base | google/embeddinggemma-300m (relación: quantized) |
| Vocabulario | 16.384 tokens (frente a 262.144 del original) |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un encoder basado en la arquitectura `gemma3_text` diseñado para generar representaciones vectoriales de texto. Sobre esa base se aplica *trimming*: se reduce el vocabulario a 16.384 tokens seleccionados para el idioma malayo, recortando las filas correspondientes de la matriz de embeddings y de la capa de salida. Esto elimina los parámetros asociados a tokens no relevantes para malayo y reduce el tamaño total en un 61,36%.

La selección de tokens se realizó mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se especifica en la información disponible si hubo un proceso adicional de fine-tuning tras el recorte, ni detalles sobre datos de entrenamiento originales, RLHF o DPO. La model card referencia el paper de EmbeddingGemma (arXiv:2509.20354) y el blog de introducción a la técnica de trimming.

## Capacidades

- Generación de embeddings de frases y documentos en malayo.
- Similitud semántica entre consultas y pasajes (`encode_query` / `encode_document`).
- Recuperación de información y ranking de documentos mediante similitud coseno.
- Búsqueda semántica y clustering de textos en malayo.
- Integración con `sentence-transformers` y `text-embeddings-inference`.
- Compatibilidad con endpoints del Hub.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda semántica en malayo: indexar documentos en malayo y recuperar los más relevantes para una consulta mediante `encode_query` y `encode_document`, aprovechando el vocabulario reducido para menor huella de memoria.
- Sistemas de preguntas y respuestas (RAG) en malayo: generar embeddings de chunks y consultas para alimentar un pipeline de recuperación aumentada, con un encoder de 118,8 M de parámetros fácil de servir.
- Clasificación y clustering de textos: agrupar noticias, reseñas o tickets en malayo por similitud semántica sin necesidad de etiquetas.
- Deduplicación de contenidos: detectar documentos o fragmentos duplicados o casi duplicados en corpus en malayo comparando embeddings.
- Recomendación de contenido: calcular similitud entre ítems textuales (artículos, productos) para sistemas de recomendación basados en contenido.
- Moderación y filtrado: comparar mensajes de usuario con listas de referencia de contenido prohibido mediante similitud vectorial.
- Despliegue en entornos con recursos limitados: al ser un 61,36% más pequeño que el modelo base, es adecuado para servir en CPU o GPU de gama baja con `text-embeddings-inference`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 118,8 M de parámetros en fp32 el modelo ocupa aproximadamente 0,5 GB, y en fp16 alrededor de 0,24 GB (estimación a partir del número de parámetros, no confirmada por el autor).
- GPU recomendadas: no especificadas; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) puede alojarlo con holgura.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, aunque el dato no está confirmado.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference`, endpoints compatibles del Hub. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idioma | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-msa-16384 | 118,8 M | 16.384 | Malayo | Gemma Terms of Use | No disponible |
| google/embeddinggemma-300m | 307,6 M | 262.144 | Multilingüe | Gemma Terms of Use | No disponible |
| Otros modelos de embeddings en malayo | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa principal es con su modelo base: el trimmed reduce parámetros un 61,36% y vocabulario un 93,75%, a cambio de perder cobertura multilingüe y quedarse solo en malayo.

## Limitaciones y advertencias

- Especializado únicamente en malayo: el vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera de malayo será degradado.
- No es un modelo generativo: no puede usarse para generar texto, solo para embeddings.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero la calidad de la recuperación depende de los datos de minería (200.000 textos) y del proceso de trimming.
- Restricciones de licencia: uso gobernado por Gemma Terms of Use; revisar condiciones para uso comercial.
- El modelo no está afiliado ni respaldado por Google según la model card.
- No se documentan longitudes de contexto ni tipos de cuantización soportados.
- Los metadatos del Hub (114.119.424 parámetros) difieren ligeramente de la model card (118.838.016); conviene verificar el recuento real antes de planificar recursos.
- El modelo tiene pocas descargas (29) y ningún like en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-msa-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Términos de uso Gemma: https://ai.google.dev/gemma/terms
