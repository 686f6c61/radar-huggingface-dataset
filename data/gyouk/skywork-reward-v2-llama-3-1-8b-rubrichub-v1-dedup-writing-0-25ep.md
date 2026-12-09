# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-0.25ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-0.25ep es un modelo de recompensa (reward model) de tipo Bradley-Terry construido por fine-tuning del checkpoint Skywork/Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto `writing` del dataset ChuGyouk/RubricHub-RM-Distill-v1-dedup. Lo publica el usuario gyouk en Hugging Face y su proposito es puntuar respuestas generadas por modelos de lenguaje para tareas de evaluacion y alineamiento, en concreto en el dominio de la escritura.

El modelo parte de una arquitectura Llama 3.1 de 8B (7.504.928.768 parametros reales segun safetensors) y se presenta como un clasificador de texto con una cabeza de puntuacion (`score`) que devuelve un escalar por par prompt-respuesta. Se entrena con perdida Bradley-Terry, lo que lo hace util como recompensa en pipelines de RLHF, filtrado de datos o evaluacion automatica de calidad.

El checkpoint publicado corresponde a la fraccion 0.25ep (step 129, epoch 0.2501) de un entrenamiento de una epoca, por lo que es un modelo intermedio y no un checkpoint final. Su relevancia es acotada: es un experimento de destilacion de rubricas orientado a escritura, sin descargas ni likes en el momento de la consulta y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1) con cabeza de clasificacion de 1 etiqueta (reward model Bradley-Terry) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (max_length de entrenamiento, truncamiento por la derecha) |
| Tipos de cuantizacion | No disponible (pesos guardados en FP32; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (torch.float32, incluida `score.weight`) |

## Arquitectura y entrenamiento

El modelo es un Llama 3.1 de 8B adaptado como reward model discriminativo: `AutoModelForSequenceClassification` con `num_labels=1`. La cabeza `score` produce un escalar y la perdida es Bradley-Terry, de modo que el modelo aprende a ordenar pares de respuestas segun preferencia en lugar de generar texto. El entrenamiento se realizo con PyTorch FSDP2, `max_length=16384` con truncamiento por la derecha, `global_batch_size=64`, `lr=5e-7`, `weight_decay=1e-3`, schedule coseno con `warmup=0.05` y una sola epoca.

La innovacion tecnica destacable es la separacion de precision: el backbone se entrena con computo en BF16 y pesos maestros en FP32, mientras que la cabeza `score` y la perdida Bradley-Terry se mantienen estrictamente en FP32. Los pesos guardados estan en FP32 completo. En inferencia se recomienda BF16 para el backbone y FP32 para la cabeza, con `flash_attention_2`. El checkpoint publicado es la fraccion 0.25ep (step 129, epoch 0.2501) sobre el subconjunto `writing`, no el modelo final de la epoca.

## Capacidades

- Puntuacion de respuestas: devuelve un escalar de recompensa por par prompt-respuesta, util para ranking y filtrado.
- Evaluacion de calidad de escritura: el entrenamiento se centra en el subconjunto `writing` del dataset de rubricas.
- Comparacion por pares: la formulacion Bradley-Terry permite ordenar respuestas alternativas.
- Clasificacion de texto: pipeline `text-classification` con una unica etiqueta.
- Compatibilidad con Text Embeddings Inference y endpoints.
- Soporte de contexto largo: hasta 16.384 tokens en entrenamiento.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo puntua.
- Tool calling, agentes, vision, audio y modo thinking: no disponibles.

## Casos de uso

- Evaluacion automatica de calidad de redaccion: puntuar respuestas de un LLM en tareas de escritura para seleccionar la mejor variante antes de publicarla.
- Filtrado de datos de entrenamiento: usar la puntuacion como criterio para descartar respuestas de baja calidad en un corpus sintetico orientado a escritura.
- Ranking en RLHF: servir como funcion de recompensa en pipelines de optimizacion de politicas para tareas de redaccion.
- Comparacion A/B de modelos: puntuar pares de respuestas de dos modelos distintos y agregar preferencias con Bradley-Terry.
- Control de calidad en produccion: monitorizar la calidad de las respuestas generadas por un asistente de redaccion y disparar revision humana por debajo de un umbral.
- Destilacion de rubricas: usar el modelo como profesor para transferir criterios de evaluacion a un evaluador mas pequeno.
- Investigacion en reward modeling: punto de partida para experimentos de fine-tuning sobre Skywork-Reward-V2 con subconjuntos especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 30 GB solo para pesos, mas activaciones; requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- VRAM estimada en BF16 (backbone) con cabeza FP32: aproximadamente 16 GB para pesos, mas overhead; cabe en RTX 4090 (24 GB) y A100 40 GB con margen limitado por el contexto.
- GPU recomendadas: A100 40/80 GB o H100 para FP32 completo y contexto largo; RTX 4090 o L40S para BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 con backbone BF16 y secuencias no demasiado largas.
- Despliegue: transformers con `flash_attention_2`, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles. No se documentan opciones GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RubricHub writing 0.25ep) | 7,5B | 16.384 | Reward model Bradley-Terry | No disponible | Hugging Face, 0 descargas |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | 7,5B | No disponible | Reward model | No disponible | Hugging Face |
| Modelos de recompensa de 7-8B de la familia Llama | ~7-8B | Variable | Reward model | Variable | Hugging Face |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base del que deriva.

## Limitaciones y advertencias

- Checkpoint intermedio (0.25ep, step 129): no representa el modelo final de la epoca y su calidad puede ser inferior a la de un checkpoint completo.
- Especializado en el subconjunto `writing`: su rendimiento fuera de tareas de escritura no esta documentado.
- Licencia no declarada: no se puede asumir uso comercial sin verificar los terminos del modelo base Skywork y del dataset.
- Idiomas no declarados: no hay garantia de comportamiento multilingue.
- Riesgo de sesgo y de recompensa espuria: como todo reward model, puede aprender atajos correlacionados con longitud o estilo en lugar de calidad real.
- No es generativo: no debe usarse para producir texto, solo para puntuar.
- Pesos en FP32: el repo ocupa 30 GB y el despliegue en FP32 exige hardware de gama alta.
- Sin descargas ni likes: no hay evidencia de validacion por la comunidad.
- No se documentan cuantizaciones ni soporte en llama.cpp, Ollama o vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v1-dedup-writing-0.25ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v1-dedup
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.
