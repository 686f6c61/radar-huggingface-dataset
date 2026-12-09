# KaLM-Embedding/KaLM-Reranker-V1-Small

## Resumen

KaLM-Reranker-V1-Small es un modelo de reranking (segunda fase de recuperación de información) desarrollado por el equipo KaLM-Embedding, vinculado al grupo HITsz-TMG. Se construye sobre el modelo base google/t5gemma-2-1b-1b, una arquitectura encoder-decoder, y se distribuye con licencia Apache 2.0. Su función es puntuar pares consulta-documento para reordenar los resultados de un sistema de recuperación, una pieza clave en pipelines RAG y motores de búsqueda semántica.

La propuesta técnica del modelo es el enfoque FBNL ("Fast but Not Late Interaction"): el encoder precalcula representaciones de los pasajes con pooling Matryoshka (MEP), mientras que el decoder procesa la instrucción del sistema, la instrucción del usuario y la consulta, y la cross-attention modela la relevancia entre ambas partes. Esto permite desacoplar la codificación de documentos de la consulta, reduciendo el coste online sin renunciar a un modelado expresivo de relevancia, a diferencia de los esquemas de late interaction tipo ColBERT.

La serie KaLM-Reranker-V1 se publica en tres tamaños (Nano, Small y Large) con 0,27B, 1B y 4B parámetros activados respectivamente. Esta ficha cubre la variante Small, con 2.115.977.456 parámetros totales según los pesos en safetensors, 26 capas, longitud de secuencia de 128K tokens y soporte de instrucciones. La model card indica que existe una revisión posterior, KaLM-Reranker-V1-Small-R2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (t5gemma2), con cross-attention para relevancia |
| Parametros totales | 2.115.977.456 (safetensors) |
| Parametros activos | 1B (parámetros activados según model card); 698M no-embedding y 302M de embedding |
| Longitud de contexto | 128K tokens (longitud de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 26 |
| Dimensión de token de documento | 1152 |
| Soporte MEP (Matryoshka) | 1x–32x |
| Instruction aware | Sí |
| Modelo base | google/t5gemma-2-1b-1b |
| Pipeline | text-ranking |

## Arquitectura y entrenamiento

KaLM-Reranker-V1-Small emplea una arquitectura encoder-decoder derivada de t5gemma-2-1b-1b. El encoder codifica los pasajes de forma independiente y con pooling Matryoshka (MEP), lo que permite truncar las representaciones a distintas dimensiones (de 1x a 32x) según el compromiso entre coste y precisión. El decoder procesa la instrucción del sistema, la instrucción de la tarea y la consulta, y la cross-attention calcula la relevancia entre el contexto de la consulta y las representaciones de los pasajes. El modelo es "instruction aware": acepta una instrucción de tarea que condiciona la puntuación de relevancia.

El entrenamiento se apoya en los datasets KaLM-reranker-training-data, KaLM-embedding-finetuning-data y Shitao/bge-m3-data, según los metadatos del repositorio. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, ni si se aplicaron etapas de RLHF o DPO. La innovación principal es el desacoplamiento de la codificación de pasajes (precomputable) respecto al cálculo de relevancia, lo que reduce la sobrecarga en línea manteniendo un modelado de relevancia expresivo mediante cross-attention, en lugar de la late interaction clásica.

## Capacidades

- Reranking de pares consulta-documento con salida de probabilidad P(yes) o margen yes_logit − no_logit.
- Codificación desacoplada de pasajes: las representaciones de documentos pueden precalcularse y reutilizarse entre consultas.
- Pooling Matryoshka (MEP) con soporte de 1x a 32x, permitiendo ajustar la dimensión de embedding de documento (1152 en esta variante).
- Modelado de relevancia condicionado por instrucción de tarea (instruction aware).
- Soporte multilingüe, con rendimiento evaluado en MIRACL pese a no entrenarse extensivamente en datos multilingües.
- Integración como CrossEncoder en sentence-transformers (requiere sentence-transformers>=5.6,<6 y transformers>=5.3,<6, backend PyTorch y trust_remote_code=True).
- Capacidad de devolver rankings ordenados con documentos y puntuaciones mediante model.rank.
- No es un modelo generativo de texto libre: su tarea es la puntuación de relevancia para ranking.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial por embedding, el modelo reordena los pasajes candidatos con cross-attention para mejorar la precisión del contexto que se entrega al LLM generador.
- Búsqueda semántica en producción: el desacoplamiento de la codificación de pasajes permite precomputar representaciones de un corpus grande y reducir la latencia en línea al puntuar solo la consulta.
- Recuperación multilingüe: su soporte multilingüe y los resultados en MIRACL lo hacen adecuado para motores de búsqueda que cubren varios idiomas sin un reranker por idioma.
- Filtrado de contexto en asistentes documentales: con instrucciones de tarea específicas, se puede condicionar la relevancia a requisitos concretos (por ejemplo, "recupera pasajes que respondan a la consulta").
- Ajuste del coste computacional: el soporte MEP permite truncar la dimensión de embedding de documento (1x–32x) para equilibrar precisión y memoria según el despliegue.
- Evaluación y depuración de sistemas de recuperación: la salida de margen (yes_logit − no_logit) facilita el análisis de calibración y la comparación de candidatos en experimentos de IR.
- Clasificación de pares consulta-documento: la salida P(yes) puede usarse como umbral para descartar pasajes irrelevantes antes de etapas posteriores.

## Benchmarks y rendimiento

La model card reporta evaluaciones en BEIR, MIRACL y LMEB, indicando que la serie KaLM-Reranker-V1 alcanza un rendimiento competitivo frente a rerankers industriales como la serie Qwen3-Reranker, y que en LMEB incluso el modelo Nano de 0,27B compite con modelos de embedding de 7–12B. Sin embargo, los resultados numéricos concretos se presentan únicamente en figuras (imágenes) del repositorio y no se incluyen cifras en el texto disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 2.115.977.456 parámetros, en bfloat16 los pesos ocupan aproximadamente 4,2 GB, a los que hay que sumar memoria para activaciones y la codificación de pasajes.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU con al menos 8–16 GB de VRAM es un punto de partida razonable en bfloat16, aunque no hay datos oficiales.
- Cabe en GPU de consumo: previsiblemente sí en modelos con 12–16 GB o más en bfloat16, y con cuantización en GPUs menores; sin confirmación oficial.
- Opciones de despliegue: sentence-transformers (CrossEncoder, con trust_remote_code=True), transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El diseño FBNL busca reducir la sobrecarga online mediante la precomputación de pasajes, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KaLM-Reranker-V1-Small | 2,1B totales / 1B activados | 128K | Apache 2.0 | Encoder-decoder, FBNL, instruction aware |
| KaLM-Reranker-V1-Nano | 0,27B activados | 128K | Apache 2.0 | Variante pequeña de la misma serie |
| KaLM-Reranker-V1-Large | 4B activados | 128K | Apache 2.0 | Variante grande de la misma serie |
| Qwen3-Reranker (serie) | no disponible | no disponible | no disponible | Referencia industrial citada en la model card |

La model card cita a la serie Qwen3-Reranker como referencia de comparación en BEIR, pero no se dispone de cifras numéricas ni de especificaciones detalladas de esos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo multilingüe entrenado con datasets específicos, puede heredar sesgos de esos corpus.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de puntuaciones de relevancia erróneas en dominios alejados de los datos de entrenamiento.
- El rendimiento multilingüe se describe como bueno pese a no entrenarse extensivamente en datos multilingües; conviene validarlo en los idiomas objetivo.
- Requiere cargar código de modelado personalizado con trust_remote_code=True, lo que implica revisar la revisión concreta del repositorio antes de usarlo en producción.
- Dependencias de versión estrictas: sentence-transformers>=5.6,<6 y transformers>=5.3,<6, con backend PyTorch.
- Existe una revisión posterior (KaLM-Reranker-V1-Small-R2) indicada en los metadatos; conviene evaluar si se debe usar esa versión en su lugar.
- No se publican cifras de latencia, throughput ni requisitos de hardware oficiales, lo que dificulta la planificación de capacidad.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los datasets de entrenamiento citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Small
- Colección KaLM-Reranker: https://huggingface.co/collections/KaLM-Embedding/lychee-kalm-reranker
- Paper KaLM-Reranker-V1: https://arxiv.org/abs/2606.22807
- Paper KaLM-Embedding: https://arxiv.org/abs/2506.20923
- Paper adicional citado: https://arxiv.org/abs/2501.01028
- Repositorio GitHub Lychee-Reranker: https://github.com/HITsz-TMG/Lychee-Reranker
- Modelo base: https://huggingface.co/google/t5gemma-2-1b-1b
- Variante Nano: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Nano
- Variante Large: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Large
