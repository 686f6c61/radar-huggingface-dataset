# advanced-control/act_piper_pick_sinkcup_1208

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición acumulado en tareas de manipulación robótica. Este repositorio concreto, `advanced-control/act_piper_pick_sinkcup_1208`, es una política entrenada con LeRobot sobre un robot Piper para la tarea de recoger un vaso de la pila (pick sinkcup), publicada por el usuario `advanced-control` bajo licencia Apache 2.0.

El modelo tiene 51.670.663 parámetros y consume tres flujos de cámara (mano, pecho y vista superior) a resolución 360x640, además del estado articular de 7 dimensiones, produciendo una acción de 7 dimensiones. Se entrenó durante 100.000 pasos con batch de 8, optimizador AdamW y learning rate de 1e-5 sobre un dataset de 100 episodios y 42.501 frames grabados a 15 FPS.

Es relevante como ejemplo práctico de política de imitación lista para desplegar en un robot de bajo coste, pero conviene señalar que no incluye resultados de evaluación en robot real y que su dataset es muy reducido y específico de una única tarea, lo que limita su generalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana temporal fijada por la configuración de ACT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer que combina un backbone visual (procesa las tres cámaras de 3x360x640) con un codificador del estado y un decodificador que genera un chunk de acciones de dimensión 7. La innovación principal del método es predecir secuencias de acciones en lugar de acciones individuales, lo que mitiga el problema de acumulación de error típico de las políticas de imitación paso a paso, y el uso de una pérdida de reconstrucción tipo CVAE sobre el chunk.

El entrenamiento se realizó con LeRobot 0.6.1 durante 100.000 pasos, batch size 8, AdamW con learning rate 1e-5 y semilla 1000, sobre el dataset `advanced-control/piper_pick_sinkcup_1208`: 100 episodios, 42.501 frames a 15 FPS, con una única tarea etiquetada genéricamente como "task". No se documenta composición del dataset, aumentos de datos ni etapas de RLHF/DPO (no aplicables en este paradigma).

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 7 dimensiones (típicamente 6 articulaciones más pinza) a partir de observaciones visuales y de estado.
- Percepción multimodal: integra tres vistas de cámara (mano, pecho, superior) para localizar el objeto y planificar el agarre.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de teleoperación, no razona simbólicamente.
- Ejecución de una tarea concreta: recoger un vaso de la pila (pick sinkcup).
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento en lenguaje natural.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modo thinking, visión general, audio ni otras capacidades fuera del control motor.

## Casos de uso

- Automatización de picking en laboratorio: el modelo ejecuta la secuencia de aproximación, agarre y elevación del vaso usando las tres cámaras; es adecuado para prototipos de investigación con robot Piper y objetos en posiciones similares a las del dataset.
- Benchmark de referencia para comparar políticas ACT: sirve como baseline reproducible (semilla y configuración documentadas) frente a nuevas políticas entrenadas con LeRobot sobre el mismo dataset.
- Reentrenamiento con fine-tuning: al ser una política pequeña (51,7 M de parámetros) y con licencia permisiva, se puede adaptar a nuevas tareas grabando episodios adicionales y ajustando los pesos.
- Docencia y formación en robótica de imitación: ejemplo completo de pipeline LeRobot (grabación, entrenamiento, rollout) con comandos documentados.
- Pruebas de integración de hardware: validar cámaras, calibración y comunicación con el robot Piper antes de escalar a tareas más complejas.
- Investigación en chunking de acciones: permite evaluar empíricamente el efecto del tamaño de chunk y de la resolución de entrada sobre la tasa de éxito en una tarea de manipulación.
- Despliegue en entornos controlados de bajo coste: al no requerir GPU de gran tamaño, se puede ejecutar en estaciones con GPU consumer junto al robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en fp32 el peso ocupa aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el modelo y los buffers de las tres cámaras a 360x640; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento se recomienda RTX 4090, A100 o H100 por velocidad.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs NVIDIA modernas con 4 GB o más.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch y CUDA; no se documentan exportaciones a GGUF, ONNX ni TensorRT.
- Latencia y throughput estimados: no disponibles. El control se ejecuta a la frecuencia del bucle de rollout, condicionada por la captura de las tres cámaras y la inferencia del transformer.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_piper_pick_sinkcup_1208 (este) | 51,7 M | 3 cámaras 360x640 + estado (7,) | pick sinkcup en robot Piper | Apache 2.0 | Hugging Face |
| Políticas ACT genéricas de LeRobot | variable (decenas de M) | configurable | múltiples tareas de manipulación | Apache 2.0 | Hugging Face / LeRobot |
| Diffusion Policy (referencia del estado del arte en imitación) | variable, típicamente mayor | imágenes + estado | manipulación diversa | MIT/Apache según implementación | Repositorios públicos |
| Políticas VLA (p. ej. familias tipo RT/OpenVLA) | cientos de M a miles de M | imágenes + instrucción textual | manipulación guiada por lenguaje | variable | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible porque este repositorio no publica tasas de éxito ni métricas de evaluación.

## Limitaciones y advertencias

- Ausencia de evaluación: no hay resultados de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Dataset muy reducido y de una sola tarea: 100 episodios y 42.501 frames limitan la generalización a posiciones, iluminación y objetos distintos de los del entrenamiento.
- Etiqueta de tarea genérica ("task"): no hay descripción semántica de la instrucción, lo que complica la integración en sistemas que seleccionan políticas por lenguaje.
- Dependencia de la configuración de cámaras: los nombres y resoluciones (`camera_hand`, `camera_chest`, `camera_top`, 360x640) deben coincidir exactamente en el despliegue.
- Sin capacidades de lenguaje ni razonamiento: no es un modelo conversacional ni un agente; no debe presentarse como tal.
- Riesgo de sobreajuste al robot Piper concreto: cambios de hardware, calibración o efector final pueden degradar el comportamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del dataset asociado.
- Sin cuantizaciones publicadas: no hay versiones GGUF u otras optimizadas, lo que limita el despliegue en hardware sin PyTorch/CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pick_sinkcup_1208
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pick_sinkcup_1208
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pick_sinkcup_1208
