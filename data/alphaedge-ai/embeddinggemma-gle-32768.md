# alphaedge-ai/embeddinggemma-gle-32768

## Resumen

embeddinggemma-gle-32768 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, publicado por alphaedge-ai y optimizado para el idioma irlandés (ga). Se ha obtenido aplicando la técnica de "trimming" sobre el vocabulario del modelo original, reduciendo el tamaño del vocabulario de 262.144 a 32.768 tokens (una reducción del 87,50%) y el número de parámetros de 307.581.696 a 131.420.928 (una reducción del 57,27%). El modelo resultante tiene 126.702.336 parámetros según los metadatos del Hub y un tamaño de repositorio de 0,5 GB.

El modelo mantiene la arquitectura gemma3_text y la librería sentence-transformers del modelo base, y está pensado para tareas de similitud semántica y recuperación de información en irlandés. Al reducir drásticamente el vocabulario, se consigue un modelo mucho más ligero y rápido de desplegar, a costa de especializarlo en un único idioma y perder cobertura multilingüe. Es relevante ahora porque demuestra cómo adaptar modelos de embeddings multilingües a idiomas de bajos recursos mediante poda de vocabulario, una técnica que reduce costes de inferencia y almacenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer, según el tag del Hub) |
| Parametros totales | 126.702.336 (metadatos del Hub); 131.420.928 según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ga (irlandés) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura gemma3_text. La modificación principal es la reducción del vocabulario mediante la técnica de trimming: se seleccionan los 32.768 tokens más relevantes para el irlandés a partir de un corpus de minería de 200.000 textos del dataset lbourdois/fineweb-2-trimming. Con ello, el vocabulario pasa de 262.144 a 32.768 tokens y el modelo pierde aproximadamente el 57,27% de sus parámetros.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo base fue cuantizado (base_model_relation: quantized) antes o durante el proceso de trimming. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings de texto para tareas de similitud semántica (pipeline sentence-similarity).
- Codificación diferenciada de consultas y documentos mediante encode_query y encode_document.
- Cálculo de similitudes y ranking de documentos con el método similarity de sentence-transformers.
- Especialización en irlandés (ga) gracias a la poda de vocabulario orientada a ese idioma.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del Hub.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda semántica en irlandés: el modelo permite indexar documentos en irlandés y recuperar los más relevantes para una consulta mediante similitud de embeddings, aprovechando su vocabulario reducido y especializado en ese idioma.
- Sistemas de preguntas y respuestas sobre corpus irlandeses: se pueden generar embeddings de fragmentos de documentos y emparejarlos con la pregunta del usuario para construir un pipeline de RAG ligero.
- Clasificación y agrupamiento de textos en irlandés: los embeddings sirven para agrupar documentos por temática o entrenar clasificadores lineales sobre representaciones densas.
- Deduplicación de contenido en irlandés: comparar embeddings de documentos para detectar duplicados o casi duplicados en bases de datos editoriales o archivísticas.
- Recomendación de contenidos: calcular similitudes entre artículos o recursos en irlandés para sugerir lecturas relacionadas.
- Despliegue en entornos con recursos limitados: al tener aproximadamente la mitad de parámetros que el modelo original y un repositorio de 0,5 GB, es adecuado para servir embeddings en CPU o GPU modestas mediante text-embeddings-inference.
- Filtrado de corpus para entrenamiento: usar el modelo para puntuar la relevancia de textos en irlandés dentro de pipelines de curación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 126,7 millones de parámetros en safetensors, la inferencia en fp32 requeriría aproximadamente 0,5 GB de pesos, y en fp16 alrededor de 0,25 GB, sin contar activaciones ni el índice de documentos.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en consumer GPU: sí, por el reducido número de parámetros (126,7 M).
- Opciones de despliegue: sentence-transformers (librería declarada), text-embeddings-inference y endpoints compatibles según los tags del Hub. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-gle-32768 | 126.702.336 | no disponible | ga | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | no disponible | multilingüe (según modelo base) | gemma | Hugging Face |
| Otros modelos de embeddings para irlandés | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo es una versión podada del original: reduce parámetros y vocabulario a cambio de especializarse en irlandés. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en irlandés (ga); su rendimiento en otros idiomas no está documentado y previsiblemente será muy limitado tras la poda de vocabulario.
- Riesgo de alucinación y sesgos: no hay información publicada sobre sesgos del modelo base ni del proceso de trimming.
- La licencia gemma (Gemma Terms of Use) impone restricciones y obligaciones de uso; es necesario revisar los términos antes de un uso comercial.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- No se documentan la longitud de contexto ni los tipos de cuantización soportados, lo que dificulta planificar despliegues en producción.
- El proceso de trimming puede degradar la calidad de las representaciones en dominios poco representados en los 200.000 textos usados para la minería.
- No se han publicado benchmarks que permitan validar la calidad de los embeddings frente al modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-gle-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma (arXiv): https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
