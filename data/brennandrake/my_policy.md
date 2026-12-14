# BrennanDrake/my_policy

## Resumen

BrennanDrake/my_policy es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un algoritmo de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en Hugging Face mediante LeRobot, la librería de aprendizaje automático para robótica real de Hugging Face, y está diseñado para controlar un robot de tipo `so_follower` (seguidor del brazo SO-100/SO-101) equipado con dos cámaras: una frontal y otra en la muñeca.

La política resuelve una tarea concreta de manipulación: "mover la pieza negra del escritorio al táper". Consume el estado articular del robot (vector de 6 dimensiones) y dos flujos de imagen RGB de 480x640 píxeles, y produce un vector de acción de 6 dimensiones. El modelo tiene 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB.

Es relevante como ejemplo práctico y reproducible del flujo de trabajo de LeRobot: grabación de datos con teleoperación, entrenamiento de una política ACT y despliegue en robot real. No obstante, se trata de un modelo experimental de un autor individual, con un conjunto de datos muy reducido (10 episodios) y sin resultados de evaluación publicados, por lo que su valor es fundamentalmente demostrativo y educativo más que de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica; ventana de observación definida por la configuración ACT) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | so_follower |
| Cámaras | front, wrist |
| Entrada observación | observation.state (6,), observation.images.front (3, 480, 640), observation.images.wrist (3, 480, 640) |
| Salida acción | action (6,) |
| Librería | lerobot |
| Pipeline | robotics |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un codificador visual (procesa las imágenes de las cámaras frontal y de muñeca) con un transformer que, a partir del estado articular y de las representaciones visuales, predice un chunk o bloque de acciones futuras en lugar de una única acción. Esta predicción por bloques reduce el error de acumulación y la varianza temporal, lo que se traduce en trayectorias más suaves y mayores tasas de éxito en tareas de manipulación. El modelo incorpora además un mecanismo de estilo CVAE (autoencoder variacional condicional) que modela la variabilidad de las demostraciones humanas.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset BrennanDrake/record-test_20261213_193744, compuesto por 10 episodios y 7.075 fotogramas a 30 FPS, todos ellos de la tarea "Move the black part from the desk into the tupperware". La configuración usó 100.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se especifica el número total de tokens ni la composición del dataset más allá de la información anterior, ni si hubo etapas de RLHF o DPO (no aplicables en este contexto de imitación supervisada).

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un brazo `so_follower` a partir de observaciones visuales y del estado articular.
- Percepción visual multimodal: procesa dos cámaras simultáneas (frontal y de muñeca) a resolución 480x640.
- Aprendizaje por imitación: reproduce la tarea aprendida de las demostraciones teleoperadas.
- Predicción por chunks de acciones: emite bloques de acciones para suavizar el control.
- Integración con LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Demostración educativa de aprendizaje por imitación: sirve como ejemplo reproducible del flujo completo de LeRobot, desde la grabación de datos hasta el despliegue en robot real, útil en cursos y talleres de robótica.
- Automatización de una tarea de pick-and-place concreta: recoger una pieza y depositarla en un recipiente, replicable en entornos controlados con el mismo robot y condiciones de iluminación.
- Prototipado rápido de políticas robóticas: permite validar la tubería de entrenamiento (dataset, configuración, checkpoint) antes de escalar a tareas más complejas.
- Investigación en manipulación con dos cámaras: útil para estudiar el efecto de la cámara de muñeca frente a la frontal en tareas de agarre.
- Base para fine-tuning: el checkpoint puede servir como punto de partida para reentrenar con datasets mayores o tareas relacionadas.
- Benchmark interno de infraestructura: permite medir latencia y throughput de inferencia de ACT en hardware concreto con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros y dos flujos de imagen de 480x640, la huella es moderada y cabe holgadamente en GPUs de consumo, aunque no se publican cifras exactas.
- GPU recomendadas: no disponible; el comando de entrenamiento de la model card usa `--policy.device=cuda`, por lo que se asume una GPU NVIDIA.
- Cabe en GPU de consumo: previsiblemente sí (dado el tamaño del modelo), aunque no se confirma en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) sobre el robot `so_follower`; no se documentan otros backends como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BrennanDrake/my_policy (ACT) | 51.668.614 | no disponible | no disponible | Hugging Face (LeRobot) | Entrenado con 10 episodios, sin evaluación publicada |
| Políticas ACT genéricas de LeRobot | variable | no disponible | según repositorio | Hugging Face | Mismo método, distintos datasets y robots |
| Diffusion Policy | no disponible | no disponible | según repositorio | Hugging Face / investigación | Método alternativo de imitación basado en difusión |
| VQ-BeT | no disponible | no disponible | según repositorio | Hugging Face / investigación | Método alternativo de imitación con cuantización vectorial |

No se dispone de datos de rendimiento comparativo para esta política concreta, por lo que la comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Dataset muy reducido: solo 10 episodios y 7.075 fotogramas, lo que limita la generalización y aumenta el riesgo de sobreajuste a las condiciones de grabación.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no puede afirmarse su fiabilidad.
- Especificidad de la tarea: entrenada únicamente para "mover la pieza negra del escritorio al táper"; no generaliza a otras tareas sin reentrenamiento.
- Sensibilidad a condiciones: cambios de iluminación, posición de objetos, fondo o un robot distinto del mismo tipo pueden degradar el rendimiento.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor.
- Idiomas no aplicables: no es un modelo lingüístico.
- Riesgo de alucinación no aplicable en el sentido de texto, pero sí de acciones erróneas o inseguras en el robot.
- Repositorio de autor individual: sin mantenimiento garantizado ni soporte oficial de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BrennanDrake/my_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/BrennanDrake/record-test_20261213_193744
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=BrennanDrake/record-test_20261213_193744
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
