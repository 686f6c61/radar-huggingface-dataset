# axiomorph-research/Axiomorph-RM-Qwen3-8B-v1

## Resumen

Axiomorph-RM-Qwen3-8B-v1 es un modelo de recompensa (reward model) escalar basado en la formulacion Bradley-Terry, desarrollado por Axiomorph Research como un ajuste fino del modelo abierto Skywork-Reward-V2-Qwen3-8B. Su proposito es puntuar respuestas generadas por modelos de lenguaje para su uso en pipelines de RLHF, DPO y evaluacion automatica de calidad, devolviendo un unico escalar de preferencia por respuesta en lugar de texto generado.

El modelo se presenta como un checkpoint estandar de `Qwen3ForSequenceClassification`, lo que significa que es un reemplazo directo (drop-in) del modelo base sin necesidad de codigo personalizado (`trust_remote_code=False`). Esto simplifica su integracion en frameworks existentes de entrenamiento y evaluacion que ya soportan la clase de clasificacion de secuencias de Qwen3.

Con 7.568.409.600 parametros (aproximadamente 7,57 mil millones), hereda la arquitectura transformer densa de Qwen3 y la licencia Apache-2.0 del modelo Skywork. Su relevancia actual radica en que mejora ligeramente las metricas del modelo base en RewardBench 2 (79,33 frente a 77,50 en contexto 2048) manteniendo la compatibilidad total con el ecosistema de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con cabeza de clasificacion de secuencias (`Qwen3ForSequenceClassification`) |
| Parametros totales | 7.568.409.600 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | evaluado a 2048 y 4096 tokens; longitud maxima nativa no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un reward model escalar basado en Bradley-Terry, construido sobre la arquitectura transformer densa de Qwen3. La cabeza de clasificacion de secuencias produce una puntuacion unica por par (prompt, respuesta), que se interpreta como la preferencia relativa de esa respuesta. Al ser un checkpoint estandar de `Qwen3ForSequenceClassification`, no requiere implementaciones personalizadas ni `trust_remote_code`.

Segun la model card, el ajuste se realizo utilizando exclusivamente datos publicos de preferencias anotados por humanos: `nvidia/HelpSteer2` y `nvidia/HelpSteer3`, con cero solapamiento con los conjuntos de evaluacion `allenai/reward-bench` y `allenai/reward-bench-2`. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como DPO o RLHF sobre el reward model. El modelo base Skywork-Reward-V2-Qwen3-8B ya incorpora el entrenamiento de recompensa original; este ajuste es una adaptacion posterior sobre datos de preferencia de NVIDIA.

## Capacidades

- Puntuacion de respuestas: genera un escalar de recompensa para un par prompt-respuesta, util para ranking y seleccion de respuestas.
- Evaluacion de calidad: permite comparar respuestas de distintos modelos o configuraciones de decodificacion.
- Entrenamiento RLHF: sirve como funcion de recompensa en pipelines de optimizacion de politicas (PPO, GRPO, etc.).
- Entrenamiento DPO/ORPO: puede utilizarse para filtrar o ponderar pares de preferencia.
- Verificacion factual: la model card reporta mejoras en la dimension de Factuality de RewardBench 2 (82,9 frente a 79,4 del base a contexto 2048).
- Seguimiento de instrucciones precisas: mejora en Precise IF (50,0 frente a 47,5 a 2048; 50,6 frente a 47,5 a 4096).
- Evaluacion de seguridad: puntuaciones altas en la dimension Safety (96,0-96,2).
- Compatibilidad con transformers: uso directo mediante `AutoModelForSequenceClassification` sin codigo personalizado.
- No es un modelo generativo: no produce texto, solo puntuaciones.

## Casos de uso

- Filtrado de datos sinteticos: puntuar grandes volumenes de respuestas generadas por modelos y descartar las de menor recompensa antes de usarlas en ajuste fino supervisado.
- Entrenamiento RLHF en produccion: integrar el modelo como reward model en frameworks como TRL, OpenRLHF o verl para optimizar la politica de un LLM mediante PPO o GRPO.
- Seleccion de mejores respuestas (best-of-N): generar multiples candidatas por prompt y elegir la de mayor puntuacion, mejorando la calidad sin reentrenar el modelo base.
- Evaluacion automatica de asistentes: sustituir o complementar evaluaciones humanas en pruebas de regresion de calidad conversacional, aprovechando su rendimiento en Factuality y Safety.
- Construccion de datasets de preferencia: usar las puntuaciones para ordenar pares y generar datos DPO a partir de salidas de distintos modelos.
- Monitorizacion de seguridad en despliegues: puntuar respuestas de un asistente en produccion y activar alertas cuando la recompensa de seguridad caiga por debajo de un umbral.
- Investigacion en alineamiento: comparar el comportamiento de distintas politicas frente a un reward model fijo y estudiar reward hacking o sobreoptimizacion.

## Benchmarks y rendimiento

Resultados autoinformados en `allenai/reward-bench-2` en bfloat16, segun la model card:

| Modelo y contexto | Overall | Factuality | Focus | Math | Precise IF | Safety | Ties |
|---|---|---|---|---|---|---|---|
| Skywork-Reward-V2-Qwen3-8B (2048) | 77,50 | 79,4 | 96,4 | 75,4 | 47,5 | 94,2 | 72,1 |
| Axiomorph-RM-Qwen3-8B-v1 (2048) | 79,33 | 82,9 | 97,8 | 74,9 | 50,0 | 96,0 | 74,4 |
| Skywork-Reward-V2-Qwen3-8B (4096) | 77,67 | 79,8 | 96,4 | 75,4 | 47,5 | 94,0 | 72,9 |
| Axiomorph-RM-Qwen3-8B-v1 (4096) | 79,49 | 82,5 | 97,8 | 75,4 | 50,6 | 96,2 | 74,4 |

No se han publicado resultados de otros benchmarks (RewardBench original, MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB solo para los pesos (7,57 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV segun la longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 4-5 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 6000 Ada para inferencia en bfloat16 con contexto largo. Una RTX 4090 (24 GB) puede alojar el modelo en bfloat16 con contexto moderado.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y GPUs con 24 GB o mas en bfloat16; en cuantizacion de 8 o 4 bits podria caber en GPUs de 12-16 GB, aunque la compatibilidad de cuantizacion con la cabeza de clasificacion no esta documentada.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`) es la via documentada. vLLM, TGI, llama.cpp u Ollama no estan confirmados para este checkpoint de clasificacion; su soporte depende de que el backend implemente la cabeza de recompensa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto evaluado | RewardBench 2 (Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-RM-Qwen3-8B-v1 | 7,57 B | 2048 / 4096 | 79,33 / 79,49 | Apache-2.0 | Hugging Face |
| Skywork-Reward-V2-Qwen3-8B (base) | 7,57 B | 2048 / 4096 | 77,50 / 77,67 | Apache-2.0 | Hugging Face |
| Otros reward models de ~8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base por falta de datos de otros reward models de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no generativo: solo produce puntuaciones escalares; no puede usarse para generar texto ni responder directamente.
- Riesgo de reward hacking: como todo reward model, puede ser explotado por politicas que optimicen la puntuacion sin mejorar la calidad real; se recomienda usar regularizacion KL y evaluacion humana periodica.
- Sesgos de los datos de entrenamiento: al ajustarse sobre HelpSteer2 y HelpSteer3, puede heredar sesgos de anotacion de esos conjuntos (predominantemente en ingles y con criterios de anotacion especificos de NVIDIA).
- Idioma: la model card no especifica idiomas soportados; el rendimiento fuera del ingles no esta documentado.
- Metricas autoinformadas: los resultados de RewardBench 2 son reportados por el autor, no verificados de forma independiente; el modelo tiene 0 descargas y 0 likes en el momento de la ficha.
- Precise IF moderado: aunque mejora al base, la puntuacion de 50,0-50,6 en Precise IF indica margen de mejora en el seguimiento de instrucciones precisas.
- Compatibilidad de cuantizacion: no documentada para la cabeza de clasificacion; el uso de tecnicas de cuantizacion puede degradar la calibracion de las puntuaciones.
- Licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Skywork y de los datasets HelpSteer utilizados en el ajuste.
- Fecha de publicacion: el modelo figura creado en diciembre de 2026, lo que puede indicar metadatos inconsistentes o un entorno de publicacion no estandar; conviene verificar la procedencia antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-8B-v1
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-8B
- Benchmark hub de Axiomorph Research: https://github.com/axiomorph-research/benchmarks/tree/main/reward-models
- Contacto de evaluacion: evals@axiomorph-research.org
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- RewardBench: https://huggingface.co/datasets/allenai/reward-bench
- RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2
