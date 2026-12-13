# axiomorph-research/Axiomorph-RM-Llama-3.1-8B-v1

## Resumen

Axiomorph-RM-Llama-3.1-8B-v1 es un modelo de recompensa (reward model) escalar de tipo Bradley-Terry, desarrollado por Axiomorph Research y derivado por ajuste fino del modelo abierto Skywork-Reward-V2-Llama-3.1-8B, que a su vez se construye sobre la arquitectura Llama 3.1 de Meta. Su funcion es puntuar respuestas generadas por un modelo de lenguaje para su uso en pipelines de RLHF (Reinforcement Learning from Human Feedback), seleccion de respuestas o evaluacion automatica de calidad. No es un modelo generativo de proposito general, sino un clasificador de secuencias que devuelve una puntuacion escalar por par prompt-respuesta.

El modelo se distribuye como un checkpoint estandar de `LlamaForSequenceClassification`, lo que significa que puede cargarse con Transformers sin necesidad de codigo personalizado (`trust_remote_code=False`). Cuenta con 7.504.928.768 parametros y un tamano de repositorio de 15 GB en formato safetensors. Su relevancia radica en que mejora ligeramente las puntuaciones de su modelo base en el benchmark RewardBench 2, manteniendo la compatibilidad con el ecosistema estandar de Hugging Face.

La adaptacion se realizo exclusivamente con datos publicos de preferencias anotadas por humanos (nvidia/HelpSteer2 y nvidia/HelpSteer3), sin solapamiento con los conjuntos de evaluacion RewardBench y RewardBench 2, segun declara el autor. El modelo se publica bajo la Licencia Comunitaria de Llama 3.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion de secuencia (`LlamaForSequenceClassification`) |
| Parametros totales | 7.504.928.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | evaluado a 2048 y 4096 tokens; longitud maxima nativa de Llama 3.1: 131.072 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; compatible con cuantizacion estandar de Transformers) |
| Idiomas soportados | no disponible |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Llama 3.1, un transformer decoder-only con atencion por grupos (GQA) y RoPE, sobre el que se anade una cabeza de clasificacion que produce una puntuacion escalar. El objetivo de entrenamiento es Bradley-Terry, el estandar en modelos de recompensa para RLHF: el modelo aprende a asignar puntuaciones mayores a las respuestas preferidas frente a las rechazadas en pares de preferencias humanas.

El ajuste fino se realizo sobre el checkpoint Skywork-Reward-V2-Llama-3.1-8B utilizando exclusivamente los datasets publicos nvidia/HelpSteer2 y nvidia/HelpSteer3, con anotaciones humanas de preferencias. El autor declara que no existe solapamiento entre estos datos de entrenamiento y los conjuntos de evaluacion allenai/reward-bench y allenai/reward-bench-2. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como DPO o decodificacion especulativa (no aplicable en un modelo de recompensa).

## Capacidades

- Puntuacion escalar de pares prompt-respuesta para seleccionar la mejor respuesta entre varias candidatas.
- Evaluacion de calidad de respuestas generadas: factualidad, foco, matematicas, seguimiento preciso de instrucciones y seguridad.
- Uso como reward model en pipelines de RLHF (PPO, GRPO u otros algoritmos que requieran una funcion de recompensa).
- Filtrado y ranking de datos sinteticos o generados por modelos para construir datasets de alta calidad.
- Evaluacion automatica de modelos de lenguaje sin intervencion humana, como alternativa o complemento a evaluadores LLM-as-a-judge.
- Compatibilidad directa con Transformers mediante `AutoModelForSequenceClassification`, sin codigo personalizado.
- Soporte de contexto hasta 4096 tokens en las evaluaciones publicadas (la ventana nativa de Llama 3.1 es mayor, pero no se han publicado resultados mas alla de 4096).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Seleccion de respuestas en produccion (best-of-N): dado un prompt y varias respuestas candidatas generadas por un LLM, el modelo puntua cada una y permite devolver la mejor, mejorando la calidad sin cambiar el modelo generador.
- Entrenamiento RLHF: integrado como funcion de recompensa en un bucle de PPO o GRPO para ajustar un modelo de politica, sustituyendo o complementando anotadores humanos.
- Filtrado de datos sinteticos: puntuar grandes volumenes de pares prompt-respuesta generados automaticamente y descartar los de baja calidad antes de usarlos en ajuste fino supervisado.
- Evaluacion continua de modelos: monitorizar la calidad de las respuestas de un modelo en produccion mediante puntuaciones automaticas, detectando regresiones tras actualizaciones.
- Moderacion y control de seguridad: la puntuacion en la dimension de seguridad de RewardBench 2 (96,0-96,9) permite usar el modelo como senal auxiliar para detectar respuestas problematicas.
- Verificacion de seguimiento de instrucciones: en pipelines de agentes o asistentes, puntuar si la respuesta cumple las restricciones del prompt (dimension "Precise IF" con 64,4-65,6 en RewardBench 2).
- Investigacion en alineacion: comparar estrategias de generacion o de ajuste midiendo la recompensa estimada de forma estandarizada y reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor en `allenai/reward-bench-2` con precision bfloat16, comparando el modelo con su base Skywork-Reward-V2-Llama-3.1-8B:

| Modelo y contexto | Overall | Factuality | Focus | Math | Precise IF | Safety | Ties |
|---|---|---|---|---|---|---|---|
| Skywork-Reward-V2-Llama-3.1-8B (2048) | 82,33 | 83,6 | 98,4 | 76,0 | 61,3 | 95,6 | 79,2 |
| Axiomorph-RM-Llama-3.1-8B-v1 (2048) | 84,13 | 84,2 | 98,4 | 76,5 | 64,4 | 96,0 | 85,3 |
| Skywork-Reward-V2-Llama-3.1-8B (4096) | 83,58 | 84,2 | 98,4 | 77,6 | 64,4 | 96,4 | 80,5 |
| Axiomorph-RM-Llama-3.1-8B-v1 (4096) | 84,77 | 84,4 | 98,6 | 76,0 | 65,6 | 96,9 | 87,2 |

La mejora mas notable se produce en la dimension de empates (Ties), con un incremento de 6,1 puntos a 2048 tokens y 6,7 puntos a 4096 tokens respecto al modelo base. En la metrica global (Overall) la mejora es de 1,8 puntos a 2048 y 1,19 puntos a 4096. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no son aplicables a un modelo de recompensa.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB solo para los pesos, mas memoria para activaciones y cache KV (dependiendo de la longitud de contexto). Se recomienda al menos 24 GB para contextos de 4096 tokens.
- En cuantizacion de 8 bits: aproximadamente 8 GB de VRAM; en 4 bits: aproximadamente 4-5 GB, aunque puede degradar la calidad de las puntuaciones.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue por lotes; RTX 4090 (24 GB) suficiente para inferencia en bfloat16 con contexto moderado; RTX 3090 (24 GB) tambien viable.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y modelos con 24 GB o mas en bfloat16; en GPUs de 16 GB o menos sera necesario cuantizar.
- Opciones de despliegue: Transformers con `AutoModelForSequenceClassification` (metodo oficial), vLLM (soporte de modelos de recompensa mediante tareas de clasificacion), TGI con soporte de sequence classification, o servidores propios con batching dinamico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto evaluado | RewardBench 2 (Overall) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axiomorph-RM-Llama-3.1-8B-v1 | 7,5 B | 4096 | 84,77 | Llama 3.1 Community | Hugging Face |
| Skywork-Reward-V2-Llama-3.1-8B | 7,5 B | 4096 | 83,58 | Llama 3.1 Community | Hugging Face |
| Modelos de recompensa de 7-8 B de la familia RewardBench | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar de forma directa con el modelo base. No se dispone de datos de otros modelos de recompensa comparables (por ejemplo, de la familia ArmoRM, Nemotron o Qwen-based reward models) en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de recompensa, no un generador de texto: no debe usarse para tareas generativas.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con HelpSteer2 y HelpSteer3 hereda los sesgos de esos datasets de anotacion humana.
- Riesgo de alucinacion: no aplica directamente al no generar texto, pero sus puntuaciones pueden ser poco fiables fuera de las distribuciones de datos de entrenamiento.
- Limitaciones de contexto: los resultados publicados solo cubren 2048 y 4096 tokens; no se ha verificado el comportamiento con contextos mas largos aunque la arquitectura base los soporte.
- Idiomas: no se especifica que idiomas estan soportados; el entrenamiento con HelpSteer (predominantemente en ingles) sugiere un rendimiento inferior en otros idiomas.
- Restricciones de licencia: la Licencia Comunitaria de Llama 3.1 impone condiciones de uso comercial, obligaciones de atribucion y restricciones de uso aceptable; es necesario revisar sus terminos antes de un despliegue en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue publicado recientemente; no cuenta con validacion independiente de terceros.
- Los resultados de benchmarks son autodeclarados por el autor; no se dispone de verificacion externa.
- La mejora sobre el modelo base es modesta en la metrica global (1-2 puntos), por lo que en muchos casos el modelo base puede ser suficiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-Llama-3.1-8B-v1
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Llama-3.1-8B
- Repositorio de benchmarks del autor: https://github.com/axiomorph-research/benchmarks/tree/main/reward-models
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Benchmark RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2
- Contacto del autor: evals@axiomorph-research.org
