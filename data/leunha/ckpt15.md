# Leunha/ckpt15

## Resumen

Leunha/ckpt15 es un fine-tuning de Qwen/Qwen3.5-9B publicado por el usuario Leunha en Hugging Face. Segun la model card, se trata de una exportacion en BF16 de un checkpoint de Qwen3.5-9B tras supervised fine-tuning y 15 pasos de reinforcement learning conjunto sobre un modulo Planificador (Planner) y un modulo Lector (Reader). El modelo acepta entradas multimodales de texto e imagen, con pipeline image-text-to-text.

El checkpoint se ha entrenado con herramientas de busqueda y un servicio de evaluacion externo que no forman parte de los pesos publicados, por lo que el repositorio contiene unicamente el modelo, el tokenizer, la plantilla de chat y el processor para inferencia. Con 9.409.813.744 parametros y un repo de 18,8 GB en BF16, es un modelo de ~9,4B denso (no MoE) bajo licencia Apache 2.0, lo que permite uso comercial amplio si se respeta la atribucion y los terminos de la licencia.

Su relevancia es limitada por ahora: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, no publica idiomas soportados ni resultados de benchmarks, y requiere una version de Transformers compatible con la arquitectura qwen3_5. Resulta relevante como ejemplo de investigacion abierta sobre RL conjunto de planificador y lector en tareas multimodal con recuperacion, pero no hay evidencia publicada de rendimiento que justifique su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-9B, un transformer denso de ~9,4B parametros. La model card no detalla la estructura de capas, atencion, dimensiones del hidden state ni la longitud de contexto nativa de la arquitectura base. La exportacion se realiza en BF16, lo que implica pesos sin cuantizar y una huella de disco coherente con un modelo de este tamano (18,8 GB en el repo, incluyendo tokenizer y processor).

El entrenamiento descrito consta de dos fases: primero supervised fine-tuning y despues 15 pasos de reinforcement learning conjunto sobre dos modulos denominados Planner y Reader. Durante ese RL se emplearon herramientas de busqueda y un servicio de evaluacion externo que no se distribuyen con los pesos. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico DPO, RLHF clasico o una variante concreta de RL; tampoco se documenta el reward model ni los hiperparametros del RL mas alla de los 15 pasos. La model card menciona "qwen3_5" y "reinforcement-learning" como tags, y el pipeline declarado es image-text-to-text, por lo que el modelo admite texto e imagen como entrada.

## Capacidades

- Generacion de texto conversacional (tag conversational) con plantilla de chat incluida en el repositorio.
- Entrada multimodal texto-imagen: pipeline image-text-to-text y processor incluido para el preprocesamiento de imagenes.
- Entrenamiento orientado a tareas con modulos Planner y Reader, es decir, descomposicion de una consulta en un plan y lectura de evidencias o contexto recuperado.
- Uso potencial de tool calling en la medida en que la arquitectura base Qwen3.5 y el entrenamiento con herramientas de busqueda lo permitan; no esta documentado de forma explicita en la model card.
- Modo de razonamiento y etiquetas think: no se documenta en la informacion disponible para este checkpoint.
- Capacidades multilingues: no documentadas; el campo de idiomas del Hub aparece como no disponible.

## Casos de uso

- Investigacion en RL de agentes: el checkpoint permite reproducir o continuar experimentos de RL conjunto Planner/Reader partiendo de un modelo ya ajustado, util para grupos que estudian busqueda y lectura con evidencia multimodal.
- Preguntas y respuestas sobre imagenes y texto combinados: al soportar entradas image-text-to-text, puede usarse en prototipos de QA visual donde se pregunta sobre un documento escaneado o una captura y se requiere razonamiento en varios pasos.
- Extraccion estructurada de informacion de capturas y documentos: el modelo toma una imagen y texto de contexto y devuelve texto estructurado; adecuado para pipelines internos de revision de recibos, formularios o facturas en fases de evaluacion.
- Asistente con recuperacion en dos etapas: los modulos Planner y Reader permiten dividir una consulta compleja en subpreguntas y luego sintetizar respuestas a partir de fragmentos recuperados, util en prototipos de RAG multimodal.
- Generacion de codigo asistido desde diagramas o capturas: al recibir imagenes, se pueden plantear tareas tipo "implementa este diagrama" para evaluar la calidad del fine-tuning en tareas de programacion visual (no documentado como capa especifica de entrenamiento en codigo).
- Evaluacion comparativa de checkpoints de research: 15 pasos de RL sobre Qwen3.5-9B lo convierten en una referencia para medir el impacto marginal del RL corto sobre un SFT, util en laboratorios que iteran poco presupuesto de RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: ~19 GB para pesos (9,41B parametros x 2 bytes), mas overhead de activaciones y KV cache; con contexto largo puede superar los 24 GB.
- VRAM estimada en cuantizacion 8 bits: ~10-11 GB; en 4 bits: ~6-7 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas para BF16: A100 40/80 GB, H100 80 GB o L40S 48 GB. Una RTX 4090 de 24 GB puede ser insuficiente en BF16 con contexto amplio y requerir cuantizacion.
- Consumer GPU: cabe en GPUs de 16-24 GB si se cuantiza a 8 o 4 bits; en BF16 requiere GPU con 24 GB o mas y contexto moderado.
- Opciones de despliegue: carga via transformers (requiere version que soporte qwen3_5); vLLM y otros motores dependen de soporte de la arquitectura Qwen3.5; no se publican GGUF ni recetas de llama.cpp en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Leunha/ckpt15 | 9,41B | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (segun el repo derivado) | Hugging Face |
| Qwen2.5-VL-7B | ~7B | no disponible en esta ficha | no disponible en esta ficha | Apache 2.0 (segun el repo oficial) | Hugging Face |
| InternVL2-8B | ~8B | no disponible en esta ficha | no disponible en esta ficha | MIT (segun el repo oficial) | Hugging Face |

Solo el dato de parametros y licencia del base model Qwen3.5-9B es directo; el resto de filas son referencias de categoria sin datos comparables verificados en esta informacion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; hereda los de Qwen3.5-9B, que no se detallan en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; los 15 pasos de RL con herramientas de busqueda no garantizan robustez sin esas herramientas en inferencia.
- Dependencia de herramientas externas: durante el entrenamiento se usaron buscadores y un servicio de grading externo que no vienen con los pesos; sin ellos, el comportamiento Planner/Reader puede divergir.
- Idiomas: no documentados; no se puede asumir un rendimiento multilingue solido.
- Contexto: la longitud de contexto no esta indicada, lo que impide garantizar despliegues con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe cumplir tambien los terminos de Qwen3.5-9B en tanto que modelo base.
- Madurez: 0 descargas, 0 likes y publicacion del mismo dia (creado y actualizado 2026-12-29), sin documentacion de hiperparametros de RL ni evaluacion; no apto para produccion sin validacion propia.
- Dependencia de version: requiere una version de Transformers que soporte qwen3_5; versiones anteriores fallaran al cargar la arquitectura.

## Enlaces

- Hugging Face: https://huggingface.co/Leunha/ckpt15
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
