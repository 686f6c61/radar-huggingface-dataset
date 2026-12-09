# KaLM-Embedding/KaLM-Reranker-V1-Large

## Resumen

KaLM-Reranker-V1-Large es un modelo de reranking de documentos desarrollado por el equipo KaLM-Embedding (vinculado a HITsz-TMG, Universidad Tecnológica de Harbin, Shenzhen). Forma parte de la familia KaLM-Reranker-V1, que introduce un enfoque denominado FBNL (Fast But Not Late interaction): un reranker que desacopla el cálculo de la consulta y del pasaje para reducir la latencia en línea, pero que conserva un modelado expresivo de la relevancia mediante cross-attention, a diferencia de los esquemas de late interaction tipo ColBERT.

El modelo se construye sobre `google/t5gemma-2-4b-4b`, una arquitectura encoder-decoder derivada de Gemma 2. El encoder precalcula los pasajes con pooling de embeddings Matryoshka (MEP), mientras que el decoder procesa la instrucción de sistema, la instrucción de usuario y la intención de la consulta; la cross-attention entre ambos captura la relevancia. Esta variante Large activa unos 4B parámetros (7.508.928.880 parámetros totales en safetensors) y soporta hasta 128K tokens de secuencia.

Es relevante ahora porque los pipelines de recuperación aumentada (RAG) necesitan rerankers precisos pero con coste de inferencia contenido. KaLM-Reranker-V1-Large compite con rerankers industriales como la serie Qwen3-Reranker en BEIR y MIRACL, y su diseño permite precomputar representaciones de pasajes, lo que reduce el coste por consulta. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (t5gemma2, base google/t5gemma-2-4b-4b) con cross-attention y pooling Matryoshka |
| Parametros totales | 7.508.928.880 |
| Parametros activos | 4B (según model card); 3209M no-embedding + 675M embedding |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas | 34 |
| Dimension de token de documento | 2560 |
| Soporte MEP | 1x-32x |
| Instruction aware | Sí |
| Libreria | sentence-transformers (CrossEncoder) |

## Arquitectura y entrenamiento

KaLM-Reranker-V1-Large emplea una arquitectura encoder-decoder basada en t5gemma-2-4b-4b. El encoder codifica los pasajes de forma independiente y los comprime mediante pooling de embeddings Matryoshka, lo que permite precomputar y almacenar representaciones de documentos. El decoder procesa la instrucción de sistema, la instrucción de usuario y la consulta; posteriormente, la cross-attention modela la relevancia entre el contexto de la consulta y las representaciones de los pasajes. Este diseño se denomina FBNL: rápido porque el cálculo de pasajes está desacoplado, pero no late interaction porque mantiene un modelado rico de la relevancia.

El modelo se entrena con datos de reranking propios (`KaLM-Embedding/KaLM-reranker-training-data`), datos de fine-tuning de embeddings (`KaLM-Embedding/KaLM-embedding-finetuning-data`) y el dataset BGE-M3 (`Shitao/bge-m3-data`). La model card no detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset, ni si se emplearon técnicas de RLHF o DPO. El modelo es instruction aware: acepta instrucciones de tarea que se interpretan como instrucciones de KaLM en el CrossEncoder. La plantilla de prompt usa formato de turnos (`<start_of_turn>user`, `<start_of_turn>model`) y una etiqueta `<Document>` para el pasaje.

## Capacidades

- Reranking de documentos: puntúa pares consulta-pasaje y devuelve P(yes) por defecto, o el margen yes_logit - no_logit con `activation_fn=torch.nn.Identity()`.
- Instruction aware: acepta instrucciones de tarea personalizadas (por ejemplo, "Given a web search query, retrieve passages that answer the query").
- Multilingüe: evaluado en MIRACL, con buen rendimiento pese a no entrenarse extensamente con datos multilingües.
- Precodificación de pasajes: el encoder permite precomputar representaciones de documentos con pooling Matryoshka (1x-32x), reduciendo el coste en línea.
- Contexto largo: soporta secuencias de hasta 128K tokens.
- Integración con Sentence Transformers como `CrossEncoder`, con `predict` y `rank`.
- No es un modelo generativo de texto libre: su salida es una puntuación de relevancia (clasificación sí/no).
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un modelo de embeddings, KaLM-Reranker-V1-Large reordena los candidatos con cross-attention para mejorar la precisión del contexto entregado al LLM generador.
- Búsqueda web y motores de búsqueda internos: con la instrucción "Given a web search query, retrieve passages that answer the query" se reordena los resultados de una primera fase de recuperación léxica o densa.
- Atención al cliente con base de conocimiento: reranking de artículos y FAQs multilingües antes de pasarlos al modelo de respuesta, aprovechando el soporte multilingüe en MIRACL.
- Precodificación de corpus estáticos: al desacoplar el cálculo de pasajes, se pueden precomputar representaciones de un corpus documental y reutilizarlas en cada consulta, reduciendo la latencia en línea.
- Evaluación de relevancia en datasets de recuperación: uso del margen yes_logit - no_logit como señal continua para análisis y umbralización.
- Filtrado de candidatos en sistemas de recomendación de contenido textual: reranking de documentos candidatos según la intención del usuario expresada en la consulta.
- Búsqueda multilingüe en entornos empresariales: reranking de documentos en varios idiomas con una única instrucción de tarea.

## Benchmarks y rendimiento

La model card reporta evaluaciones en BEIR, MIRACL y LMEB, indicando que la serie KaLM-Reranker-V1 alcanza un rendimiento competitivo frente a rerankers industriales como la serie Qwen3-Reranker, y que en LMEB incluso el modelo Nano (0.27B) es competitivo con modelos de embeddings de 7-12B. Sin embargo, no se proporcionan cifras numéricas concretas en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 7.508.928.880 parámetros totales, en bfloat16 se requerirían aproximadamente 15 GB solo para pesos, más memoria para activaciones y cache.
- GPU recomendadas: no especificadas en la model card; por tamaño, GPUs de 24 GB o superiores (RTX 4090, A100, H100) son las candidatas razonables.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en bfloat16, aunque no está confirmado; con cuantización no documentada no se puede asegurar.
- Opciones de despliegue: Sentence Transformers `CrossEncoder` (requiere `sentence-transformers>=5.6,<6`, `transformers>=5.3,<6` y backend PyTorch, con `trust_remote_code=True`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el diseño FBNL busca reducir el overhead en línea mediante precodificación de pasajes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KaLM-Reranker-V1-Large | 7.508.928.880 totales / 4B activos | 128K | Encoder-decoder FBNL con cross-attention | Apache 2.0 | Hugging Face |
| KaLM-Reranker-V1-Small | 1B activos | 128K | Encoder-decoder FBNL | Apache 2.0 | Hugging Face |
| KaLM-Reranker-V1-Nano | 0.27B activos | 128K | Encoder-decoder FBNL | Apache 2.0 | Hugging Face |
| Qwen3-Reranker (serie) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La model card menciona comparaciones con la serie Qwen3-Reranker en BEIR y con modelos de embeddings de 7-12B en LMEB, pero no se aportan cifras ni especificaciones detalladas de los competidores en la información disponible.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce puntuaciones de relevancia; no genera texto, código ni respuestas.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos o negativos en la puntuación de relevancia.
- Sesgos: no documentados en la información disponible; al entrenarse con datasets de recuperación, puede heredar sesgos de esos corpus.
- Limitaciones de idioma: aunque es multilingüe, la model card indica que no se entrenó extensamente con datos multilingües, por lo que el rendimiento puede ser inferior en idiomas poco representados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el repositorio contiene código de modelado personalizado; se debe cargar solo revisiones de confianza y usar `trust_remote_code=True`, lo que implica ejecutar código del autor.
- Requiere versiones específicas de librerías (`sentence-transformers>=5.6,<6`, `transformers>=5.3,<6`) y backend PyTorch; no se documentan otros backends.
- Existe una versión más reciente (`KaLM-Reranker-V1-Large-R2`) indicada en la model card; conviene evaluar si se debe usar esa revisión.
- No se documentan requisitos de hardware, latencia ni throughput, lo que dificulta la planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Large
- Colección KaLM-Reranker: https://huggingface.co/collections/KaLM-Embedding/lychee-kalm-reranker
- Paper KaLM-Reranker-V1: https://arxiv.org/abs/2606.22807
- Paper KaLM-Embedding: https://arxiv.org/abs/2506.20923
- Paper adicional (arxiv:2501.01028): https://arxiv.org/abs/2501.01028
- Repositorio GitHub Lychee-Reranker: https://github.com/HITsz-TMG/Lychee-Reranker
- Modelo base: https://huggingface.co/google/t5gemma-2-4b-4b
- Dataset de entrenamiento de reranker: https://huggingface.co/datasets/KaLM-Embedding/KaLM-reranker-training-data
- Dataset de fine-tuning de embeddings: https://huggingface.co/datasets/KaLM-Embedding/KaLM-embedding-finetuning-data
- Dataset BGE-M3: https://huggingface.co/datasets/Shitao/bge-m3-data
- Variante Small: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Small
- Variante Nano: https://huggingface.co/KaLM-Embedding/KaLM-Reranker-V1-Nano
