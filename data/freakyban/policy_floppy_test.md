# Freakyban/policy_floppy_test

## Resumen

`Freakyban/policy_floppy_test` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado por primera vez en el artículo arXiv:2304.13705. El modelo lo ha desarrollado el usuario Freakyban y se distribuye a través de Hugging Face Hub con la librería LeRobot, el framework de robótica de Hugging Face. Su función es predecir fragmentos cortos de acciones (action chunks) a partir de observaciones visuales y del estado del robot, en lugar de predecir un único paso, lo que reduce el error de acumulación en tareas de manipulación.

El modelo está especializado en una única tarea: "put the duck in a box" (meter el pato en una caja), aprendida a partir de 30 episodios y 9.172 fotogramas grabados a 30 FPS con un robot `so_follower` y dos cámaras (`wrist` y `top`). Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo pequeño orientado a inferencia en tiempo real sobre hardware modesto. Su relevancia es limitada: se trata de un artefacto de prueba o demostración, no de un modelo generalista, y no cuenta con resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de robótica por episodio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Libreria | lerobot |
| Tamano del repositorio | 0,2 GB |
| Tipo de robot | so_follower |
| Camaras | wrist, top |
| Entrada | observation.state (6,), observation.images.wrist (3, 480, 640), observation.images.top (3, 480, 640) |
| Salida | action (6,) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (procesa las imágenes de las cámaras `wrist` y `top` a 480x640 píxeles) con un transformer que genera "chunks" de acciones, es decir, secuencias cortas de comandos de control en lugar de un único paso. Esta predicción por fragmentos mitiga el problema de compounding error típico de las políticas paso a paso y suele mejorar las tasas de éxito en tareas de manipulación. La política consume el estado del robot (vector de 6 dimensiones) y las dos vistas de imagen, y produce un vector de acción de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `Freakyban/Floppy_Woopy_20261214_150836`, compuesto por 30 episodios y 9.172 fotogramas a 30 FPS de la tarea "put the duck in a box". La configuración registrada es de solo 20 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. Este número de pasos es extremadamente bajo para una política de imitación, lo que sugiere que se trata de una ejecución de prueba o de validación del pipeline más que de un modelo entrenado hasta convergencia. No se documenta el uso de RLHF, DPO ni técnicas de refuerzo.

## Capacidades

- Predicción de acciones robóticas por fragmentos (action chunking) para un robot `so_follower`.
- Procesamiento de observaciones multimodales: estado proprioceptivo de 6 dimensiones y dos cámaras RGB de 480x640 (`wrist` y `top`).
- Ejecución de una única tarea especializada: "put the duck in a box".
- Inferencia en tiempo real a 30 FPS, coherente con la tasa de captura del dataset de entrenamiento.
- Integración con el ecosistema LeRobot mediante los comandos `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Replicación de la tarea de manipulación "put the duck in a box": el modelo se ejecuta con `lerobot-rollout` sobre un robot `so_follower` equipado con dos cámaras y reproduce la política aprendida durante 60 segundos o de forma indefinida.
- Validación del pipeline de entrenamiento de LeRobot: al haberse entrenado con solo 20 pasos, sirve como prueba de humo (smoke test) para verificar que la instalación, la grabación de datos y el despliegue funcionan de extremo a extremo.
- Punto de partida para fine-tuning con datos propios: la configuración `--policy.type=act` permite reentrenar la política sobre un dataset nuevo con el mismo formato de observaciones y acciones.
- Docencia y demostración de aprendizaje por imitación: el modelo y su dataset asociado (30 episodios, 9.172 fotogramas) permiten ilustrar el flujo completo de teleoperación, grabación y entrenamiento de una política ACT.
- Investigación sobre action chunking: sirve como referencia reproducible para comparar el efecto del tamaño del chunk y del número de pasos de entrenamiento en tareas de manipulación sencillas.
- Integración en bancos de pruebas de robótica: al ocupar 0,2 GB y tener 51,7 M de parámetros, puede desplegarse en equipos de laboratorio con GPU modesta para pruebas de latencia y estabilidad del control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repositorio), la inferencia en fp32 requeriría del orden de 0,2-0,5 GB de VRAM, aunque no se documenta la precisión de los pesos.
- GPU recomendadas: no disponibles. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica soporte para GPU NVIDIA, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del modelo, aunque no hay confirmación en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte para cámaras OpenCV a 640x480 y 30 FPS. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de robótica.
- Latencia y throughput estimados: no disponibles; la única referencia temporal es la tasa de 30 FPS del dataset de entrenamiento.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas ACT, Diffusion Policy u otros métodos de imitación para robótica.

## Limitaciones y advertencias

- Entrenamiento mínimo: solo 20 pasos con batch size 8, lo que hace muy improbable que la política haya convergido; no debe esperarse un rendimiento fiable en robot real.
- Especialización extrema: entrenada para una única tarea ("put the duck in a box") y un único tipo de robot (`so_follower`); no generaliza a otras tareas, objetos ni morfologías.
- Sin evaluación publicada: no existen tasas de éxito ni pruebas en robot real que respalden su funcionamiento.
- Licencia no especificada: la model card marca la licencia como "[More Information Needed]" y el Hub no la declara, por lo que el uso comercial queda sin marco legal claro.
- Dependencia de hardware específico: requiere un robot `so_follower` y dos cámaras con los nombres `wrist` y `top` y resolución 480x640 a 30 FPS; cualquier desviación en la configuración de sensores invalida las observaciones.
- Sesgos y alucinación: no aplican en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de acciones erráticas fuera de la distribución de entrenamiento (posiciones de objeto, iluminación o distracciones distintas a las del dataset).
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no procesa instrucciones en lenguaje natural; la tarea está fijada en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Freakyban/policy_floppy_test
- Dataset de entrenamiento: https://huggingface.co/datasets/Freakyban/Floppy_Woopy_20261214_150836
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Freakyban/Floppy_Woopy_20261214_150836
