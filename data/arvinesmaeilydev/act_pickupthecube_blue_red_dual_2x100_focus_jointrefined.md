# arvinesmaeilydev/act_PickUpTheCube_Blue_Red_Dual_2x100_Focus_JointRefined

## Resumen

`act_PickUpTheCube_Blue_Red_Dual_2x100_Focus_JointRefined` es una política de imitación basada en Action Chunking with Transformers (ACT), el método presentado en el paper arXiv 2304.13705 (Zhao et al., 2023). El modelo ha sido entrenado con la librería LeRobot de Hugging Face por el usuario `arvinesmaeilydev` y está publicado en el Hub con licencia Apache 2.0. No es un modelo de lenguaje: es un controlador visomotor que mapea observaciones (estado articular de 6 dimensiones y dos cámaras RGB de 480x640) a comandos de acción de 6 dimensiones para un robot de tipo `so_follower` (SO-100/SO-101 de bajo coste).

La política resuelve una tarea concreta de manipulación: recoger un cubo azul o un cubo rojo. El dataset de entrenamiento contiene 200 episodios teleoperados (90679 frames a 30 FPS) repartidos entre las dos tareas, con dos cámaras (vista superior y vista de muñeca). El modelo se entrenó durante 20000 pasos con batch de 32, optimizador AdamW y learning rate 1e-5, usando LeRobot 0.6.2.

Su relevancia es práctica: sirve como referencia reproducible de un pipeline completo de imitation learning en robótica de bajo coste, desde la grabación de datos hasta el despliegue con `lerobot-rollout`. No hay evaluación cuantitativa publicada por el autor, por lo que su rendimiento real en robot debe validarse empíricamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones con chunking |
| Parámetros totales | no disponible (el recuento del Hub no está verificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política robótica; ventana de observación definida por la configuración de ACT) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo visomotor, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` (SO-100/SO-101) |
| Cámaras de entrada | `top` y `wrist`, RGB 3x480x640 |
| Dimensión de observación | estado articular (6,) |
| Dimensión de acción | (6,) |
| Frecuencia de control | 30 FPS (según dataset) |
| Tamaño del repo | 2.5 GB |

## Arquitectura y entrenamiento

ACT es un método de imitation learning que predice chunks de acciones (varias acciones futuras de una vez) en lugar de pasos individuales, lo que reduce el error de compounding y mejora la estabilidad del control. La arquitectura combina un backbone visual (típicamente ResNet) para procesar las dos cámaras con un transformer encoder-decoder que fusiona las features visuales con el estado articular y genera la secuencia de acciones. El modelo incluye una componente de predicción de estilo CVAE durante el entrenamiento para modelar la variabilidad de las demostraciones humanas.

El entrenamiento se realizó sobre 200 episodios teleoperados (90679 frames, 30 FPS) del dataset `PickUpTheCube_Blue_Red_Dual_2x100_Focus_JointRefined`, con dos tareas ("pick up the blue cube" y "pick up the red cube"). Configuración: 20000 pasos, batch 32, AdamW, lr 1e-5, semilla 1000, LeRobot 0.6.2. No se documenta el número de tokens ni composición del dataset más allá de los episodios y frames indicados, ni si hubo RLHF/DPO (no aplica en imitation learning).

## Capacidades

- Control visomotor para manipulación robótica de recogida de objetos (cubo azul y cubo rojo).
- Fusión de dos vistas RGB (superior y de muñeca) con estado articular de 6 dimensiones.
- Predicción de chunks de acciones de 6 dimensiones a 30 FPS.
- Ejecución condicionada por instrucción de tarea en lenguaje natural ("pick up the blue cube" / "pick up the red cube").
- Despliegue mediante `lerobot-rollout` con `strategy.type=base` (sin grabación de episodios).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües: es una política específica de tarea.

## Casos de uso

- Recogida de cubos en entorno de laboratorio: el modelo ejecuta la política entrenada para levantar el cubo azul o rojo con un SO-100/SO-101, usando las dos cámaras para localizar el objeto y el estado articular para el control fino.
- Base para fine-tuning en tareas de pick-and-place: al estar entrenado con LeRobot, se puede reentrenar con `lerobot-train` sobre un dataset propio para nuevas posiciones u objetos, aprovechando el pipeline existente.
- Benchmark de referencia para comparar métodos de imitation learning en robótica de bajo coste: sirve como baseline ACT reproducible con hiperparámetros documentados.
- Docencia y formación en robótica: ejemplo completo de grabación teleoperada, entrenamiento y despliegue con LeRobot 0.6.2.
- Pruebas de robustez ante variaciones de iluminación y posicionamiento: al no haber evaluación publicada, es un caso de uso para medir la degradación del modelo en condiciones fuera de distribución.
- Integración en pipelines de evaluación automatizada: el comando `lerobot-rollout` permite lanzar ejecuciones con `--duration` acotada y registrar resultados para comparar checkpoints.
- Prototipado de control visomotor dual-camera: la configuración top+wrist es directamente reutilizable para otras tareas de manipulación que requieran percepción cercana y global.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito por tarea, ni de comparaciones con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repo es de 2,5 GB (incluye pesos safetensors y artefactos de entrenamiento), pero el recuento de parámetros no está verificado y no debe inferirse de ese tamaño.
- GPU recomendadas: no especificadas por el autor. Por el tipo de política ACT (backbone visual + transformer pequeño), es habitual que quepa en GPUs consumer, pero no hay dato confirmado en la información proporcionada.
- ¿Cabe en GPU consumer? No confirmado; depende del backbone visual y del tamaño real de los pesos, no disponible.
- Opciones de despliegue: `lerobot-rollout` (CLI de LeRobot) con `--policy.path` apuntando al repo; entrenamiento con `lerobot-train` y `--policy.type=act`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponibles. El control opera a 30 FPS según el dataset, pero no se confirma que la inferencia alcance ese régimen en hardware concreto.

## Comparativa con modelos similares

| Modelo | Método | Tipo de robot | Cámaras | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| act_PickUpTheCube_Blue_Red_Dual_2x100_Focus_JointRefined | ACT | so_follower | top, wrist | Pick cubo azul/rojo | Apache 2.0 | Hugging Face Hub |
| Otros checkpoints ACT en LeRobot Hub | ACT | variable | variable | variable | variable | Hugging Face Hub |
| Políticas Diffusion Policy (LeRobot) | Diffusion Policy | variable | variable | variable | variable | Hugging Face Hub |
| Políticas π0 / VLA (referencia) | VLA | variable | variable | multi-tarea | variable | variable |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas. La comparación anterior es cualitativa y basada en la categoría del método.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasas de éxito ni validación en robot real documentada; el rendimiento debe medirse antes de cualquier uso en producción.
- Específico de tarea: solo entrenado para "pick up the blue cube" y "pick up the red cube"; no generaliza a otros objetos, posiciones o instrucciones sin reentrenamiento.
- Dependencia de hardware: requiere un robot `so_follower` y dos cámaras con nombres `top` y `wrist` que coincidan con las claves de observación del entrenamiento; cualquier desviación rompe la política.
- Sensibilidad a condiciones de captura: iluminación, calibración de cámaras y posicionamiento inicial pueden degradar el comportamiento; no documentado por el autor.
- Riesgo de alucinación en sentido robótico: la política puede generar acciones plausibles pero incorrectas ante estados fuera de distribución, sin mecanismo de verificación.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del dataset asociado.
- Idiomas: no aplica; el condicionamiento por tarea es textual en inglés ("pick up the blue cube" / "pick up the red cube").
- Fecha de creación futura (2026-12-11): metadato del Hub que puede indicar un artefacto de publicación; conviene verificar la integridad del repo antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arvinesmaeilydev/act_PickUpTheCube_Blue_Red_Dual_2x100_Focus_JointRefined
- Dataset de entrenamiento: https://huggingface.co/datasets/arvinesmaeilydev/PickUpTheCube_Blue_Red_Dual_2x100_Focus_JointRefined
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=arvinesmaeilydev/PickUpTheCube_Blue_Red_Dual_2x100_Focus_JointRefined
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
