# anonymouscode/instinct-reranker-4b

## Resumen

Instinct-Reranker-4B es un reranker puntual (pointwise) obtenido por fine-tuning mediante LoRA (fusionado en los pesos) sobre el modelo base Qwen3.5-4B. Lo desarrolla el autor anónimo "anonymouscode" como copia anónima para revisión a doble ciego de un artículo enviado a SIGIR 2027 titulado "Instinct-Reranker: From Ranking to Decisions in Retrieval". El modelo no genera texto libre: para cada par consulta-documento devuelve la probabilidad P(yes) de que el documento satisfaga la consulta bajo una instrucción de tarea, lo que permite ordenar candidatos por esa probabilidad o filtrarlos con un umbral (por ejemplo, 0,5).

La relevancia práctica del modelo está en que unifica ranking y decisión en una sola puntuación calibrada: no solo ordena, sino que permite aplicar un corte directo para seleccionar documentos relevantes. Al derivar de un modelo de 4B parámetros con licencia Apache-2.0, es desplegable en infraestructura moderada y utilizable comercialmente, algo poco habitual en rerankers de este tamaño.

El checkpoint tiene 4.659.865.088 parámetros según los metadatos del Hub, un repositorio de 9,3 GB y está etiquetado con el pipeline `text-ranking`. Aunque el modelo base es multimodal (etiqueta `image-text-to-text`), esta versión es solo texto y trunca los documentos a 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.5-4B), fine-tuning LoRA fusionado |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como ventana del modelo; los documentos se truncan a 2.048 tokens en entrenamiento y evaluación |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only, y se especializa mediante LoRA fusionado en los pesos para una tarea de reranking puntual. La formulación es de clasificación binaria condicionada: se construye un prompt con un mensaje de sistema que instruye a juzgar si el documento cumple los requisitos de la consulta y un mensaje de usuario con los campos `<Instruct>`, `<Query>` y `<Document>`. El modelo aplica la plantilla de chat con `enable_thinking=False` y se lee la distribución de logits en el último token, restringida a los tokens "yes"/"no". La puntuación final es `sigmoid(logsumexp(yes) - logsumexp(no))`, es decir, P(yes | yes o no).

El entrenamiento y la evaluación usan una longitud máxima de documento de 2.048 tokens, y los documentos más largos se truncan. La instrucción de tarea es un parámetro en tiempo de inferencia, lo que permite redefinir el criterio de relevancia sin reentrenar (por ejemplo, "Given a claim, find documents that refute the claim"). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Puntuación de relevancia consulta-documento: devuelve P(yes) por cada candidato, calibrada para umbrales directos.
- Ranking por ordenación de puntuaciones y selección por umbral (por ejemplo, P(yes) ≥ 0,5).
- Condicionamiento por instrucción de tarea: el criterio de relevancia se define en el prompt, lo que permite adaptar la tarea sin reentrenar.
- Procesamiento por lotes con padding a la izquierda y lectura del último token.
- Solo texto: no procesa imágenes aunque el modelo base sea multimodal.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un clasificador puntual, no un generador.
- Capacidades multilingües: no disponible (no se declaran idiomas).

## Casos de uso

- Búsqueda web en dos etapas: recuperar candidatos con un retriever léxico o denso y reordenarlos con Instinct-Reranker-4B usando la instrucción "Given a web search query, retrieve relevant passages that answer the query"; el umbral de 0,5 permite además descartar pasajes irrelevantes antes de pasarlos al generador.
- Filtrado en pipelines RAG: puntuar los fragmentos recuperados y conservar solo los que superan 0,5, reduciendo el contexto enviado al LLM y el coste de inferencia.
- Verificación de afirmaciones (fact-checking): con la instrucción "Given a claim, find documents that refute the claim", seleccionar evidencias que refuten o apoyen una afirmación.
- Atención al cliente sobre base documental: ordenar artículos de ayuda frente a la consulta del usuario y decidir si existe respuesta suficiente (P(yes) bajo indica que conviene escalar a un humano).
- Deduplicación y priorización de resultados en motores de búsqueda internos: reordenar resultados de Elasticsearch u OpenSearch con un criterio semántico condicionado por instrucción.
- Evaluación de conjuntos de datos de recuperación: usar las puntuaciones como juez automático de relevancia para anotar pares consulta-documento en experimentos de IR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que 2.048 tokens es la longitud usada en entrenamiento y evaluación, sin cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 9,3 GB solo para pesos, más activaciones y caché KV; se recomienda al menos 16 GB de VRAM.
- GPU recomendadas: A100, H100 o L40S para producción con lotes grandes; RTX 4090 (24 GB) para desarrollo y despliegue en una sola GPU.
- GPU de consumo: cabe en RTX 4090 y, con cuantización a 8 bits o 4 bits (no documentada por el autor), podría caber en GPUs de 12-16 GB; no hay pesos GGUF publicados.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (ejemplo oficial); vLLM, TGI o llama.cpp no están documentados para este checkpoint y requerirían adaptar la lectura de logits yes/no.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Instinct-Reranker-4B | 4,66B | documentos truncados a 2.048 tokens | Reranker puntual con P(yes) | Apache-2.0 |
| BGE-reranker-v2-m3 | no disponible en esta ficha | no disponible | Cross-encoder de reranking | MIT |
| Qwen3-Reranker-4B | ~4B | no disponible | Reranker generativo yes/no | Apache-2.0 |
| Qwen3.5-4B (base) | ~4B | no disponible | LLM generativo multimodal | Apache-2.0 |

La comparación con alternativas concretas no está respaldada por datos de benchmarks en la información disponible; las filas de modelos comparables se incluyen solo como referencia de categoría y sus cifras deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Es un clasificador puntual, no un generador: no produce texto, explicaciones ni razonamiento.
- Los documentos superiores a 2.048 tokens se truncan, lo que puede perder información relevante en pasajes largos.
- Solo texto: no aprovecha las capacidades multimodales del modelo base.
- No se declaran idiomas soportados; el rendimiento multilingüe es desconocido.
- Riesgo de alucinación bajo en la tarea de clasificación, pero la calibración de P(yes) puede desviarse fuera de la distribución de entrenamiento o con instrucciones muy distintas.
- Sesgos: no documentados en la información disponible; al derivar de un LLM general, puede heredar sesgos del corpus de Qwen3.5-4B.
- Licencia Apache-2.0 permite uso comercial, pero el checkpoint es una copia anónima para revisión; conviene verificar la versión final publicada por los autores.
- El umbral de 0,5 es una recomendación de la model card, no una garantía de calibración en todos los dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anonymouscode/instinct-reranker-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Artículo de referencia: "Instinct-Reranker: From Ranking to Decisions in Retrieval", envío a SIGIR 2027 (sin enlace disponible en la información proporcionada)
