# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4rev-gbs128-lr1e-6-0.75ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4rev-gbs128-lr1e-6-0.75ep es un modelo de recompensa discriminativo basado en Bradley-Terry, obtenido mediante ajuste fino de Skywork/Skywork-Reward-V2-Llama-3.1-8B. Lo publica el usuario gyouk en Hugging Face y esta especializado en el subconjunto "medical" del dataset DRRM-RubricHub, con un pipeline de entrenamiento centrado en la eliminacion de solapamiento entre respuestas y el control del sesgo de longitud.

La variante se corresponde con el checkpoint 0.75ep (paso 549), entrenado con FSDP2 sobre 4 GPU H100 de 80 GB, con una longitud maxima de 16.384 tokens y un batch global de 128. Su funcion no es generar texto, sino puntuar respuestas candidatas para tareas de comparacion y seleccion, lo que lo hace util en pipelines de RLHF, RLAIF y filtrado de datos sinteticos.

Su interes radica en la combinacion de una arquitectura derivada de Llama 3.1 de 8B con una cabeza de puntuacion en FP32 y un esquema de entrenamiento especialmente disenado para evitar atajos de longitud (respuestas mas largas puntuadas artificialmente mejor). El modelo esta etiquetado como text-classification y es compatible con text-embeddings-inference, aunque no incluye informacion de licencia ni de idiomas en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivado de Llama 3.1, con cabeza de clasificacion (`score.weight`) para puntuacion escalar |
| Parametros totales | 7.504.928.768 (7,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens durante el entrenamiento (truncado por la derecha); la ventana nativa de Llama 3.1 es mayor, no disponible en la ficha |
| Tipos de cuantizacion | No disponible (los pesos se guardan en FP32; el autor recomienda backbone en BF16 y cabeza de puntuacion en FP32) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (torch.float32, incluida la cabeza `score.weight`) |

## Arquitectura y entrenamiento

El modelo parte de Skywork/Skywork-Reward-V2-Llama-3.1-8B, un reward model construido sobre Llama 3.1 con una cabeza de regresion escalar (`AutoModelForSequenceClassification`, `num_labels=1`). El ajuste fino se realiza con PyTorch FSDP2 en 4 GPU H100 de 80 GB, `max_length=16384` con truncado por la derecha, `global_batch_size=128`, `lr=1e-6`, `weight_decay=1e-3`, esquema coseno con `warmup=0.05`, una epoca completa, `eval_steps=0.25` y `save_steps=0.25`. El checkpoint publicado corresponde al paso 549 (epoch 0.7511, el 0.75ep del nombre).

La perdida es Bradley-Terry pura sobre pares de respuestas (etiqueta `bradley-terry`). La precision empleada combina computo de backbone en BF16, pesos maestros en FP32 y una cabeza `score` y perdida Bradley-Terry estrictamente en FP32; los pesos guardados se persisten en FP32 completo. El dataset de entrenamiento es `ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap-revised`, subconjunto `medical`, con un nucleo "strict response-disjoint", un ~2,7% de datos anti-bloat (<=1 por prompt), un maximo total de 4 respuestas por prompt, proporcion natural T1:T3 y un bin post-cap exacto 50:50. No se reporta RLHF adicional ni decodificacion especulativa.

## Capacidades

- Puntuacion escalar de respuestas candidatas para un mismo prompt (reward modeling discriminativo).
- Comparacion por pares mediante Bradley-Terry y, por extension, ranking de respuestas en un mismo prompt.
- Aplicable a tareas de texto generalistas heredadas de Llama 3.1 (generacion y razonamiento), aunque el post-entrenamiento esta orientado a puntuacion.
- Etiquetado especifico del dominio medico en el dataset de entrenamiento.
- Integracion con la API de `transformers` (`AutoModelForSequenceClassification`) y con text-embeddings-inference para despliegue como endpoint compatible.
- No se documentan capacidades de vision, audio, tool calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- RLHF / RLAIF: servir como reward model para puntuar generaciones candidatas de un LLM y alimentar un optimizador tipo PPO o DPO. Es adecuado porque la cabeza escalar y la perdida Bradley-Terry estan disenadas exactamente para esta tarea.
- Ranking de respuestas en evaluacion cualitativa: ordenar N respuestas generadas para el mismo prompt medico antes de revision humana. La ventana de 16.384 tokens permite incluir prompts largos con contexto clinico.
- Filtrado de datos sinteticos: descartar respuestas con puntuacion baja en un corpus generado para un dominio medico o #rubrichub#; el esquema anti-bloat reduce el sesgo hacia respuestas largas.
- Best-of-N en generacion asistida: elegir la mejor de N salidas de un modelo generativo en un asistente de consulta medica, usando el reward model como juez.
- Investigacion en metricas de recompensa: comparar checkpoints (por ejemplo `0.75ep` frente a otras variantes `T1-T3-Proc-split`) para medir el efecto del control de longitud y del split response-disjoint.
- Integracion en pipelines de evaluacion automatica: exponerlo como endpoint con text-embeddings-inference y consultar la puntuacion escalar por par (prompt, respuesta) en una pipeline de CI de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~30 GB en FP32, ~15 GB en BF16, ~8-9 GB en cuantizacion de 4 bits (estimacion funcional a partir de 7,5B parametros; no publicada en la model card).
- GPU recomendadas: 4x H100 80 GB fue el entorno de entrenamiento; en inferencia bastan H100, A100 (40/80 GB) o GPU equivalentes para FP32/BF16.
- Consumo en GPU consumer: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16; para 4 bits cabe en GPUs de 12-16 GB.
- Opciones de despliegue: `transformers` (recomendado por el autor con `flash_attention_2` y backbone en BF16 + cabeza `score` en FP32), text-embeddings-inference y, en principio, vLLM/llama.cpp para cuantizaciones, aunque no se documenta soporte explicito en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (gyouk/...DRRM...0.75ep) | 7,5B | 16.384 tokens de entrenamiento | Reward model Bradley-Terry sobre Llama 3.1 | No disponible | Hugging Face, repo de 30 GB |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | No disponible en la informacion | No disponible en la informacion | Reward model base | No disponible | Hugging Face |
| Reward models basados en Llama 3.1 8B (familia general) | ~7,5-8B | No disponible | Reward model | Variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible a partir de la informacion proporcionada (sin datos de benchmarks publicados para este checkpoint).

## Limitaciones y advertencias

- Es un modelo de puntuacion, no un generador: no debe usarse para tareas de generacion directa.
- No se declara licencia en la ficha; antes de uso comercial o produccion conviene verificar la licencia del modelo base Llama 3.1 y las condiciones de Skywork/Skywork-Reward-V2-Llama-3.1-8B.
- No se documentan idiomas soportados ni evaluacion multilingue.
- El entrenamiento se restringe al subconjunto `medical` del dataset DRRM-RubricHub; la generalizacion fuera de ese dominio no esta verificada.
- Riesgo de sesgo de longitud mitigado solo parcialmente (datos anti-bloat ~2,7% y cap de 4 respuestas por prompt); no hay garantia de neutralidad fuera de la distribucion T1:T3 usada en entrenamiento.
- El truncado por la derecha a 16.384 tokens implica que prompts o respuestas mas largos se ven parcialmente.
- Tasa de alucinacion en la puntuacion no medida; el checkpoint publicado tiene 0 descargas y 1 like, sin validacion comunitaria visible.
- Guardado en FP32 (30 GB de repo): el despliegue requiere conversion o carga en BF16 para uso eficiente.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4rev-gbs128-lr1e-6-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap-revised
