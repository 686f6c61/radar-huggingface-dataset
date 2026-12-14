# alphaedge-ai/embeddinggemma-mya-16384

## Resumen

embeddinggemma-mya-16384 es una versión recortada (trimmed) y optimizada para birmano (código de idioma `my`) del modelo de embeddings google/embeddinggemma-300m, publicada por alphaedge-ai. El modelo reduce el vocabulario original de 262.144 tokens a 16.384 tokens mediante la técnica de trimming, lo que elimina los tokens poco relevantes para el birmano y reduce el tamaño del modelo en un 61,36% (de 307.581.696 a 118.838.016 parámetros).

El objetivo es ofrecer un modelo de embeddings de texto ligero y específico para birmano, adecuado para tareas de similitud semántica y recuperación de información en ese idioma, con un coste de almacenamiento e inferencia mucho menor que el modelo base. Está pensado para integrarse en pipelines de búsqueda semántica, RAG o clustering de documentos en birmano.

La ficha se basa en la información disponible en el Hub de Hugging Face; no se han publicado datos detallados de entrenamiento, benchmarks ni arquitectura interna más allá de los metadatos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (modelo de embeddings basado en transformer, según metadatos del Hub) |
| Parametros totales | 118.838.016 (según model card); 114.119.424 según metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | birmano (my) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de google/embeddinggemma-300m, un modelo de embeddings de texto basado en la arquitectura gemma3_text. La modificación principal es la reducción del vocabulario de 262.144 a 16.384 tokens mediante trimming, una técnica que elimina los tokens menos relevantes para el idioma objetivo (birmano) y reajusta las matrices de embeddings y de salida en consecuencia. El resultado es un modelo de 118.838.016 parámetros frente a los 307.581.696 del original.

Para el proceso de minería de tokens se utilizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni si hubo fases de ajuste como RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del propio proceso de trimming.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), orientada a tareas de búsqueda y ranking.
- Cálculo de similitudes entre embeddings para ranking de documentos.
- Soporte específico para el idioma birmano (my).
- Integración con la librería sentence-transformers.
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del Hub.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda semántica en birmano: el modelo permite indexar documentos en birmano y recuperar los más relevantes para una consulta mediante similitud de embeddings, con un modelo de solo 118 millones de parámetros que reduce costes de almacenamiento y cómputo.
- Sistemas RAG para birmano: puede usarse como componente de recuperación en pipelines de generación aumentada por recuperación, codificando chunks de documentos y consultas para seleccionar el contexto más relevante antes de pasarlo a un modelo generativo.
- Clustering y deduplicación de documentos en birmano: los embeddings permiten agrupar textos similares o detectar duplicados en corpus birmanos sin necesidad de un modelo multilingüe de mayor tamaño.
- Recomendación de contenido: en plataformas con contenido en birmano, el modelo puede generar embeddings de artículos o publicaciones para recomendar elementos similares a los que el usuario ha consumido.
- Moderación y clasificación semántica: comparando embeddings de mensajes con embeddings de referencia de categorías (spam, contenido sensible, etc.) se pueden construir clasificadores ligeros en birmano.
- Búsqueda en bases de conocimiento internas: empresas con documentación en birmano pueden desplegar un buscador semántico con este modelo en infraestructura modesta, dado su reducido tamaño (repo de 0,5 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 118,8 millones de parámetros en safetensors (repo de 0,5 GB), la inferencia en fp32 requiere aproximadamente 0,5 GB de memoria para los pesos, y menos en fp16 o cuantizado.
- GPU recomendadas: no disponible; por su tamaño, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, así como para GPUs de datacenter (A100, H100) si se necesita alto throughput.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño del repo (0,5 GB).
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (según tags del Hub) y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-mya-16384 | 118.838.016 | no disponible | birmano (my) | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | no disponible | multilingüe (según modelo base) | gemma | Hugging Face |
| Modelos de embeddings multilingües de la familia Gemma | no disponible | no disponible | multilingüe | gemma | Hugging Face |

La ventaja principal del modelo recortado frente al base es la reducción del 61,36% en parámetros y del 93,75% en vocabulario, a cambio de perder cobertura de idiomas distintos del birmano. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para birmano; su rendimiento en otros idiomas no está garantizado y probablemente sea degradado tras el recorte de vocabulario.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de la calidad de los embeddings frente al modelo base.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero sí existe riesgo de recuperaciones irrelevantes si el dominio de los textos difiere del corpus de minería (fineweb-2).
- La licencia Gemma Terms of Use impone restricciones y obligaciones para uso comercial; es necesario revisar los términos antes de desplegar en producción.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- No se documentan la longitud de contexto soportada ni los tipos de cuantización disponibles.
- El número de descargas (22) y likes (0) indica un modelo poco validado por la comunidad; conviene evaluarlo en el caso de uso concreto antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-mya-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
