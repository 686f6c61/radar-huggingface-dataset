# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-0.75ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-0.75ep es un modelo de recompensa (reward model) de tipo discriminativo entrenado con el objetivo Bradley-Terry, derivado del checkpoint Skywork/Skywork-Reward-V2-Llama-3.1-8B. Lo publica el usuario gyouk como un fine-tune especializado en la dimension de escritura (writing) del dataset ChuGyouk/RubricHub-RM-Distill-v1-dedup. No es un modelo generativo de chat, sino un clasificador de secuencias que asigna una puntuacion escalar a un par prompt-respuesta para estimar su calidad.

El modelo se apoya en la arquitectura Llama 3.1 de 8B parametros (7.504.928.768 parametros reales segun los pesos en safetensors) y conserva la ventana de contexto extendida del backbone, ya que el entrenamiento se realizo con max_length de 16.384 tokens y truncamiento por la derecha. Su proposito practico es servir como recompensa o filtro de calidad en pipelines de RLHF, DPO, filtrado de datos sinteticos o evaluacion automatica de respuestas, especialmente en tareas de redaccion.

Es relevante porque los reward models especializados por dimension permiten construir senales de recompensa mas finas que un unico juez generico, y porque el checkpoint se distribuye en FP32 completo (incluida la cabeza de puntuacion), lo que facilita su uso en evaluacion sin perdida de precision en la cabeza. El autor lo publica como un checkpoint intermedio (0.75 epocas, step 387) de un entrenamiento de una epoca.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion de una etiqueta (score head) para Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en entrenamiento (max_length, truncamiento por la derecha); contexto nativo del backbone Llama 3.1 no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; el autor documenta uso en BF16 para el backbone) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (FP32, incluida score.weight) |

## Arquitectura y entrenamiento

El modelo parte de Skywork/Skywork-Reward-V2-Llama-3.1-8B, un reward model basado en Llama 3.1 8B, y se fine-tunea como modelo discriminativo Bradley-Terry: la cabeza de clasificacion produce una puntuacion escalar y la perdida compara pares de respuestas para aprender preferencias. El entrenamiento se realizo con PyTorch FSDP2, max_length de 16.384 tokens con truncamiento por la derecha, global_batch_size de 64, learning rate de 5e-7, weight_decay de 1e-3, scheduler coseno con warmup del 0.05 y una sola epoca sobre el subconjunto writing de ChuGyouk/RubricHub-RM-Distill-v1-dedup. El checkpoint publicado corresponde al step 387 (epoch 0,7504).

La innovacion tecnica destacable es el esquema de precision mixta: computo del backbone en BF16, pesos maestros en FP32 y cabeza de puntuacion junto con la perdida Bradley-Terry estrictamente en FP32. Los pesos guardados estan en FP32 completo, incluida score.weight, de modo que la evaluacion puede hacerse con backbone en BF16 y cabeza en FP32 sin perdida de precision en la senal de recompensa. No se documentan en la informacion disponible detalles sobre composicion del dataset, RLHF posterior ni tecnicas de decodificacion especulativa, que no aplican a un modelo discriminativo.

## Capacidades

- Puntuacion de calidad de respuestas: asigna un score escalar a un par prompt-respuesta para ordenar o filtrar candidatos.
- Modelado de preferencias Bradley-Terry: adecuado para construir pares ganador-perdedor y entrenar con perdida de preferencias.
- Evaluacion especializada en escritura: el fine-tune se centra en el subconjunto writing del dataset RubricHub.
- Contexto largo: entrenado con secuencias de hasta 16.384 tokens, util para evaluar respuestas o documentos extensos.
- Integracion con transformers: se carga con AutoModelForSequenceClassification y num_labels=1.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, segun los tags del repositorio.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-step por si mismo; su funcion es puntuar.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Filtrado de datos sinteticos: puntuar respuestas generadas por un LLM y descartar las de menor score antes de incluirlas en un dataset de entrenamiento, usando el modelo como juez de calidad en la dimension de escritura.
- RLHF y DPO: emplear el score como recompensa o como base para construir pares de preferencia en pipelines de alineamiento centrados en calidad de redaccion.
- Evaluacion automatica de asistentes: comparar variantes de un mismo prompt y seleccionar la respuesta mejor valorada sin intervencion humana.
- Control de calidad en generacion de contenido: revisar borradores largos (hasta 16.384 tokens) en flujos editoriales y priorizar los que superan un umbral de score.
- Best-of-N sampling: generar varias candidatas con un modelo generativo y reordenarlas con este reward model para mejorar la salida final.
- Investigacion en reward modeling: servir como checkpoint intermedio reproducible (step 387, 0,75 epocas) para estudiar el efecto de la especializacion por dimension y del esquema FP32/BF16.
- Destilacion de rubricas: usar las puntuaciones para aproximar evaluaciones basadas en rubricas de escritura en sistemas de evaluacion a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 30 GB solo para pesos (7.504.928.768 parametros x 4 bytes), mas activaciones y cache KV; requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- VRAM estimada con backbone en BF16 y cabeza en FP32: unos 15 GB para pesos del backbone, lo que permite ejecucion en GPU de 24 GB (RTX 3090, RTX 4090) con margen limitado para contexto largo.
- Contexto largo: con 16.384 tokens la cache KV y las activaciones elevan el consumo; se recomienda A100/H100 para lotes grandes o secuencias completas.
- GPU recomendadas: A100 80 GB o H100 para produccion con contexto completo; RTX 4090 para evaluacion con secuencias moderadas.
- Cabe en GPU de consumo: si, en RTX 4090 o 3090 con backbone en BF16 y secuencias no maximas; en FP32 completo no cabe en 24 GB.
- Opciones de despliegue: transformers con flash_attention_2 (documentado por el autor), text-embeddings-inference y endpoints compatibles segun los tags; vLLM, llama.cpp y Ollama no estan confirmados para este checkpoint discriminativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-0.75ep | 7,5B | 16.384 (entrenamiento) | Writing (RubricHub) | no disponible | Hugging Face (gyouk) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | 7,5B | no disponible | Reward model general | no disponible | Hugging Face (Skywork) |
| Alternativas de reward model de 7-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, contexto de entrenamiento y especializacion.

## Limitaciones y advertencias

- Es un modelo discriminativo: no genera texto ni soporta tool calling, agentes o razonamiento multi-step.
- Checkpoint intermedio (0,75 epocas, step 387): puede estar por debajo del rendimiento de un entrenamiento completo de una epoca.
- Especializado en writing: su senal puede no transferir bien a otras dimensiones (codigo, matematicas, factualidad).
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del modelo base Skywork antes de produccion.
- Idiomas no declarados: el comportamiento multilingue no esta garantizado.
- Riesgo de sesgo y de recompensa espuria: los reward models pueden aprender atajos (longitud, estilo) en lugar de calidad real; requiere validacion con datos propios.
- Pesos en FP32 (30 GB de repo): el despliegue en FP32 exige hardware de gama alta; el uso en BF16 debe hacerse segun el patron documentado (backbone BF16, cabeza FP32).
- Sin descargas ni likes en el momento de la consulta: ecosistema de validacion practicamente nulo, lo que aumenta el riesgo de comportamiento no verificado.
- No se documentan datos de entrenamiento detallados ni evaluaciones, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v1-dedup
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
