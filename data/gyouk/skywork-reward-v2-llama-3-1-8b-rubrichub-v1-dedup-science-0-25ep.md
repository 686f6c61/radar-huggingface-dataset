# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-0.25ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-0.25ep es un modelo de recompensa (reward model) de tipo discriminativo basado en la formulacion Bradley-Terry, obtenido mediante fine-tuning del checkpoint Skywork/Skywork-Reward-V2-Llama-3.1-8B. Lo publica el usuario gyouk en Hugging Face y esta especializado en el subconjunto `science` del dataset ChuGyouk/RubricHub-RM-Distill-v1-dedup. Su funcion es asignar una puntuacion escalar a una respuesta dada una instruccion, lo que lo hace util como componente de evaluacion o de optimizacion (por ejemplo, en RLHF o en filtrado de datos sinteticos).

El modelo parte de la arquitectura Llama 3.1 de 8B (7.504.928.768 parametros reales segun los pesos en safetensors) y anade una cabeza de clasificacion con `num_labels=1` que produce el score de recompensa. El entrenamiento se realizo con PyTorch FSDP2, `max_length=16384` con truncamiento por la derecha, `global_batch_size=64`, `lr=5e-7`, `weight_decay=1e-3` y schedule coseno con `warmup=0.05` durante 1 epoca. El checkpoint publicado corresponde al paso 139 (epoch 0.2513562386980108), es decir, un cuarto de epoca.

Es relevante para quien necesite un reward model afinado en el dominio cientifico y quiera reutilizar la infraestructura de Skywork-Reward-V2 sin entrenar desde cero. Al tratarse de un checkpoint intermedio (0.25 ep) y de un repositorio sin descargas ni likes, debe considerarse un artefacto experimental mas que un modelo validado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Llama 3.1 con cabeza de clasificacion (`num_labels=1`) para reward model Bradley-Terry |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16384 tokens durante entrenamiento (truncamiento por la derecha); contexto nativo del base Llama 3.1: no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32; el ejemplo de uso recomienda backbone BF16 y cabeza FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 30.0 GB, pesos en `torch.float32`) |

## Arquitectura y entrenamiento

El modelo es un Llama 3.1 de 8B (transformer decoder-only denso) adaptado como reward model discriminativo. En lugar de generar texto, aplica una cabeza `score` sobre la representacion para producir un unico valor escalar que estima la calidad de una respuesta. La perdida es Bradley-Terry, formulada sobre pares de respuestas preferidas y rechazadas. El fine-tuning parte de Skywork/Skywork-Reward-V2-Llama-3.1-8B, que ya incorpora la cabeza de recompensa, y se especializa en el subconjunto `science` del dataset ChuGyouk/RubricHub-RM-Distill-v1-dedup.

El setup de entrenamiento es llamativo por su precision mixta: computo del backbone en BF16, pesos maestros en FP32 y cabeza `score` junto con la perdida Bradley-Terry estrictamente en FP32. Los pesos guardados estan en FP32 completo, incluido `score.weight`, lo que explica el tamano de 30 GB del repositorio (cuatro veces el de un checkpoint BF16 equivalente). Se uso FSDP2 para el reparto de parametros, `max_length=16384` con truncamiento por la derecha, `global_batch_size=64`, `lr=5e-7`, `weight_decay=1e-3`, schedule coseno con `warmup=0.05` y 1 epoca planificada; el checkpoint publicado corresponde al paso 139 (epoch 0.2513), por lo que el entrenamiento no se completo en este artefacto.

## Capacidades

- Puntuacion de respuestas: asigna un score escalar a un par instruccion-respuesta, util para ranking y seleccion.
- Evaluacion comparativa: permite ordenar respuestas candidatas segun preferencia aprendida (formulacion Bradley-Terry).
- Especializacion en contenido cientifico: afinado sobre el subconjunto `science` del dataset RubricHub, orientado a respuestas tecnicas y de dominio cientifico.
- Uso como reward model en pipelines de RLHF/DPO o en filtrado de datos sinteticos.
- Compatibilidad con `transformers` (`AutoModelForSequenceClassification`) y con Text Embeddings Inference / endpoints compatibles segun los tags del repositorio.
- Soporte de contexto largo de hasta 16384 tokens en el entrenamiento.
- No es un modelo generativo: no produce texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Filtrado de datos sinteticos cientificos: puntuar respuestas generadas por un LLM sobre temas cientificos y descartar las de menor score antes de incorporarlas a un dataset de entrenamiento. El afinado en el subconjunto `science` lo hace adecuado para este dominio concreto.
- RLHF y optimizacion de politicas: usar el score como recompensa en PPO, DPO o variantes para alinear un modelo generativo en tareas tecnicas, aprovechando la cabeza Bradley-Terry.
- Ranking de respuestas en evaluacion automatica: comparar varias salidas de un modelo para una misma pregunta cientifica y ordenarlas por preferencia estimada.
- Best-of-N en inferencia: generar N candidatas y seleccionar la de mayor score antes de devolverla al usuario, con coste adicional de una pasada del reward model por candidata.
- Control de calidad en pipelines de documentacion tecnica: puntuar borradores generados y marcar los que caen por debajo de un umbral para revision humana.
- Investigacion en reward modeling: servir como punto de partida o baseline para experimentos de destilacion de rubricas y comparacion de checkpoints intermedios (0.25 ep frente a epocas completas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en FP32 ocupan aproximadamente 30 GB, por lo que la carga directa requiere al menos 30-32 GB de VRAM. Convirtiendo el backbone a BF16 en memoria (como en el ejemplo de la model card) se reduce a unos 15-16 GB, manteniendo la cabeza en FP32.
- GPU recomendadas: A100 40/80 GB, H100, L40S o cualquier GPU con 32 GB o mas para FP32 completo. Con backbone BF16, una RTX 4090 (24 GB) o RTX A6000 (48 GB) pueden ser suficientes para inferencia.
- Consumer GPU: si cabe en GPUs de 24 GB solo si se convierte el backbone a BF16 o se cuantiza; en FP32 completo no cabe en ninguna consumer actual.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (soporte de `flash_attention_2` segun el ejemplo del autor), Text Embeddings Inference segun los tags, y endpoints compatibles. No hay indicios de pesos GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con contexto de hasta 16384 tokens, el coste por evaluacion crece de forma cuadratica en atencion; se recomienda truncar a la longitud real del par evaluado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-0.25ep | 7,5B | 16384 (entrenamiento) | Reward model Bradley-Terry, dominio cientifico | no disponible | Hugging Face (0 descargas) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | 7,5B | segun Llama 3.1 (no confirmado) | Reward model generalista | no disponible en esta ficha | Hugging Face (modelo base publico) |
| Skywork-Reward-Llama-3.1-8B (generacion previa de Skywork) | 8B | segun Llama 3.1 | Reward model generalista | no disponible en esta ficha | Hugging Face |
| Modelos de recompensa tipo ArmoRM / Nemotron-RM | variable | variable | Reward model con cabezas multiples o escalares | variable | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible: no hay benchmarks publicados para este checkpoint ni datos de evaluacion en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a 0.25 epocas (paso 139) de un entrenamiento planificado a 1 epoca; no representa el modelo final y su calidad puede ser inferior a la de un checkpoint completo.
- Artefacto experimental: 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validacion por terceros.
- Licencia no especificada: no se puede asumir uso comercial permitido. Hereda las condiciones del modelo base Skywork-Reward-V2-Llama-3.1-8B y de Llama 3.1, que deben verificarse antes de cualquier despliegue.
- Especializacion estrecha: el afinado se limita al subconjunto `science`; su comportamiento fuera de ese dominio no esta documentado y podria degradarse.
- No es generativo: no debe usarse para producir texto, codigo ni respuestas; solo para puntuar.
- Riesgo de sesgo y alucinacion: como reward model aprendido de preferencias, puede reproducir sesgos del dataset de destilacion y sobrevalorar respuestas plausibles pero incorrectas. No hay analisis de sesgo publicado.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingue es incierto.
- Pesos en FP32: el repositorio de 30 GB complica el despliegue y aumenta el coste de memoria frente a checkpoints BF16.
- Contexto: el truncamiento por la derecha a 16384 tokens implica que pares mas largos pierden informacion final, lo que puede sesgar el score.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-science-0.25ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v1-dedup
- Repositorio Skywork-Reward-V2 (referencia del modelo base): https://github.com/SkyworkAI/Skywork-Reward-V2
