# Haku-2004/act_is45e_c50_pred_20

## Resumen

`act_is45e_c50_pred_20` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación publicado en el paper arXiv:2304.13705 que predice bloques cortos de acciones en lugar de pasos individuales. El modelo lo ha entrenado y publicado el usuario Haku-2004 utilizando LeRobot, la librería de robótica de Hugging Face, sobre el dataset `Haku-2004/i_4seg`.

La política está pensada para control robótico de imitación: se entrena con datos de teleoperación y ejecuta tareas manipulativas prediciendo secuencias de acciones (chunks) que reducen el error de acumulación típico de los enfoques paso a paso. El repositorio ocupa 0,2 GB y contiene 51.621.514 parámetros en formato safetensors, lo que lo hace ligero y desplegable en GPUs de consumo.

Es relevante porque ejemplifica el flujo estándar de LeRobot para publicar políticas entrenadas listas para evaluar con `lerobot-record`, con licencia Apache 2.0 y sin dependencias de infraestructura pesada. No obstante, se trata de un checkpoint experimental con 0 descargas y 0 likes, sin métricas de éxito publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acciones |
| Parametros totales | 51.621.514 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un mecanismo de *action chunking*: en lugar de predecir una acción por paso de control, el modelo predice un chunk de acciones futuras, lo que mejora la estabilidad y la tasa de éxito en tareas de manipulación. El paper original (arXiv:2304.13705) describe el entrenamiento con datos de teleoperación y el uso de una pérdida de reconstrucción sobre las acciones objetivo.

En este caso concreto, el modelo se ha entrenado con LeRobot sobre el dataset `Haku-2004/i_4seg` mediante el comando `lerobot-train --policy.type=act`. No se dispone de información sobre el número de episodios, el robot utilizado, la composición del dataset ni si hubo aumentos de datos o ajustes de hiperparámetros. El nombre del repositorio (`is45e_c50_pred_20`) sugiere una configuración concreta de experimento (posiblemente 45 episodios, chunk size 50 y horizonte de predicción 20), pero no hay documentación que lo confirme.

## Capacidades

- Control robótico por imitación: genera chunks de acciones a partir de observaciones visuales y de estado.
- Ejecución de tareas manipulativas aprendidas de datos de teleoperación.
- Integración nativa con el ecosistema LeRobot (`lerobot-train`, `lerobot-record`).
- Compatible con robots tipo `so100_follower` según el ejemplo de la model card.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general ni tool calling: es una política de control, no un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni capacidades multilingües.

## Casos de uso

- Manipulación de objetos en laboratorio: la política predice chunks de acciones que se envían al robot `so100_follower` para tareas de pick-and-place aprendidas por teleoperación; el chunking reduce la deriva acumulada frente a políticas paso a paso.
- Evaluación reproducible de políticas: con `lerobot-record --policy.path=Haku-2004/act_is45e_c50_pred_20 --episodes=10` se puede medir la tasa de éxito del checkpoint sobre el entorno real sin reentrenar.
- Punto de partida para fine-tuning: al tener 51,6 M de parámetros y licencia Apache 2.0, sirve como inicialización para nuevos datasets de manipulación en el mismo robot.
- Prototipado de pipelines de imitación: útil para validar el flujo completo de LeRobot (dataset, entrenamiento, grabación de evaluación) antes de escalar a datasets mayores.
- Investigación en action chunking: permite reproducir y comparar variantes de ACT con distinto tamaño de chunk y horizonte de predicción.
- Despliegue en estaciones de bajo coste: al ocupar 0,2 GB y tener 51,6 M de parámetros, cabe en GPUs de consumo para inferencia en tiempo real de control robótico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, curvas de entrenamiento ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,6 M de parámetros en fp32 el peso ocupa aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (el comando de entrenamiento de ejemplo usa `--policy.device=cuda`); no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4070, RTX 4090 y similares, dado el tamaño reducido del checkpoint.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de checkpoints locales o del Hub.
- Latencia y throughput estimados: no disponibles; dependen del robot, la frecuencia de control y el hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Haku-2004/act_is45e_c50_pred_20` | 51,6 M | no aplica | no disponible | Apache 2.0 | Hub de Hugging Face (0 descargas) |
| ACT original (paper arXiv:2304.13705) | no disponible | no aplica | tasas de éxito publicadas en el paper | no disponible | código de referencia |
| Políticas LeRobot publicadas (p. ej. diffusion policy, pi0) | variable | no aplica | variable según dataset | variable | Hub de Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Checkpoint experimental con 0 descargas y 0 likes: no hay evidencia pública de que la política funcione correctamente en el robot objetivo.
- No se documenta el dataset de entrenamiento (`Haku-2004/i_4seg`) ni el robot utilizado, lo que impide evaluar la generalización.
- Riesgo de sobreajuste al entorno de teleoperación: las políticas de imitación suelen degradarse ante cambios de iluminación, posición de cámara u objetos.
- Sin métricas de éxito publicadas: no se puede afirmar que supere a una política base.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe verificar que el dataset de entrenamiento no imponga restricciones adicionales.
- No es un modelo de lenguaje: no debe usarse para tareas de texto, código o razonamiento.
- El nombre del repositorio sugiere una configuración concreta de hiperparámetros, pero no está documentada; conviene revisar el config del checkpoint antes de reutilizarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Haku-2004/act_is45e_c50_pred_20
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset: https://huggingface.co/datasets/Haku-2004/i_4seg
