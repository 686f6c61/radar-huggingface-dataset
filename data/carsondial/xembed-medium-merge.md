# carsondial/xembed-medium-merge

## Resumen

xembed-medium-merge es un modelo de embeddings de texto en inglés de 768 dimensiones desarrollado por el usuario carsondial. Se construye mediante destilación relacional del modelo Qwen3-Embedding-8B sobre la arquitectura de ibm-granite/granite-embedding-english-r2, sin utilizar datos etiquetados, y posteriormente se fusiona linealmente con los pesos del modelo base original (50 % destilado, 50 % base). El resultado mantiene la misma arquitectura, tamaño y velocidad que granite-embedding-english-r2, con 149 millones de parámetros.

El modelo resuelve tareas de recuperación de información y similitud semántica en inglés, ofreciendo una mejora medible sobre su base (NanoBEIR 0,6511 frente a 0,6443; media MTEB 0,6586 frente a 0,6519) sin incrementar el coste computacional. Es relevante porque demuestra que la destilación relacional sin etiquetas y la fusión de pesos pueden extraer parte del rendimiento de un teacher de 8B parámetros en un student de 149M, manteniendo la licencia Apache-2.0 y la compatibilidad con el ecosistema sentence-transformers.

La arquitectura subyacente es ModernBERT (según los tags del repositorio), con un espacio de embedding de 768 dimensiones y un contexto que hereda del modelo base. El modelo está pensado para despliegues de recuperación y búsqueda semántica de bajo coste en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), según tags del repositorio |
| Parámetros totales | 149.014.272 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de granite-embedding-english-r2) |
| Tipos de cuantización | no disponible (pesos safetensors; compatible con cuantización estándar de sentence-transformers/Transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Dimensión de embedding | 768 |
| Tamaño del repositorio | 0,3 GB |
| Modelo base | ibm-granite/granite-embedding-english-r2 |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura ModernBERT de granite-embedding-english-r2, un encoder transformer con 149M de parámetros y espacio de embedding de 768 dimensiones. El entrenamiento se realizó en dos fases. Primero, destilación relacional sobre aproximadamente 10,5 millones de textos en inglés sin etiquetar (queries, documentos y frases simétricas del dataset carsondial/qwen-8b-embed), usando como teacher a Qwen3-Embedding-8B con objetivos truncados a 1024 dimensiones y las queries embedidas con la instrucción de búsqueda web del teacher (carsondial/xembed-teachers). No se añadió cabeza de proyección: el student conserva su espacio de 768 dimensiones y aprende únicamente la estructura de similitud in-batch del teacher mediante MSE sobre la matriz de similitud (peso 200) más KL entre filas softmax de similitud (temperatura 0,02, peso 1), aplicado también sobre un prefijo de 256 dimensiones. Se usó batch de 512, una época, fine-tuning completo y decaimiento coseno del learning rate.

En la segunda fase, los pesos destilados se interpolaron linealmente con el modelo base original al 50 %. Según la model card, el modelo destilado por sí solo mejora en tareas STS pero pierde en clustering; la fusión conserva la mayor parte de las ganancias y recupera clustering y recuperación. El resultado mantiene exactamente la misma arquitectura, tamaño y velocidad que el base.

## Capacidades

- Generación de embeddings de texto en inglés para similitud semántica y recuperación de información.
- Codificación asimétrica query/documento mediante los métodos `encode_query` y `encode_document`, con el prefijo `"query: "` para consultas y sin prefijo para documentos y texto simétrico (STS).
- Similitud por coseno (las salidas no están normalizadas L2, igual que el modelo base).
- Recuperación densa (dense retrieval) sobre corpus en inglés.
- Clustering de textos y clasificación por similitud (evaluado en Banking77 y 20NG).
- Soporte de sentence-transformers, lo que permite integración directa en pipelines de embeddings.
- No soporta tool calling, agentes, visión ni audio: es un modelo exclusivamente de embeddings.
- No dispone de modo thinking ni capacidades generativas.

## Casos de uso

- Búsqueda semántica en documentación técnica: el modelo permite indexar documentación en inglés y recuperar pasajes relevantes mediante similitud por coseno, con la ventaja de que el prefijo `"query: "` está optimizado para consultas de búsqueda web.
- Motor de recuperación en pipelines RAG: al ser un encoder de 149M parámetros y 0,3 GB, puede desplegarse junto a un LLM generador para recuperar contexto en inglés con latencia baja y coste reducido.
- Deduplicación y clustering de contenidos: la evaluación en 20NG clustering (0,481 nDCG) y Banking77 (0,856) indica que es adecuado para agrupar documentos o clasificar textos por similitud semántica.
- Moderación y filtrado por similitud: comparar mensajes de entrada contra un conjunto de referencia mediante embeddings para detectar contenido similar, aprovechando la velocidad del modelo base.
- Sistemas de recomendación de contenido textual: calcular similitud entre artículos, noticias o publicaciones para sugerir elementos relacionados, con la ventaja de no requerir normalización explícita si se usa similitud por coseno.
- Evaluación de calidad de respuestas: comparar respuestas generadas con respuestas de referencia en inglés mediante similitud semántica, útil en pipelines de evaluación automática.
- Búsqueda en bases de conocimiento internas: indexar FAQs y artículos de soporte en inglés para atención al cliente, con despliegue en CPU o GPU de gama baja gracias a su tamaño.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con el mismo harness para todas las filas:

| Modelo | NanoBEIR | STSB | SICK-R | SciFact | NFCorpus | ArguAna | Banking77 | 20NG clust. | MTEB mean |
|---|---|---|---|---|---|---|---|---|---|
| xembed-medium-merge | 0,6511 | 0,804 | 0,739 | 0,757 | 0,381 | 0,593 | 0,856 | 0,481 | 0,6586 |
| granite-embedding-english-r2 (base) | 0,6443 | 0,791 | 0,713 | 0,759 | 0,376 | 0,592 | 0,856 | 0,476 | 0,6519 |
| Qwen3-Embedding-8B @1024d (teacher) | 0,6994 | 0,883 | 0,849 | 0,778 | 0,409 | 0,758 | 0,835 | 0,560 | 0,7246 |

Desglose por dataset de NanoBEIR (nDCG@10):

| Dataset | nDCG@10 |
|---|---|
| NanoArguAna | 0,6917 |
| NanoClimateFEVER | 0,4087 |
| NanoDBPedia | 0,5876 |
| NanoFEVER | 0,9439 |
| NanoFiQA2018 | 0,5649 |
| NanoHotpotQA | 0,7999 |
| NanoMSMARCO | 0,6055 |
| NanoNFCorpus | 0,3886 |
| NanoNQ | 0,6754 |
| NanoQuoraRetrieval | 0,9561 |
| NanoSCIDOCS | 0,4800 |
| NanoSciFact | 0,8418 |
| NanoTouche2020 | 0,5203 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en precisión completa (fp32) para los 149M de parámetros; en fp16 alrededor de 0,3 GB; en int8 aproximadamente 0,15 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para cargas moderadas.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU, dado su reducido tamaño.
- Opciones de despliegue: sentence-transformers (librería nativa), Text Embeddings Inference (TEI, según el tag `text-embeddings-inference`), Transformers, y endpoints compatibles (tag `endpoints_compatible`). No se menciona soporte explícito de llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no se han publicado mediciones concretas en la información disponible; la model card indica que la velocidad es la misma que la del modelo base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | NanoBEIR | MTEB mean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| xembed-medium-merge | 149M | no disponible | 0,6511 | 0,6586 | Apache-2.0 | Hugging Face |
| granite-embedding-english-r2 | 149M | no disponible | 0,6443 | 0,6519 | Apache-2.0 | Hugging Face (IBM) |
| Qwen3-Embedding-8B | 8B | no disponible | 0,6994 | 0,7246 | no disponible en la información | Hugging Face (Qwen) |

El modelo ofrece una mejora modesta pero consistente sobre su base con idéntico coste computacional. Frente al teacher de 8B, queda por debajo en todas las métricas, pero con una diferencia de tamaño de más de 50 veces.

## Limitaciones y advertencias

- Solo soporta inglés; no está entrenado para otros idiomas.
- Las salidas no están normalizadas L2; es necesario usar similitud por coseno o normalizar manualmente.
- Las queries requieren el prefijo `"query: "`; omitirlo puede degradar la recuperación.
- Riesgo de alucinación no aplicable directamente (no genera texto), pero la similitud puede producir falsos positivos en dominios muy especializados.
- El entrenamiento incluye texto de MS MARCO, cuya licencia es para uso no comercial en investigación; la model card advierte de que debe comprobarse que esto encaja con el uso previsto, pese a que los pesos sean Apache-2.0.
- La mejora sobre el modelo base es pequeña (aproximadamente 0,007 en NanoBEIR y 0,0067 en la media MTEB); en SciFact el modelo base obtiene ligeramente mejor resultado (0,759 frente a 0,757).
- No se dispone de información sobre sesgos específicos ni sobre el contexto máximo soportado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/carsondial/xembed-medium-merge
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-english-r2
- Teacher: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Dataset de destilación: https://huggingface.co/datasets/carsondial/qwen-8b-embed
- Dataset de teachers: https://huggingface.co/datasets/carsondial/xembed-teachers
