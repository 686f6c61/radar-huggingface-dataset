# alphaedge-ai/embeddinggemma-glg-16384

## Resumen

embeddinggemma-glg-16384 es un modelo de embeddings de texto derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y especializado en gallego (gl). Se ha obtenido mediante la técnica de trimming, que reduce el vocabulario original de 262.144 tokens a 16.384 tokens, lo que disminuye el número de parámetros del modelo en un 61,36 % (de 307,6 M a 118,8 M) y el tamaño del repositorio a 0,5 GB. El modelo conserva la arquitectura gemma3_text del modelo base y se distribuye en formato safetensors bajo la librería sentence-transformers.

El propósito del modelo es la generación de representaciones vectoriales (embeddings) para tareas de similitud semántica y recuperación en gallego, con una ventana de contexto de 16.384 tokens (según indica el nombre del modelo y los tags). Al reducir drásticamente el vocabulario, se eliminan tokens poco relevantes para el gallego, lo que reduce el tamaño en disco y memoria de la matriz de embeddings, manteniendo la utilidad para búsqueda semántica y RAG en ese idioma. Es relevante para desarrolladores que necesitan un modelo de embeddings ligero y específico para gallego, desplegable en entornos con recursos limitados y compatible con text-embeddings-inference y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer, encoder de embeddings) |
| Parametros totales | 118.838.016 (según model card); 114.119.424 reportados por metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (según nombre del modelo; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gallego (gl) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura gemma3_text del modelo base google/embeddinggemma-300m, un transformer diseñado para producir embeddings de texto. La modificación principal es el trimming del vocabulario: se reduce de 262.144 a 16.384 tokens (un 93,75 % menos), lo que elimina los tokens menos usados en gallego y reduce la matriz de embeddings y la cabeza de salida, pasando de 307,6 M a 118,8 M de parámetros. Para determinar qué tokens conservar se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming.

No se dispone de información sobre el número de tokens de entrenamiento adicional, la composición del dataset de ajuste, ni si hubo fases de RLHF o DPO. El modelo base EmbeddingGemma se describe en el paper arXiv:2509.20354 (Vera et al., 2025), pero la model card no detalla el proceso de entrenamiento específico del modelo recortado.

## Capacidades

- Generación de embeddings de texto para similitud semántica (pipeline sentence-similarity).
- Codificación separada de consultas (encode_query) y documentos (encode_document), útil para recuperación.
- Recuperación semántica y ranking de documentos en gallego.
- Compatible con text-embeddings-inference y endpoints.
- Soporte de contexto largo (hasta 16.384 tokens según el nombre del modelo).
- Capacidades multilingües: limitadas al gallego según el tag de idioma; no se documentan otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en gallego: indexar documentos en gallego y recuperar los más relevantes para una consulta mediante similitud coseno, aprovechando la ventana de 16.384 tokens para chunks largos.
- RAG (generación aumentada por recuperación) en gallego: usar el modelo para recuperar pasajes relevantes de una base documental antes de pasarlos a un LLM generador.
- Clasificación y agrupamiento de textos en gallego: generar embeddings y aplicar clustering o clasificación sobre ellos para organizar corpus.
- Deduplicación y detección de near-duplicates en corpus gallegos: comparar embeddings para identificar documentos repetidos o muy similares.
- Sistemas de recomendación de contenido en gallego: calcular similitud entre ítems y consultas de usuario para sugerir artículos o recursos.
- Despliegue en entornos con recursos limitados: al tener 118,8 M de parámetros y 0,5 GB de repositorio, puede ejecutarse en CPU o GPUs modestas para servicios de búsqueda en producción.
- Filtrado de contenido y moderación semántica en gallego: comparar textos contra embeddings de referencia de contenido no deseado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 118,8 M de parámetros en fp32 serían aproximadamente 0,5 GB de pesos, y en fp16 unos 0,25 GB, más overhead de activaciones para contexto de 16.384 tokens.
- GPU recomendadas: no disponible; por tamaño, cabe en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM libre, aunque no se confirma en la documentación.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (según tags), endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-glg-16384 | 118,8 M | 16.384 (según nombre) | gl | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m | 307,6 M | no disponible | multilingüe | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para gallego | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo es un 61,36 % más pequeño que su base google/embeddinggemma-300m y está especializado en gallego, frente al carácter multilingüe del original. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo está especializado únicamente en gallego; su rendimiento en otros idiomas no está documentado y probablemente sea degradado tras el trimming del vocabulario.
- Riesgo de alucinación: no aplica directamente a un modelo de embeddings, pero los vectores generados pueden no capturar matices semánticos fuera del dominio de entrenamiento.
- La reducción de vocabulario puede afectar a la cobertura de términos poco frecuentes o de otros idiomas presentes en textos gallegos (préstamos, nombres propios, código).
- Licencia Gemma Terms of Use: el uso comercial está sujeto a los términos de Google; el modelo no está afiliado ni respaldado por Google.
- El número de parámetros difiere entre la model card (118.838.016) y los metadatos del Hub (114.119.424); conviene verificar el dato real.
- La longitud de contexto de 16.384 tokens se infiere del nombre del modelo y no está confirmada explícitamente en la model card.
- Solo 27 descargas y 0 likes en el momento de la consulta; el modelo tiene poca validación comunitaria.
- No se documentan procesos de evaluación ni benchmarks que avalen su calidad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-glg-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
