# Banjozo/act_stack_cubes_front

## Resumen

Banjozo/act_stack_cubes_front es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv:2304.13705. El modelo ha sido entrenado y publicado en Hugging Face mediante la librería LeRobot, el framework de aprendizaje automático para robótica real de Hugging Face. No se trata de un modelo de lenguaje: es una política visomotora que mapea observaciones (estado de las articulaciones y una imagen de cámara frontal) a comandos de acción de un brazo robótico.

El modelo resuelve una tarea concreta de manipulación: apilar cubos. Consume un vector de estado de 6 dimensiones y una imagen RGB de 3x480x640 píxeles, y produce un vector de acción de 6 dimensiones. Su relevancia es la de un ejemplo reproducible de entrenamiento de políticas ACT con LeRobot sobre el robot SO-101 (tipo `so_follower`), útil para desarrolladores que quieran replicar el flujo completo de grabación de datos, entrenamiento y despliegue.

Con 51.668.614 parámetros y un repositorio de 0,2 GB, es un modelo compacto pensado para inferencia en tiempo real sobre hardware de robótica de bajo coste. La model card no incluye resultados de evaluación en robot real ni datos de licencia, por lo que debe tratarse como una política experimental y no como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | so_follower (SO-101) |
| Camaras | front |
| Entrada observation.state | STATE, shape (6,) |
| Entrada observation.images.front | VISUAL, shape (3, 480, 640) |
| Salida action | ACTION, shape (6,) |
| Tamano del repositorio | 0,2 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice trozos de acción (action chunks) en lugar de pasos individuales. La política combina un codificador visual para la imagen de cámara frontal con un transformer que modela la secuencia de acciones, y se entrena sobre datos de teleoperación. Predecir chunks de acción mitiga el problema del error acumulado en tareas de horizonte largo y suele lograr tasas de éxito altas en manipulación, según el artículo original.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset Banjozo/so101_stack_cubes_front_20261207_151711, compuesto por 3 episodios, 3503 fotogramas a 30 FPS y la tarea "Stack the cubes on top of each other". La configuración fue de 4000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni innovaciones técnicas adicionales más allá del propio método ACT.

## Capacidades

- Generación de acciones de manipulación robótica: produce vectores de acción de 6 dimensiones a partir del estado de las articulaciones y una imagen frontal.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Predicción de chunks de acción para tareas de horizonte corto y medio.
- Control visomotor con una única cámara RGB de 480x640.
- Ejecución de la tarea específica de apilar cubos sobre el robot SO-101.
- Integración con el ecosistema LeRobot (comandos `lerobot-rollout` y `lerobot-train`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la imagen de entrada.

## Casos de uso

- Replicación de experimentos de aprendizaje por imitación: sirve como referencia para reproducir el flujo completo de LeRobot (grabación, entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`) sobre el robot SO-101.
- Apilado de cubos en laboratorio: la política ejecuta directamente la tarea "Stack the cubes on top of each other" sobre el robot `so_follower` con una cámara frontal, adecuada para demostraciones y validación de pipelines.
- Base para fine-tuning con datos propios: al ser un modelo ACT compacto (51,7 M de parámetros) entrenado con pocos episodios, es un punto de partida para reentrenar con nuevos objetos o posiciones.
- Docencia y formación en robótica: ejemplifica de forma concreta cómo se estructura una política visomotora y qué entradas y salidas maneja.
- Pruebas de integración de hardware de bajo coste: permite validar la cadena cámara-robot-control en el SO-101 antes de escalar a tareas más complejas.
- Benchmark interno de políticas ACT: útil como línea base para comparar variantes de arquitectura o de configuración de entrenamiento en la misma tarea.
- Prototipado de automatización de manipulación simple: para tareas repetitivas de apilado en entornos controlados con iluminación y posiciones estables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos en safetensors, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer moderna, aunque el consumo real depende del codificador visual y del tamaño de lote.
- GPU recomendadas: no disponible. Por tamaño, una GPU consumer como una RTX 3060 o superior debería ser suficiente; el cuello de botella probable es la captura de cámara a 30 FPS y la latencia del robot, no el modelo.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: LeRobot con `lerobot-rollout` (estrategia `base`); el ecosistema LeRobot admite entrenamiento con `lerobot-train` en CUDA.
- Latencia y throughput estimados: no disponible. La ejecución se plantea en tiempo real a 30 FPS según el dataset de entrenamiento, pero no se documentan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Banjozo/act_stack_cubes_front | 51.668.614 | no aplica | Apilar cubos (SO-101) | no disponible | Hugging Face (LeRobot) |
| Otros modelos ACT en LeRobot | no disponible | no aplica | Manipulación genérica | variable | Hugging Face (LeRobot) |
| Políticas Diffusion Policy | no disponible | no aplica | Manipulación genérica | variable | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de evaluación en robot real; se desconoce la tasa de éxito de la política.
- El entrenamiento se realizó con solo 3 episodios y 3503 fotogramas, lo que limita la generalización a nuevas posiciones, iluminación o distractores.
- La política está especializada en una única tarea ("Stack the cubes on top of each other") y en un robot concreto (`so_follower`).
- Depende de una cámara frontal concreta y de un vector de estado de 6 dimensiones; cambios en la configuración de hardware pueden invalidar el modelo.
- La licencia no está especificada, por lo que no se puede confirmar el uso comercial.
- Riesgo de sobreajuste a las condiciones de grabación y de fallo ante variaciones del entorno.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural ni razonamiento simbólico.
- No se documentan sesgos, pero al ser un modelo de imitación puede reproducir los sesgos presentes en los datos de teleoperación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Banjozo/act_stack_cubes_front
- Dataset de entrenamiento: https://huggingface.co/datasets/Banjozo/so101_stack_cubes_front_20261207_151711
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Banjozo/so101_stack_cubes_front_20261207_151711
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
