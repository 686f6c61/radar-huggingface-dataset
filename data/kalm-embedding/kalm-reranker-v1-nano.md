# KaLM-Embedding/KaLM-Reranker-V1-Nano

## Resumen

KaLM-Reranker-V1-Nano es un modelo de reranking de documentos desarrollado por el equipo KaLM-Embedding (vinculado a HITsz-TMG, Universidad de Tecnología de Harbin, Shenzhen). Forma parte de la familia KaLM-Reranker-V1, que introduce el paradigma FBNL ("Fast but Not Late Interaction"): un reranker que desacopla el cálculo de la consulta y del pasaje para reducir la sobrecarga en línea, sin renunciar a un modelado de relevancia expresivo mediante cross-attention.

El modelo se construye sobre una arquitectura encoder-decoder derivada de `google/t5gemma-2-270m-270m`. El encoder pre-codifica los pasajes con pooling Matryoshka (MEP), mientras que el decoder procesa la instrucción del sistema, la instrucción del usuario y la intención de la consulta; la cross-attention calcula después la relevancia entre el contexto de la consulta y las representaciones de los pasajes. La variante Nano activa 0,27B parámetros (786 millones totales en safetensors) y soporta hasta 128K tokens de longitud de secuencia.

Es relevante ahora porque ofrece un rendimiento competitivo frente a rerankers industriales como la serie Qwen3-Reranker en BEIR, MIRACL y LMEB, con un coste de inferencia muy inferior gracias a la codificación desacoplada de pasajes. Su licencia Apache 2.0 y su reducido tamaño lo hacen apto para despliegues en producción de pipelines RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (T5Gemma 2) con cross-attention para reranking |
| Parametros totales | 786.029.296 |
| Parametros activos | 0,27B (100M no-embedding + 168M embedding) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 18 |
| Dimension de token de documento | 640 |
| Soporte MEP (Matryoshka) | 1x-32x |
| Instruction aware | Si |
| Modelo base | google/t5gemma-2-270m-270m |

## Arquitectura y entrenamiento

KaLM-Reranker-V1-Nano emplea una arquitectura encoder-decoder basada en T5Gemma 2. La innovación principal es el esquema FBNL: el encoder pre-codifica cada pasaje de forma independiente con pooling Matryoshka (permitiendo truncar las representaciones de 1x a 32x dimensiones), mientras que el decoder procesa conjuntamente la instrucción del sistema, la instrucción de tarea del usuario y la consulta. Una capa de cross-attention entre el estado del decoder y las representaciones pre-codificadas de los pasajes calcula la puntuación de relevancia. Esto permite cachear las codificaciones de pasajes y reducir el coste en línea frente a los rerankers de interacción completa.

El modelo se ha afinado sobre los datasets `KaLM-Embedding/KaLM-reranker-training-data`, `KaLM-Embedding/KaLM-embedding-finetuning-data` y `Shitao/bge-m3-data`. La model card no detalla el número exacto de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO. El modelo es instruction-aware: acepta una instrucción de tarea que se inyecta en la plantilla de prompt junto con la consulta, y la salida se interpreta como probabilidad de "yes" (o margen logit yes−no).

## Capacidades

- Reranking de documentos y pasajes para recuperación de información (pipeline `text-ranking`).
- Puntuación de relevancia consulta-pasaje con salida calibrada P(yes) o margen logit.
- Soporte de instrucciones de tarea (instruction-aware): permite adaptar el criterio de relevancia por caso de uso.
- Codificación desacoplada de pasajes con pooling Matryoshka (1x-32x), apta para precomputar y cachear representaciones.
- Capacidades multilingües, aunque el entrenamiento no se centró extensivamente en datos multilingües.
- Integración con Sentence Transformers como `CrossEncoder` (requiere `sentence-transformers>=5.6,<6` y `transformers>=5.3,<6`).
- No se documentan capacidades de generación de texto libre, tool calling ni agentes; es un modelo especializado en ranking.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial densa o híbrida, el modelo reordena los pasajes candidatos con cross-attention para mejorar la precisión del contexto entregado al LLM generador, aprovechando el bajo coste de la codificación cacheada de pasajes.
- Búsqueda empresarial sobre corpus grandes: la codificación desacoplada permite precomputar representaciones de documentos y solo codificar la consulta en línea, reduciendo la latencia en motores de búsqueda internos.
- Filtrado de resultados en atención al cliente: dado un conjunto de artículos de ayuda, el modelo puntúa la relevancia respecto a la consulta del usuario con instrucciones específicas del dominio.
- Evaluación de calidad de recuperación: uso como juez de relevancia para construir datasets de evaluación o para anotar pares consulta-documento en experimentos de IR.
- Reranking multilingüe en MIRACL: aunque no está entrenado extensivamente en multilingüe, la model card reporta buen rendimiento en MIRACL, lo que lo hace útil en buscadores multilingües.
- Despliegue en entornos con recursos limitados: con 0,27B parámetros activos y licencia Apache 2.0, puede ejecutarse en GPUs de consumo para prototipos y servicios de baja latencia.
- Recuperación de documentos largos: con 128K tokens de longitud de secuencia, puede puntuar pasajes extensos sin truncamiento agresivo.

## Benchmarks y rendimiento

La model card reporta evaluaciones en BEIR, MIRACL y LMEB, indicando que la serie KaLM-Reranker-V1 alcanza rendimiento estado del arte en BEIR, a la par de modelos industriales como Qwen3-Reranker, y que el modelo Nano de 0,27B sigue siendo competitivo con modelos de embedding de 7–12B en LMEB. Sin embargo, los resultados numéricos concretos se presentan únicamente en figuras (imágenes) y no como tablas de valores en el texto disponible.

No se han publicado resultados numéricos de benchmarks en la información textual disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 786M parámetros totales, en bfloat16 requiere aproximadamente 1,6 GB solo para pesos; en fp32 unos 3,1 GB. La VRAM real depende del tamaño de lote y de la longitud de los pasajes.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para uso básico; A100/H100 para alto throughput con lotes grandes y pasajes largos.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, con margen suficiente para batching moderado.
- Opciones de despliegue: Sentence Transformers `CrossEncoder` con backend PyTorch (requiere `trust_remote_code=True`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la arquitectura FBNL está diseñada para reducir la sobrecarga en línea mediante codificación cacheada de pasajes.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KaLM-Reranker-V1-Nano | 0,27B | 128K | Apache 2.0 | FBNL, instruction-aware, MEP 1x-32x |
| KaLM-Reranker-V1-Small | 1B | 128K | Apache 2.0 | Misma familia, 26 capas |
| KaLM-Reranker-V1-Large | 4B | 128K | Apache 2.0 | Misma familia, 34 capas |
| Qwen3-Reranker (serie) | no disponible | no disponible | no disponible | Referencia industrial citada en la model card |

La model card cita a la serie Qwen3-Reranker como referencia industrial comparable en BEIR, pero no se dispone de una tabla numérica detallada de la comparación en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo especializado en ranking; no genera texto libre ni soporta tool calling o razonamiento multi-paso.
- El entrenamiento no se centró extensivamente en datos multilingües, por lo que el rendimiento en idiomas distintos del inglés puede ser inferior al de modelos específicamente multilingües.
- Existe una versión posterior, `KaLM-Reranker-V1-Nano-R2`, indicada en la model card como `new_version`; conviene evaluar si esa revisión corrige limitaciones de esta.
- Requiere `trust_remote_code=True` y versiones concretas de `sentence-transformers` y `transformers`; el código de modelado personalizado implica revisar la revisión (revision) cargada en producción.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo de puntuación, el riesgo principal es una calibración incorrecta de relevancia en dominios fuera de distribución.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los datasets de entrenamiento citados.
- Los resultados de benchmarks se presentan en figuras sin valores numéricos en el texto, lo que dificulta la reproducibilidad de las comparaciones.

## Enlaces

- Hugging Face: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Nano
- Colección HF: https://huggingface.co/collections/KaLM-Embedding/lychee-kalm-reranker
- Paper KaLM-Reranker-V1: https://arxiv.org/abs/2606.22807
- Paper KaLM-Embedding: https://arxiv.org/abs/2506.20923
- Paper adicional citado: https://arxiv.org/abs/2501.01028
- Repositorio GitHub: https://github.com/HITsz-TMG/Lychee-Reranker
- Modelo base: https://huggingface.co/google/t5gemma-2-270m-270m
- Versión posterior: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Nano-R2
