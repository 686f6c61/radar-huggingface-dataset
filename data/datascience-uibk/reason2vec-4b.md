# DataScience-UIBK/Reason2Vec-4B

## Resumen

Reason2Vec-4B es un modelo de recuperación densa (dense retriever) de 4.022 millones de parámetros desarrollado por DataScience-UIBK, orientado a la recuperación intensiva en razonamiento: escenarios donde el documento relevante explica un principio que la consulta no nombra explícitamente. Está construido sobre el modelo base hanhainebula/qwen3-4b-ft-msmarco, es decir, un backbone de la familia Qwen3 de 4B de parámetros afinado previamente para recuperación, y emplea una arquitectura transformer con extracción de características a partir del estado oculto del último token, normalizado en L2.

Su relevancia radica en el método Reason2Vec: durante el entrenamiento el retriever actúa como su propio profesor y aprende a reproducir, con un único vector de la consulta sin procesar, el ranking que se obtiene cuando se condiciona la lectura de los documentos con un texto de razonamiento generado por un LLM. En inferencia, el modelo codifica la consulta original en un único vector, sin reescritura de consulta, sin reranker y sin llamada a un LLM. Con 44,5 nDCG@10 en BRIGHT (consultas originales) se sitúa 6,2 puntos por encima del mejor retriever publicado sin LLM en inferencia y 7,4 puntos por encima de ReasonEmbed-Qwen3-4B, que comparte backbone.

El contexto de trabajo es de hasta 8.192 tokens en consultas y documentos, los pesos se publican en safetensors bajo licencia Apache 2.0 y el modelo está etiquetado únicamente para el idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) con embedding del estado oculto del último token, normalizado en L2 con left padding |
| Parametros totales | 4.022.468.096 (4B, segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8.192 tokens en consultas y documentos (configuracion de evaluacion) |
| Tipos de cuantizacion | Pesos almacenados en float32; se recomienda cargar en bfloat16 o float16. No se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Reason2Vec-4B es un retriever denso de una sola torre sobre hanhainebula/qwen3-4b-ft-msmarco. La representacion de consultas y documentos se obtiene del estado oculto del último token (el tokenizer añade `<|endoftext|>`), con left padding durante el batching, seguido de normalizacion L2. Las consultas se formatean con una instruccion de tarea concreta (`Instruct: {task}\nQuery: {query}`) y los documentos se codifican tal cual, sin plantilla de instruccion.

El entrenamiento sigue el paradigma Reason2Vec, descrito como self-distillation: cada consulta de entrenamiento va acompañada de un texto de razonamiento producido por un LLM; durante el entrenamiento el retriever lee ese texto token a token para ordenar los documentos candidatos, y el vector unico de la consulta sin procesar aprende a reproducir ese ranking. Los datos empleados son DataScience-UIBK/Reason2Vec-train, DataScience-UIBK/Reason2Vec-graded-positives y hanhainebula/reason-embed-data. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO. Un modelo profesor de 8B (Reason2Vec-8B-teacher) y una variante agente (Reason2Vec-Agent-4B) forman parte del mismo proyecto.

## Capacidades

- Recuperacion densa de pasajes para consultas que requieren razonamiento implicito: el documento relevante explica un principio que la consulta no menciona.
- Codificacion de consultas y documentos en un unico vector de la dimension del modelo, con similitud coseno.
- Recuperacion condicionada por instruccion de tarea (task instruction) en la consulta, sin necesidad de reescritura previa.
- Ventana de hasta 8.192 tokens, que permite indexar documentos tecnicos extensos y formulaciones de consulta largas.
- Rendimiento destacado en dominios de codigo, ciencias y matematicas: LeetCode (52,0), Biologia (69,9), Stack Overflow (42,1), Earth Science (62,9).
- Evaluado satisfactoriamente en los conjuntos de razonamiento TEMPO (34,7 nDCG@10, mejor promedio), BRIGHT-Pro (72,8 α-nDCG@25, mejor en los siete dominios) y R2MED (43,24).
- Inferencia sin LLM, sin reranker y sin reescritura de consulta; necesita una sola pasada por texto.
- Compatibilidad con FlagEmbedding (FlagLLMModel) y text-embeddings-inference, endpoints compatibles.
- No se mencionan capacidades de generacion de texto, tool calling, agentes autonomos ni vision en la informacion disponible.

## Casos de uso

- Motor de recuperacion para RAG sobre documentacion tecnica: el modelo convierte preguntas formuladas de forma imprecisa en vectores que recuperan pasajes que explican el concepto subyacente, sin coste adicional de un LLM en la fase de recuperacion.
- Asistentes de estudio y tutorizacion: para preguntas de estudiantes del tipo "por que ocurre X", la recuperacion devuelve explicaciones de principios aunque la consulta no use la terminologia exacta, gracias al entrenamiento con razonamiento y la ventana de 8.192 tokens.
- Busqueda en base de codigo y documentacion de APIs: los resultados en Stack Overflow (42,1) y LeetCode (52,0) lo hacen adecuado para indexar foros tecnicos y articulos de programacion.
- Recuperacion en ciencias biologicas y de la Tierra: la puntuacion de 69,9 en Biologia y 62,9 en Earth Science lo sitúa como primera etapa de recuperacion en pipelines academicos sobre corpus cientificos.
- Recuperacion medica en contexto de razonamiento (R2MED): con 43,24 nDCG@10, puede usarse como retriever de primera etapa en asistentes de revision bibliografica, siempre que se valide clinicamente.
- Despliegue en entornos de baja latencia sin presupuesto de LLM: al necesitar una sola pasada por consulta y documento, es viable en servidores con una GPU consumer o con text-embeddings-inference en CPU/GPU.
- Indexacion masiva de corpus en lote: al producir vectores independientes por documento y admitir longitudes de 8.192 tokens, sirve para generar embeddings offline de corpus documentales y servir despues busquedas coseno.

## Benchmarks y rendimiento

BRIGHT (nDCG@10, consultas originales), segun la model card:

| Modelo | Bio. | Earth. | Econ. | Psy. | Rob. | Stack. | Sus. | Leet. | Pony | AoPS | TheoQ. | TheoT. | Avg. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BM25 | 18,9 | 27,2 | 14,9 | 12,5 | 13,6 | 18,4 | 15,0 | 24,4 | 7,9 | 6,2 | 10,4 | 4,9 | 14,5 |
| ReasonIR-8B | 26,2 | 31,4 | 23,3 | 30,0 | 18,0 | 23,9 | 20,5 | 35,0 | 10,5 | 14,7 | 31,9 | 27,2 | 24,4 |
| ReasonEmbed-Qwen3-4B | 55,4 | 54,5 | 34,9 | 46,9 | 34,0 | 36,1 | 37,4 | 34,5 | 13,6 | 11,3 | 41,4 | 45,1 | 37,1 |
| ReasonEmbed-Qwen3-8B | 55,5 | 56,6 | 36,2 | 47,4 | 35,3 | 36,6 | 39,1 | 33,6 | 16,4 | 12,5 | 41,4 | 47,2 | 38,1 |
| llama-nv-embed-reasoning-3b | 63,4 | 60,2 | 39,5 | 45,5 | 32,6 | 34,0 | 43,3 | 37,5 | 15,0 | 10,5 | 39,5 | 38,5 | 38,3 |
| Reason2Vec-4B | 69,9 | 62,9 | 37,8 | 50,6 | 38,7 | 42,1 | 39,4 | 52,0 | 36,4 | 15,3 | 40,1 | 48,4 | 44,5 |

Otros resultados reportados en la model card:

| Conjunto | Metrica | Resultado |
|---|---|---|
| TEMPO | nDCG@10 promedio | 34,7 (mejor media) |
| BRIGHT-Pro | α-nDCG@25 | 72,8 (mejor en los siete dominios) |
| R2MED | nDCG@10 | 43,24 (frente a 43,18 de ReasonEmbed-Qwen3-8B) |
| BRIGHT, promedio sin redondear | nDCG@10 | 44,466 |

Configuracion de medida: evaluacion BRIGHT de FlagEmbedding, instrucciones cortas de tarea, entradas de hasta 8.192 tokens, revision 3066d29 de xlangai/BRIGHT (ultima anterior a los cambios de etiquetas de noviembre de 2026). Las filas de la comparativa son resultados publicados por sus autores.

## Requisitos de hardware

- Los metadatos del Hub indican un repositorio de 16,1 GB con pesos almacenados en float32; cargar en bfloat16 o float16 reduce el peso a aproximadamente 8 GB.
- VRAM estimada: en float32, no cabe comodamente en GPU consumer de 24 GB con batching amplio; en bf16/fp16, unos 8 GB de pesos mas memoria de activaciones y KV, manejable en GPU de 16-24 GB. Para lotes grandes o secuencias de 8.192 tokens se recomienda GPU de 40-80 GB (A100, H100).
- GPU recomendadas: A100 o H100 para produccion con alto throughput; RTX 4090 (24 GB) o RTX A6000 para desarrollo y volumen moderado; en GPUs consumer de 16 GB puede cargar en bf16 con lotes pequenos.
- Cabe en consumer GPU: si, en modelos con al menos 16 GB de VRAM trabajando en bf16 o fp16 con batch limitado.
- Despliegue: transformers (AutoModel + AutoTokenizer), FlagEmbedding (FlagLLMModel), text-embeddings-inference y endpoints compatibles. La model card no menciona soporte de GGUF, llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no se han publicado cifras de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | BRIGHT avg (nDCG@10) | LLM en test-time | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Reason2Vec-4B | 4B | Qwen3-4B afinado (msmarco) | 44,5 | No | Apache 2.0 | Hugging Face (DataScience-UIBK) |
| ReasonEmbed-Qwen3-4B | 4B | Qwen3-4B | 37,1 | No (en esta comparativa) | No disponible en la informacion | Hugging Face |
| ReasonEmbed-Qwen3-8B | 8B | Qwen3-8B | 38,1 | No (en esta comparativa) | No disponible en la informacion | Hugging Face |
| llama-nv-embed-reasoning-3b | 3B | No disponible | 38,3 | No (en esta comparativa) | No disponible en la informacion | No disponible en la informacion |
| ReasonIR-8B | 8B | No disponible | 24,4 | No (en esta comparativa) | No disponible en la informacion | No disponible en la informacion |

## Limitaciones y advertencias

- Soporte exclusivo de ingles: el modelo esta etiquetado solo para `en`; el rendimiento en castellano u otros idiomas no esta validado.
- Evaluado exclusivamente en tareas de recuperacion; no genera texto, no admite tool calling ni razonamiento multi-turno.
- Riesgo de alucinacion: aunque no genera texto, los rankings pueden devolver documentos plausibles pero irrelevantes cuando la consulta enuncia un principio implicito fuera de la distribucion de los datos de entrenamiento.
- La instruccion de tarea forma parte del rendimiento esperado: omitirla o usar instrucciones distintas a las de evaluacion puede degradar la calidad de la recuperacion.
- Los pesos se almacenan en float32; cargar en float32 en GPU limitada provoca fallos de memoria y aumenta el coste de inferencia.
- La evaluacion BRIGHT se hizo sobre la revision 3066d29 de xlangai/BRIGHT, anterior a los cambios de etiquetas de noviembre de 2026; los resultados pueden variar en revisiones posteriores del conjunto.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de la licencia; no impone restricciones adicionales conocidas sobre el uso, pero el uso en dominios sensibles (medico, legal) requiere validacion propia.
- Repositorio recien publicado (creado el 2026-12-29, 0 descargas y 0 likes en el momento de la consulta): carece de validacion comunitaria extensa y la compatibilidad con servidores de produccion distintos a los documentados no esta verificada.
- Longitud maxima practica de 8.192 tokens: documentos mas largos deben trocearse para la indexacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DataScience-UIBK/Reason2Vec-4B
- Codigo del metodo: https://github.com/DataScienceUIBK/Reason2Vec
- Modelo profesor 8B: https://huggingface.co/DataScience-UIBK/Reason2Vec-8B-teacher
- Variante agente 4B: https://huggingface.co/DataScience-UIBK/Reason2Vec-Agent-4B
- Datos de entrenamiento: https://huggingface.co/datasets/DataScience-UIBK/Reason2Vec-train
- Positivos graduados: https://huggingface.co/datasets/DataScience-UIBK/Reason2Vec-graded-positives
- Dataset de razonamiento de terceros referenciado en la model card: hanhainebula/reason-embed-data
- Modelo base: https://huggingface.co/hanhainebula/qwen3-4b-ft-msmarco
- FlagEmbedding (libreria de evaluacion e inferencia): https://github.com/FlagOpen/FlagEmbedding
- Conjunto BRIGHT: https://huggingface.co/datasets/xlangai/BRIGHT (revision 3066d29)
