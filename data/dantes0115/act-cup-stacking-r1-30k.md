# dantes0115/act-cup-stacking-r1-30k

## Resumen
`dantes0115/act-cup-stacking-r1-30k` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), publicada en Hugging Face Hub mediante la librería LeRobot. ACT es un método de aprendizaje por imitación que predice bloques cortos de acciones ("action chunks") en lugar de un único paso, lo que reduce el error de compounding y suele lograr tasas de éxito altas en tareas de manipulación aprendidas a partir de datos de teleoperación. El modelo se entrenó sobre el dataset `dantes0115/cup-stacking-r1` para la tarea concreta de apilar vasos.

El checkpoint ocupa 0,2 GB en el repositorio y contiene 51.673.736 parámetros en pesos completos. Se distribuye en formato safetensors, con licencia Apache 2.0 y pipeline declarado `robotics`. No es un modelo de lenguaje: no tiene capacidades generativas de texto, tool calling ni ventana de contexto textual. Es relevante para desarrolladores y equipos de robótica interesados en pipelines de aprendizaje por imitación reproducibles con LeRobot y en políticas listas para ejecutar en robots de bajo coste como SO-100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer codificador-decodificador con tokens de consulta para predecir trozos de acción |
| Parametros totales | 51.673.736 (metadatos de pesos completos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica / no disponible (política de robótica, no LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint LeRobot, repo de 0,2 GB) |

## Arquitectura y entrenamiento
ACT (Action Chunking with Transformers, paper arXiv:2304.13705) usa una arquitectura transformer con un codificador que procesa observaciones (habitualmente imágenes de cámaras e información de estado del robot) y un decodificador con tokens de consulta que emite un chunk de acciones futuras de forma paralela. La predicción por chunks reduce el horizonte efectivo de decisión y mitiga el desajuste acumulado típico de políticas de imitación por paso individual.

El entrenamiento se realizó con LeRobot sobre el dataset de teleoperación `dantes0115/cup-stacking-r1`, orientado a la tarea de apilar vasos. La model card no documenta el número de episodios, frames, configuraciones de cámaras, ni hiperparámetros de entrenamiento (tasa de aprendizaje, número de épocas, aumentación), por lo que esos datos son no disponibles. No se reporta RLHF, DPO ni entrenamiento por refuerzo: es una política de imitación supervisada.

## Capacidades
- Control robótico por imitación: genera secuencias de acciones (chunks) para manipulación física, en concreto para la tarea de apilar vasos del dataset de entrenamiento.
- Operación con observaciones multimodales robotizadas: imágenes de cámara y estado del robot, según el pipeline estándar de ACT en LeRobot.
- Ejecución mediante `lerobot-record` con robots compatibles (la model card muestra el ejemplo `so100_follower`).
- Sin capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling ni agentes multi-paso.
- Sin soporte multilingüe (no aplica).
- Sin modo de pensamiento ni etiquetas think: no es un modelo de razonamiento textual.

## Casos de uso
- Apilado automático de vasos en laboratorio: la política se ejecuta con `lerobot-record` sobre un SO-100 follower para reproducir la tarea de apilado aprendida del dataset cup-stacking-r1.
- Benchmark de políticas de imitación: usar el checkpoint como referencia para comparar variantes de ACT (distinto chunk size, resolución de cámara) en la misma tarea.
- Prototipado rápido en robótica de bajo coste: validar el pipeline LeRobot completo (dataset, entrenamiento, evaluación con prefijo `eval_`) antes de escalar a tareas más complejas.
- Evaluación de reproducibilidad: al estar entrenado con un dataset público y una receta documentada, permite reproducir el entrenamiento desde cero con `lerobot-train --policy.type=act`.
- Integración en demos de manipulación: desplegar una política ligera (0,2 GB) en estaciones con GPU consumer para demostraciones de aprendizaje por imitación.
- Dataset de partida para fine-tuning: reentrenar sobre datos propios de tareas similares partiendo de los pesos publicados o ajustando hiperparámetros de ACT.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de pérdida, ni comparaciones con otras políticas en la tarea de apilado de vasos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 M de parámetros y checkpoint de 0,2 GB, el modelo es muy pequeño y cabe holgadamente en GPU consumer; la VRAM real depende de la resolución de las cámaras de entrada y del tamaño del chunk de acciones.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM (RTX 3050/3060 en adelante) debería ser suficiente en FP32, aunque el dato no está confirmado.
- GPU consumer: compatible por tamaño; sí cabe en GPUs consumer actuales.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`) y el ecosistema LeRobot para entrenamiento y evaluación. No se documenta soporte de vLLM, Ollama, llama.cpp ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `dantes0115/act-cup-stacking-r1-30k` | ACT (imitación) | 51.673.736 | no aplica | no disponible | Apache 2.0 | Hub de Hugging Face |
| Otras políticas ACT en LeRobot Hub | ACT | no disponible | no aplica | no disponible | variable | Hugging Face |
| Políticas diffusion policy (LeRobot) | Diffusion Policy | no disponible | no aplica | no disponible | variable | Hugging Face |
| Políticas VLA (p. ej. familias tipo SmolVLA/OpenVLA) | Transformer multimodal | no disponible en la ficha | no aplica | no disponible | variable | Hugging Face |

No se dispone en la información proporcionada de métricas comparativas publicadas frente a estos modelos; la comparación se limita a la categoría y a la disponibilidad.

## Limitaciones y advertencias
- Es una política específica de tarea: generaliza mal fuera de la distribución de `cup-stacking-r1` (objetos, iluminación, posiciones de cámara o robot distintas).
- Depende de la configuración hardware y de cámaras usada en el dataset de entrenamiento; cambios de calibración o de robot pueden degradar el rendimiento.
- Riesgo de acumulación de error si se ejecuta durante episodios largos o ante oclusiones; ACT mitiga pero no elimina el problema.
- No tiene capacidades lingüísticas ni de razonamiento; cualquier uso fuera de control robótico no es válido.
- No se documentan sesgos, límites de contexto ni evaluación de seguridad física; para uso en producción con robots reales se requiere validación propia de seguridad y límites de par/fuerza.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; no hay restricciones adicionales documentadas en la model card.
- No hay descargas ni likes registrados en el momento de la consulta; el modelo es reciente (creado el 25 de diciembre de 2026) y no cuenta con validación de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/dantes0115/act-cup-stacking-r1-30k
- Dataset: https://huggingface.co/datasets/dantes0115/cup-stacking-r1
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
