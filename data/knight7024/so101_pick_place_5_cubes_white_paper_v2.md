# knight7024/so101_pick_place_5_cubes_white_paper_v2

## Resumen

`so101_pick_place_5_cubes_white_paper_v2` es una política de robótica entrenada con el método ACT (Action Chunking with Transformers) mediante la librería LeRobot de Hugging Face. El modelo aprende por imitación a partir de datos de teleoperación y predice fragmentos cortos de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación. Está especializado en una única tarea: colocar cinco cubos sobre un papel blanco.

La política opera sobre un robot `so_follower` con dos cámaras (`top` y `wrist`) a 480x640 y 30 FPS, y recibe el estado articular de 6 dimensiones para producir una acción también de 6 dimensiones. El repositorio ocupa 0,2 GB y contiene 51.668.614 parámetros, un tamaño manejable para inferencia en tiempo real en hardware de consumo.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de un pipeline completo de imitation learning con LeRobot, desde la grabación del dataset (50 episodios, 37.739 frames) hasta el despliegue con `lerobot-rollout`, y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de imitation learning basado en un transformer con un codificador visual (típicamente ResNet) que procesa las imágenes de las cámaras y un decodificador que genera chunks de acciones. En lugar de predecir una acción por paso, el modelo predice una secuencia corta de acciones futuras, lo que mitiga el problema de compounding error típico de las políticas de imitación. La entrada combina `observation.state` (vector de 6 dimensiones) con dos imágenes RGB de 3x480x640 (`top` y `wrist`), y la salida es un vector `action` de 6 dimensiones.

El entrenamiento se realizó sobre el dataset `knight7024/so101_pick_place_5_cubes_white_paper`, con 50 episodios, 37.739 frames a 30 FPS y la tarea "Place the cubes on the white paper.". La configuración fue de 25.000 pasos, batch size 16, optimizador AdamW, learning rate 2e-05, semilla 1000 y LeRobot 0.6.1. No se documenta el uso de RLHF, DPO ni técnicas de refuerzo; el entrenamiento es puramente supervisado por imitación.

## Capacidades

- Control robótico de manipulación mediante imitación: predice chunks de acciones de 6 dimensiones a partir de estado articular e imágenes.
- Procesamiento visual multimodal: consume dos cámaras simultáneas (`top` y `wrist`) a 480x640.
- Ejecución en tiempo real a 30 FPS sobre robot `so_follower`.
- Tarea especializada: recoger y colocar cinco cubos sobre un papel blanco.
- Integración con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de colocar cubos sobre papel blanco con `lerobot-rollout`, sirviendo como banco de pruebas para validar hardware `so_follower` y calibración de cámaras antes de escalar a tareas más complejas.
- Referencia reproducible para formación en imitation learning: al incluir dataset, configuración de entrenamiento y comandos de despliegue, se usa como tutorial completo del flujo de trabajo de LeRobot.
- Base para fine-tuning en tareas similares: partiendo de esta política se puede reentrenar con `lerobot-train` sobre datasets propios de manipulación de objetos pequeños, aprovechando la arquitectura ACT ya validada.
- Validación de pipelines de datos de teleoperación: el modelo permite comprobar si un dataset recién grabado (episodios, FPS, sincronización de cámaras) produce una política funcional antes de invertir en tareas mayores.
- Benchmark interno de latencia de inferencia: con 51,6 M de parámetros y dos cámaras a 30 FPS, sirve para medir el rendimiento de una GPU o de un dispositivo embebido en un bucle de control robótico.
- Demostración educativa de políticas visuales: útil en cursos y talleres para ilustrar cómo un transformer con codificador visual aprende acciones a partir de observaciones multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors y dos imágenes de 480x640, el modelo es lo suficientemente pequeño para caber en cualquier GPU de consumo moderna (estimación orientativa por debajo de 1 GB en precisión completa, sin dato oficial).
- GPU recomendadas: no disponible; el comando de entrenamiento de la model card usa `--policy.device=cuda`, por lo que se asume GPU NVIDIA.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se especifican modelos concretos.
- Opciones de despliegue: `lerobot-rollout` (inferencia) y `lerobot-train` (entrenamiento) con la librería LeRobot 0.6.1; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible; la tarea se ejecuta a 30 FPS según el dataset, pero no se publican mediciones de latencia de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia metodológica, ACT compite con otras políticas de imitation learning del ecosistema LeRobot (por ejemplo, Diffusion Policy o TDMPC), pero no se aportan datos de comparación en la información disponible.

## Limitaciones y advertencias

- Especialización extrema: la política solo ha sido entrenada para la tarea "Place the cubes on the white paper." y no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- Dependencia del hardware: requiere un robot `so_follower` y dos cámaras con los nombres `top` y `wrist` exactos; cambios de cámara, iluminación o posición de objetos pueden degradar el comportamiento.
- Dataset pequeño: 50 episodios y 37.739 frames son datos limitados, lo que aumenta el riesgo de sobreajuste a las condiciones de grabación.
- Sin capacidades lingüísticas ni de razonamiento: no debe emplearse como modelo de texto, visión general ni agente.
- Licencia Apache 2.0: permite uso comercial con atribución; no obstante, la ausencia de evaluación limita su uso en producción sin validación previa.
- No se documentan sesgos ni riesgos de alucinación en el sentido de modelos de lenguaje, pero sí existe riesgo de fallos de manipulación no cuantificados.

## Enlaces

- Hugging Face: https://huggingface.co/knight7024/so101_pick_place_5_cubes_white_paper_v2
- Dataset: https://huggingface.co/datasets/knight7024/so101_pick_place_5_cubes_white_paper
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=knight7024/so101_pick_place_5_cubes_white_paper
