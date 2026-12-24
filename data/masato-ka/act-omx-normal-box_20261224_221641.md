# masato-ka/act-omx-normal-box_20261224_221641

## Resumen
`act-omx-normal-box_20261224_221641` es una política de imitación robótica entrenada con LeRobot por el usuario masato-ka, basada en el método Action Chunking with Transformers (ACT), publicado en el paper arXiv 2304.13705. El modelo aprende a partir de datos de teleoperación y predice fragmentos cortos de acción (chunks) en lugar de pasos individuales, lo que reduce el error acumulado en control de robots manipuladores.

Se ha entrenado sobre un conjunto de 10 episodios y 3.893 fotogramas a 30 FPS para la tarea concreta "Pick-up-red-block", con un robot de tipo `omx_follower` y una sola cámara cenital (`overhead`) a 640x480. La entrada combina el estado de las articulaciones (vector de 6 dimensiones) y la imagen, y la salida es un vector de acción de 6 dimensiones.

Su relevancia es acotada: es un ejemplo reproducible de extremo a extremo del flujo de LeRobot 0.7.2 (registro de datos, entrenamiento y despliegue en robot real) más que un modelo de propósito general. No aporta métricas de evaluación ni licencia declarada, por lo que debe tratarse como una política experimental de un solo caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de observaciones; sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo robótico, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 0,2 GB) |

## Arquitectura y entrenamiento
ACT es un método de aprendizaje por imitación que predice fragmentos de acción de varios pasos temporales a partir de observaciones (imagen y estado propioceptivo). La arquitectura combina un codificador de visión con un transformer que genera la secuencia de acciones, y en la práctica suele emplear agregación temporal para suavizar la predicción. El modelo consume `observation.state` con forma `(6,)` y `observation.images.overhead` con forma `(3, 480, 640)`, y produce `action` con forma `(6,)`.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `masato-ka/omx-normal-box_20261224_221641`: 10 episodios, 3.893 fotogramas a 30 FPS y una única tarea ("Pick-up-red-block"). La configuración fue de 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el número de tokens, la composición del dataset ni el uso de RLHF o DPO, algo esperable en un modelo de robótica basado en imitación supervisada.

## Capacidades
- Generación de acciones robóticas de 6 grados de libertad para el robot `omx_follower`.
- Política de imitación visual: condicionada por una imagen cenital de 640x480 y el estado articular.
- Predicción de chunks de acción, orientada a tareas de manipulación de corta duración.
- Ejecución de una única tarea entrenada: recoger un bloque rojo ("Pick-up-red-block").
- Despliegue mediante `lerobot-rollout` con grabación opcional de episodios.
- No tiene capacidades de texto, razonamiento, código, matemáticas, tool calling ni multilingües.

## Casos de uso
- Recogida de un bloque rojo en un banco de pruebas: el modelo ejecuta la política entrenada con `lerobot-rollout` y un solo stream de cámara cenital; es adecuado porque la tarea y la configuración de sensores coinciden exactamente con las del entrenamiento.
- Validación de un pipeline de aprendizaje por imitación: sirve de referencia reproducible para comprobar que la instalación de LeRobot, la calibración del robot `omx_follower` y los índices de cámara funcionan antes de escala.
- Prototipo de manipulación pick-and-place: con 10 episodios y 3.893 fotogramas, el modelo demuestra el ciclo completo de captura de datos, entrenamiento y despliegue en hardware real, útil como base para tareas análogas.
- Banco de pruebas de evaluación de políticas: al no incluir resultados de éxito, obliga a medir tasas de acierto en robot real con trials repetidos, lo que lo convierte en un ejercicio de metodología de evaluación.
- Automatización de laboratorio a pequeña escala: para entornos con objetos de color y posición controlados, la política puede sustituir una secuencia de teleoperación repetitiva mientras se recopila más datos.
- Docencia en robótica con aprendizaje profundo: los comandos de entrenamiento y despliegue documentados permiten a estudiantes reproducir el flujo completo sin infraestructura pesada (repositorio de 0,2 GB).
- Integración en pruebas de regresión de software robótico: ejecutar la política durante un tiempo fijo (`--duration=60`) sirve para detectar fallos de comunicación con el robot o de lectura de cámara.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Con 51,7 millones de parámetros y pesos en safetensors de 0,2 GB, la inferencia en FP32 requiere del orden de 0,2-0,3 GB de VRAM, más el procesamiento de una imagen de 3x480x640.
- GPU recomendadas: no disponibles. El comando de entrenamiento documentado usa `--policy.device=cuda`, pero no se especifica un modelo concreto de GPU.
- GPU de consumo: por el tamaño de pesos, cualquier GPU de consumo con 4 GB o más de VRAM debería ser suficiente para inferencia, aunque no está verificado por el autor.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` y `--policy.path=masato-ka/act-omx-normal-box_20261224_221641`. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. El control opera a 30 FPS en el dataset de entrenamiento, pero no hay medición de latencia en robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `masato-ka/act-omx-normal-box_20261224_221641` | 51.668.614 | no disponible | sin evaluación publicada | no disponible | Hugging Face, biblioteca lerobot |
| Políticas ACT de referencia de LeRobot | no disponible en la información proporcionada | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos de la familia ACT (arXiv 2304.13705) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | paper y repositorio |
| Políticas de imitación para `omx_follower` | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos fiables en la información proporcionada.

## Limitaciones y advertencias
- Licencia no declarada: la model card marca "[More Information Needed]" y el Hub no indica licencia, por lo que el uso comercial queda sin autorización explícita.
- Entrenada para una única tarea ("Pick-up-red-block") y un único robot (`omx_follower`); no generaliza a otras tareas, objetos o morfologías.
- Dataset muy pequeño: 10 episodios y 3.893 fotogramas a 30 FPS, lo que implica alta probabilidad de sobreajuste a posiciones, iluminación y fondo concretos.
- Dependencia estricta de la configuración de sensores: una sola cámara `overhead` a 640x480 y estado de 6 dimensiones; cambiar el nombre o la resolución de la cámara rompe la política.
- Ausencia total de evaluación: no hay tasa de éxito medida en robot real, por lo que no puede asumirse fiabilidad en producción.
- Riesgo de fallo físico: al ser una política de control, los errores pueden provocar colisiones o daños en el robot y en el entorno; se requiere parada de emergencia y supervisión.
- Sin capacidades lingüísticas, de razonamiento ni de comprensión de instrucciones; el campo `--task` es una etiqueta fija, no una entrada de texto libre.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso comunitario ni mantenimiento.
- Cuantización no documentada: no hay pesos GGUF ni versiones reducidas verificadas.

## Enlaces
- Hugging Face: https://huggingface.co/masato-ka/act-omx-normal-box_20261224_221641
- Dataset: https://huggingface.co/datasets/masato-ka/omx-normal-box_20261224_221641
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=masato-ka/omx-normal-box_20261224_221641
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
