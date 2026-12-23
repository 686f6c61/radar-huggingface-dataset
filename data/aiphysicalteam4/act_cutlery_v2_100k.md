# AIphysicalteam4/act_cutlery_v2_100k

## Resumen

`act_cutlery_v2_100k` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación publicado en el paper arXiv 2304.13705. El modelo lo ha entrenado el usuario AIphysicalteam4 y se distribuye a través del Hub de Hugging Face con la librería LeRobot. Su propósito es controlar un brazo robótico (el ejemplo de la model card usa `so100_follower`) para tareas de manipulación y colocación de cubiertos, aprendiendo de datos de teleoperación en lugar de programación explícita.

El modelo se ha entrenado sobre el dataset `AIphysicalteam4/Cutlery_Arrangement` (rama v2, 272 episodios, commit dfb8f9d) y cuenta con 51.673.736 parámetros según los metadatos del Hub, con un tamaño de repositorio de 1,0 GB. La relevancia de ACT radica en que predice bloques cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora las tasas de éxito en tareas de imitación con datos limitados.

Es un modelo de nicho, con 45 descargas y 0 likes en el momento de la consulta, orientado a experimentación en robótica de escritorio y no a aplicaciones de lenguaje general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Action Chunking (ACT), aprendizaje por imitación |
| Parámetros totales | 51.673.736 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de robótica, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones futuras en lugar de una única acción por paso. La arquitectura combina un codificador de observaciones (imágenes de cámara y estado del robot) con un transformer que genera los chunks de acción, y se entrena con datos de teleoperación. El paper de referencia es arXiv 2304.13705.

El entrenamiento se ha realizado con LeRobot sobre el dataset `AIphysicalteam4/Cutlery_Arrangement`, rama v2, con 272 episodios (commit dfb8f9d). No se dispone de información sobre el número total de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplican en este tipo de política). Tampoco se detallan innovaciones adicionales más allá del propio mecanismo de action chunking.

## Capacidades

- Control robótico por imitación para tareas de manipulación y colocación de cubiertos.
- Predicción de chunks de acción (varias acciones por inferencia) para reducir el error acumulado.
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) e inferencia/evaluación (`lerobot-record`).
- Compatible con robots tipo `so100_follower` según el ejemplo de la model card.
- No es un modelo de lenguaje: no soporta generación de texto, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni capacidades de audio.

## Casos de uso

- Automatización de colocación de cubiertos en entornos de laboratorio: el modelo ejecuta la política aprendida para disponer cubiertos sobre una superficie, usando el dataset de 272 episodios como referencia de comportamiento.
- Investigación en aprendizaje por imitación: sirve como checkpoint base para comparar variantes de ACT, ajustar hiperparámetros o evaluar el efecto del action chunking frente a políticas paso a paso.
- Evaluación reproducida con LeRobot: mediante `lerobot-record` con `--policy.path` apuntando al checkpoint y `--episodes=10`, se puede medir la tasa de éxito en el robot `so100_follower`.
- Reentrenamiento desde cero: la model card documenta el comando `lerobot-train` con `--policy.type=act` para reproducir el entrenamiento sobre el dataset `Cutlery_Arrangement`.
- Prototipado de pipelines de robótica de escritorio: útil para validar la integración entre el Hub de Hugging Face, LeRobot y un brazo robótico de bajo coste antes de escalar a tareas más complejas.
- Benchmark interno de políticas de manipulación: al ser un checkpoint pequeño (51,7 M de parámetros) y con licencia Apache 2.0, se puede usar como línea base en comparativas de políticas de imitación en tareas de organización de objetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros el modelo es pequeño y previsiblemente cabe en GPUs de consumo, pero no se confirma el dato.
- GPU recomendadas: no disponible. La model card solo indica `--policy.device=cuda` como ejemplo de entrenamiento.
- Cabe en GPU de consumo: no confirmado explícitamente, aunque el tamaño de parámetros lo hace plausible.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento y `lerobot-record` para inferencia/evaluación). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia conceptual, el propio paper de ACT (arXiv 2304.13705) compara el método con políticas de imitación previas, pero no se incluyen aquí datos numéricos de dicha comparativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_cutlery_v2_100k | 51.673.736 | no aplica | no disponible | Apache 2.0 | Hub de HF (LeRobot) |
| Alternativas ACT | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de robótica específico para la tarea de colocación de cubiertos; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Entrenado con solo 272 episodios de teleoperación, lo que limita la robustez ante variaciones de entorno, iluminación u objetos no vistos.
- Riesgo de fallo por distribución fuera de dominio: cambios en la posición inicial, el tipo de cubierto o la cámara pueden degradar la política.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento simbólico ni multilingüismo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del dataset `Cutlery_Arrangement`, cuya licencia y condiciones no se detallan en la información disponible.
- No se han publicado benchmarks ni métricas de tasa de éxito, por lo que no hay evidencia cuantitativa de rendimiento en la información proporcionada.
- El modelo tiene muy poca tracción (45 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no hay validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/AIphysicalteam4/act_cutlery_v2_100k
- Dataset: https://huggingface.co/datasets/AIphysicalteam4/Cutlery_Arrangement
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv 2304.13705)
- LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
