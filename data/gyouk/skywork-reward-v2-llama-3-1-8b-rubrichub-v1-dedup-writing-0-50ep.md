# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-0.50ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-0.50ep es un modelo de recompensa (reward model) de tipo discriminativo con formulación Bradley-Terry, obtenido por ajuste fino supervisado del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto `writing` del dataset ChuGyouk/RubricHub-RM-Distill-v1-dedup. Lo publica el usuario gyouk en Hugging Face y su propósito es asignar una puntuación escalar a una respuesta de texto para evaluar su calidad, especialmente en tareas de escritura, dentro de pipelines de RLHF, RLAIF o filtrado de datos sintéticos.

El modelo parte de una arquitectura Llama-3.1 de 8B parámetros (7.504.928.768 parámetros reales según safetensors) configurada como clasificador de secuencia con una única etiqueta de salida (`num_labels=1`), es decir, una cabeza `score` que produce un logit escalar. El checkpoint publicado corresponde al paso 258, equivalente a 0,5 épocas de entrenamiento, y se distribuye con pesos en FP32 completos, lo que explica el tamaño del repositorio (30,0 GB).

Es relevante porque demuestra un patrón de ajuste fino de bajo coste (media época, learning rate 5e-7) sobre un reward model ya entrenado, especializándolo en el dominio de escritura sin reentrenar desde cero. No obstante, la información pública disponible es muy escasa: no se documentan resultados de benchmarks, licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama-3.1 con cabeza de clasificación escalar (Bradley-Terry), `AutoModelForSequenceClassification` con `num_labels=1` |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens durante entrenamiento (`max_length=16384`, truncamiento por la derecha); contexto nativo del base Llama-3.1 no confirmado en la información disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; el autor documenta uso en BF16 para el backbone) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (FP32, `torch.float32`, incluida `score.weight`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only Llama-3.1 de 8B parámetros al que se le sustituye la cabeza de lenguaje por una cabeza de puntuación lineal (`score`) que emite un único valor escalar por par (prompt, respuesta). La formulación es Bradley-Terry discriminativa: el score se interpreta como preferencia relativa entre respuestas. El backbone se ha ajustado desde Skywork/Skywork-Reward-V2-Llama-3.1-8B, que ya era un reward model, sobre el subconjunto `writing` de ChuGyouk/RubricHub-RM-Distill-v1-dedup.

El entrenamiento usó PyTorch FSDP2 con `max_length=16384` y truncamiento por la derecha, `global_batch_size=64`, learning rate 5e-7, weight decay 1e-3, scheduler coseno con warmup del 5 %, una sola época y checkpoint intermedio en el paso 258 (época 0,5002). La precisión fue BF16 en el cómputo del backbone con pesos maestros en FP32, y cabeza `score` y pérdida Bradley-Terry estrictamente en FP32. Los pesos guardados están en FP32 completo, lo que duplica el espacio respecto a un guardado BF16 típico de un 8B. No se documentan detalles sobre el volumen de pares de preferencia, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Puntuación de calidad de respuestas de texto mediante un score escalar (reward model), no generación de texto.
- Evaluación de pares de preferencia bajo formulación Bradley-Terry.
- Especialización en el dominio de escritura (`writing`), según el subconjunto del dataset de ajuste.
- Procesamiento de secuencias de hasta 16.384 tokens en entrenamiento, útil para evaluar respuestas largas.
- Integración con `transformers` mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatibilidad declarada con text-embeddings-inference y endpoints compatibles (tags del repositorio).
- Soporte de Flash Attention 2 en inferencia (`attn_implementation="flash_attention_2"`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes, visión, audio o modo thinking: no documentados; al ser un reward model, no se esperan.

## Casos de uso

- Filtrado de datos sintéticos de escritura: puntuar respuestas generadas por un LLM y descartar las de score bajo antes de incorporarlas a un corpus de entrenamiento, aprovechando la especialización en el subconjunto `writing`.
- RLHF/RLAIF sobre modelos generadores: usar el score como función de recompensa en PPO, GRPO o DPO para alinear la calidad de redacción de un modelo de lenguaje.
- Evaluación automática de calidad redaccional: comparar variantes de un mismo texto (por ejemplo, resúmenes o artículos) y ordenarlas por preferencia estimada.
- Selección de mejor respuesta (best-of-N): generar N candidatos con un modelo generador y elegir el de mayor score, con contexto de hasta 16.384 tokens para respuestas largas.
- Construcción de datasets de preferencias: puntuar pares de respuestas para derivar etiquetas de preferencia y entrenar otros reward models o modelos de recompensa implícita.
- Control de calidad en pipelines editoriales: puntuar borradores generados por IA antes de revisión humana, priorizando los que el modelo considera mejor escritos.
- Investigación en evaluación de reward models: servir como checkpoint intermedio (0,5 épocas) para estudiar el efecto del sobreajuste o la especialización por dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de accuracy de preferencia, RewardBench ni comparaciones numéricas con el modelo base.

## Requisitos de hardware

- Pesos publicados en FP32: el repositorio ocupa 30,0 GB, por lo que la carga en FP32 requiere al menos ~30 GB de VRAM solo para pesos.
- El autor documenta el patrón BF16 backbone + FP32 score head, que reduce el peso del backbone a ~15 GB; en esa configuración cabría en GPUs de 24 GB (RTX 4090, A10G, L4 con holgura limitada) siempre que se gestione bien la memoria de activaciones.
- GPU recomendadas: A100 40/80 GB, H100, L40S para FP32 completo o lotes grandes; RTX 4090 o A6000 para BF16 backbone.
- Cabe en GPU de consumo (RTX 4090, 24 GB) usando BF16 en el backbone y FP32 solo en la cabeza `score`, tal como indica la model card.
- Despliegue: `transformers` con Flash Attention 2; compatible con text-embeddings-inference y endpoints compatibles según los tags. No se documenta soporte de vLLM, llama.cpp u Ollama para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-0.50ep (este) | 7,5B | 16.384 en entrenamiento | Reward model Bradley-Terry, dominio writing | No disponible | Hugging Face, 0 descargas |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | 7,5B | No disponible en esta ficha | Reward model Bradley-Terry general | No disponible | Hugging Face |
| Otros reward models Llama-3.1-8B de la familia Skywork-Reward-V2 | ~7,5B | No disponible | Reward model general | No disponible | Hugging Face |

La comparación cuantitativa de rendimiento con el modelo base u otras alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce un score escalar; no puede redactar ni responder preguntas.
- Entrenado únicamente sobre el subconjunto `writing`; su comportamiento fuera de ese dominio no está validado y puede degradarse.
- Checkpoint intermedio (0,5 épocas, paso 258): no es el resultado de un entrenamiento completo, por lo que puede estar infraajustado o presentar un comportamiento distinto al de un modelo con una época completa.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de emplearlo en producción.
- Idiomas soportados no documentados; no se garantiza calidad fuera del idioma o idiomas del dataset de ajuste.
- Riesgo de sesgo heredado del modelo base y del dataset de preferencias; los reward models pueden amplificar preferencias estilísticas y penalizar respuestas correctas pero con formato distinto.
- Riesgo de recompensa adversaria (reward hacking): un generador puede optimizar el score sin mejorar la calidad real; se recomienda validación humana.
- Pesos en FP32: mayor coste de almacenamiento y de VRAM que un checkpoint BF16 equivalente.
- Sin métricas publicadas de fiabilidad ni de correlación con juicios humanos.
- Descargas y likes nulos en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-0.50ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de ajuste: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v1-dedup
- Perfil del autor: https://huggingface.co/gyouk
