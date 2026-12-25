# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr1e-6-0.50ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr1e-6-0.50ep es un modelo de recompensa (reward model) discriminativo basado en Bradley-Terry, obtenido por ajuste fino supervisado del modelo Skywork/Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto medico del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1 (63.989 ejemplos de entrenamiento y 3.437 de validacion). Lo publica el usuario gyouk en Hugging Face como parte de una familia de checkpoints experimentales orientados a la evaluacion de calidad de respuestas en dominio sanitario.

El modelo reutiliza el backbone Llama de 8B de Skywork-Reward-V2, al que se le anade una cabeza de clasificacion de una unica salida (`num_labels=1`, `score.weight`) que produce una puntuacion escalar por par prompt-respuesta. Es relevante ahora porque demuestra la viabilidad de especializar modelos de recompensa genericos de 8B en un dominio vertical regulado (medicina) mediante destilacion por rubricas (RubricHub), una tecnica que permite generar preferencias sinteticas mas interpretables y trazables que las anotaciones humanas clasicas.

El checkpoint corresponde al 50 % de una epoca de entrenamiento (paso 500, epoca 0,5001) con `global_batch_size=64` y `lr=1e-6`, por lo que es un punto intermedio de un experimento mayor y no un modelo finalizado ni validado en produccion. Su publicacion tiene cero descargas y cero likes en el momento de redactar esta ficha, y no incluye resultados de benchmarks ni datos de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion escalar (`num_labels=1`) para Bradley-Terry |
| Parametros totales | 7.504.928.768 (7,5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (max_length de entrenamiento, truncado por la derecha); contexto nativo del backbone Llama 3.1: 128K |
| Tipos de cuantizacion | FP32 en pesos guardados; BF16 recomendado para el backbone en inferencia; no se documentan cuantizaciones GGUF/INT8/INT4 |
| Idiomas soportados | No disponible (el backbone Llama 3.1 soporta 8 idiomas oficiales, pero no se documenta para este checkpoint) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 30,0 GB, pesos en `torch.float32`) |
| Tarea (pipeline) | `text-classification` |
| Libreria | transformers |
| Modelo base | Skywork/Skywork-Reward-V2-Llama-3.1-8B |
| Dataset de ajuste | ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1 (subconjunto `medical`) |
| Tamano del dataset | 63.989 train / 3.437 validation |

## Arquitectura y entrenamiento

El modelo es un reward model discriminativo de tipo Bradley-Terry construido sobre el backbone Llama 3.1 de 8B de Skywork-Reward-V2. En lugar de generar texto, procesa pares prompt-respuesta y emite una puntuacion escalar mediante una cabeza de clasificacion con una sola salida. La funcion de perdida es exactamente el objetivo Bradley-Terry, que modela la probabilidad de preferencia entre dos respuestas como una sigmoide de la diferencia de sus puntuaciones. El entrenamiento se realizo en 4 GPU H100 de 80 GB con PyTorch FSDP2, `global_batch_size=64`, `lr=1e-6`, `weight_decay=1e-3`, planificador coseno con `warmup=0.05` y una unica epoca, con `max_length=16384` y truncado por la derecha.

La novedad tecnica principal reside en el esquema de entrenamiento mixto de precision: el backbone se entrena en BF16, los pesos maestros se mantienen en FP32 y tanto la cabeza `score` como la perdida Bradley-Terry se ejecutan estrictamente en FP32. Los pesos publicados se guardan integramente en FP32 (`torch.float32`, incluida `score.weight`), lo que explica el tamano de 30 GB del repositorio. En inferencia se recomienda convertir solo el backbone a BF16 y mantener la cabeza de puntuacion en FP32 (`model.model.to(torch.bfloat16)`), lo que reduce el uso de memoria sin perder precision en la comparacion de puntuaciones. El uso de `attn_implementation="flash_attention_2"` esta documentado en el ejemplo de evaluacion. La receta de anotacion procede de RubricHub (destilacion de preferencias basadas en rubricas) aplicada sobre el subconjunto medico ya deduplicado, lo que implica que las etiquetas de preferencia son sinteticas y derivadas de rubricas, no anotaciones humanas directas. No se documenta uso de RLHF, DPO ni un segundo ajuste por refuerzo sobre este checkpoint.

## Capacidades

- Puntuacion de respuestas: dada una tupla prompt-respuesta, devuelve un escalar continuo que puede interpretarse como preferencia relativa; no es un generador de texto.
- Razonamiento comparativo de respuestas: permite ordenar dos o mas candidatos por calidad mediante la diferencia de puntuaciones (modelo Bradley-Terry).
- Dominio medico especializado: ajustado sobre un subconjunto sanitario, por lo que es adecuado para discriminar calidad de respuestas en ese dominio.
- Evaluacion sobre entradas largas: ventana de entrenamiento de 16.384 tokens con truncado por la derecha, lo que permite puntuar conversaciones y contextos extensos.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles, segun los tags del Hub, lo que facilita su despliegue como servicio de reescritura inferencial.
- No tiene capacidad de tool calling, agentes ni multi-step reasoning por si mismo: es un cabezal de puntuacion.
- Capacidades multilingues: no disponibles para este checkpoint especifico; hereda lo que aporta el backbone Llama 3.1.
- Capacidad especial: head de clasificacion de una unica salida con probabilidad por sigmoide para preferencia; no dispone de modo "thinking" ni modalidades adicionales (vision, audio).

## Casos de uso

- Filtrado de respuestas generated para un asistente medico virtual: el modelo puntua cada respuesta candidata del LLM generador y un umbral sobre la puntuacion descarta las que no superan calidad minima antes de mostrarlas al usuario; es adecuado porque fue ajustado especificamente sobre datos medicos.
- Seleccion best-of-N en generacion medica: generar N respuestas con un LLM base y seleccionar la de mayor puntuacion bajo este reward model reduce la probabilidad de respuestas de baja calidad sin necesidad de RLHF completo.
- Ranking de pares para evaluacion A/B offline: dado un conjunto de respuestas humanas y sinteticas, el modelo ordena por preferencia para construir evaluaciones comparativas dinamicas, gracias a la interpretacion directa de la diferencia de puntuaciones Bradley-Terry.
- Construccion de datasets de instrucciones medicas: usar el modelo para anotar preferencias y filtrar datos de entrenamiento SFT, aplicable a pipelines de curaduria de datasets sanitarios donde el coste de revisores expertos es alto.
- Control de calidad de resumenes de historiales clinicos: puntuar resumenes generados por otro modelo y comparar con el texto original truncado a 16K tokens; la ventana larga permite introducir contexto clinico extenso sin trocear.
- Servicio de reescritura de recomendaciones en entornos de investigacion sanitaria: desplegado con `text-embeddings-inference` y endpoints compatibles, actua como micro-servicio de puntuacion de respuestas en un stack de investigacion que no puede usar APIs cerradas.
- Auditoria de respuestas de modelos generalistas en preguntas medicas: permite calcular si un modelo generalista mejora o empeora respecto a otro tras cambios de prompt, comparando medias y distribuciones de puntuacion sobre un banco fijo de preguntas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Ni la model card ni los metadatos del Hub incluyen metricas como MMLU, HumanEval, GSM8K, MT-Bench, RewardBench ni AUC sobre el conjunto de validacion. La model card solo documenta el dataset, la receta de entrenamiento y el ejemplo de evaluacion; no reporta precision de pares ni tasa de acierto en validacion.

## Requisitos de hardware

- VRAM para inferencia en FP32 completo: alrededor de 30 GB solo de pesos, mas activaciones y estado de atencion; requiere GPU de 40 GB o superior si se mantiene FP32 integral.
- VRAM recomendada con la receta documentada (backbone BF16, cabeza FP32): aproximadamente 15 a 17 GB de pesos, mas overhead de FlashAttention y KV cache para secuencias de 16K; encaja en una A100 40 GB, H100 40/80 GB o L40S sin problemas.
- GPU recomendadas: el training se realizo con 4x H100 80 GB (FSDP2). Para inferencia, una H100 80 GB es la opcion holgada; una A100 40 GB da margen suficiente para la ventana de 16K.
- En consumer GPU: con BF16 completo es probable que no quepa en tarjetas de 24 GB (4090) para 16K tokens; para secuencias cortas podria intentarse, pero no hay cuantizaciones publicadas (GGUF, GPTQ, AWQ) en la informacion disponible, lo que impide confirmar despliegue en 4090 o 3090.
- Opciones de despliegue: transformers (receta documentada con `AutoModelForSequenceClassification`, `num_labels=1`, `flash_attention_2`), y compatible con `text-embeddings-inference` y endpoints compatibles segun los tags. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se aportan mediciones de tokens por segundo ni de tiempo de puntuacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B (base) | 7,5B | 128K nativo | Reward model generico | No disponible en esta ficha | Hugging Face |
| Este checkpoint (gyouk, medical split 0.50ep) | 7,5B | 16K de entrenamiento | Reward model especializado en dominio medico | No disponible | Hugging Face, 0 descargas |
| Modelos de recompensa alternativos (p. ej. familias RewardBench) | No disponible | No disponible | Reward model | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparado entre este checkpoint y su modelo base ni con otros reward models, por lo que la comparativa se limita a parametros, contexto de entrenamiento, dominio y disponibilidad. La diferencia practica frente al base es el ajuste fino sobre 63.989 ejemplos medicos con receta RubricHub y un truncado a 16K; el modelo base conserva la ventana nativa de 128K del backbone.

## Limitaciones y advertencias

- Checkpoint intermedio: 0,50 epocas (paso 500 de un plan de 1 epoca) y `lr=1e-6` con `global_batch_size=64`; la model card no acredita convergencia ni mejora sobre el modelo base. No se recomienda para produccion sin evaluacion propia.
- Sin licencia declarada: no se especifica licencia ni en el Hub ni en la model card, lo que impide a priori su uso comercial o su redistribucion legal. Debe consultarse con el autor antes de cualquier despliegue o publicacion derivada.
- Etiquetas derivadas de rubricas sinteticas: las preferencias proceden de un proceso de destilacion por rubricas, por lo que el modelo puede amplificar sesgos de ese proceso, incluidas preferencias estilisticas no relevantes clinicamente.
- Dominio estrecho: ajustado sobre un split medico; su comportamiento extrapolado a otros dominios no esta validado y puede ser peor que el del modelo base.
- Truncado por la derecha a 16.384 tokens: los prompts-respuesta mas largos pierden informacion, lo que puede distorsionar la puntuacion en historiales clinicos extensos.
- Sesgos y alucinacion: no hay documentacion sobre sesgos demograficos, de genero ni de patologia, ni evaluacion de robustez frente a respuestas plausibles pero incorrectas; un reward model puntua preferencias, no verifica veracidad.
- Idiomas no documentados: se desconoce el comportamiento multilingue del ajuste fino; el backbone soporta varios idiomas, pero el ajuste es sobre un dataset de idioma no especificado.
- Riesgo de sobreajuste al evaluador: el conjunto de validacion (3.437 ejemplos) y el de entrenamiento (63.989) proceden del mismo proceso RubricHub, lo que no garantiza generalizacion a preferencias humanas reales.
- El repositorio ocupa 30 GB por los pesos FP32; sin una version cuantizada, el coste de descarga y de memoria es elevado.
- No se han publicado resultados de benchmarks ni evaluaciones de calibracion de la puntuacion, por lo que no hay forma de fijar un umbral objetivo sin datos propios.
- Los tags incluyen `text-embeddings-inference` y `endpoints_compatible`, pero no se documenta un endpoint publico desplegado ni un ejemplo de uso como servicio.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-medical-split-v1-gbs64-lr1e-6-0.50ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup-medical-split-v1
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
