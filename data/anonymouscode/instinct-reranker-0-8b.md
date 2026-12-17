# anonymouscode/instinct-reranker-0.8b

## Resumen

Instinct-Reranker-0.8B es un modelo de reranking pointwise obtenido mediante fine-tuning con LoRA (fusionado en los pesos) sobre Qwen/Qwen3.5-0.8B, un modelo base de 873 millones de parametros. Lo publica el usuario de Hugging Face anonymouscode como copia anonima para revision, con fines de evaluacion por la comunidad. El modelo resuelve una tarea concreta: dado un query, un documento candidato y una instruccion de tarea, devuelve la probabilidad P(yes) de que el documento cumpla los requisitos, lo que permite ordenar candidatos por relevancia o filtrarlos con un umbral (por ejemplo, 0.5).

Su relevancia practica radica en que ofrece un reranker ligero (0.8B) que cabe en una GPU de consumo, con licencia Apache-2.0 y compatible con el ecosistema transformers, lo que facilita integrarlo como segunda etapa en pipelines de recuperacion (RAG, busqueda web, filtrado de documentos). La arquitectura subyacente es la de Qwen3.5-0.8B (familia qwen3_5, multimodal en su version base), aunque este checkpoint se usa exclusivamente en modo texto para ranking. El contexto de entrenamiento y evaluacion es de 2.048 tokens por documento, y el modelo no usa modo thinking en la inferencia (se desactiva explicitamente en la plantilla de chat).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-0.8B, familia qwen3_5) |
| Parametros totales | 873.438.784 (0,87B) |
| Parametros activos | no disponible (no es MoE, segun los metadatos) |
| Longitud de contexto | 2.048 tokens por documento (longitud usada en entrenamiento y evaluacion); el contexto maximo del modelo base no se especifica |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bfloat16 es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible (la model card no declara idiomas; el modelo base Qwen3.5 es multilingue, pero no se confirma para este finetune) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se ajusta mediante LoRA, cuyos adaptadores se fusionan en los pesos finales, dando lugar a un checkpoint unico de 873 millones de parametros en safetensors. La tarea de entrenamiento es reranking pointwise: el modelo recibe un prompt con tres campos (`<Instruct>`, `<Query>`, `<Document>`) precedido de un mensaje de sistema que instruye a responder solo "yes" o "no", y se extrae la probabilidad normalizada entre los tokens "yes" y "no" en la ultima posicion del logits. El score final es `sigmoid(logsumexp(logP(yes)) - logsumexp(logP(no)))`, es decir, P(yes | yes o no).

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO. Si se indica que la longitud de documento usada en entrenamiento y evaluacion es de 2.048 tokens (los documentos mas largos se truncan) y que la inferencia se realiza con `enable_thinking=False` en la plantilla de chat, lo que evita el modo de razonamiento extendido del modelo base. El modelo base es multimodal (image-text-to-text), pero este finetune es solo texto.

## Capacidades

- Reranking pointwise de documentos: devuelve P(yes) para cada par (query, documento) bajo una instruccion de tarea, permitiendo ordenar o filtrar candidatos.
- Instrucciones de tarea personalizables: el campo `<Instruct>` permite definir el criterio de relevancia (por ejemplo, "Given a claim, find documents that refute the claim"), no solo busqueda web.
- Clasificacion binaria yes/no calibrada: la salida se obtiene de la distribucion de probabilidad sobre los tokens "yes"/"No"/"no"/"Yes", con umbral sugerido de 0.5 para seleccion.
- Procesamiento por lotes: el ejemplo oficial usa tokenizacion con padding a la izquierda y evaluacion batch de multiples documentos en una sola pasada.
- Sin modo thinking: la plantilla de chat se aplica con `enable_thinking=False`.
- Capacidades multilingues: no confirmadas para este checkpoint (el modelo base Qwen3.5 es multilingue, pero la model card no lo declara para el reranker).
- Tool calling, agentes, vision, audio: no disponibles en este finetune (solo texto y ranking).

## Casos de uso

- Reranking en pipelines RAG: tras una primera etapa de recuperacion (BM25 o embeddings), el modelo reordena los 20-100 fragmentos recuperados usando el query del usuario como `<Query>` y cada fragmento como `<Document>`, y se conservan los que superan P(yes) >= 0.5. Su tamano de 0.8B permite ejecutarlo en la misma GPU que el generador o en una GPU de consumo.
- Busqueda web y motores de recuperacion: el ejemplo oficial de la model card usa la instruccion "Given a web search query, retrieve relevant passages that answer the query", adecuada para reordenar resultados de un indice invertido antes de mostrarlos o pasarlos a un LLM.
- Verificacion de afirmaciones (fact-checking): con la instruccion "Given a claim, find documents that refute the claim", el modelo puntua documentos que refutan o apoyan una afirmacion, util en pipelines de deteccion de desinformacion.
- Filtrado de contexto para agentes: dado un conjunto de documentos candidatos recuperados por un agente, el reranker descarta los que no superan el umbral 0.5 antes de construir el prompt final, reduciendo tokens de contexto y ruido.
- Deduplicacion y seleccion de pasajes en corpus tecnicos: para una consulta concreta (por ejemplo, una pregunta sobre documentacion de API), el modelo prioriza los pasajes que responden directamente, lo que ayuda a construir respuestas citadas.
- Evaluacion offline de sistemas de recuperacion: al devolver una probabilidad continua, sirve para calcular metricas de ranking (NDCG, MRR) sobre conjuntos de evaluacion sin necesidad de un LLM juez de mayor coste.
- Clasificacion de relevancia en moderacion o triaje de tickets: cambiando la instruccion, se puede puntuar si un documento o mensaje cumple un criterio definido y derivar una decision binaria con el umbral 0.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,8-2,2 GB para los pesos (873M parametros x 2 bytes) mas overhead de activaciones y KV cache; en la practica, entre 2,5 y 4 GB con lotes pequenos y documentos de hasta 2.048 tokens.
- En cuantizacion de 8 bits: alrededor de 1,2-1,5 GB de pesos; en 4 bits, alrededor de 0,7-1 GB (requiere conversion externa, ya que la model card solo publica safetensors en bfloat16).
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM para bfloat16 (RTX 3060 12GB, RTX 4060 Ti, RTX 4090); para despliegue en servidor, A100, H100 o L40S con vLLM o TGI para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas en bfloat16, y en tarjetas de 2-4 GB si se cuantiza a 4/8 bits.
- Opciones de despliegue: transformers (ejemplo oficial con `AutoModelForCausalLM` y `AutoTokenizer`), vLLM y TGI para servir en produccion (el repo incluye el tag `endpoints_compatible`), llama.cpp/Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo de 0.8B, se espera una latencia por documento en el orden de decenas de milisegundos en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Instinct-Reranker-0.8B | 0,87B | 2.048 tokens por documento | Reranking pointwise (yes/no) | Apache-2.0 | Hugging Face (copia anonima, 43 descargas) |
| Qwen/Qwen3.5-0.8B (base) | 0,87B | no disponible | Generacion multimodal (image-text-to-text) | Apache-2.0 | Hugging Face |
| BGE-reranker-v2-m3 | no disponible en la informacion | no disponible | Reranking cross-encoder | no disponible en la informacion | Hugging Face |
| Jina Reranker v2 | no disponible en la informacion | no disponible | Reranking multilingue | no disponible en la informacion | Hugging Face |

Nota: los datos de los modelos alternativos no provienen de la informacion proporcionada en esta ficha; se listan como referencia de categoria y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Es una copia anonima publicada "for review": no hay autoria identificada ni garantia de mantenimiento, y el numero de descargas (43) y likes (0) indica que no ha sido validado por la comunidad.
- Solo texto: aunque el modelo base es multimodal, este finetune no procesa imagenes.
- Truncamiento: los documentos de mas de 2.048 tokens se recortan, lo que puede perder informacion relevante en pasajes largos.
- Sesgos: no se documentan sesgos conocidos; al derivar de Qwen3.5-0.8B hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: bajo en el sentido de que la salida se restringe a una probabilidad yes/no, pero la calibracion de P(yes) no esta evaluada en la informacion disponible; el umbral 0.5 es una recomendacion del autor, no un valor validado.
- Idiomas: no se declara soporte multilingue para el reranker; el comportamiento fuera del ingles no esta verificado.
- Licencia: Apache-2.0 permite uso comercial, pero al ser una copia anonima conviene verificar la procedencia y los terminos del modelo base antes de desplegarlo en produccion.
- No se han publicado benchmarks ni evaluaciones de rendimiento, por lo que no hay evidencia cuantitativa de su calidad frente a rerankers establecidos.

## Enlaces

- Hugging Face: https://huggingface.co/anonymouscode/instinct-reranker-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
