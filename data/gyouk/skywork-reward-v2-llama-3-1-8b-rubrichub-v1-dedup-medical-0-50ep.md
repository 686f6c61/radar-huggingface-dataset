# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-medical-0.50ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-medical-0.50ep es un modelo de recompensa (reward model) de tipo discriminativo basado en la formulacion Bradley-Terry, obtenido por ajuste fino del checkpoint Skywork/Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto `medical` del dataset ChuGyouk/RubricHub-RM-Distill-v1-dedup. Lo publica el usuario gyouk en Hugging Face y su proposito es puntuar respuestas generadas por modelos de lenguaje para tareas de alineamiento (RLHF, RLAIF, reranking de candidatos o filtrado de datos de entrenamiento) en el dominio sanitario.

El modelo parte de la arquitectura Llama 3.1 de 8B parametros (7.504.928.768 parametros en safetensors) y conserva la cabeza de clasificacion de una sola etiqueta que produce un escalar de recompensa. Frente a un modelo de chat convencional, aqui la salida no es texto sino una puntuacion continua que ordena pares de respuestas segun su calidad percibida, lo que lo hace util como componente de un pipeline de preferencias.

Es relevante ahora porque la especializacion por dominio en reward models es una linea activa para reducir el ruido de senal en RLHF: un modelo afinado solo con datos medicos puede discriminar mejor matices clinicos (precision terminologica, seguridad, ausencia de afirmaciones peligrosas) que un reward model generico. El checkpoint corresponde a un entrenamiento parcial (0.50 epocas, step 404), por lo que debe tratarse como un artefacto intermedio de investigacion mas que como un modelo final de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion de 1 etiqueta (reward head) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento (max_length=16384, truncamiento por la derecha); contexto nativo de Llama 3.1: 131.072 tokens |
| Tipos de cuantizacion | no disponible (los pesos se publican en FP32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (torch.float32, incluida score.weight) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del reward model Skywork-Reward-V2-Llama-3.1-8B, que a su vez se apoya en el backbone Llama 3.1 8B. La cabeza de recompensa (`score`) es una capa lineal que proyecta el estado final a un escalar, y la perdida es Bradley-Terry sobre pares de preferencias (comparaciones entre respuesta elegida y rechazada). El entrenamiento se realizo con PyTorch FSDP2, `max_length=16384` con truncamiento por la derecha, `global_batch_size=64`, tasa de aprendizaje `5e-7`, `weight_decay=1e-3`, scheduler coseno con `warmup=0.05` y un total de 1 epoca, del cual se publica el checkpoint intermedio en step 404 (epoch 0.5013573256806019).

La innovacion tecnica destacable es el esquema de precision mixta: computo del backbone en BF16, pesos maestros en FP32 y cabeza `score` junto con la perdida Bradley-Terry estrictamente en FP32. Los pesos guardados estan en FP32 completo, lo que explica el tamano del repositorio (30.0 GB) y obliga a una conversion explicita a BF16 del backbone en inferencia para reducir VRAM. El dataset de entrenamiento es el subconjunto `medical` de ChuGyouk/RubricHub-RM-Distill-v1-dedup, orientado a preferencias con rubricas en el dominio sanitario; no se documenta el numero de tokens ni la composicion detallada del dataset.

## Capacidades

- Puntuacion de recompensa: dada una conversacion (prompt + respuesta), devuelve un escalar que estima la calidad de la respuesta segun el criterio aprendido.
- Comparacion de pares: permite ordenar dos o mas respuestas candidatas a un mismo prompt seleccionando la de mayor score.
- Discriminacion de calidad en dominio medico: al estar afinado sobre el subconjunto `medical`, captura mejor criterios de precision clinica y seguridad que un reward model generico.
- Integracion en pipelines de RLHF/RLAIF como funcion de recompensa sustituible.
- Reranking de salidas: util para seleccionar la mejor entre N muestras generadas por un LLM.
- Filtrado de datos: puede puntuar pares de un corpus para descartar ejemplos de baja calidad.
- Compatibilidad con text-embeddings-inference y endpoints compatibles (segun tags del repositorio).
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-step por si mismo.

## Casos de uso

- RLHF en dominio sanitario: usar el score como recompensa en un bucle PPO/DPO para alinear un LLM asistente medico, aprovechando que el modelo fue entrenado sobre preferencias con rubricas clinicas y puede penalizar respuestas imprecisas o inseguras.
- Reranking de respuestas medicas: generar N candidatos con un LLM y seleccionar el de mayor score para reducir alucinaciones en respuestas a preguntas clinicas.
- Filtrado de datasets de instrucciones medicas: puntuar pares prompt-respuesta de un corpus y descartar los de score bajo antes de usarlos en ajuste supervisado.
- Evaluacion automatica de asistentes clinicos: como metrica proxy de calidad en pruebas de regresion de un sistema de triaje o FAQ sanitaria, complementando revision humana.
- Destilacion de preferencias: emplear el score para etiquetar pares y generar un dataset de preferencias que entrene un modelo mas pequeno.
- Investigacion en reward modeling: servir como punto de partida para estudiar el efecto de la especializacion por dominio y del esquema de precision mixta BF16/FP32 en la estabilidad del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos en FP32: el repositorio ocupa 30.0 GB, por lo que cargar el checkpoint tal cual requiere al menos ~30 GB de VRAM o descarga en CPU con conversion posterior.
- Inferencia recomendada (backbone BF16 + cabeza FP32): aproximadamente 15-16 GB de VRAM para los pesos, mas overhead de activaciones y cache KV; con contexto de 16K tokens el consumo crece de forma notable.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para contexto largo; RTX 4090 (24 GB) es suficiente para inferencia en BF16 con contexto moderado.
- Consumer GPU: cabe en RTX 4090 y en GPUs de 24 GB en BF16; en GPUs de 16 GB requeriria cuantizacion, que no esta documentada para este checkpoint.
- Despliegue: transformers con `AutoModelForSequenceClassification`, FlashAttention 2 (`attn_implementation="flash_attention_2"`), text-embeddings-inference y endpoints compatibles segun los tags del repositorio. No se documentan variantes GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-medical-0.50ep | 7,5B | 16K en entrenamiento | Reward model, dominio medico | no disponible | Hugging Face (gyouk) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (modelo base) | 7,5B | 131K nativo | Reward model generico | no disponible | Hugging Face (Skywork) |
| Modelos de recompensa genericos de 7-8B de la familia Llama | ~7-8B | variable | Reward model generico | variable | Hugging Face |

La comparativa cuantitativa de rendimiento no esta disponible: no se han publicado benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: solo 0.50 epocas y step 404; no es un modelo convergido y su calidad puede ser inferior a la del modelo base sin ajuste.
- Especializacion estrecha: afinado solo sobre el subconjunto `medical`; su comportamiento fuera de ese dominio no esta documentado y podria degradarse.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- Idiomas no documentados: no hay garantia de comportamiento multilingue.
- Riesgo de sesgo heredado del backbone Llama 3.1 y del dataset de preferencias; no se documentan analisis de sesgo.
- Riesgo de recompensa mal calibrada (reward hacking) si se usa como unica senal en RLHF sin supervision humana.
- Pesos en FP32 que requieren conversion explicita a BF16 del backbone; un uso descuidado puede disparar la VRAM o introducir diferencias numericas.
- No es un modelo generativo: no debe emplearse para producir texto, codigo ni tool calling.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en tareas medicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-medical-0.50ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v1-dedup
