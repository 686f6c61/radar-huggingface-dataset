# HIT-Robotics/ur5e_Laura_smolvla_remove_bricks

## Resumen

`HIT-Robotics/ur5e_Laura_smolvla_remove_bricks` es una política de visión-lenguaje-acción (VLA) basada en SmolVLA, ajustada por HIT-Robotics a partir del modelo base `lerobot/smolvla_base`. El modelo está especializado en una única tarea robótica: retirar todos los ladrillos de un campo de trabajo ("Remove all bricks from the field") sobre un brazo manipulador Universal Robots UR5e con dos cámaras (`wrist_cam` y `top_cam`).

SmolVLA es una arquitectura compacta y eficiente de VLA que, según su paper (arXiv:2506.01844), busca un rendimiento competitivo con costes computacionales reducidos y despliegue viable en hardware de consumo. Este checkpoint concreto tiene 450.046.176 parámetros (unos 450 M), ocupa 0,9 GB en el repositorio y se distribuye en formato safetensors bajo licencia Apache 2.0, integrado en el ecosistema LeRobot (versión 0.6.1).

Su relevancia es la de un ejemplo reproducible de ajuste fino de imitación sobre datos reales de robot: 73 episodios y 84.057 fotogramas a 30 FPS recogidos con un UR5e, lo que permite estudiar el flujo completo de captura, entrenamiento y despliegue de una política VLA en un robot industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (modelo visión-lenguaje-acción compacto); detalles internos de capas no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo consume instrucciones de tarea en texto, pero no se documentan idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | ur5e (Universal Robots UR5e) |
| Camaras | wrist_cam, top_cam |
| Entradas | observation.state (6,), observation.images.camera1/2/3 (3, 256, 256) |
| Salidas | action (7,) |
| Libreria | lerobot 0.6.1 |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) de `lerobot/smolvla_base`, una política VLA de tipo SmolVLA descrita en el paper arXiv:2506.01844. SmolVLA combina percepción visual, comprensión de la instrucción textual de la tarea y predicción de acciones continuas, con un diseño orientado a la eficiencia computacional para poder ejecutarse en hardware de consumo. La model card no detalla la configuración interna de capas, el mecanismo de atención ni la composición exacta del codificador visual y del decodificador de acciones, por lo que esos datos se consideran no disponibles.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `HIT-Robotics/ur5e_Laura_remove_bricks_20261209_210000`, compuesto por 73 episodios, 84.057 fotogramas a 30 FPS y la tarea única "Remove all bricks from the field". La configuración de entrenamiento reportada es: 21.015 pasos, batch size 16, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, ni el número de tokens o composición del dataset de preentrenamiento del modelo base.

## Capacidades

- Generación de acciones robóticas continuas: produce un vector de acción de dimensión 7 a partir del estado del robot y de tres entradas visuales de 256x256 píxeles.
- Condicionamiento por instrucción textual: acepta una descripción de tarea (por ejemplo, "Remove all bricks from the field") como parte de la política.
- Percepción visual multi-cámara: consume hasta tres flujos de imagen (`observation.images.camera1`, `camera2`, `camera3`), aunque el modelo se entrenó con dos cámaras nombradas `wrist_cam` y `top_cam`.
- Control de imitación (imitation learning): la política se ha ajustado a partir de demostraciones teleoperadas, no mediante recompensas explícitas.
- Ejecución en bucle cerrado sobre el robot: el script `lerobot-rollout` permite ejecutar la política durante un tiempo determinado o de forma indefinida.
- No se documentan capacidades de razonamiento general, generación de texto libre, código, matemáticas, tool calling, agentes multi-paso ni modo de pensamiento; el modelo está orientado exclusivamente a la tarea robótica para la que fue ajustado.

## Casos de uso

- Automatización de retirada de piezas en célula de trabajo: la política está entrenada específicamente para "Remove all bricks from the field" sobre un UR5e, por lo que puede desplegarse directamente en una celda con ese brazo y dos cámaras para vaciar un campo de ladrillos de forma autónoma.
- Banco de pruebas de imitación en robótica industrial: sirve como referencia reproducible para validar el pipeline de LeRobot (captura, entrenamiento y despliegue) con datos reales de 73 episodios y 84.057 fotogramas.
- Punto de partida para ajuste fino en tareas similares: al derivar de `lerobot/smolvla_base` y usar Apache 2.0, puede reentrenarse con `lerobot-train` sobre nuevos datasets de picking o clasificación de piezas con el mismo robot.
- Investigación en políticas VLA compactas: con 450 M de parámetros y 0,9 GB de pesos, es adecuado para experimentos académicos que necesiten ejecutar una política VLA en hardware asequible sin infraestructura de gran escala.
- Evaluación de generalización visual: al depender de dos cámaras (muñeca y cenital), permite estudiar cómo afectan cambios de iluminación, posiciones de objetos o distractores al éxito de la tarea.
- Integración en demostraciones y prototipos de laboratorio: el comando `lerobot-rollout` con `--strategy.type=base` permite ejecutar la política sin grabar episodios, útil para demos de corta duración (por ejemplo, `--duration=60`).
- Comparación de estrategias de control: puede emplearse como línea base frente a políticas entrenadas con más episodios o con otras arquitecturas VLA en la misma tarea de retirada de ladrillos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros y pesos en safetensors de 0,9 GB, la huella en memoria es del orden de 1-2 GB en precisión completa o media, más el coste de procesar tres imágenes de 256x256.
- GPU recomendadas: no se especifican; el modelo base SmolVLA se describe como desplegable en hardware de consumo, por lo que cabría en GPU consumer tipo RTX 3060/4070/4090, aunque no hay cifras publicadas para este checkpoint.
- Cabe en GPU consumer: sí, según la afirmación general de SmolVLA sobre despliegue en hardware de consumo; no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot y `lerobot-train` para reentrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política VLA.
- Latencia y throughput estimados: no disponibles. El dataset de entrenamiento se grabó a 30 FPS, pero no se reporta la tasa de inferencia real de la política.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HIT-Robotics/ur5e_Laura_smolvla_remove_bricks | 450.046.176 | no disponible | sin evaluación publicada | Apache 2.0 | Hugging Face (LeRobot) |
| lerobot/smolvla_base | no disponible en la informacion proporcionada | no disponible | paper arXiv:2506.01844 reporta rendimiento competitivo en VLA compacto | no disponible en la informacion proporcionada | Hugging Face (LeRobot) |
| Otras políticas VLA (por ejemplo, familias tipo OpenVLA o pi0) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación se limita al modelo base del que deriva, ya que la información proporcionada no incluye datos de otros modelos VLA comparables.

## Limitaciones y advertencias

- Especialización extrema: la política está ajustada a una única tarea ("Remove all bricks from the field") y a un robot concreto (UR5e); no se espera que generalice a otras tareas, objetos o brazos sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito reportada en robot real, por lo que el rendimiento en producción es desconocido.
- Dependencia de la configuración de cámaras: el modelo espera claves de observación concretas (`observation.images.camera1/2/3` con 256x256) y dos cámaras nombradas `wrist_cam` y `top_cam`; cambios de montaje, resolución o iluminación pueden degradar el comportamiento.
- Dataset pequeño: 73 episodios y 84.057 fotogramas a 30 FPS es un volumen reducido, lo que aumenta el riesgo de sobreajuste a las condiciones de captura.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar sesgo hacia las posiciones, colores y disposición de ladrillos presentes en las demostraciones.
- Riesgo de alucinación en el sentido de acciones incorrectas: al ser una política de imitación sin verificación explícita, puede generar trayectorias no seguras ante estados fuera de distribución; se recomienda supervisión y límites de seguridad en el robot.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se documentan restricciones adicionales.
- Advertencias para producción: el modelo se distribuye sin garantías, con 0 descargas y 0 "likes" en el momento de la consulta, y sin resultados de evaluación; debe validarse en el entorno real antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIT-Robotics/ur5e_Laura_smolvla_remove_bricks
- Dataset de entrenamiento: https://huggingface.co/datasets/HIT-Robotics/ur5e_Laura_remove_bricks_20261209_210000
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=HIT-Robotics/ur5e_Laura_remove_bricks_20261209_210000
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
