# MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_wrist_cam_act-policy-v1

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino una política de control robótico entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación presentada en el paper arXiv:2304.13705. La política ha sido entrenada y publicada con LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real, por el usuario MakinoKF. Su función es convertir observaciones del robot (estado de las articulaciones e imágenes de cámara) en comandos de acción de 7 dimensiones, con el objetivo concreto de recoger un perno ("pick the bolt").

El modelo resuelve una tarea de manipulación muy específica sobre un robot `rebot_b601_follower`, utilizando una única cámara (etiquetada `right`, aunque el nombre del repositorio menciona `wrist_cam`) con resolución 640x480 a 30 FPS. En lugar de predecir una acción por paso, ACT predice fragmentos de acciones (action chunks), lo que aporta estabilidad y reduce el error acumulado en tareas de imitación. El checkpoint tiene 51.670.663 parámetros y ocupa 0,2 GB en el repositorio.

Es relevante como ejemplo práctico del flujo completo de LeRobot 0.6.0: grabación de un dataset de 159 episodios y 41.540 fotogramas, entrenamiento de 30.000 pasos con AdamW y despliegue mediante el comando `lerobot-rollout`. No es un modelo generalista: su utilidad está acotada a la tarea y al hardware con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación por chunk de acciones) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. La política consume `observation.state` con forma `(7,)` y una imagen visual `observation.images.right` con forma `(3, 480, 640)`, y produce una acción de forma `(7,)`. El entrenamiento se realizó sobre el dataset `MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134`, compuesto por 159 episodios y 41.540 fotogramas grabados a 30 FPS, con la tarea "pick the bolt.".

La configuración de entrenamiento registrada es de 30.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 1000, ejecutada con LeRobot 0.6.0. No se documenta en la model card el uso de RLHF, DPO ni ningún proceso de refinamiento posterior; se trata de aprendizaje supervisado puro a partir de demostraciones teleoperadas. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 7 dimensiones para el robot `rebot_b601_follower`.
- Aprendizaje por imitación: reproduce la tarea "pick the bolt." a partir de demostraciones teleoperadas.
- Predicción por chunks de acciones, lo que aporta estabilidad frente a la predicción paso a paso.
- Fusión de estado propioceptivo (7 valores de estado) e imagen de cámara (640x480, 3 canales).
- Ejecución en bucle cerrado mediante `lerobot-rollout` con estrategia base.
- No soporta tool calling, function calling, razonamiento multi-paso genérico ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control motor.

## Casos de uso

- Recogida automatizada de pernos en línea de montaje: la política ejecuta la tarea "pick the bolt." sobre el robot `rebot_b601_follower`, adecuada para demostrar un ciclo pick-and-place repetitivo en un banco de pruebas.
- Prototipado de flujos de imitación con LeRobot: sirve como referencia para validar el pipeline completo (grabación, entrenamiento y despliegue) antes de escalar a tareas más complejas.
- Investigación en aprendizaje por imitación: permite reproducir el método ACT con un dataset pequeño (159 episodios) y comparar curvas de éxito con variantes propias.
- Formación de operarios en teleoperación: el modelo puede ejecutar la política entrenada mientras se documenta el comportamiento esperado del robot.
- Pruebas de integración hardware-software: útil para verificar calibración de cámaras, puertos y cinemática del `rebot_b601_follower` con una política conocida.
- Benchmark interno de políticas robóticas: al ser un checkpoint ligero (0,2 GB, ~51,7 M de parámetros), se puede desplegar en estaciones de trabajo con GPU consumer para comparar latencia y tasa de éxito frente a otras políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros y pesos safetensors, el checkpoint ocupa 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 2-4 GB de VRAM, incluyendo el procesamiento de imágenes 640x480.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 3060, RTX 4090, A100 o H100 son suficientes. El cuello de botella real será la captura de cámara y el bucle de control a 30 FPS, no el modelo.
- Cabe en GPU consumer: sí, con cualquier GPU moderna con varios GB de VRAM.
- Opciones de despliegue: `lerobot-rollout` (estrategia base) según la model card; también es posible cargar la política con la librería `lerobot` en Python. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones. El sistema está pensado para operar a 30 FPS, la frecuencia de grabación del dataset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este checkpoint) | 51,7 M | no aplica (chunks de acciones) | sin evaluación publicada | apache-2.0 | Hugging Face |
| Diffusion Policy | no disponible | no aplica | no disponible en esta ficha | no disponible | no disponible |
| VQ-BeT | no disponible | no aplica | no disponible en esta ficha | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con un único operador y un único robot, la política puede reproducir sesgos de trayectoria y de posicionamiento de objetos del dataset.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erráticas o fallos de agarre fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica idioma; la política solo entiende la tarea "pick the bolt." y las observaciones con las que fue entrenada (cámara `right` a 640x480 y estado de 7 dimensiones).
- Restricciones de licencia: apache-2.0 permite uso comercial y modificación, pero no hay garantías del autor sobre el comportamiento en producción.
- Caveats para producción: la model card no incluye evaluación en robot real; el nombre del repositorio menciona `wrist_cam` mientras que la cámara documentada es `right`, lo que puede generar confusión al configurar el despliegue. Es imprescindible que los nombres e índices de cámara coincidan con las claves de observación del entrenamiento. El rendimiento puede degradarse con cambios de iluminación, posiciones de objeto o un robot distinto del mismo modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_wrist_cam_act-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
