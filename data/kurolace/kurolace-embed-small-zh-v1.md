# kurolace/kurolace-embed-small-zh-v1

## Resumen

Kurolace Embed Small ZH v1 es un modelo de embeddings de frases especializado en chino, desarrollado por el usuario independiente kurolace. Se trata de un fine-tuning del conocido `BAAI/bge-small-zh-v1.5` orientado a un nicho muy concreto: la memoria y el filtrado de relevancia en asistentes conversacionales y aplicaciones de IA de compania (companion AI) que se ejecutan en dispositivos moviles. El modelo se distribuye en tres formatos (PyTorch FP32, ONNX FP16 y ONNX INT8) y su variante cuantizada ocupa solo 22,9 MB, lo que lo hace viable en CPU de moviles sin acelerador dedicado.

La propuesta de valor principal es el denominado "D5 防串台" (filtrado anti-cruce de conversaciones), una tarea de discriminacion que decide si un recuerdo recuperado pertenece realmente a la conversacion activa o pertenece a otra sesion. Segun la model card, el modelo alcanza un TPR@FPR5% del 27,00% y un ROC-AUC de 0,7337 en un banco de pruebas propio de mas de 20.000 casos, frente al 8,17% del bge-small original y el 12,67% de Qwen3-Embedding-0.6B. Con 23.953.920 parametros y una latencia de 1,99 ms por frase en CPU de 4 hilos, esta pensado para recuperacion en el propio dispositivo.

Es relevante ahora porque la mayoria de los embeddings de calidad requieren GPU o modelos de cientos de millones de parametros, mientras que este ofrece un compromiso agresivo entre tamano, latencia y rendimiento en una tarea vertical (dialogo chino, memoria de asistente). Su alcance es limitado: solo chino, sin benchmarks estandar publicos y con muy poca traccion en la comunidad (34 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), derivado de BAAI/bge-small-zh-v1.5 |
| Parametros totales | 23.953.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (safetensors), ONNX FP16, ONNX INT8 |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 (modelo base BAAI/bge-small-zh-v1.5 bajo MIT) |
| Formato de pesos | safetensors (FP32), ONNX (FP16 e INT8) |
| Dimension del embedding | 512 |
| Capas | 4 |
| Tamano del repo | 0.2 GB |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo BERT con 4 capas y 512 dimensiones de embedding, heredado de la arquitectura de `bge-small-zh-v1.5`. La model card indica que el fine-tuning se realizo exclusivamente sobre datos publicos de dialogo en chino ("100% pure public data"), sin especificar el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta la estrategia de pares positivos/negativos ni el uso de hard negatives.

La innovacion declarada no esta en la arquitectura sino en el objetivo de entrenamiento y en la optimizacion para despliegue: el modelo esta afinado para discriminar entre recuerdos relevantes y recuerdos de otras sesiones (tarea D5), y se distribuye con pesos ONNX INT8 listos para ejecucion en CPU. La model card menciona variantes hermanas con distintos equilibrios: `v1.1` (mejor en PsyQA y recuperacion de parrafos largos), `kurolace-embed-base-zh-v1` (98 MB QAT-INT8, mayor precision) y `kurolace-reranker-tiny-zh-v1` (reranker de 23,2 MB). No se detalla si se empleo destilacion, QAT o pruning durante el entrenamiento; la cuantizacion INT8 parece ser post-entrenamiento.

## Capacidades

- Generacion de embeddings de frases en chino para similitud semantica y recuperacion (pipeline feature-extraction).
- Similitud coseno entre frases con normalizacion de embeddings.
- Filtrado de relevancia conversacional (tarea D5): decidir si un recuerdo pertenece a la conversacion activa.
- Recuperacion de memoria en asistentes de compania y chatbots multi-sesion.
- Recuperacion aumentada por generacion (RAG) sobre corpus en chino.
- Ejecucion en dispositivo (on-device): inferencia en CPU de movil con ONNX INT8.
- Compatible con text-embeddings-inference y endpoints de Hugging Face (segun tags del repo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No tiene capacidades de vision, audio ni modo thinking.

## Casos de uso

- Memoria de asistente de compania en movil: el modelo indexa recuerdos de conversaciones previas y, dado un turno nuevo, recupera solo los recuerdos de la sesion activa, usando la tarea D5 para evitar que el asistente mezcle contextos de otras conversaciones. Su tamano de 22,9 MB permite ejecutarlo en el propio telefono sin enviar datos a la nube.
- Filtrado anti-cruce en chatbots multi-sesion: en aplicaciones donde un usuario mantiene varias conversaciones paralelas (por ejemplo, distintos proyectos o personas), el modelo actua como puerta de relevancia antes de inyectar memoria en el prompt, reduciendo contaminacion de contexto.
- RAG ligero en chino para apps moviles: recuperacion de fragmentos de una base de conocimiento local con embeddings de 512 dimensiones y latencia de 1,99 ms por consulta en CPU de 4 hilos, adecuado para asistentes offline o con conectividad intermitente.
- Deduplicacion y agrupacion de mensajes: agrupar mensajes de chat o resenas por similitud semantica en pipelines de moderacion o analisis, aprovechando la baja latencia para procesar lotes grandes en CPU.
- Busqueda semantica en dispositivos de gama baja: integracion en apps Android mediante ONNX Runtime con el modelo INT8, sin necesidad de GPU ni de servicios externos de embeddings.
- Prefiltrado antes de un reranker: combinar este modelo con `kurolace-reranker-tiny-zh-v1` (23,2 MB) para una etapa de recuperacion y otra de reordenacion, ambas en dispositivo, en asistentes de memoria personal.
- Prototipado de sistemas de memoria para agentes conversacionales en chino: usar el modelo como componente de recuperacion en un pipeline de agente, con la ventaja de que el coste de inferencia es despreciable frente a un LLM.

## Benchmarks y rendimiento

Los datos proceden del banco de pruebas propio del autor (mas de 20.000 casos, segun la model card). No son benchmarks estandar de la comunidad (MMLU, MTEB, etc.) y no se han verificado de forma independiente.

| Modelo (ONNX INT8 en CPU, 22,9 MB) | D5 anti-cruce TPR@FPR5% / AUC | D2 SoulChat 2000 | D4 HardTrap 981 | D3 NaturalConv / LCCC | D1 PsyQA 1500 | D7 parrafos compuestos (N=1500) | Latencia p50 |
|---|---|---|---|---|---|---|---|
| BAAI/bge-small-zh-v1.5 (stock) | 8,17% / 0,6446 | 2,20% | 0,6372 | 20,82% / 18,44% | 54,60% | 56,11% | 3,38 ms |
| Qwen3-Embedding-0.6B (~1,14 GB FP16) | 12,67% / 0,6841 | 2,40% | 0,6667 | 21,79% / 17,97% | 58,20% | 56,94% | no disponible (GPU) |
| kurolace-embed-small-zh-v1 | 27,00% / 0,7337 | 3,25% | 0,6433 | 26,46% / 20,76% | 52,47% | 49,72% | 1,99 ms |
| kurolace-embed-small-zh-v1.1 | 20,17% / 0,6959 | 2,85% | 0,6033 | 27,63% / 22,91% | 63,20% | 66,39% | 1,85 ms |

Lectura: el modelo v1 destaca en D5 (mejor TPR@FPR5% de la tabla) y en D2 (empatia/compania), pero queda por debajo del stock en D1 (PsyQA) y D7 (parrafos compuestos). La variante v1.1 es superior en recuperacion de parrafos largos y PsyQA. No se han publicado resultados en benchmarks estandar como MTEB en la informacion disponible.

## Requisitos de hardware

- VRAM para FP32: aproximadamente 0,1 GB (91,4 MB de pesos), cabe en cualquier GPU.
- VRAM para ONNX FP16: aproximadamente 46 MB; para ONNX INT8: 22,9 MB.
- GPU recomendadas: cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es sobredimensionada; el modelo esta pensado para CPU.
- Cabe en CPU de movil: si, es el objetivo principal; 1,99 ms por frase en CPU de 4 hilos con ONNX INT8 segun el autor.
- Despliegue: ONNX Runtime (movil y escritorio), sentence-transformers, transformers, text-embeddings-inference. No se menciona soporte explicito de vLLM, llama.cpp u Ollama (no aplica a un encoder de embeddings, aunque llama.cpp podria ejecutarlo via conversion GGUF, no documentada).
- Throughput: no disponible mas alla de la latencia p50 por frase indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | D5 TPR@FPR5% | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kurolace-embed-small-zh-v1 | 23,9 M | no disponible | 27,00% | Apache-2.0 | Hugging Face (34 descargas) |
| BAAI/bge-small-zh-v1.5 | 24 M aprox. | 512 tokens (tipico en bge-small) | 8,17% | MIT | Hugging Face, ampliamente usado |
| Qwen3-Embedding-0.6B | ~600 M | no disponible | 12,67% | Apache-2.0 (Qwen3) | Hugging Face |
| kurolace-embed-small-zh-v1.1 | 23,9 M aprox. | no disponible | 20,17% | Apache-2.0 | Hugging Face |

El modelo compite en la franja de embeddings pequenos en chino. Frente a bge-small-zh-v1.5, mejora mucho en la tarea D5 pero empeora en PsyQA y parrafos compuestos. Frente a Qwen3-Embedding-0.6B, es 25 veces mas pequeno y mas rapido en CPU, pero no se dispone de comparacion en benchmarks estandar. La variante v1.1 del mismo autor es la alternativa natural si el caso de uso es recuperacion de parrafos largos.

## Limitaciones y advertencias

- Solo soporta chino; no se ha entrenado ni evaluado en castellano u otros idiomas.
- Los benchmarks son propios del autor, con datasets no estandar (SoulChat, HardTrap, NaturalConv, LCCC, PsyQA) y no verificados de forma independiente; no hay resultados en MTEB.
- El modelo rinde peor que el bge-small original en PsyQA (52,47% frente a 54,60%) y en parrafos compuestos (49,72% frente a 56,11%), por lo que no es una mejora universal.
- No se documenta la longitud maxima de contexto; el bge-small base suele limitarse a 512 tokens, pero no esta confirmado para este fine-tuning.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero si de recuperacion erronea: un embedding mal calibrado puede inyectar recuerdos irrelevantes en el prompt del LLM.
- Sesgos: no se documenta analisis de sesgos; los datos de dialogo publicos en chino pueden incorporar sesgos de genero, edad o dialecto.
- Licencia Apache-2.0 permite uso comercial, pero la model card indica que esta pensado "principalmente para investigacion, aprendizaje y proyectos personales de IA de compania"; conviene revisar la procedencia de los datos de entrenamiento antes de un despliegue comercial.
- Traccion minima (34 descargas, 0 likes) y un unico autor; sin garantias de mantenimiento ni soporte.
- No es un modelo generativo: no sirve para chat, razonamiento, codigo ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kurolace/kurolace-embed-small-zh-v1
- Repositorio de benchmarks y guia de despliegue en dispositivo: https://github.com/bxybfy-hash/kurolace-memory-models
- Variante v1.1: https://huggingface.co/kurolace/kurolace-embed-small-zh-v1.1
- Variante base: https://huggingface.co/kurolace/kurolace-embed-base-zh-v1
- Reranker complementario: https://huggingface.co/kurolace/kurolace-reranker-tiny-zh-v1
- Modelo base: https://huggingface.co/BAAI/bge-small-zh-v1.5
