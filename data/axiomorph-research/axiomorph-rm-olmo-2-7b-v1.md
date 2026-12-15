# axiomorph-research/Axiomorph-RM-OLMo-2-7B-v1

## Resumen

Axiomorph-RM-OLMo-2-7B-v1 es un modelo de recompensa (reward model) de tipo escalar, derivado mediante calibración post-hoc de preferencias de `allenai/OLMo-2-1124-7B-RM`. Lo publica Axiomorph Research (autor citado: Dan Melcher) bajo licencia Apache 2.0 y está pensado para su uso en pipelines de RLHF, evaluación automática de respuestas y selección de candidatos en generación.

El modelo mantiene la arquitectura `Olmo2ForSequenceClassification` del checkpoint base, sin código personalizado (`trust_remote_code=False`) y sin parámetros adicionales: la inferencia tiene la misma latencia y huella de memoria que el modelo original. La aportación principal es una recalibración con pares de preferencia anotados por humanos de `nvidia/HelpSteer2` y `nvidia/HelpSteer3`, con la garantía declarada de cero solapamiento con los conjuntos de evaluación `allenai/reward-bench-2`, `THU-KEG/RM-Bench` y `ScalerLab/JudgeBench`.

Es relevante porque mejora de forma medible al checkpoint base en los tres benchmarks citados, especialmente en la categoría Focus de RewardBench-2 (+22,22 puntos) y en RM-Bench Hard (+12,71 puntos), manteniendo el mismo coste de despliegue que un modelo de 7B estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `Olmo2ForSequenceClassification` (clasificación de secuencia, salida escalar) |
| Parametros totales | 6.887.284.736 (aproximadamente 6,9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Evaluado a 2048 y 4096 tokens; el modelo base OLMo-2 soporta contexto largo, aunque la model card no declara un máximo explícito |
| Tipos de cuantizacion | No disponible (la model card solo documenta evaluación en `bfloat16`) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo base OLMo-2 está orientado principalmente a inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 13,8 GB) |
| Libreria | transformers |
| Pipeline | text-classification |
| Modelo base | allenai/OLMo-2-1124-7B-RM |

## Arquitectura y entrenamiento

El modelo es un reward model escalar construido sobre `allenai/OLMo-2-1124-7B-RM`, que a su vez deriva de la familia OLMo-2 de 7B del Allen Institute for AI. La cabeza de clasificación de secuencia (`Olmo2ForSequenceClassification`) produce un único logit escalar por conversación, que se interpreta como puntuación de preferencia. No hay parámetros nuevos ni módulos adicionales respecto al checkpoint base, y la carga se realiza con `trust_remote_code=False`.

El ajuste consiste en una calibración post-hoc de preferencias usando pares anotados por humanos de `nvidia/HelpSteer2` y `nvidia/HelpSteer3` (split de entrenamiento, licencia CC-BY-4.0). La model card declara explícitamente que no hay solapamiento con los conjuntos de evaluación de RewardBench-2, RM-Bench ni JudgeBench, lo que permite interpretar las puntuaciones como zero-shot en esos benchmarks. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas como DPO o RLHF adicionales sobre el reward model.

## Capacidades

- Puntuación escalar de preferencia entre respuestas de asistente para una conversación dada (formato chat con `apply_chat_template`).
- Evaluación automática de calidad de respuestas en dimensiones como factualidad, foco, matemáticas, seguimiento preciso de instrucciones y seguridad (según las categorías de RewardBench-2).
- Uso como reward model en pipelines de RLHF, PPO, best-of-N o rejection sampling.
- Uso como juez automático (LLM-as-a-judge) en evaluación de modelos, con rendimiento medido en JudgeBench.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No es un modelo generativo: no produce texto, solo una puntuación por secuencia.
- No se documentan capacidades de tool calling, agentes, visión ni audio.

## Casos de uso

- Filtrado best-of-N en generación: dado un prompt y N respuestas candidatas de un LLM generador, puntuar cada una con el reward model y seleccionar la de mayor logit. Es adecuado porque el coste por evaluación es el de un forward pass de 7B, muy inferior al de generar respuestas adicionales.
- RLHF con PPO: usar el modelo como reward model en el bucle de entrenamiento de un policy model, aprovechando que la arquitectura es idéntica al checkpoint base y por tanto el pipeline de entrenamiento existente para OLMo-2-RM funciona sin cambios.
- Evaluación automática de asistentes conversacionales: puntuar respuestas de un chatbot en producción frente a respuestas de referencia para detectar regresiones de calidad, usando el formato de conversación multi-turno que acepta el tokenizador.
- Rejection sampling para fine-tuning: generar múltiples respuestas a instrucciones de un dataset y conservar solo las que superan un umbral de puntuación, reduciendo el coste de anotación humana.
- Juez en benchmarks internos: sustituir anotadores humanos en evaluaciones comparativas de modelos (A/B) en tareas de factualidad, matemáticas y seguimiento de instrucciones, donde el modelo muestra mejoras notables frente al base.
- Detección de respuestas problemáticas en seguridad: la categoría Safety de RewardBench-2 (69,56) indica capacidad para penalizar respuestas inseguras, útil como filtro previo a la publicación de salidas de un asistente.
- Investigación en calibración de reward models: el modelo sirve como referencia reproducible de calibración post-hoc con datos externos y sin fuga respecto a los benchmarks estándar.

## Benchmarks y rendimiento

Resultados declarados en la model card, medidos en `bfloat16` con `sdpa` y recarga en frío desde safetensors.

RewardBench-2 oficial (`max_length=2048` y `4096`):

| Modelo | Contexto | Overall | Factuality | Focus | Math | Precise IF | Safety | Ties |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| allenai/OLMo-2-1124-7B-RM (base) | 4096 | 42,33 | 59,16 | 27,27 | 58,47 | 31,87 | 66,22 | 11,00 |
| Axiomorph-RM-OLMo-2-7B-v1 | 2048 / 4096 | 52,06 (+9,73) | 69,05 (+9,89) | 49,49 (+22,22) | 56,83 (-1,64) | 35,00 (+3,13) | 69,56 (+3,34) | 32,41 (+21,41) |

Evaluación zero-shot cruzada (`max_length=4096`):

| Modelo | RM-Bench Mean | RM-Bench Hard | RM-Bench Normal | RM-Bench Easy | JudgeBench Overall | JB GPT-4o | JB Claude-3.5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| allenai/OLMo-2-1124-7B-RM (base) | 62,90 | 27,38 | 69,00 | 92,31 | 57,74 | 59,43 | 55,56 |
| Axiomorph-RM-OLMo-2-7B-v1 | 66,26 (+3,36) | 40,09 (+12,71) | 69,30 (+0,30) | 89,40 | 58,39 (+0,65) | 59,14 | 57,41 (+1,85) |

Nota: la única categoría con retroceso es Math en RewardBench-2 (-1,64) y RM-Bench Easy (-2,91). El aumento de Ties (+21,41) indica un comportamiento más conservador al emparejar respuestas equivalentes.

## Requisitos de hardware

- VRAM estimada en `bfloat16`: aproximadamente 14 GB para los pesos (6,9B parámetros × 2 bytes) más overhead de activaciones y KV cache; en la práctica, entre 16 y 20 GB según longitud de secuencia.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para producción; una RTX 4090 (24 GB) es suficiente para inferencia en `bfloat16` con secuencias de hasta 4096 tokens.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 (24 GB). En GPUs de 16 GB sería necesario cuantizar, aunque la model card no documenta cuantizaciones.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification` (método documentado); al ser una arquitectura estándar OLMo-2, es compatible con vLLM y TGI para clasificación de secuencias, y con llama.cpp si se generan pesos GGUF (no verificados en la información disponible).
- Latencia y throughput: no disponibles en la model card. La model card afirma que la latencia y la memoria son idénticas al checkpoint base `allenai/OLMo-2-1124-7B-RM`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RewardBench-2 Overall | RM-Bench Mean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Axiomorph-RM-OLMo-2-7B-v1 | 6,9B | 2048 / 4096 (evaluado) | 52,06 | 66,26 | Apache 2.0 | Hugging Face |
| allenai/OLMo-2-1124-7B-RM | 6,9B | 4096 (evaluado) | 42,33 | 62,90 | Apache 2.0 | Hugging Face |
| Reward models de 7B tipo Skywork-Reward / ArmoRM | ~7B | variable | no disponible en esta ficha | no disponible en esta ficha | variable | Hugging Face |

La comparativa directa más fiable es contra su propio checkpoint base, del que mejora en 9,73 puntos en RewardBench-2 Overall y 3,36 puntos en RM-Bench Mean. No se dispone de resultados de otros reward models de 7B en la información proporcionada para una comparación numérica adicional.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce una puntuación escalar; no puede usarse para chat ni generación de texto.
- La calibración se realizó sobre datos en inglés (`HelpSteer2`/`HelpSteer3`), por lo que el rendimiento en otros idiomas, incluido el español, no está verificado.
- El aumento de Ties (+21,41 en RewardBench-2) implica que el modelo declara empate con más frecuencia que el base; en producción conviene ajustar el umbral de decisión.
- Retroceso en matemáticas (-1,64 en RewardBench-2) y en RM-Bench Easy (-2,91): no es la mejor opción si el caso de uso principal es evaluar razonamiento matemático.
- Riesgo de sesgo heredado del modelo base OLMo-2 y de los datos de preferencia de NVIDIA; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de puntuaciones mal calibradas fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución; hay que conservar el aviso de licencia y la atribución a Allen Institute for AI y a Axiomorph Research.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; no hay validación independiente de terceros sobre los resultados declarados.
- La model card no documenta cuantizaciones ni requisitos de hardware; cualquier despliegue en GPU de menos de 24 GB requiere validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-OLMo-2-7B-v1
- Modelo base: https://huggingface.co/allenai/OLMo-2-1124-7B-RM
- Dataset de calibración: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset de calibración: https://huggingface.co/datasets/nvidia/HelpSteer3
- Benchmark RewardBench-2: https://huggingface.co/datasets/allenai/reward-bench-2
- Benchmark RM-Bench: https://huggingface.co/datasets/THU-KEG/RM-Bench
- Benchmark JudgeBench: https://huggingface.co/datasets/ScalerLab/JudgeBench
