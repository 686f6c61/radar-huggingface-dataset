# jakejb53/Qwen3-Embedding-8B-FP8

## Resumen

Qwen3-Embedding-8B-FP8 es una versión cuantizada a FP8 E4M3 del modelo de embeddings Qwen3-Embedding-8B, desarrollado originalmente por el equipo Qwen de Alibaba. La cuantización la ha realizado el usuario jakejb53 mediante la herramienta `llmcompressor`, y el resultado se publica en Hugging Face con licencia Apache 2.0. El modelo está diseñado específicamente para tareas de generación de embeddings y ranking de texto, y su versión original alcanzó el primer puesto en el leaderboard multilingüe MTEB con una puntuación de 70,58 (a fecha de 5 de junio de 2025).

Se trata de un transformer denso de aproximadamente 7.567 millones de parámetros (etiquetado como 8B), con una longitud de contexto de 32.000 tokens y una dimensión de embedding de hasta 4096, configurable entre 32 y 4096 gracias al soporte de Matryoshka Representation Learning (MRL). El modelo soporta más de 100 idiomas, incluidos lenguajes de programación, y es "instruction aware": permite personalizar la instrucción de entrada según la tarea. La versión FP8 reduce el tamaño del repositorio a 8,2 GB, lo que facilita el despliegue en infraestructura con GPUs compatibles con FP8.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada de un modelo de embeddings de referencia, con soporte para vLLM, text-embeddings-inference y sentence-transformers, lo que permite integrarlo en pipelines de recuperación, búsqueda semántica y clasificación sin necesidad de hardware de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 36 capas |
| Parametros totales | 7.567.295.488 (aproximadamente 8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens |
| Tipos de cuantizacion | FP8 E4M3 (via llmcompressor); el modelo base admite cuantizaciones adicionales no especificadas |
| Idiomas soportados | Mas de 100 idiomas, incluidos lenguajes de programacion |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM y text-embeddings-inference |

## Arquitectura y entrenamiento

El modelo base Qwen3-Embedding-8B se construye sobre los modelos fundacionales densos de la serie Qwen3. Tiene 36 capas y una dimensión de embedding de 4096, con soporte de Matryoshka Representation Learning (MRL), que permite truncar la salida a dimensiones personalizadas entre 32 y 4096 sin reentrenar. Es un modelo "instruction aware": acepta instrucciones definidas por el usuario para adaptar el comportamiento a tareas, idiomas o escenarios concretos. Según la model card, el uso de instrucciones suele mejorar el rendimiento entre un 1 % y un 5 % en la mayoría de tareas downstream, y se recomienda escribirlas en inglés.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La versión FP8 E4M3 se obtiene mediante cuantización post-entrenamiento con `llmcompressor`, que reduce el peso de los parámetros a 8 bits en formato E4M3, manteniendo el formato compressed-tensors para su uso en vLLM y text-embeddings-inference.

## Capacidades

- Generación de embeddings de texto para similitud semántica, recuperación y extracción de características.
- Soporte de dimensiones de salida personalizables (MRL) entre 32 y 4096.
- Capacidad multilingüe con más de 100 idiomas, incluyendo recuperación cross-lingual y de código.
- Soporte de instrucciones personalizadas por tarea (instruction aware).
- Compatible con sentence-transformers, transformers, vLLM y text-embeddings-inference.
- Adecuado para tareas de ranking y reranking (aunque el modelo es de embedding; existe una familia separada de rerankers).
- No se indica soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Búsqueda semántica en bases de conocimiento: el modelo genera embeddings de consultas y documentos con contexto de hasta 32.000 tokens, lo que permite indexar documentos largos sin fragmentación excesiva y recuperar pasajes relevantes mediante similitud coseno.
- Recuperación aumentada (RAG) multilingüe: al soportar más de 100 idiomas y recuperación cross-lingual, se puede usar para consultar documentación en un idioma y recuperar fragmentos en otro, integrándose en pipelines de RAG con vLLM o text-embeddings-inference.
- Clasificación de texto y clustering: los embeddings de 4096 dimensiones (o truncados a dimensiones menores con MRL) sirven como características para modelos de clasificación y algoritmos de clustering, reduciendo la necesidad de ingeniería de características manual.
- Búsqueda de código: el modelo soporta lenguajes de programación, por lo que puede indexar repositorios de código y recuperar fragmentos relevantes a partir de consultas en lenguaje natural.
- Deduplicación y minería de bitextos: la capacidad multilingüe y de similitud semántica permite detectar documentos duplicados o alinear pares de frases entre idiomas para construir corpus paralelos.
- Reranking en pipelines de recuperación: aunque existe una familia específica de rerankers, el modelo de embedding puede usarse para puntuar candidatos recuperados en una primera fase y reordenarlos según similitud semántica.
- Análisis de similitud entre documentos largos: con 32.000 tokens de contexto, se pueden comparar informes, contratos o artículos completos sin truncar, generando un único vector por documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks específicos para la versión FP8 en la información disponible. La model card del modelo base indica que Qwen3-Embedding-8B alcanzó el primer puesto en el leaderboard multilingüe MTEB con una puntuación de 70,58 (a fecha de 5 de junio de 2025). No se proporcionan tablas comparativas detalladas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de pesos FP8 de aproximadamente 8 GB, se estima un consumo de VRAM de alrededor de 8-10 GB para los pesos, más memoria adicional para activaciones y el contexto de hasta 32.000 tokens.
- GPU recomendadas: GPUs con soporte nativo de FP8, como NVIDIA H100, H200, L40S o A100 (con conversión o kernels compatibles). Para GPUs sin soporte FP8 nativo, puede requerirse descompresión o conversión a BF16/FP16, lo que aumentaría el consumo a aproximadamente 16 GB.
- Cabe en GPU consumer: sí, en GPUs con al menos 12-16 GB de VRAM (por ejemplo, RTX 4090 con 24 GB) si se usa FP8 o cuantizaciones adicionales; en GPUs de 8 GB puede ser ajustado y requerir técnicas de offloading.
- Opciones de despliegue: vLLM, text-embeddings-inference, sentence-transformers, transformers (>= 4.51.0) y sentence-transformers (>= 2.7.0). Se recomienda flash_attention_2 y padding_side="left" para acelerar la inferencia y ahorrar memoria.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Embedding-8B-FP8 (este) | 8B (7,57B) | 32K | Hasta 4096 (MRL 32-4096) | Apache 2.0 | Hugging Face (jakejb53) |
| Qwen3-Embedding-8B (base) | 8B | 32K | Hasta 4096 (MRL 32-4096) | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-Embedding-4B | 4B | 32K | Hasta 2560 (MRL) | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-Embedding-0.6B | 0.6B | 32K | 1024 (MRL) | Apache 2.0 | Hugging Face (Qwen) |

La versión FP8 mantiene las mismas capacidades que el modelo base con un tamaño de repositorio reducido (8,2 GB frente a los aproximadamente 16 GB de la versión BF16). No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan sesgos específicos en la información disponible; como modelo entrenado con datos web multilingües, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto libre, por lo que el riesgo de alucinación se limita a posibles errores en la representación semántica; no obstante, los embeddings pueden no capturar matices finos en dominios muy especializados.
- Limitaciones de contexto o idioma: el contexto máximo es de 32.000 tokens; textos más largos deben truncarse o dividirse. Aunque soporta más de 100 idiomas, el rendimiento puede variar según el idioma y se recomienda usar instrucciones en inglés para mejorar resultados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución, con atribución y sin garantías.
- Caveats para producción: la cuantización FP8 puede introducir una ligera degradación en la calidad de los embeddings frente al modelo base; se recomienda validar en el caso de uso concreto. Requiere transformers >= 4.51.0 y sentence-transformers >= 2.7.0 para evitar errores de carga. El modelo es de solo embedding, no de generación de texto, pese a la etiqueta "text-generation" en los metadatos del Hub.

## Enlaces

- Hugging Face (versión FP8): https://huggingface.co/jakejb53/Qwen3-Embedding-8B-FP8
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Blog de Qwen3-Embedding: https://qwenlm.github.io/blog/qwen3-embedding/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3-Embedding
- Paper (arXiv): https://arxiv.org/abs/2506.05176
- Modelos relacionados: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B, https://huggingface.co/Qwen/Qwen3-Embedding-4B, https://huggingface.co/Qwen/Qwen3-Reranker-8B
