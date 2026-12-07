# castanetnicolas/diffusion_ur3_joint_H80_A40_dd2048_bs32_tf_true

## Resumen

Este repositorio contiene una política de control visuomotor entrenada con el algoritmo Diffusion Policy sobre el framework LeRobot. No es un modelo de lenguaje: es una política de imitación para un brazo robótico Universal Robots UR3, que aprende a generar trayectorias de acción a partir de observaciones compuestas por el estado de las articulaciones y dos cámaras (frontal y de muñeca). El modelo trata el control como un proceso generativo de difusión, lo que produce secuencias de acción suaves y multimodales, adecuadas para tareas de manipulación con contacto rico.

El autor es el usuario de Hugging Face `castanetnicolas` y el modelo se ha entrenado con LeRobot 0.6.1 sobre un dataset propio de 100 episodios y 47.701 fotogramas a 30 FPS, con la tarea etiquetada genéricamente como "test". La arquitectura es una red de difusión condicionada por observaciones (estado de 7 dimensiones y dos imágenes RGB de 240x320), con 277,9 millones de parámetros y pesos en formato safetensors.

Su relevancia es acotada: se trata de un artefacto experimental de un solo autor, sin resultados de evaluación publicados, con cero descargas y cero likes en el momento de la ficha. Resulta útil como ejemplo reproducible de entrenamiento de Diffusion Policy con LeRobot para un UR3, pero no como política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo de difusión para control visuomotor) sobre LeRobot |
| Parametros totales | 277.900.231 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no procesa lenguaje; la tarea se pasa como cadena "test") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Robot | UR3 |
| Cámaras | front, wrist |
| Entrada observation.state | STATE, shape (7,) |
| Entrada observation.images.front | VISUAL, shape (3, 240, 320) |
| Entrada observation.images.wrist | VISUAL, shape (3, 240, 320) |
| Salida action | ACTION, shape (7,) |
| Dataset de entrenamiento | castanetnicolas/ur3_50_test_0_joint (100 episodios, 47.701 fotogramas, 30 FPS) |
| Pasos de entrenamiento | 300.000 |
| Batch size | 32 |
| Optimizador | Adam |
| Learning rate | 0,0001 |
| Semilla | 1000 |
| Versión de LeRobot | 0.6.1 |
| Tamaño del repo | 1,1 GB |

## Arquitectura y entrenamiento

La política sigue el método Diffusion Policy descrito en el paper arXiv:2303.04137. El control se modela como un proceso generativo: en lugar de predecir directamente una acción, la red aprende a denoizar una secuencia de acciones condicionada por la observación (estado articular de 7 dimensiones más dos imágenes de 240x320 píxeles). Esto permite representar distribuciones multimodales de comportamiento y generar trayectorias coherentes en el tiempo, lo que resulta especialmente útil en manipulación con contacto.

El entrenamiento se realizó con LeRobot 0.6.1 durante 300.000 pasos, con batch size 32, optimizador Adam, learning rate 1e-4 y semilla 1000. El dataset consta de 100 episodios y 47.701 fotogramas grabados a 30 FPS, con una única tarea etiquetada como "test". No se documenta composición del dataset más allá de esas cifras, ni se indica si hubo aumentos de datos, normalización específica o ajuste fino posterior. Tampoco se detalla la variante concreta de Diffusion Policy (UNet o transformer) ni el número de pasos de difusión empleados en inferencia.

## Capacidades

- Generación de trayectorias de acción de 7 dimensiones para un UR3 a partir de estado articular y dos vistas de cámara.
- Control visuomotor de manipulación con contacto rico, gracias a la naturaleza generativa del modelo de difusión.
- Producción de secuencias de acción suaves y multimodales, adecuadas para tareas donde existen varias soluciones válidas.
- Ejecución en bucle cerrado mediante `lerobot-rollout` con `--strategy.type=base`.
- Entrenamiento reproducible con `lerobot-train` usando `--policy.type=diffusion`.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües: no es un modelo de lenguaje.
- No procesa audio ni texto libre; la tarea se identifica mediante la cadena "test".

## Casos de uso

- Reproducción de experimentos de Diffusion Policy: sirve como referencia para validar un pipeline de LeRobot con un UR3 antes de entrenar políticas propias, ya que incluye configuración completa de entrenamiento.
- Investigación en imitación visuomotora: permite estudiar cómo se comporta una política de difusión con dos cámaras y estado de 7 dimensiones en una tarea concreta, sin necesidad de grabar datos desde cero.
- Prototipado de control para UR3 en laboratorio: se puede desplegar con `lerobot-rollout` sobre un UR3 real para comprobar la integración de hardware, cámaras y política.
- Docencia y formación: ejemplo didáctico de entrenamiento de políticas de imitación con LeRobot, útil para explicar el flujo dataset-entrenamiento-despliegue.
- Base para ajuste fino: punto de partida para reentrenar con un dataset propio del mismo robot y tarea similar, aprovechando los pesos preentrenados.
- Evaluación comparativa de algoritmos: sirve como baseline de Diffusion Policy frente a otros métodos de imitación (ACT, VQ-BeT) en el mismo robot y dataset.
- Pruebas de integración de software robótico: validar la compatibilidad de LeRobot 0.6.1 con el stack del UR3 y las cámaras configuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real y deja la tabla de éxito vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 277,9 millones de parámetros, una estimación orientativa en FP32 ronda 1,1 GB solo de pesos, más el coste de las dos imágenes y del proceso de difusión; en FP16 sería aproximadamente la mitad. Son estimaciones, no datos del autor.
- GPU recomendadas: no especificadas por el autor. El nombre del repositorio menciona A40 y H80, lo que sugiere que el entrenamiento se realizó en hardware de datacenter, pero no se documenta la configuración exacta.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo, pero no hay confirmación oficial ni cifras de VRAM medidas.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para reentrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La política está pensada para operar a 30 FPS, la frecuencia del dataset, pero no se reportan latencias medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Evaluación publicada |
|---|---|---|---|---|---|
| Este modelo (diffusion_ur3_joint) | Diffusion Policy para UR3 | 277,9 M | no aplica | apache-2.0 | no |
| Diffusion Policy original (Chi et al., 2023) | Diffusion Policy, referencia metodológica | no disponible | no aplica | no disponible | sí, en paper |
| ACT (Action Chunking Transformer, LeRobot) | Transformer de imitación | no disponible | no aplica | no disponible | no en esta ficha |
| VQ-BeT (LeRobot) | Cuantización vectorial + transformer | no disponible | no aplica | no disponible | no en esta ficha |

No se dispone de datos comparativos de rendimiento entre estas políticas en el mismo robot y dataset, por lo que la comparación se limita a tipo de método y licencia.

## Limitaciones y advertencias

- Sin resultados de evaluación: la model card no reporta tasa de éxito ni número de ensayos en robot real, por lo que se desconoce su fiabilidad.
- Dataset muy específico: 100 episodios de una única tarea etiquetada "test", sin descripción de variabilidad de posiciones, iluminación u objetos. La generalización fuera de esa distribución es incierta.
- Sin datos de sesgo ni de robustez: no se documentan sesgos, pero tampoco análisis de fallos, alucinación (no aplica en el sentido de lenguaje) ni comportamiento ante perturbaciones.
- Dependencia de hardware concreto: la política espera un UR3 con cámaras `front` y `wrist` y claves de observación exactas; cualquier cambio de montaje o resolución puede degradar el rendimiento.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la ficha, lo que reduce la validación comunitaria.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin información sobre cuantización ni despliegue en hardware limitado: no se documenta si funciona en GPUs de consumo ni con qué latencia.
- El nombre del repositorio incluye etiquetas de configuración (`H80_A40_dd2048_bs32_tf_true`) que no se explican en la model card, lo que dificulta interpretar algunos hiperparámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_ur3_joint_H80_A40_dd2048_bs32_tf_true
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/ur3_50_test_0_joint
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/ur3_50_test_0_joint
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
