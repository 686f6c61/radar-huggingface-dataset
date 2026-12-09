# gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-science-0.75ep

## Resumen

Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-science-0.75ep es un modelo de recompensa (reward model) de tipo Bradley-Terry discriminativo, obtenido por fine-tuning del checkpoint Skywork/Skywork-Reward-V2-Llama-3.1-8B sobre el subconjunto `science` del dataset ChuGyouk/RubricHub-RM-Distill-v2-dedup. Lo publica el usuario gyouk en Hugging Face y su funcion es puntuar respuestas generadas por modelos de lenguaje para tareas de alineamiento (RLHF, RLAIF, seleccion de mejores respuestas o filtrado de datos).

El modelo parte de la arquitectura Llama 3.1 de 8B parametros (7.504.928.768 parametros reales segun los safetensors) y anade una cabeza de puntuacion (`score`) para producir un escalar por par prompt-respuesta. Es un checkpoint intermedio de entrenamiento (step 555, epoca 0.753 de 1 epoca), entrenado con FSDP2, longitud maxima de 16384 tokens con truncado por la derecha, batch global de 64 y learning rate 5e-7.

Su relevancia es acotada: es un artefacto de investigacion derivado de un modelo base ya publicado, sin descargas ni likes en el momento de la consulta y sin model card extendida mas alla de los detalles de entrenamiento y el snippet de uso. Resulta util para quien quiera reproducir o continuar el pipeline de destilacion de reward models sobre el subconjunto cientifico de RubricHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion de 1 etiqueta (reward model Bradley-Terry) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (max_length de entrenamiento, truncado por la derecha) |
| Tipos de cuantizacion | no disponible (pesos guardados en FP32; el autor documenta inferencia con backbone BF16 + cabeza FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 30,0 GB, pesos en `torch.float32` incluida `score.weight`) |

## Arquitectura y entrenamiento

El modelo es un Llama 3.1 de 8B (transformer decoder-only) reconvertido en reward model mediante `AutoModelForSequenceClassification` con `num_labels=1`. La cabeza `score` proyecta el estado final a un escalar y la perdida es Bradley-Terry sobre pares de preferencia. El entrenamiento se realizo con PyTorch FSDP2, `max_length=16384` con truncado por la derecha, `global_batch_size=64`, `lr=5e-7`, `weight_decay=1e-3`, schedule coseno con `warmup=0.05` y una sola epoca. El checkpoint publicado corresponde al step 555 (epoca 0.753).

La innovacion tecnica destacable es la mezcla de precisiones: computo del backbone en BF16 con pesos maestros en FP32 y cabeza de puntuacion y perdida Bradley-Terry estrictamente en FP32. Los pesos guardados estan en FP32 completo (incluida `score.weight`), lo que explica el tamano de 30 GB del repositorio. El autor documenta la pauta de inferencia: cargar en FP32, mover el backbone a BF16 y mantener la cabeza en FP32 para conservar la fidelidad de las puntuaciones. No se documentan detalles sobre composicion del dataset mas alla de su procedencia (subconjunto `science` de RubricHub-RM-Distill-v2-dedup) ni sobre tecnicas de RLHF/DPO adicionales.

## Capacidades

- Puntuacion de respuestas: genera un escalar de recompensa por par prompt-respuesta, adecuado para ranking y seleccion de mejores respuestas (best-of-N).
- Modelado de preferencias Bradley-Terry: entrenado sobre pares de preferencia, por lo que compara respuestas de forma relativa.
- Dominio cientifico: el fine-tuning se limita al subconjunto `science` del dataset RubricHub, por lo que su especializacion es tematica.
- Contexto largo: soporta secuencias de hasta 16.384 tokens, util para respuestas largas o prompts con documentacion extensa.
- Integracion con el ecosistema transformers: pipeline `text-classification` y compatibilidad declarada con `text-embeddings-inference` y endpoints.
- Capacidades de generacion de texto, tool calling, agentes, vision o audio: no disponibles (es un modelo discriminativo de recompensa, no un modelo generativo en este checkpoint).

## Casos de uso

- Filtrado de datos cientificos: puntuar pares prompt-respuesta de dominios cientificos para descartar respuestas de baja calidad antes de usarlas en SFT o en mezclas de preentrenamiento.
- Best-of-N en generacion cientifica: generar varias respuestas con un LLM y seleccionar la de mayor recompensa segun este modelo, mejorando la calidad factual en preguntas tecnicas.
- RLHF/RLAIF: usar la senal escalar como reward en un bucle de optimizacion por politicas (PPO, GRPO u otros) para ajustar un modelo generativo a respuestas cientificas mejor valoradas.
- Evaluacion automatica de asistentes: sustituir o complementar evaluaciones humanas en benchmarks internos de QA cientifico mediante ranking por pares.
- Destilacion de rubricas: el modelo se entreno sobre un dataset de destilacion de rubricas (RubricHub-RM-Distill-v2-dedup), por lo que sirve como profesor para generar etiquetas de preferencia en nuevos datos cientificos.
- Investigacion sobre reward models: al ser un checkpoint intermedio (epoca 0.753) con detalles completos de hiperparametros, es util para estudiar la evolucion de la senal de recompensa durante el entrenamiento y reproducir el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP32: aproximadamente 30 GB solo para pesos, mas activaciones y cache KV; requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- VRAM estimada con backbone en BF16 y cabeza FP32: en torno a 16 GB para pesos, pero el autor no documenta una cuantizacion oficial; la carga en FP32 con conversion posterior exige capacidad para FP32 durante la carga.
- GPU consumer: una RTX 4090 (24 GB) puede alojar los pesos en BF16 tras la conversion, aunque la carga inicial en FP32 completa probablemente requiera offloading a CPU o memoria unificada.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification`, FlashAttention 2 (`attn_implementation="flash_attention_2"`), y compatibilidad declarada con text-embeddings-inference y endpoints. No se documenta soporte de vLLM, llama.cpp u Ollama para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-science-0.75ep | 7,5B | 16.384 | Reward model Bradley-Terry (fine-tune cientifico) | no disponible | Hugging Face (0 descargas) |
| Skywork/Skywork-Reward-V2-Llama-3.1-8B (base) | 7,5B | no disponible en la informacion | Reward model Bradley-Terry | no disponible | Hugging Face |
| Otros reward models de ~8B de la familia Llama 3.1 | no disponible | no disponible | Reward model | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (epoca 0.753 de 1), no el modelo final; su calidad puede ser inferior a la de un entrenamiento completo.
- Especializado en el subconjunto `science`: su senal de recompensa puede no generalizar bien a otros dominios (codigo, conversacion general, creatividad).
- Riesgo de sobreajuste a las rubricas y al estilo del dataset de destilacion RubricHub, lo que puede introducir sesgos en la seleccion de respuestas.
- No es un modelo generativo: no debe usarse para producir texto directamente, solo para puntuar.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor o revisar el modelo base antes de un despliegue en produccion.
- Idiomas no declarados: se desconoce el soporte multilingue real; el modelo base Llama 3.1 es multilingue, pero el fine-tuning puede haber reducido esa cobertura.
- Sin descargas ni validacion comunitaria: no hay evidencia publica de calidad ni de reproducibilidad mas alla de la model card.
- La carga en FP32 completo exige hardware de gama alta; la conversion a BF16 del backbone debe hacerse con cuidado para no degradar la cabeza de puntuacion.

## Enlaces

- Hugging Face: https://huggingface.co/gyouk/Skywork-Reward-V2-Llama-3.1-8B-RubricHub-v2-dedup-science-0.75ep
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/ChuGyouk/RubricHub-RM-Distill-v2-dedup
