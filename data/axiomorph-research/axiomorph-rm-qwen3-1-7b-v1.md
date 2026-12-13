# axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v1

## Resumen

Axiomorph-RM-Qwen3-1.7B-v1 es un modelo de recompensa (reward model) escalar basado en Bradley-Terry, desarrollado por Axiomorph Research. Se construye mediante ajuste fino del checkpoint Skywork-Reward-V2-Qwen3-1.7B, que a su vez deriva de la familia Qwen3. El modelo asigna una puntuacion escalar a pares prompt-respuesta, lo que lo hace util como componente en pipelines de RLHF, filtrado de datos y evaluacion automatica de calidad de respuestas.

La relevancia practica del modelo reside en su tamano contenido (1.720.577.024 parametros, es decir, aproximadamente 1,7 mil millones) y en su empaquetado como un checkpoint estandar `Qwen3ForSequenceClassification`, sin requerir codigo personalizado (`trust_remote_code=False`). Esto facilita su integracion directa con la libreria Transformers y su despliegue en infraestructura modesta.

El ajuste se realizo exclusivamente con datos publicos de preferencias anotadas por humanos (nvidia/HelpSteer2 y nvidia/HelpSteer3), sin solapamiento con RewardBench v1 ni RewardBench 2, segun declara el autor. La licencia es Apache-2.0, lo que permite uso comercial sin restricciones adicionales mas alla de la atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabeza de clasificacion de secuencia (`Qwen3ForSequenceClassification`) |
| Parametros totales | 1.720.577.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (evaluado con `max_length=2048`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; inferencia reportada en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3 con una cabeza de clasificacion de secuencia que produce una puntuacion escalar por par (prompt, respuesta). El objetivo de entrenamiento es Bradley-Terry, el estandar en modelado de recompensas: el modelo aprende a puntuar mas alto la respuesta preferida frente a la rechazada en cada par de preferencias.

El ajuste fino parte de Skywork-Reward-V2-Qwen3-1.7B y utiliza exclusivamente datos publicos de preferencias anotadas por humanos: nvidia/HelpSteer2 y nvidia/HelpSteer3. El autor declara cero solapamiento con los conjuntos de evaluacion RewardBench v1 y RewardBench 2, lo que refuerza la validez de las metricas zero-shot reportadas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como DPO o RLHF sobre el reward model.

## Capacidades

- Puntuacion escalar de calidad de respuestas: asigna una recompensa a un par prompt-respuesta, adecuada para ranking y filtrado.
- Modelado de preferencias humanas: entrenado con datos de preferencias anotadas, captura juicios de calidad alineados con evaluadores humanos.
- Evaluacion zero-shot en RewardBench 2: cubre las dimensiones Factuality, Focus, Math, Precise IF y Safety.
- Integracion directa con Transformers: checkpoint estandar sin `trust_remote_code`.
- Uso como componente en RLHF: puede emplearse como reward model en pipelines de optimizacion de politicas.
- Capacidades generativas: no disponible (el modelo esta configurado para clasificacion de secuencia, no para generacion de texto).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- RLHF y optimizacion de politicas: el modelo actua como funcion de recompensa que puntua las respuestas generadas por un modelo de politica durante el entrenamiento, permitiendo aplicar PPO u otros algoritmos de optimizacion con senal de calidad humana.
- Filtrado de datos de entrenamiento: dado un corpus de pares prompt-respuesta, el modelo puntua cada respuesta y permite descartar las de baja calidad antes de usarlas en ajuste supervisado, reduciendo ruido en el dataset.
- Evaluacion automatica de calidad en produccion: en un pipeline de generacion, el reward model puntua las salidas antes de servirlas al usuario, permitiendo rechazar o regenerar respuestas por debajo de un umbral.
- Seleccion de mejores respuestas (best-of-N): se generan N candidatas por prompt y el modelo elige la de mayor puntuacion, una tecnica sencilla y eficaz para mejorar la calidad sin reentrenar el modelo generador.
- Benchmarking interno de modelos: el reward model sirve como juez escalar para comparar versiones de un modelo generador en tareas de factualidad, seguridad o instrucciones precisas, con coste muy inferior a la evaluacion humana.
- Investigacion en alineacion: al ser un checkpoint abierto con licencia Apache-2.0 y entrenado sobre datos publicos, permite reproducir experimentos de modelado de recompensas y estudiar sesgos en las preferencias humanas.
- Moderacion y seguridad: la dimension Safety del modelo (92,7 en RewardBench 2 segun el autor) permite usarlo como filtro complementario para detectar respuestas potencialmente inseguras.

## Benchmarks y rendimiento

Resultados zero-shot reportados por el autor en `allenai/reward-bench-2` con `max_length=2048` y `bfloat16`:

| Modelo | Overall | Factuality | Focus | Math | Precise IF | Safety | Ties |
|---|---|---|---|---|---|---|---|
| Skywork/Skywork-Reward-V2-Qwen3-1.7B (paridad local) | 67,94 | 66,3 | 88,5 | 72,1 | 43,8 | 88,7 | 48,3 |
| axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v1 | 68,82 | 70,5 | 92,5 | 69,4 | 40,6 | 92,7 | 47,1 |

El modelo mejora al base en Overall (+0,88), Factuality (+4,2), Focus (+4,0) y Safety (+4,0), mientras que retrocede en Math (-2,7) y Precise IF (-3,2). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no son aplicables a un reward model.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,5 GB solo para pesos (1,72 mil millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 4 y 6 GB segun longitud de secuencia y batch.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,8 GB para pesos; en 4 bits, aproximadamente 0,9 GB (aunque el autor no publica pesos cuantizados oficiales).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 con batches pequenos; A100, H100 o L40S para throughput alto; RTX 4090, RTX 3090, RTX 4080 o incluso RTX 3060 de 12 GB son suficientes para inferencia en consumer.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 8 GB o mas de VRAM en bfloat16, y en GPUs de 4-6 GB si se cuantiza.
- Opciones de despliegue: Transformers con `AutoModelForSequenceClassification` (metodo oficial documentado); vLLM y TGI para servir a escala; llama.cpp y Ollama solo si se generan pesos GGUF, que no se publican en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall RewardBench 2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v1 | 1,72 B | no disponible | 68,82 | Apache-2.0 | Hugging Face |
| Skywork/Skywork-Reward-V2-Qwen3-1.7B | 1,72 B | no disponible | 67,94 | Apache-2.0 | Hugging Face |
| Modelos de recompensa de mayor tamano (p. ej., variantes de 7-8 B de la familia Skywork-Reward-V2) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base por falta de datos verificables sobre alternativas de la misma categoria en la informacion proporcionada. El modelo de Axiomorph mejora marginalmente al base en Overall y de forma mas clara en Factuality, Focus y Safety, a costa de un pequeno retroceso en Math y Precise IF.

## Limitaciones y advertencias

- Es un reward model, no un modelo generativo: no produce texto, solo puntuaciones escalares; no debe usarse para generacion.
- Riesgo de sobreajuste a los dominios de HelpSteer2 y HelpSteer3: el rendimiento puede degradarse en tareas o idiomas alejados de la distribucion de esos datasets.
- Sesgos de los anotadores humanos: al entrenarse con preferencias humanas, hereda los sesgos presentes en HelpSteer2 y HelpSteer3 (culturales, de estilo, de longitud de respuesta).
- Riesgo de reward hacking: en RLHF, la politica puede aprender a explotar las preferencias del reward model en lugar de mejorar la calidad real; se recomienda combinarlo con verificadores externos.
- Idiomas soportados no declarados: no hay garantia de calidad fuera del ingles, dado que los datasets de entrenamiento son predominantemente en ingles.
- Contexto maximo no documentado: la evaluacion se hizo con `max_length=2048`; no se especifica la ventana nativa del modelo base ni el comportamiento mas alla de ese limite.
- Sin pesos cuantizados oficiales ni pipeline declarado en Hugging Face: la integracion requiere cargar el checkpoint manualmente como `Qwen3ForSequenceClassification`.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar el aviso de licencia y la atribucion a Axiomorph Research y a Skywork.
- Modelo con muy poca traccion (0 descargas, 1 like en el momento de la consulta): no hay validacion independiente de los resultados reportados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-RM-Qwen3-1.7B-v1
- Modelo base: https://huggingface.co/Skywork/Skywork-Reward-V2-Qwen3-1.7B
- Dataset HelpSteer2: https://huggingface.co/datasets/nvidia/HelpSteer2
- Dataset HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Benchmark RewardBench 2: https://huggingface.co/datasets/allenai/reward-bench-2
- Sitio del autor: https://axiomorph-research.org
- Contacto de evaluacion: evals@axiomorph-research.org
