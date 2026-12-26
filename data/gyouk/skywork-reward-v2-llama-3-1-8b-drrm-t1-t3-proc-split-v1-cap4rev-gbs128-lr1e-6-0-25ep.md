# gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4rev-gbs128-lr1e-6-0.25ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4rev-gbs128-lr1e-6-0.25ep es un modelo de recompensa discriminativo (reward model) derivado de Skywork/Skywork-Reward-V2-Llama-3.1-8B, afinado por el usuario gyouk. Emplea el esquema Bradley-Terry para puntuar respuestas y se distribuye como un modelo de clasificación de secuencias con una única salida escalar (`score`). Con 7.504.928.768 parámetros, está pensado para evaluar y clasificar respuestas generadas por modelos de lenguaje.

El ajuste se ha realizado sobre el subconjunto `medical` del conjunto ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap-revised, con un diseño de datos que prioriza la separación estricta entre respuestas (response-disjoint core), un control anti-bloat (uno por prompt como máximo, límite total de cuatro por prompt) y un reparto equilibrado 50:50 entre bins tras el cap. El checkpoint publicado corresponde a 0,25 épocas (step 183). 

Su relevancia actual radica en que permite construir pipelines de evaluación de modelos en el dominio médico y sanitario, con un modelo de recompensa open source que reproduce el comportamiento del esquema Bradley-Terry de Skywork-Reward-V2. El autor lo publica sin licencia declarada ni precisión sobre idiomas soportados, lo que limita su uso en producción sin revisión adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama 3.1 (base Skywork/Skywork-Reward-V2-Llama-3.1-8B), cabeza de clasificación con `num_labels=1` para puntuación escalar |
| Parametros totales | 7.504.928.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (entrenamiento con `max_length=16384` y truncamiento por la derecha) |
| Tipos de cuantizacion | No disponible (pesos guardados en FP32; la model card propone BF16 para el backbone y FP32 para la cabeza) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (biblioteca `transformers`); repositorio de 30,0 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.1 de Skywork-Reward-V2-Llama-3.1-8B, adaptada como modelo de recompensa discriminativo: `AutoModelForSequenceClassification` con `num_labels=1` y una cabeza `score` que produce un valor escalar por par (prompt, respuesta). La pérdida es Bradley-Terry, calculada en FP32 estricto junto con la cabeza `score`, mientras que el backbone opera en BF16.

El ajuste se ejecutó en PyTorch con FSDP2 sobre 4 GPU H100 de 80 GB, con `max_length=16384`, truncamiento por la derecha, `global_batch_size=128`, `lr=1e-6`, `weight_decay=1e-3`, schedule coseno con `warmup=0.05`, una época completa y evaluación y guardado cada 0,25 épocas. El conjunto de datos de entrenamiento aplica separación estricta de respuestas, cap anti-bloat (≤1 por prompt), límite total de 4 por prompt y bin 50:50 exacto tras el cap. Los pesos publicados están en FP32 completo, incluida `score.weight`.

## Capacidades

- Puntuación y clasificación de respuestas mediante reward model Bradley-Terry (salida escalar por par prompt-respuesta).
- Ranking de respuestas candidatas generadas por modelos de lenguaje para selección o evaluación.
- Evaluación entrenada en el dominio médico (`medical` subset), con datos diseñados para evitar bloat y desequilibrio por prompt.
- Integración con `transformers` como `AutoModelForSequenceClassification` (`num_labels=1`).
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No dispone de capacidades de generación de texto, tool calling, agentes ni vision; es un modelo discriminativo.
- No dispone de modo de razonamiento explícito documentado.

## Casos de uso

- Evaluación de respuestas médicas generadas por LLM: el modelo puntúa pares (prompt, respuesta) y permite ordenar candidatos según su calidad estimada en el dominio médico gracias al ajuste sobre el subconjunto `medical`.
- Construcción de preferencias para RLHF/DPO: las puntuaciones escalares sirven para generar pares de preferencia y alimentar el ajuste posterior de modelos generativos.
- Filtrado de outputs en pipelines de QA clínico: dados varios candidatos de un modelo de base, el reward model selecciona el de mayor puntuación antes de mostrarlo a revisión humana.
- Monitorización de calidad en producción: comparar la puntuación de respuestas en caliente para detectar degradaciones o derivas en un asistente médico desplegado.
- Selección de variantes en A/B testing: puntuar sistemáticamente salidas de distintos prompts o configuraciones de generación y elegir la mejor.
- Benchmark interno de modelos: comparar sistemas generativos en el mismo conjunto de prompts médicos con una métrica escalar reproducible basada en Bradley-Terry.
- Detección de respuestas problemáticas en conjuntos de evaluación: usar los bins tras el cap para clasificar respuestas de baja calidad en datasets grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~30 GB (7.504.928.768 parámetros × 4 bytes), coherente con el tamaño del repositorio de 30,0 GB.
- VRAM estimada en BF16: ~15 GB para los pesos del backbone; si se mantiene la cabeza `score` en FP32, el total ronda los 15-16 GB.
- GPU recomendadas: H100 80 GB o A100 80 GB para FP32 completo; una A100 40 GB o RTX 4090 de 24 GB puede servir si se opta por BF16 para el backbone y FP32 para la cabeza, según la configuración sugerida por el autor.
- En GPU de consumo: cabe en RTX 4090 (24 GB) con el esquema BF16 backbone + FP32 score head; en tarjetas menores habría que cuantizar (no documentado).
- Opciones de despliegue: `transformers` (con `flash_attention_2`), Text Embeddings Inference (etiqueta del modelo) y endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4rev-gbs128-lr1e-6-0.25ep | 7.504.928.768 | max_length de entrenamiento 16384 | No disponible | Hugging Face | Checkpoint en dominio médico, 0,25 épocas |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B | No disponible | No disponible | No disponible | Hugging Face | Base generalista del ajuste |
| Otros reward models del ecosistema open source (p. ej. variantes de DeBERTa o Llama de tamaño similar) | No disponible | No disponible | No disponible | No disponible | No se ha dispuesto de datos comparables en la información disponible |

No se dispone de resultados de benchmarks públicos para una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- No se declara licencia en la model card ni en los metadatos del Hub; el uso comercial queda sujeto a la licencia del modelo base Skywork/Skywork-Reward-V2-Llama-3.1-8B y a la revisión legal correspondiente.
- No se declaran idiomas soportados; el comportamiento en lenguas distintas del inglés no está garantizado.
- El ajuste cubre únicamente el subconjunto `medical`; la calidad fuera de ese dominio puede degradarse.
- El checkpoint publicado corresponde a 0,25 épocas (step 183), lo que supone un ajuste parcial y no un modelo totalmente convergido.
- No hay resultados de benchmarks que acrediten su rendimiento frente a la base Skywork o a otros reward models.
- La aplicación de la cabeza `score` en FP32 es crítica: usar precisión reducida puede introducir errores en las comparaciones Bradley-Terry.
- El repositorio ocupa 30,0 GB por almacenar pesos en FP32; hay que prever espacio y bandwidth en despliegues.
- Riesgo de sesgos no evaluados en la información disponible; en dominio médico conviene validación adicional antes de uso clínico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-DRRM-T1-T3-Proc-split-v1-cap4rev-gbs128-lr1e-6-0.25ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/ChuGyouk/DRRM-RubricHub-Qwen3.5-9B-NT-RM-Trainset-T1-T3-Proc-split-v1-PerPromptCap-revised
