# chrautomes/act_svla_so101

## Resumen

`chrautomes/act_svla_so101` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación presentada en el artículo arXiv 2304.13705. El modelo ha sido entrenado y publicado en Hugging Face Hub mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real. No se trata de un modelo de lenguaje: es un controlador visomotor que consume el estado de las articulaciones y dos flujos de imagen de cámara para producir comandos de acción de 6 dimensiones.

El modelo está especializado en una única tarea: introducir un ladrillo de Lego rosa en una caja transparente ("pink lego brick into the transparent box"). Se entrenó sobre el dataset `lerobot/svla_so101_pickplace`, compuesto por 50 episodios y 11.939 fotogramas grabados a 30 FPS mediante teleoperación. El robot objetivo es un `so100_follower` con dos cámaras (`up` y `side`), cada una capturando imágenes de 480x640 píxeles.

Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware modesto. Su relevancia radica en ser un ejemplo reproducible del flujo completo de LeRobot: grabación de datos, entrenamiento de una política ACT y despliegue en un robot de bajo coste de la familia SO-100/SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural como entrada principal) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada observacion.state | tensor de forma (6,) |
| Entrada observation.images.up | imagen (3, 480, 640) |
| Entrada observation.images.side | imagen (3, 480, 640) |
| Salida action | tensor de forma (6,) |
| Tipo de robot | so100_follower |
| Libreria | lerobot 0.7.1 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce la acumulación de errores y suaviza el control. La arquitectura combina un backbone visual (encoder de imágenes) con un transformer que fusiona las observaciones del estado de las articulaciones y de las cámaras para generar la secuencia de acciones. El modelo consume dos vistas (`up` y `side`) y el vector de estado de 6 dimensiones del robot, y emite un vector de acción de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.1 durante 20.000 pasos, con batch size de 8, optimizador AdamW, learning rate de 1e-05 y semilla 1000. El dataset de entrenamiento contiene 50 episodios y 11.939 fotogramas a 30 FPS de una única tarea de pick-and-place. No se documenta el uso de RLHF, DPO ni datos adicionales; se trata de aprendizaje supervisado puro a partir de demostraciones teleoperadas. La model card no especifica innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control visomotor de un robot `so100_follower` para la tarea de recoger un ladrillo de Lego rosa y depositarlo en una caja transparente.
- Predicción de fragmentos de acción (action chunking) a partir de dos vistas de cámara y del estado articular.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Inferencia en tiempo real mediante el comando `lerobot-rollout`.
- Entrenamiento reproducible con `lerobot-train` usando `--policy.type=act`.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso en el sentido de agentes LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de las dos cámaras de entrada.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de introducir un ladrillo de Lego rosa en una caja transparente sobre un SO-100/SO-101, sirviendo como referencia para validar la cadena de hardware y software de LeRobot.
- Prototipado de políticas de imitación: investigadores pueden usar este checkpoint como punto de partida para comparar hiperparámetros (pasos, batch size, learning rate) en sus propios datasets.
- Docencia y formación en robótica: el modelo ilustra de forma completa el flujo grabar-entrenar-desplegar con LeRobot, con comandos reproducibles y dataset público.
- Benchmark interno de hardware: al ser una política ligera (51,7 M de parámetros), permite medir latencia y throughput de inferencia en distintas GPUs o incluso en CPU.
- Base para fine-tuning en tareas similares: partiendo de este checkpoint se puede reentrenar con un dataset propio de otra tarea de manipulación con el mismo robot y cámaras.
- Validación de pipelines de despliegue: sirve para probar `lerobot-rollout`, la calibración de cámaras y la configuración de puertos antes de entrenar políticas propias más costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros y pesos safetensors, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; una RTX 3060 o superior permite inferencia en tiempo real. Para entrenamiento se recomienda al menos una RTX 4090 o A100/H100 si se escala el dataset.
- Cabe en GPU de consumo: sí, con margen amplio; también es viable en CPU para pruebas, aunque la latencia aumentará.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de `lerobot-train` para reentrenamiento. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La captura de cámaras se realiza a 30 FPS según el dataset.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chrautomes/act_svla_so101 | 51.668.614 | no aplica | Pick-and-place Lego en SO-100 | no disponible | Hugging Face |
| Políticas ACT de referencia de LeRobot | no disponible | no aplica | Manipulación genérica | no disponible | Hugging Face / LeRobot |
| Políticas Diffusion Policy (LeRobot) | no disponible | no aplica | Manipulación genérica | no disponible | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparables publicados para este checkpoint frente a alternativas, por lo que la comparación se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- El modelo está entrenado para una única tarea y un único robot (`so100_follower`); no generaliza a otras tareas, objetos o configuraciones de cámara sin reentrenamiento.
- La model card no reporta evaluación en robot real, por lo que se desconoce la tasa de éxito real.
- La licencia no está especificada ("More Information Needed"), lo que impide confirmar el uso comercial.
- No se documentan sesgos, pero al ser una política entrenada con 50 episodios de una sola tarea, su comportamiento fuera de la distribución de entrenamiento es impredecible.
- Riesgo de fallo ante cambios de iluminación, posiciones de objetos, distractores o variaciones del robot, tal como advierte la propia plantilla de la model card.
- No es un modelo de lenguaje: no procesa texto libre ni mantiene conversaciones; la etiqueta `task` del rollout debe coincidir con la tarea entrenada.
- Requiere calibración de cámaras y configuración de puertos específicos de cada máquina; los nombres de cámara deben coincidir con las claves de observación (`up`, `side`).
- Depende de la versión de LeRobot 0.7.1 para reproducir el entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chrautomes/act_svla_so101
- Dataset de entrenamiento: https://huggingface.co/datasets/lerobot/svla_so101_pickplace
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lerobot/svla_so101_pickplace
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
