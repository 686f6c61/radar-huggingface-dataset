# knight7024/act_so101_pick_place_5_cubes_white_paper_place_5_cubes_white_paper

## Resumen

`knight7024/act_so101_pick_place_5_cubes_white_paper_place_5_cubes_white_paper` es una política de imitación robótica entrenada con el método ACT (Action Chunking with Transformers) mediante la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador visuomotor que, a partir de una observación del estado articular de un brazo `so_follower` (6 dimensiones) y dos cámaras (`top` y `wrist`, 480x640), predice un chunk de acciones de 6 dimensiones para ejecutar la tarea "Place the cubes on the white paper".

El modelo se entrenó sobre un dataset propio de 50 episodios y 37.739 fotogramas a 30 FPS, con 20.000 pasos de entrenamiento, batch size 16, optimizador AdamW y learning rate 1e-5. Los pesos suman 51.668.614 parámetros en formato safetensors y el repositorio ocupa 0,2 GB, lo que lo hace desplegable en hardware modesto.

Su relevancia es acotada pero práctica: sirve como ejemplo reproducible de un pipeline completo de aprendizaje por imitación en LeRobot (grabación de datos, entrenamiento ACT, rollout en robot real) para tareas de pick-and-place con un SO-101. La licencia Apache 2.0 permite reutilización comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación por paso, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo robótico, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones cortas en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La política consume `observation.state` (vector de 6 dimensiones del brazo `so_follower`) y dos imágenes RGB de 3x480x640 (`observation.images.top` y `observation.images.wrist`), y produce `action` de 6 dimensiones. El backbone visual y el transformer siguen la implementación de ACT en LeRobot, referenciada al paper arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.6.1 durante 20.000 pasos, batch size 16, AdamW y learning rate 1e-5, con semilla 1000. El dataset `knight7024/so101_pick_place_5_cubes_white_paper` contiene 50 episodios y 37.739 fotogramas a 30 FPS para la tarea "Place the cubes on the white paper". No se documenta uso de RLHF, DPO ni datos externos: es imitación supervisada pura sobre teleoperación.

## Capacidades

- Control visuomotor de un brazo robótico `so_follower` con 6 grados de libertad.
- Predicción de chunks de acciones (no pasos aislados), lo que aporta suavidad y robustez en manipulación.
- Fusión de dos vistas de cámara (`top` y `wrist`) con el estado articular como entrada.
- Ejecución de una tarea concreta de pick-and-place: colocar cubos sobre papel blanco.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea "Place the cubes on the white paper" sobre un SO-101 real mediante `lerobot-rollout`, útil como banco de pruebas para validar hardware y calibración antes de escalar a tareas más complejas.
- Referencia reproducible de aprendizaje por imitación: sirve como plantilla para equipos que quieran grabar su propio dataset con LeRobot y entrenar una política ACT con la misma configuración (20.000 pasos, batch 16, lr 1e-5).
- Evaluación de pipelines de datos robóticos: al estar entrenado sobre 50 episodios y 37.739 fotogramas, permite estudiar cómo varía el éxito según la cantidad y calidad de teleoperación.
- Prototipado de manipulación con dos cámaras: el uso conjunto de vista cenital y de muñeca es un caso práctico para comparar configuraciones de sensores en robots de bajo coste.
- Educación e investigación en robótica: el tamaño (0,2 GB, 51,7 M de parámetros) y la licencia Apache 2.0 lo hacen adecuado para cursos y experimentos académicos sin coste de licencia.
- Base para fine-tuning en tareas afines: al ser una política ACT estándar en LeRobot, puede reentrenarse con nuevos datasets de pick-and-place cambiando `--dataset.repo_id` y `--policy.repo_id`.
- Integración en celdas de demostración: despliegue en ferias o demos con un SO-101 y dos cámaras OpenCV a 30 FPS, con ejecución acotada mediante `--duration`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet"), por lo que no hay tasas de éxito, latencias ni comparativas numéricas verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y dos entradas de imagen de 3x480x640, el modelo cabe holgadamente en GPUs consumer de 4-8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se documenta `--policy.device=cuda` en el entrenamiento, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no se aportan mediciones.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte de cámaras OpenCV a 640x480 y 30 FPS. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. La ejecución se realiza a 30 FPS (frecuencia del dataset), pero no se publican cifras de latencia por inferencia.

## Comparativa con modelos similares

No se dispone de datos comparativos en la información proporcionada. Como referencia cualitativa, ACT es una alternativa a políticas de imitación como Diffusion Policy o VQ-BeT, pero no se aportan parámetros, contextos, rendimientos ni licencias de esos modelos en la documentación disponible, por lo que la comparativa numérica queda como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act (este modelo) | 51.668.614 | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face (LeRobot) |
| Alternativas (Diffusion Policy, VQ-BeT, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 50 episodios de un único operador y entorno, la política probablemente sobreajusta a posiciones, iluminación y objetos vistos en el dataset.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento (nuevas posiciones de cubos, distractores, cambios de luz).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto. La tarea está fijada a "Place the cubes on the white paper".
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican cláusulas adicionales en la información disponible.
- Caveats para producción: no hay evaluación en robot real publicada, por lo que la tasa de éxito es desconocida; el despliegue exige calibrar el `so_follower`, los índices de cámara y los nombres de observación (`top`, `wrist`) para que coincidan con los del entrenamiento; el modelo está acoplado a la morfología del SO-101 y a la resolución 480x640.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/knight7024/act_so101_pick_place_5_cubes_white_paper_place_5_cubes_white_paper
- Dataset de entrenamiento: https://huggingface.co/datasets/knight7024/so101_pick_place_5_cubes_white_paper
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=knight7024/so101_pick_place_5_cubes_white_paper
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
