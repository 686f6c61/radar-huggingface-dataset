# MakinoKF/rebot_pick_bolt_on_scale_dataset_20261202_141258_act-policy-v1

## Resumen

Este repositorio contiene una política de imitación entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales. El modelo ha sido desarrollado por el usuario MakinoKF y publicado en Hugging Face Hub mediante la librería LeRobot de Hugging Face. Su propósito es controlar un brazo robótico de tipo `rebot_b601_follower` para ejecutar la tarea concreta de recoger un tornillo ("pick the bolt"), a partir de observaciones visuales de dos cámaras y del estado propioceptivo del robot.

Se trata de una política especializada y de ámbito reducido, no de un modelo de lenguaje general. Cuenta con 51.670.663 parámetros totales almacenados en formato safetensors, un tamaño de repositorio de 0,2 GB y una licencia Apache 2.0. El modelo consume dos flujos de imagen de 480x640 píxeles (cámaras `top` y `left`) junto con un vector de estado de 7 dimensiones, y produce un vector de acción de 7 dimensiones. Su relevancia radica en que ejemplifica el flujo completo de LeRobot para entrenar y desplegar políticas robóticas reales con hardware asequible.

La política fue entrenada sobre un dataset propio de 40 episodios y 12.712 fotogramas a 30 FPS, durante 30.000 pasos con batch de 32. Es un artefacto de investigación reproducible más que un modelo listo para producción general, y su utilidad está acotada a la tarea y al robot para los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no aplica; salida de acciones robóticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | rebot_b601_follower |
| Camaras | top, left (3, 480, 640) |
| Entrada de estado | observation.state (7,) |
| Salida de accion | action (7,) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en transformers que, en lugar de predecir una única acción por paso de tiempo, predice un chunk de acciones futuras. Esto reduce el error de acumulación y mejora la estabilidad del control en tareas de manipulación. El modelo integra un codificador visual que procesa las dos cámaras (`top` y `left`) a resolución 480x640, junto con el estado propioceptivo del robot de 7 dimensiones, y un decodificador que emite el vector de acción de 7 dimensiones. La innovación principal del método es el chunking de acciones combinado con un esquema de entrenamiento tipo comportamiento clonado sobre datos de teleoperación.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `MakinoKF/rebot_pick_bolt_on_scale_dataset_20261202_141258`, compuesto por 40 episodios y 12.712 fotogramas a 30 FPS, todos ellos de la tarea "pick the bolt". La configuración fue de 30.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni técnicas de refuerzo; se trata de aprendizaje supervisado puro a partir de demostraciones.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 7 dimensiones para el brazo `rebot_b601_follower`.
- Percepción visual multimodal: procesa simultáneamente dos cámaras RGB a 480x640.
- Aprendizaje por imitación: reproduce la tarea "pick the bolt" a partir de demostraciones teleoperadas.
- Predicción de chunks de acciones para control más estable que la predicción paso a paso.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: la política ejecuta la recogida de tornillos sobre una balanza, adecuada para tareas repetitivas de alimentación de componentes en un puesto de ensamblaje.
- Prototipado rápido de políticas robóticas: sirve como plantilla reproducible para entrenar políticas ACT con LeRobot sobre nuevos datasets y hardware similar.
- Investigación en aprendizaje por imitación: útil para estudiar el efecto del chunking de acciones, el número de episodios y la configuración de cámaras en la tasa de éxito.
- Docencia y formación en robótica: ejemplo completo y ligero (0,2 GB) para enseñar el flujo de teleoperación, entrenamiento y despliegue con LeRobot.
- Benchmark interno de hardware: permite comparar el comportamiento del brazo `rebot_b601_follower` frente a otros brazos de bajo coste en la misma tarea.
- Base para fine-tuning: al ser Apache 2.0, puede reentrenarse sobre datasets propios para tareas de manipulación relacionadas, como insertar o atornillar piezas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real (trials, éxitos y tasa de éxito).

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 51,7 M de parámetros y pesos en safetensors, el modelo ocupa del orden de 0,2 GB, por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se ha entrenado con `--policy.device=cuda`, por lo que se recomienda una GPU NVIDIA (RTX 3060 o superior) para entrenamiento.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo (RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` para ejecución en robot real, y `lerobot-train` para reentrenamiento. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; dependen del robot, las cámaras y el hardware de control. El dataset se grabó a 30 FPS, lo que sugiere un ciclo de control compatible con esa frecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MakinoKF ACT (este) | 51,7 M | no aplica | pick the bolt (rebot_b601_follower) | Apache 2.0 | Hugging Face Hub |
| Políticas ACT de LeRobot (generales) | variable | no aplica | manipulación variada | Apache 2.0 | Hugging Face Hub |
| Diffusion Policy (referencia) | variable | no aplica | manipulación por difusión | variable | Hugging Face Hub |
| VLA generalistas (p. ej. OpenVLA) | miles de millones | sí | manipulación instruida por lenguaje | variable | Hugging Face Hub |

No se dispone de datos de rendimiento comparativos en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: solo está entrenado para la tarea "pick the bolt" y el robot `rebot_b601_follower`; no generaliza a otras tareas, objetos o brazos sin reentrenamiento.
- Dataset reducido: 40 episodios y 12.712 fotogramas son una base pequeña, lo que aumenta el riesgo de sobreajuste a posiciones, iluminación y configuraciones concretas.
- Sin evaluación publicada: no hay tasa de éxito reportada en robot real, por lo que no puede afirmarse su fiabilidad en producción.
- Dependencia de las cámaras: los nombres e índices de cámara deben coincidir con las claves de observación (`observation.images.top`, `observation.images.left`); un cambio de montaje o calibración degrada el rendimiento.
- Sesgos y alucinación: no aplican en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones erráticas ante distribuciones de entrada no vistas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el modelo en el entorno real antes de desplegarlo.
- Reproducibilidad: el dataset y el código de entrenamiento están vinculados a LeRobot 0.6.0, por lo que cambios de versión pueden afectar a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_bolt_on_scale_dataset_20261202_141258_act-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_pick_bolt_on_scale_dataset_20261202_141258
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_pick_bolt_on_scale_dataset_20261202_141258
