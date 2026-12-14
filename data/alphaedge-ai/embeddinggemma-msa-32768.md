# alphaedge-ai/embeddinggemma-msa-32768

## Resumen

`embeddinggemma-msa-32768` es un modelo de embeddings de frases (sentence-similarity) derivado de `google/embeddinggemma-300m` y publicado por el usuario `alphaedge-ai`. Se trata de una versión "trimmed" (podada) del modelo original, en la que el vocabulario se ha reducido de 262.144 a 32.768 tokens para optimizarlo al idioma malayo (`ms`). El resultado es un modelo un 57,27 % más pequeño en parámetros (131.420.928 frente a 307.581.696) y con un repositorio de 0,5 GB.

La relevancia de este modelo radica en su eficiencia: al recortar el vocabulario a los tokens realmente relevantes para el malayo, se reduce el tamaño de la matriz de embeddings y, por tanto, el coste de almacenamiento y de inferencia, manteniendo la arquitectura base `gemma3_text` de EmbeddingGemma. Es un ejemplo práctico de la técnica de trimming aplicada a un modelo de representaciones textuales, útil para despliegues en entornos con recursos limitados o para pipelines de búsqueda semántica en malayo.

El modelo se distribuye en formato safetensors, es compatible con `sentence-transformers` y con Text Embeddings Inference (TEI), y está pensado para tareas de similitud semántica, recuperación de información y ranking de documentos en malayo. Su licencia es la Gemma Terms of Use, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer encoder, base de EmbeddingGemma) |
| Parámetros totales | 131.420.928 (metadatos del Hub: 126.702.336) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el modelo base está etiquetado como `base_model:quantized`) |
| Idiomas soportados | Malayo (`ms`) |
| Licencia | Gemma Terms of Use (`gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings de texto basado en la arquitectura `gemma3_text`. La modificación principal es la reducción del vocabulario mediante la técnica de trimming: se pasa de 262.144 tokens a 32.768 tokens, lo que supone una reducción del 87,50 % en el tamaño del vocabulario y del 57,27 % en el número total de parámetros (de 307.581.696 a 131.420.928).

El proceso de minería para seleccionar el vocabulario se realizó sobre 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`, orientados al malayo. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni sobre si se aplicaron técnicas de RLHF o DPO; estos datos corresponden al modelo base EmbeddingGemma y no se detallan en la información proporcionada. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings de frases y documentos para tareas de similitud semántica.
- Recuperación de información y ranking de documentos mediante `encode_query` y `encode_document`.
- Soporte de la API de `sentence-transformers` (método `similarity` para calcular similitudes).
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints compatibles.
- Especialización en el idioma malayo (`ms`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, al tratarse de un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en malayo: el modelo genera embeddings de consultas y documentos para construir un índice vectorial y recuperar los fragmentos más relevantes. Su vocabulario reducido a 32.768 tokens lo hace adecuado para despliegues con presupuesto de almacenamiento limitado.
- Ranking de resultados en motores de búsqueda: usar `encode_query` y `encode_document` para reordenar candidatos recuperados por un sistema léxico (BM25) y mejorar la precisión del ranking en corpus malayos.
- Sistemas de preguntas y respuestas (RAG) en malayo: integrar el modelo en un pipeline de recuperación aumentada para localizar pasajes relevantes antes de pasarlos a un modelo generador.
- Deduplicación y agrupamiento de documentos: calcular similitudes entre embeddings para detectar contenido duplicado o casi duplicado en grandes colecciones de texto en malayo.
- Clasificación de textos por similitud: comparar embeddings de documentos con prototipos de categoría para asignar etiquetas sin necesidad de un clasificador supervisado.
- Recomendación de contenido: calcular la similitud entre el perfil de un usuario (representado como embedding) y el catálogo de artículos para sugerir contenido relevante en malayo.
- Moderación y detección de contenido similar: usar la similitud semántica para identificar mensajes que se aproximan a patrones conocidos de spam o abuso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 131,4 M de parámetros en precisión completa (fp32) el modelo ocupa aproximadamente 0,5 GB, y en fp16/bf16 alrededor de 0,26 GB, sin contar el overhead de activaciones y del tokenizador.
- GPU recomendadas: no se especifican; por tamaño, el modelo cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, así como en A100, H100 o T4 para despliegues en servidor.
- Cabe en GPU consumer: sí, dado su tamaño reducido (0,5 GB de repositorio).
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI) y endpoints compatibles; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-msa-32768` | 131.420.928 | No disponible | Malayo (`ms`) | Gemma Terms of Use | Hugging Face (25 descargas) |
| `google/embeddinggemma-300m` | 307.581.696 | No disponible | Multilingüe (no detallado) | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para malayo | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo comparativo principal es su base `google/embeddinggemma-300m`, del que hereda arquitectura y licencia pero con un 57,27 % menos de parámetros y un vocabulario adaptado al malayo. No se dispone de información sobre otros modelos de embeddings específicos para malayo en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de EmbeddingGemma, puede heredar los sesgos del modelo base.
- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto, por lo que el riesgo de alucinación se limita a representaciones semánticas imprecisas en dominios fuera de su distribución de entrenamiento.
- Limitaciones de contexto o idioma: el modelo está optimizado exclusivamente para malayo (`ms`); su rendimiento en otros idiomas no está garantizado y no se documenta la longitud máxima de contexto.
- Restricciones de licencia: el uso está sujeto a la Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no está afiliado ni respaldado por Google.
- Caveats para producción: no se han publicado benchmarks que validen el rendimiento tras el trimming; se recomienda evaluar en el dominio objetivo antes de desplegar. El modelo tiene un uso muy limitado en el Hub (25 descargas, 0 likes), lo que reduce la validación comunitaria.
- El proceso de trimming puede degradar la cobertura léxica en textos que contengan términos fuera del vocabulario reducido de 32.768 tokens.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-msa-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
