# kavin734/onehandedact

## Resumen

`kavin734/onehandedact` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice bloques cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario kavin734 en Hugging Face y se ha entrenado con la librería LeRobot de Hugging Face sobre un dataset propio de teleoperación (`kavin734/onehandedsort`) con 148 episodios y 40.039 fotogramas a 30 FPS.

La política está especializada en una única tarea, "pick up the cube", con un robot de tipo `specialist` y dos cámaras (`right` y `overview`). Consume el estado del robot (vector de 8 dimensiones) y dos imágenes de 360x360 píxeles, y produce un vector de acción de 8 dimensiones. Con 51,67 millones de parámetros y un repositorio de 0,2 GB, es un modelo pequeño pensado para ejecutarse en hardware local conectado al robot, no para inferencia en la nube.

Su relevancia es práctica: ilustra el flujo completo de LeRobot para entrenar y desplegar políticas de imitación con ACT, y sirve como referencia reproducible para quienes quieran replicar el pipeline con sus propios datos de teleoperación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parámetros totales | 51.672.712 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de robótica, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Tipo de robot | specialist |
| Cámaras | right, overview |
| Entrada `observation.state` | STATE, forma (8,) |
| Entrada `observation.images.right` | VISUAL, forma (3, 360, 360) |
| Entrada `observation.images.overview` | VISUAL, forma (3, 360, 360) |
| Salida `action` | ACTION, forma (8,) |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers), descrito en el paper arXiv:2304.13705, es un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de una sola acción por paso. La arquitectura combina un codificador visual con un transformer que modela la secuencia de acciones, lo que reduce el error de acumulación típico de las políticas paso a paso y suele mejorar las tasas de éxito en tareas de manipulación.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `kavin734/onehandedsort`: 148 episodios, 40.039 fotogramas a 30 FPS, tarea "pick up the cube". La configuración registrada es de 60.000 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el número total de tokens ni composición de datos adicional, ni si hubo etapas de RLHF o DPO (no aplica en este tipo de política).

## Capacidades

- Control robótico por imitación para la tarea "pick up the cube" con un robot de tipo `specialist`.
- Predicción de chunks de acción de 8 dimensiones a partir de estado propioceptivo y dos vistas de cámara.
- Fusión de dos flujos visuales (`right` y `overview`) de 360x360 píxeles con el estado del robot.
- Ejecución en bucle cerrado mediante `lerobot-rollout` con estrategia `base`.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbólico, no soporta tool calling ni agentes multi-paso.
- No dispone de capacidades multilingües, visión general, audio ni modo de pensamiento.

## Casos de uso

- Recogida de cubos en laboratorio: la política ejecuta la tarea "pick up the cube" sobre un robot `specialist` con las cámaras `right` y `overview`, usando `lerobot-rollout --strategy.type=base` para validar el comportamiento en bucle cerrado durante una duración fija (por ejemplo, 60 segundos).
- Base para reentrenamiento con datos propios: el repositorio sirve como plantilla para lanzar `lerobot-train --policy.type=act` sobre un dataset nuevo y comparar curvas de entrenamiento con la configuración de referencia (60.000 pasos, batch 32, lr 1e-05).
- Banco de pruebas de pipelines de imitación: útil para verificar la instalación de LeRobot, la calibración de cámaras y el emparejamiento de claves de observación (`observation.images.right`, `observation.images.overview`) antes de escalar a tareas más complejas.
- Docencia y formación en robótica: ejemplo reproducible y de tamaño reducido (0,2 GB, 51,7 M de parámetros) para explicar el ciclo completo de teleoperación, grabación, entrenamiento y despliegue con ACT.
- Evaluación comparativa de políticas: punto de partida para medir tasas de éxito frente a variantes como Diffusion Policy o políticas basadas en VLA, siempre que se documenten los ensayos reales (el modelo aún no publica resultados).
- Integración en celdas de manipulación de un solo brazo: al consumir un estado de 8 dimensiones y emitir una acción de 8 dimensiones, encaja en configuraciones de brazo con pinza y sensores adicionales sin requerir cambios en la interfaz de observación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño (51,7 M de parámetros y 0,2 GB de pesos), es razonable esperar que quepa en GPUs de consumo, pero no hay cifra oficial.
- GPU recomendadas: no disponible. El comando de entrenamiento de referencia usa `--policy.device=cuda`, lo que implica que el entrenamiento se pensó para GPU NVIDIA; no se especifica modelo concreto.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de pesos, aunque no está confirmado en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=kavin734/onehandedact`); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La model card solo fija la tasa de captura del dataset en 30 FPS, sin cifras de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas de robótica (por ejemplo, Diffusion Policy u otras políticas ACT de LeRobot) ni datos de rendimiento que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para la tarea "pick up the cube" y el tipo de robot `specialist`; no se espera que generalice a otras tareas, objetos o morfologías.
- Sin resultados de evaluación: la model card declara que no hay ensayos en robot real publicados, por lo que la tasa de éxito es desconocida.
- Dependencia de las cámaras: las claves de observación (`observation.images.right`, `observation.images.overview`) y sus resoluciones (360x360) deben coincidir exactamente con las usadas en el entrenamiento; cualquier cambio en nombres, índices o resolución invalida la política.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda sin marco legal claro y conviene contactar con el autor antes de integrarlo en producción.
- Dataset pequeño: 148 episodios y 40.039 fotogramas son una base reducida; es probable que la política sea sensible a cambios de iluminación, posiciones de objeto o distractores.
- Sin cuantizaciones documentadas: no se ofrecen versiones GGUF, ONNX ni cuantizadas, lo que limita el despliegue en hardware sin CUDA.
- Sesgos conocidos: no disponibles en la documentación; al ser un modelo de imitación, heredará los sesgos y la variabilidad de las demostraciones de teleoperación.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento; se recomienda supervisión humana y límites de seguridad en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/onehandedact
- Dataset de entrenamiento: https://huggingface.co/datasets/kavin734/onehandedsort
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kavin734/onehandedsort
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
