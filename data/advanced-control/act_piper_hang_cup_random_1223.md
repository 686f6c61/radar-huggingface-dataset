# advanced-control/act_piper_hang_cup_random_1223

## Resumen

`advanced-control/act_piper_hang_cup_random_1223` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. Lo publica el usuario `advanced-control` en el Hub de Hugging Face, entrenado y empaquetado con la librería LeRobot de Hugging Face.

El modelo resuelve una tarea concreta de manipulación: colgar una taza en un perchero o soporte ("hang cup"), a partir de observaciones compuestas por el estado articular del robot y tres cámaras (mano, pecho y vista superior). Se entrenó con 100 episodios de teleoperación (54.718 fotogramas a 15 FPS) del dataset `advanced-control/piper_hang_cup_random_1223`, lo que lo convierte en un ejemplo de política de imitación de nicho, no en un modelo de lenguaje.

Su relevancia es práctica: muestra el flujo completo de LeRobot para entrenar y desplegar una política ACT en un robot real, con pesos en safetensors y un script de rollout listo para usar. El repositorio ocupa 0,2 GB y declara 51.670.663 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por imitación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación publicado en el paper arXiv:2304.13705. La política consume observaciones multimodales (estado articular de 7 dimensiones y tres imágenes RGB de 3x360x640 procedentes de las cámaras `camera_hand`, `camera_chest` y `camera_top`) y produce un vector de acción de 7 dimensiones. En lugar de predecir una acción por paso, el modelo predice un "chunk" de acciones futuras, lo que reduce el error de compounding y mejora la estabilidad del control.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_hang_cup_random_1223`: 100 episodios, 54.718 fotogramas a 15 FPS, tarea etiquetada como "task". La configuración registrada es de 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni datos adicionales fuera del dataset citado.

## Capacidades

- Control robótico por imitación para la tarea "hang cup" (colgar una taza).
- Predicción de chunks de acciones de 7 dimensiones a partir de estado articular e imágenes.
- Fusión de tres vistas de cámara (mano, pecho y superior) en una única política.
- Ejecución en robot real mediante `lerobot-rollout` con la estrategia `base`.
- Reentrenamiento y ajuste con `lerobot-train` usando el mismo pipeline.
- No soporta generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Automatización de una tarea de pick-and-place específica: la política ejecuta la secuencia de colgar una taza en un soporte a partir de las tres cámaras y el estado articular, adecuada para celdas de trabajo donde la tarea está acotada y se ha teleoperado previamente.
- Prototipado rápido de robots manipuladores: sirve como punto de partida para validar el pipeline de LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas más complejas.
- Investigación en aprendizaje por imitación: permite reproducir el método ACT con una configuración concreta (100k pasos, batch 8, lr 1e-5) y comparar curvas de éxito frente a otras políticas.
- Benchmark interno de hardware robótico: al fijar la tarea y el dataset, se puede usar para medir latencia de inferencia y tasa de éxito en distintas GPUs o configuraciones de cámara.
- Base para fine-tuning con datos propios: el checkpoint se puede reentrenar con `lerobot-train` sobre un dataset ampliado del mismo robot Piper para mejorar la generalización a posiciones aleatorias de la taza.
- Demostración docente de robótica con IA: el repositorio incluye comandos de rollout y entrenamiento que permiten montar una práctica completa de imitación en un laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y tres imágenes de 360x640, el modelo es pequeño y cabe holgadamente en GPUs de consumo, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el ejemplo de entrenamiento usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de parámetros, aunque no hay confirmación en la model card.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| advanced-control/act_piper_hang_cup_random_1223 | 51,67 M | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face Hub |
| Otras políticas ACT de LeRobot | no disponible | no aplica | no disponible | habitualmente apache-2.0 | Hugging Face Hub |
| Políticas Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face Hub |

No se dispone de datos comparativos concretos (parámetros, contexto ni métricas) de modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Sin resultados de evaluación publicados: no hay tasa de éxito medida en robot real, por lo que el rendimiento en producción es desconocido.
- Especialización extrema: la política está entrenada para una única tarea ("hang cup") y un robot concreto (Piper), con tres cámaras y un espacio de acciones de 7 dimensiones; no generaliza a otras tareas ni configuraciones sin reentrenamiento.
- Dependencia de las cámaras: los nombres y resoluciones de cámara (`camera_hand`, `camera_chest`, `camera_top`, 3x360x640) deben coincidir con los de entrenamiento; cambios de iluminación, posición de objetos o distractores pueden degradar el comportamiento.
- Dataset pequeño: 100 episodios y 54.718 fotogramas a 15 FPS limitan la cobertura de variaciones; la model card sugiere que la tarea se grabó con posiciones aleatorias, pero no cuantifica la diversidad.
- Riesgo de alucinación en el sentido de acciones incorrectas: como toda política de imitación, puede producir trayectorias fuera de distribución ante entradas no vistas.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin información sobre sesgos, idiomas ni cuantizaciones, al no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_hang_cup_random_1223
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_hang_cup_random_1223
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_hang_cup_random_1223
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
