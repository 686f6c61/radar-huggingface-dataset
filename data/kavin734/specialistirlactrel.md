# kavin734/specialistirlactrel

## Resumen

`kavin734/specialistirlactrel` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación publicado en el paper arXiv:2304.13705 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y subido al Hub mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real, y está etiquetado con el pipeline `robotics`.

La política está especializada en una única tarea de manipulación: "place red block in red box and blue block in blue box". Consume observaciones de estado del robot (vector de 8 dimensiones) e imágenes de una cámara derecha de 360x360 píxeles, y produce un vector de acción de 8 dimensiones. El repositorio ocupa 0,2 GB y los metadatos del Hub reportan 51.672.712 parámetros totales.

Es relevante como ejemplo de política de imitación entrenada con un conjunto de datos pequeño (49 episodios, 4580 fotogramas a 30 FPS) y lista para desplegarse sobre un robot del tipo `specialist` mediante los comandos `lerobot-rollout` y `lerobot-train`. No obstante, no incluye resultados de evaluación ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación |
| Parametros totales | 51.672.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | specialist |
| Camaras | right |
| Entrada de estado | observation.state, shape (8,) |
| Entrada visual | observation.images.right, shape (3, 360, 360) |
| Salida | action, shape (8,) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos de acción (chunks) en lugar de una sola acción por paso. La política aprende de datos de teleoperación y, segun el paper, suele alcanzar tasas de éxito elevadas en tareas de manipulación. La arquitectura se basa en un transformer que procesa observaciones multimodales (estado del robot e imágenes de cámara) y genera secuencias de acciones.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `kavin734/specialistirlrel`, compuesto por 49 episodios y 4580 fotogramas a 30 FPS para la tarea "place red block in red box and blue block in blue box". La configuración reportada incluye 20.000 pasos de entrenamiento, batch size de 32, optimizador AdamW, learning rate de 1e-5 y semilla 1000. No se especifica en la información disponible el número de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO (no aplicables a una política de imitación).

## Capacidades

- Generación de acciones de robótica para manipulación: predice chunks de acción de 8 dimensiones a partir de estado del robot e imagen.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Procesamiento de observaciones visuales (una cámara derecha, 360x360) y de estado proprioceptivo (8 dimensiones).
- Ejecución de la tarea específica "place red block in red box and blue block in blue box".
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y despliegue (`lerobot-rollout`).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento, por tratarse de una política de robótica y no de un modelo de lenguaje.

## Casos de uso

- Manipulación de bloques en entorno controlado: la política ejecuta la tarea de colocar un bloque rojo en una caja roja y un bloque azul en una caja azul sobre un robot `specialist` con cámara derecha, usando `lerobot-rollout` con `--strategy.type=base`.
- Replicación de una tarea de pick-and-place en laboratorio: sirve como punto de partida para validar el pipeline de imitación de LeRobot con 49 episodios y 4580 fotogramas a 30 FPS.
- Base para fine-tuning con nuevos datos: el comando `lerobot-train` con `--policy.type=act` permite reentrenar sobre un dataset propio y comparar con esta política de referencia.
- Evaluación de infraestructura de robótica: útil para comprobar la configuración de hardware (puerto del robot, índices de cámara, calibración) antes de entrenar políticas más complejas.
- Docencia e investigación en aprendizaje por imitación: ejemplo reproducible de una política ACT entrenada con LeRobot 0.7.0, 20.000 pasos, batch 32, AdamW y learning rate 1e-5.
- Integración en pipelines de robótica con LeRobot: el repositorio se carga directamente desde el Hub (`--policy.path=kavin734/specialistirlactrel`) y puede combinarse con el visualizador de datasets de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51.672.712 parámetros en safetensors y un repositorio de 0,2 GB, la huella en memoria es pequeña, pero no se especifica el consumo real.
- GPU recomendadas: no disponible. El ejemplo de entrenamiento de LeRobot usa `--policy.device=cuda`, por lo que se asume GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: no confirmado en la información disponible; por el tamaño del modelo (51,7 M de parámetros) es plausible, pero no hay dato explícito.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. La política opera a 30 FPS según el dataset, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables de la misma categoría (ACT u otras políticas de imitación en LeRobot) con datos de parámetros, contexto o rendimiento para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se reportan análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero la política puede fallar en la tarea si las condiciones difieren de las del entrenamiento (posiciones de objetos, iluminación, distractores).
- Limitaciones de contexto o idioma: no aplica; es una política de robótica entrenada para una única tarea y un único tipo de robot (`specialist`) con una sola cámara (`right`).
- Restricciones de licencia para uso comercial: la licencia figura como "no disponible" y la model card indica "[More Information Needed]"; no se puede asumir uso comercial sin confirmación del autor.
- Caveats para producción: no hay resultados de evaluación publicados; el dataset es pequeño (49 episodios, 4580 fotogramas); la tarea está restringida a "place red block in red box and blue block in blue box"; el repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- Dependencia de LeRobot 0.7.0 y de la configuración exacta de cámara y robot para reproducir el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/specialistirlactrel
- Dataset de entrenamiento: https://huggingface.co/datasets/kavin734/specialistirlrel
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kavin734/specialistirlrel
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
