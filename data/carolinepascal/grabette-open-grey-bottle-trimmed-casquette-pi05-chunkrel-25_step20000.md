# CarolinePascal/grabette-open-grey-bottle-trimmed-casquette-pi05-chunkrel-25_step20000

## Resumen

Este repositorio contiene una política de robótica (policy) denominada `pi05`, un modelo de visión-lenguaje-acción (VLA) desarrollado originalmente por Physical Intelligence y adaptado para su uso en el ecosistema LeRobot de Hugging Face. En concreto, se trata de un fine-tuning del modelo base `lerobot/pi05_base` sobre un dataset propio de demostraciones de robot, orientado a una única tarea de manipulación: abrir una botella gris. El modelo consume tres flujos de vídeo de cámaras y un vector de estado del robot, y produce un vector de acciones de 16 dimensiones.

La relevancia de esta ficha es acotada: no es un modelo de lenguaje generalista, sino un artefacto de investigación reproducible que ilustra el flujo de trabajo de imitación (imitation learning) en LeRobot. El modelo tiene 4.143.404.816 parámetros (aproximadamente 4,14 mil millones) según los pesos en safetensors, y el repositorio ocupa 489,7 GB, un tamaño desproporcionado respecto al número de parámetros que sugiere la presencia de múltiples checkpoints o artefactos de entrenamiento.

La licencia es Apache 2.0 y la arquitectura subyacente es la de π₀.₅, que evoluciona el modelo π₀ para generalizar a entornos no vistos durante el entrenamiento. No obstante, este checkpoint concreto está especializado en una tarea muy concreta y no debe confundirse con el modelo base generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA), basada en π₀.₅ (Pi05) de Physical Intelligence; implementación LeRobot adaptada de OpenPI |
| Parametros totales | 4.143.404.816 (≈4,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural de forma general; la tarea se especifica mediante una instrucción textual fija) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `grabette` |
| Cámaras de entrada | `left_cam0`, `right_cam0`, `casquette` |
| Entrada visual | 3 × (3, 360, 480) |
| Entrada de estado | `observation.state` de forma (4,) |
| Salida de acción | `action` de forma (16,) |
| Dataset de entrenamiento | `local/open-grey-bottle-trimmed-casquette_act_graspproj_480x360` |
| Episodios / frames | 99 episodios / 23.695 frames a 30 FPS |
| Tarea | "open the grey bottle" |
| Pasos de entrenamiento | 20.000 |
| Tamaño del repositorio | 489,7 GB |
| Librería | lerobot |
| Modelo base | lerobot/pi05_base |

## Arquitectura y entrenamiento

La arquitectura es un modelo de visión-lenguaje-acción (VLA) de la familia π₀.₅, que combina un codificador visual (procesa tres cámaras de 360×480 píxeles) con un componente de lenguaje y un cabezal de acciones que emite un vector de 16 dimensiones. El modelo se inicializa desde `lerobot/pi05_base`, un checkpoint preentrenado de propósito general, y se ajusta finamente sobre demostraciones de una única tarea. La implementación proviene de OpenPI (el repositorio abierto de Physical Intelligence) y se ejecuta dentro del framework LeRobot.

El entrenamiento se realizó con 20.000 pasos, batch size de 16, optimizador AdamW y learning rate de 2,5e-05, con semilla 1000, usando LeRobot 0.6.1. El dataset consta de 99 episodios y 23.695 frames a 30 FPS, todos correspondientes a la tarea "open the grey bottle". No se especifica en la información disponible si hubo RLHF, DPO ni detalles sobre la composición del preentrenamiento del modelo base. Tampoco se documentan innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.) más allá de la propia naturaleza VLA del modelo.

## Capacidades

- Control robótico de manipulación: genera acciones de 16 dimensiones a partir de observaciones multimodales (tres cámaras + estado del robot).
- Percepción visual multi-cámara: procesa simultáneamente tres flujos de imagen de 360×480 píxeles.
- Ejecución de una tarea específica de manipulación: abrir una botella gris ("open the grey bottle").
- Condicionamiento por instrucción textual: la tarea se pasa como cadena de texto en el comando de rollout.
- Integración con el ecosistema LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, matemáticas, código ni multilingüismo, ya que no es un modelo de lenguaje de propósito general.

## Casos de uso

- Investigación en imitación robótica: sirve como ejemplo reproducible de fine-tuning de un VLA sobre un dataset propio, útil para estudiar el flujo completo de LeRobot (grabación, entrenamiento, rollout).
- Reproducción de experimentos: permite replicar el entrenamiento con los hiperparámetros documentados (20.000 pasos, batch 16, lr 2,5e-05) y comparar resultados.
- Benchmark de políticas VLA: puede usarse como línea base especializada en una tarea concreta para comparar con otras políticas entrenadas sobre el mismo dataset.
- Demostración de manipulación con robot `grabette`: ejecuta la tarea de abrir la botella en un robot físico del mismo tipo, siempre que las cámaras y el puerto se configuren correctamente.
- Docencia y formación: ilustra de forma práctica cómo se estructura una policy en LeRobot (entradas visuales, estado, salida de acción) para quienes aprenden robótica de imitación.
- Punto de partida para nuevos fine-tunings: al derivar de `pi05_base`, puede servir como inicialización para tareas similares de manipulación con el mismo robot y configuración de cámaras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4,14 mil millones de parámetros, una estimación orientativa en fp16 rondaría los 8-9 GB solo para pesos, pero no hay dato confirmado.
- GPU recomendadas: no disponible. El comando de rollout usa `--policy.device=cuda` de forma genérica.
- ¿Cabe en GPU de consumo? No confirmado; por el número de parámetros podría ser viable en GPUs de consumo con suficiente VRAM, pero no hay validación documentada.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi05 fine-tuned) | ≈4,14 mil M | no disponible | Abrir botella gris (tarea única) | Apache 2.0 | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista (base) | Apache 2.0 (según repo base) | Hugging Face |
| Políticas ACT de LeRobot | no disponible | no disponible | Imitación robótica (varía) | varía | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente para la tarea "open the grey bottle" con un robot `grabette` y una configuración de cámaras concreta; no generaliza a otras tareas ni objetos.
- Sin evaluación publicada: no hay métricas de éxito en robot real, por lo que se desconoce su fiabilidad.
- Dependencia de hardware: requiere el robot `grabette`, tres cámaras con los nombres exactos (`left_cam0`, `right_cam0`, `casquette`) y un puerto serie específico; cualquier desviación invalida el uso.
- Dataset pequeño: 99 episodios y 23.695 frames son una base limitada, lo que puede provocar sobreajuste y escasa robustez ante cambios de iluminación, posición u objetos distractores.
- Idiomas: no disponible; la instrucción textual es fija y en inglés ("open the grey bottle").
- Tamaño del repositorio: 489,7 GB es un volumen elevado que puede dificultar la descarga y el almacenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos subyacentes pueden tener sus propias condiciones que conviene verificar.
- Riesgo de alucinación: no aplica en el sentido de lenguaje natural, pero sí existe riesgo de acciones erróneas o inseguras en el robot físico; se recomienda supervisión y parada de emergencia.

## Enlaces

- Hugging Face: https://huggingface.co/CarolinePascal/grabette-open-grey-bottle-trimmed-casquette-pi05-chunkrel-25_step20000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/local/open-grey-bottle-trimmed-casquette_act_graspproj_480x360
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía LeRobot pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
