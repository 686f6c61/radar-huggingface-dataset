# alphaedge-ai/embeddinggemma-nya-32768

## Resumen

`embeddinggemma-nya-32768` es una versión podada (trimming) del modelo de embeddings `google/embeddinggemma-300m`, optimizada específicamente para el idioma chichewa (código ISO `ny`). El autor, alphaedge-ai, aplica una reducción del vocabulario de 262.144 a 32.768 tokens, lo que se traduce en una disminución del 87,50% en el tamaño del vocabulario y del 57,27% en el número total de parámetros (de aproximadamente 307,6 millones a 131,4 millones). El modelo resultante ocupa 0,5 GB en el repositorio y se distribuye en formato safetensors bajo la librería sentence-transformers.

La relevancia de esta ficha radica en que ejemplifica una técnica de compresión de modelos de embeddings orientada a idiomas de bajos recursos: al eliminar los tokens del vocabulario original que no son relevantes para el idioma objetivo, se reduce drásticamente el coste computacional y de almacenamiento sin necesidad de reentrenar desde cero. El modelo está pensado para tareas de similitud semántica y recuperación de información en chichewa, y es compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma3_text), basado en google/embeddinggemma-300m |
| Parametros totales | 126.702.336 (metadatos Hub); 131.420.928 según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ny (chichewa) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings de texto basado en la arquitectura `gemma3_text`. Sobre esa base se aplica la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se reduce el vocabulario de 262.144 a 32.768 tokens, eliminando los tokens menos relevantes para el chichewa. Este proceso se apoya en un conjunto de minería de 97.692 textos extraídos del dataset `lbourdois/fineweb-2-trimming`.

La poda del vocabulario implica también la reducción de la matriz de embeddings de entrada y de la capa de salida, lo que explica la disminución del 57,27% en parámetros totales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni si hubo fases de ajuste fino con RLHF o DPO. La model card no detalla innovaciones técnicas adicionales más allá del propio proceso de trimming.

## Capacidades

- Generación de embeddings de texto para tareas de similitud semántica y recuperación de información.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), lo que permite calcular similitudes y rankings.
- Soporte para el pipeline `sentence-similarity` de sentence-transformers.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- Capacidad multilingüe limitada al idioma chichewa (`ny`); no se declaran otros idiomas.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda semántica en chichewa: el modelo permite indexar documentos en chichewa y recuperar los más relevantes ante una consulta, gracias a su codificación especializada en ese idioma y a la reducción de vocabulario que elimina ruido de otros idiomas.
- Sistemas de preguntas y respuestas sobre corpus locales: se pueden generar embeddings de fragmentos de texto en chichewa para construir un índice vectorial y alimentar un pipeline RAG ligero.
- Clasificación y agrupamiento de textos en chichewa: al ser un modelo de embeddings, permite calcular similitudes entre documentos para tareas de clustering o detección de duplicados en corpus de bajos recursos.
- Recomendación de contenido en chichewa: se pueden comparar embeddings de ítems y usuarios para sugerir artículos o recursos relacionados.
- Moderación y filtrado semántico: permite detectar mensajes similares a patrones conocidos en chichewa mediante comparación de embeddings.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB y tener 131 millones de parámetros, es adecuado para servir en CPU o GPU de gama baja con TEI o sentence-transformers, reduciendo costes frente al modelo original de 307 millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 131 millones de parámetros en safetensors y un repositorio de 0,5 GB, la inferencia en precisión completa requeriría aproximadamente 0,5-1 GB de VRAM, y menos con cuantización.
- GPU recomendadas: no disponible; por tamaño, cabe en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-nya-32768 | 126.702.336 | no disponible | ny | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | no disponible | multilingüe (no detallado) | gemma | Hugging Face |
| Otros modelos de embeddings para chichewa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto libre, pero puede producir representaciones menos precisas en dominios no cubiertos por los 97.692 textos de minería.
- Limitaciones de contexto o idioma: el modelo está optimizado únicamente para chichewa (`ny`); su rendimiento en otros idiomas no está garantizado y probablemente sea degradado tras la poda del vocabulario.
- Restricciones de licencia: el uso está sujeto a los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no está afiliado ni respaldado por Google.
- Caveats para producción: la reducción de vocabulario puede afectar a la cobertura de términos poco frecuentes en chichewa; se recomienda validar el rendimiento en el corpus objetivo antes de desplegar. No se dispone de datos de benchmarks que respalden la calidad tras el trimming.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-nya-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
