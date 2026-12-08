# autorobo/dit_vials_all_v1_h96_ft

## Resumen

`autorobo/dit_vials_all_v1_h96_ft` es una política de robótica entrenada con LeRobot que implementa la arquitectura Multi-Task Diffusion Transformer (DiT), una extensión de Diffusion Policy que incorpora un Diffusion Transformer de gran tamano con condicionamiento conjunto de texto y visión para aprendizaje multi-tarea en robots. El modelo lo publica el usuario `autorobo` y está pensado para controlar un robot manipulador `so101_follower` equipado con dos cámaras (una cámara ego y una RealSense D455 externa), ejecutando la tarea concreta "Pick up the vial and place it in the rack" (coger un vial y colocarlo en una gradilla).

El modelo resuelve el problema de generar trayectorias de acciones de 6 dimensiones a partir de observaciones multimodales: el estado del robot (vector de 6 componentes) y dos imágenes RGB de 480x640. Con 248.855.302 parámetros reales en sus pesos safetensors, se sitúa en la gama de políticas de imitación de tamano medio, adecuada para inferencia en tiempo real a 30 FPS en hardware de consumo o estaciones de trabajo con GPU.

Es relevante ahora porque forma parte del ecosistema LeRobot de Hugging Face, que estandariza el entrenamiento, publicación y despliegue de políticas robóticas, y porque aplica la arquitectura DiT (originalmente popularizada en generación de imágenes) al dominio del control robótico con objetivos de difusión y flow-matching. El repositorio ocupa 9,9 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-Task Diffusion Transformer (DiT) con condicionamiento texto + visión |
| Parametros totales | 248.855.302 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por pasos) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (condicionamiento por instrucción de tarea en inglés en el ejemplo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La arquitectura es un Diffusion Transformer (DiT) multi-tarea que extiende Diffusion Policy: en lugar de un pequeño MLP o U-Net como denoiser, emplea un transformer de gran tamano que recibe como condicionamiento tanto instrucciones de texto como observaciones visuales, y genera secuencias de acciones mediante un proceso de difusión (o alternativamente flow-matching, según la model card del método). El modelo consume `observation.state` de forma `(6,)`, dos imágenes `observation.images.ego` y `observation.images.external_D455` de forma `(3, 480, 640)` cada una, y produce `action` de forma `(6,)`. El sufijo `h96` del nombre del repositorio sugiere un horizonte de predicción de 96 pasos, aunque este dato no se confirma explícitamente en la información disponible.

El entrenamiento se realizó sobre el dataset `autorobo/vials_all_v1`, con 621 episodios, 387.069 frames a 30 FPS, para una única tarea de manipulación. La configuración reportada es: 20.000 pasos de entrenamiento, batch size 64, optimizador Adam, learning rate 2e-05, semilla 1000 y LeRobot versión 0.6.1. No se especifica el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no aplica típicamente en imitation learning robótico). La model card del método menciona que alcanza alta destreza con solo ~450M parámetros, aunque los pesos publicados en este repositorio contabilizan 248,8M.

## Capacidades

- Generación de secuencias de acciones de 6 dimensiones para control de un robot manipulador `so101_follower`.
- Condicionamiento multimodal: combina estado proprioceptivo, dos vistas de cámara e instrucción de tarea en texto.
- Aprendizaje multi-tarea mediante condicionamiento por lenguaje (la model card del método lo describe como multi-task).
- Soporte de objetivos de difusión y flow-matching en el entrenamiento (según la descripción del método).
- Ejecución de una tarea concreta de pick-and-place: "Pick up the vial and place it in the rack".
- Inferencia en tiempo real a 30 FPS compatible con el flujo `lerobot-rollout`.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de LLM; es una política de control motor.
- Capacidades multilingües: no disponibles; el condicionamiento textual se ejemplifica en inglés.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo puede coger viales y colocarlos en gradillas, integrándose en flujos de preparación de muestras donde la repetibilidad y la velocidad (30 FPS) importan.
- Prototipado rápido de políticas robóticas con LeRobot: sirve como punto de partida para fine-tuning sobre nuevos datasets de manipulación usando `lerobot-train`.
- Investigación en imitation learning: permite reproducir y comparar la arquitectura DiT frente a Diffusion Policy clásica en tareas de manipulación con dos cámaras.
- Benchmarking de hardware robótico: al estar entrenado para un robot `so101_follower` concreto, se usa para validar calibración, sincronización de cámaras y latencia de control.
- Docencia y formación en robótica: el flujo `lerobot-rollout` con `--strategy.type=base` permite demostrar una política entrenada en un robot real sin grabar episodios.
- Generación de datos sintéticos o aumentados: la política puede ejecutarse de forma indefinida (omitiendo `--duration`) para recoger trayectorias adicionales que alimenten nuevos entrenamientos.
- Evaluación de robustez ante cambios de iluminación o posiciones: útil para estudiar la generalización de políticas DiT en entornos controlados de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se reportan tasas de éxito, número de ensayos ni métricas de error de trayectoria.

## Requisitos de hardware

- VRAM estimada para inferencia: con 248,8M parámetros en FP32 los pesos ocupan aproximadamente 1 GB; en FP16/BF16 unos 0,5 GB. A esto hay que sumar el coste de procesar dos imágenes de 480x640 y el estado del robot, por lo que una GPU con 4-8 GB de VRAM es suficiente en la práctica.
- GPU recomendadas: NVIDIA RTX 3060/4060 o superiores para inferencia en tiempo real; A100/H100 no son necesarias para este tamano de modelo, pero pueden usarse para entrenamiento a mayor throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3050 en adelante).
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot) con `--policy.path=autorobo/dit_vials_all_v1_h96_ft`; el modelo se carga vía la librería `lerobot`. No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, ya que no es un LLM.
- Latencia y throughput estimados: no disponibles de forma oficial; el dataset y las cámaras operan a 30 FPS, lo que sugiere que la política está pensada para inferencia a esa frecuencia, pero no se publican mediciones de latencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autorobo/dit_vials_all_v1_h96_ft | 248,8M | no disponible (h96 en el nombre) | Pick-and-place de viales con so101_follower | Apache 2.0 | Hugging Face (LeRobot) |
| Diffusion Policy (baseline original) | no disponible | no disponible | Manipulación visomotora | MIT (repo original) | Repositorio académico |
| Otras políticas LeRobot publicadas | variable | variable | Tareas diversas | variable | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparativo (tasas de éxito, latencia) entre este modelo y alternativas, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- No se han publicado evaluaciones reales: se desconoce la tasa de éxito de la política en el robot objetivo.
- Entrenado para una única tarea y un único tipo de robot (`so101_follower`) con configuración de cámaras concreta (`ego` y `external_D455`); no generaliza a otros robots ni a otras tareas sin reentrenamiento.
- Requiere que los nombres y índices de cámara coincidan exactamente con las claves de observación del entrenamiento; un desajuste provoca fallos de inferencia.
- Sensible a cambios de iluminación, posiciones de objetos, distractores y variaciones del entorno no representadas en los 621 episodios del dataset.
- Riesgo de alucinación en el sentido de generar trayectorias plausibles pero incorrectas ante estados fuera de distribución; no hay mecanismo de verificación interna.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento en el contexto de seguridad física del robot.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso; el condicionamiento textual se limita a la instrucción de tarea.
- El repositorio ocupa 9,9 GB, lo que puede ser pesado para despliegues con almacenamiento limitado.
- No se documentan sesgos demográficos ni lingüísticos porque el modelo no procesa lenguaje natural de forma generativa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/autorobo/dit_vials_all_v1_h96_ft
- Dataset de entrenamiento: https://huggingface.co/datasets/autorobo/vials_all_v1
- Paper del método (Multi-Task DiT): https://huggingface.co/papers/2507.05331
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía LeRobot multi_task_dit: https://huggingface.co/docs/lerobot/main/en/multi_task_dit
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_all_v1
