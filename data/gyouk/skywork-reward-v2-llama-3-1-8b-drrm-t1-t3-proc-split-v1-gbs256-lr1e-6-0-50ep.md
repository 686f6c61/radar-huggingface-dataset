# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr1e-6-0.50ep

## Resumen
Este repositorio contiene un modelo de recompensa discriminativo basado en Bradley-Terry, obtenido mediante ajuste fino de `Skywork/Skywork-Reward-V2-Llama-3.1-8B`. Lo publica el usuario `gyouk` y esta especializado en el subconjunto `medical` del dataset `ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1`, con 422.293 ejemplos de entrenamiento y 22.074 de validacion. La tarea es `text-classification` con `num_labels=1`: el modelo emite una puntuacion escalar que ordena pares de respuestas.

El checkpoint corresponde al paso 826 (epoca 0.5007) de un entrenamiento de una epoca con FSDP2 sobre 4 GPU H100 de 80 GB, `global_batch_size=256`, `lr=1e-6`, `weight_decay=1e-3` y planificacion coseno con `warmup=0.05`. Es relevante para flujos de RLHF/RLAIF y evaluacion automatica en dominio sanitario, donde se necesita un juez escalar reproducible en lugar de un LLM generativo.

Los pesos se guardan en FP32 completo (incluida la cabeza `score.weight`) y el repositorio ocupa 30,0 GB. El autor recomienda ejecutar el backbone en BF16 con la cabeza de puntuacion en FP32 para preservar la precision de la senal de recompensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama 3.1 con cabeza de clasificacion (`AutoModelForSequenceClassification`, `num_labels=1`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento (`max_length=16384`, truncado por la derecha); contexto nativo del backbone Llama 3.1: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; el autor propone BF16 para el backbone en inferencia) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32, `torch.float32`) |

## Arquitectura y entrenamiento
El modelo parte de `Skywork/Skywork-Reward-V2-Llama-3.1-8B`, un transformer decoder-only de la familia Llama 3.1 con 7.504.928.768 parametros y una cabeza lineal escalar que produce la recompensa. El ajuste fino se realizo como modelo de recompensa discriminativo Bradley-Terry: dados dos textos, la perdida compara las puntuaciones del par para aprender el orden preferido, en lugar de generar texto.

El entrenamiento uso PyTorch FSDP2 sobre 4 GPU H100 de 80 GB, con `global_batch_size=256`, `lr=1e-6`, `weight_decay=1e-3`, planificacion coseno con `warmup=0.05`, una epoca y truncado por la derecha a 16.384 tokens. La computacion del backbone se hizo en BF16, con pesos maestros en FP32 y una cabeza `score` y perdida Bradley-Terry estrictamente en FP32. El checkpoint publicado es el paso 826 (epoca 0.5007). El dataset de entrenamiento tiene 422.293 ejemplos de entrenamiento y 22.074 de validacion, correspondientes al subconjunto `medical`.

## Capacidades
- Puntuacion escalar de respuestas individuales o comparacion de pares mediante la logica Bradley-Terry (mayor puntuacion, mayor preferencia).
- Evaluacion de calidad de respuestas en dominio sanitario, segun el subconjunto `medical` del dataset de entrenamiento.
- Procesamiento de entradas largas de hasta 16.384 tokens durante el entrenamiento, util para respuestas extensas o contextos con multiples turnos.
- Uso como recompensa en pipelines de RLHF, RLAIF, DPO/IPO y mejor-de-N en generacion.
- Compatible con `transformers` (`AutoModelForSequenceClassification`, `num_labels=1`) y con Text Embeddings Inference, segun las etiquetas del Hub.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es un clasificador de un solo escalar.

## Casos de uso
- Filtrado de respuestas medicas en un corpus sintetico: se puntua cada respuesta candidata con el modelo y se descartan las de puntuacion baja antes de construir un dataset de ajuste supervisado, aprovechando el entrenamiento especifico sobre el subconjunto `medical`.
- RLAIF en asistencia clinica: el modelo actua como recompensa escalar para PPO o GRPO sobre un LLM generador, con la ventaja de ser un juez de 8B parametros mucho mas barato que un LLM juez generativo.
- Construccion de pares de preferencia: dado un mismo prompt y varias salidas, se ordenan por puntuacion y se generan pares ganador-perdedor para entrenamiento DPO sin anotacion humana adicional.
- Mejor-de-N en generacion: se muestrean N respuestas de un modelo base y se selecciona la de mayor puntuacion, un metodo que suele mejorar la calidad percibida sin reentrenar el generador.
- Monitorizacion de calidad en produccion: se puntuan respuestas de un asistente sanitario antes de enviarlas al usuario y se desvian a revision humana las que caen por debajo de un umbral configurable.
- Evaluacion comparativa de versiones de un modelo: se fija un conjunto de prompts y se comparan las puntuaciones medias de dos checkpoints del generador para decidir que version desplegar.
- Investigacion en recompensas con rubricas: el modelo sirve como linea base para estudiar el efecto de la especializacion por dominio frente al modelo base `Skywork-Reward-V2-Llama-3.1-8B`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Los pesos se publican en FP32 completo, por lo que cargar el repositorio tal cual requiere aproximadamente 30 GB de memoria (7.504.928.768 parametros x 4 bytes) mas el overhead de activaciones.
- Con el backbone en BF16 y la cabeza en FP32, como recomienda el autor, el peso ronda los 15 GB, lo que permite inferencia en una GPU de 24 GB como la RTX 4090 o una L4 de 24 GB con margen limitado para secuencias largas.
- Para lotes grandes o secuencias cercanas a 16.384 tokens se recomienda una A100 40/80 GB, H100 80 GB o L40S 48 GB; el entrenamiento se hizo con 4 H100 de 80 GB.
- El modelo cabe en GPU de consumo (RTX 4090, RTX 5090) en BF16 con lotes pequenos; en GPU de 16 GB seria necesario cuantizar o reducir la longitud de secuencia.
- Despliegue: `transformers` con `attn_implementation="flash_attention_2"`, Text Embeddings Inference (etiqueta `text-embeddings-inference` en el Hub) y endpoints compatibles; no consta soporte GGUF ni de llama.cpp en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr1e-6-0.50ep | 7,50 B | 16.384 tokens en entrenamiento | Reward model discriminativo Bradley-Terry, dominio medical | no disponible | Hugging Face, 0 descargas, 0 likes |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (modelo base) | ~7,5 B (el dato exacto del base no consta en la informacion) | no disponible | Reward model generico | no disponible | Hugging Face |
| Modelos de recompensa comparables de la misma familia o tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otras alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias
- Especializacion estrecha: el ajuste se hizo sobre el subconjunto `medical` de un dataset concreto, por lo que el comportamiento fuera de ese dominio no esta validado.
- Riesgo de alucinacion irrelevante en sentido estricto (no genera texto), pero si de recompensa mal calibrada: una puntuacion alta no garantiza veracidad clinica ni ausencia de contenido danino.
- Sesgos: no se documentan analisis de sesgo, toxicidad ni disparidad demografica en la informacion disponible; en dominio sanitario esto es un riesgo relevante antes de uso en produccion.
- La licencia no esta declarada en el repositorio; no se puede asumir uso comercial sin consultar la licencia del modelo base `Skywork/Skywork-Reward-V2-Llama-3.1-8B`.
- Idiomas no declarados: se desconoce si el ajuste conserva el multilingueismo del backbone.
- El repositorio ocupa 30 GB por almacenar los pesos en FP32, lo que complica el despliegue en entornos con almacenamiento o ancho de banda limitados.
- Checkpoint intermedio (epoca 0.5007 de 1 epoca): no es el modelo final del entrenamiento y no hay curva de validacion publicada que confirme que sea el mejor punto.
- Popularidad nula (0 descargas, 0 likes) y ausencia de evaluaciones externas: se recomienda validacion propia antes de integrarlo en un pipeline.
- Requiere atencion a la precision: ejecutar la cabeza `score` en BF16 puede degradar el orden de preferencias; el autor insiste en mantenerla en FP32.
- El truncado por la derecha a 16.384 tokens implica que respuestas mas largas pierden informacion sin aviso.

## Enlaces
- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-gbs256-lr1e-6-0.50ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
