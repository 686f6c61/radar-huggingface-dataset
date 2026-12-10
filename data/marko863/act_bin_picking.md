# marko863/act_bin_picking

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, reduciendo el error de composición acumulado en tareas de manipulación de horizonte largo. Este repositorio concreto, `marko863/act_bin_picking`, es una política entrenada con LeRobot sobre un robot Seeed B601 DM Follower con tres cámaras (muñeca, superior y lateral) para la tarea de recoger cubos y depositarlos en un contenedor.

El modelo consume el estado articular de 7 dimensiones y tres flujos de imagen RGB de 480x640, y produce un vector de acción de 7 dimensiones a 30 FPS. Con 51,67 millones de parámetros y un repositorio de 0,4 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de consumo, no a despliegue en servidor.

Su relevancia es práctica: demuestra el flujo completo de LeRobot (grabación de datos teleoperados, entrenamiento y despliegue) sobre un brazo robótico de bajo coste, con licencia Apache 2.0 y pesos en safetensors. No obstante, se trata de una política específica de tarea y de robot, sin resultados de evaluación publicados ni capacidades de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por la configuración de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada ni salida de texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio LeRobot) |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Tipo de robot | `seeed_b601_dm_follower` |
| Camaras | `wrist`, `top`, `side` (3 x RGB 480x640) |
| Entrada de estado | `observation.state`, forma (7,) |
| Salida de accion | `action`, forma (7,) |
| Frecuencia de datos | 30 FPS |
| Episodios de entrenamiento | 190 |
| Fotogramas de entrenamiento | 242.656 |
| Pasos de entrenamiento | 50.000 |
| Batch size | 16 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.2 |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

ACT sigue un esquema de aprendizaje por imitación supervisado. Un codificador visual procesa las tres cámaras (muñeca, superior y lateral) y fusiona sus representaciones con el estado propioceptivo de 7 dimensiones; un transformer codificador-decoder genera un chunk de acciones futuras en lugar de una única acción, lo que mitiga el problema de error de composición y estabiliza el control. La variante de ACT implementada en LeRobot incorpora además una predicción auxiliar de estilo CVAE sobre la variable latente para modelar la multimodalidad de las demostraciones humanas.

El entrenamiento se realizó exclusivamente sobre el dataset `marko863/bin_picking_3cam`: 190 episodios teleoperados, 242.656 fotogramas a 30 FPS, una única instrucción de tarea ("Pick up the cubes and place them in the bin"), 50.000 pasos con batch de 16 y AdamW a learning rate 1e-05. No se documenta uso de RLHF, DPO ni datos externos; el corpus es enteramente demostraciones humanas del propio autor.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 7 dimensiones para un brazo follower a partir de observaciones visuales y de estado.
- Aprendizaje por imitación multi-cámara: fusiona tres vistas RGB (muñeca, superior, lateral) para estimar la posición de objetos y planificar el agarre.
- Predicción de chunks de acción: emite secuencias cortas de acciones coherentes, lo que reduce el jitter y el error acumulado frente a políticas paso a paso.
- Ejecución en tiempo real: diseñado para inferencia a 30 FPS sobre hardware modesto.
- Tarea única: únicamente "recoger cubos y colocarlos en el contenedor"; no generaliza a otras instrucciones.
- Sin capacidades de lenguaje: no procesa ni genera texto, no soporta tool calling ni razonamiento multi-paso simbólico.
- Sin capacidades de visión general: las cámaras se usan como entrada de control, no para descripción, OCR ni VQA.

## Casos de uso

- Clasificación y picking de piezas en línea de laboratorio: la política puede ejecutar ciclos repetidos de recogida y depósito de cubos sobre una cinta o mesa, adecuada por su entrenamiento específico en esa tarea y su inferencia a 30 FPS.
- Prototipado de flujos de imitación con LeRobot: sirve como referencia reproducible para validar la cadena completa (grabación con `lerobot-record`, entrenamiento con `lerobot-train`, despliegue con `lerobot-rollout`) antes de escalar a tareas propias.
- Banco de pruebas de hardware de bajo coste: útil para validar el brazo Seeed B601 DM Follower y la calibración de tres cámaras en un entorno controlado.
- Base para fine-tuning con datos propios: al estar en formato LeRobot y licencia Apache 2.0, puede reentrenarse con un dataset propio de otra tarea de manipulación manteniendo la arquitectura ACT.
- Investigación en aprendizaje por imitación: permite comparar variantes de ACT, tamaños de chunk o configuraciones de cámaras sobre una tarea de referencia con dataset público asociado.
- Demostraciones educativas de robótica: reproducible en talleres y cursos por su tamaño reducido (0,4 GB) y su integración con el CLI de LeRobot.
- Automatización de tareas de recogida en almacén a pequeña escala: solo tras validar la tasa de éxito en el entorno real, dado que no hay métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet"). No se dispone de tasas de éxito, MMLU, HumanEval ni métricas equivalentes, que además no aplican a un modelo de control motor.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,67 M de parámetros (aproximadamente 0,2 GB en fp32 y 0,1 GB en fp16), por lo que la carga de pesos es marginal; el coste dominante es el procesamiento de tres imágenes de 480x640 por paso.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM efectiva para el pipeline completo (tres cámaras, preprocesado y política). Una RTX 3060, RTX 4060 o superior es suficiente; A100/H100 no aportan ventaja significativa para este tamaño.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas con 4 GB o más; también es viable en CPU para pruebas lentas, aunque no a 30 FPS.
- Opciones de despliegue: `lerobot-rollout` con `--policy.path=marko863/act_bin_picking`; el ecosistema LeRobot usa PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas de este tipo.
- Latencia y throughput: no disponibles de forma medida. El diseño apunta a control a 30 FPS, pero la latencia real depende de la GPU, del driver de las cámaras y del bus del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| marko863/act_bin_picking | 51,67 M | 3 camaras + estado (7,) | Pick and place de cubos | Apache 2.0 | Hugging Face (18 descargas) |
| ACT original (paper 2304.13705) | no disponible en la informacion | 4 camaras + estado | Simulacion y robot real (ALOHA) | codigo abierto segun paper | Paper y repositorio de referencia |
| Otras politicas LeRobot (p. ej. Diffusion Policy, pi0) | no disponible en la informacion | variables | manipulacion diversa | variable | Hugging Face / LeRobot |

La comparación cuantitativa con alternativas no es posible: no hay métricas de éxito publicadas para esta política ni datos de rendimiento de los comparadores en la información proporcionada. La diferencia principal frente a Diffusion Policy es el mecanismo de generación de acciones (chunks deterministas con latente CVAE frente a difusión iterativa), y frente a modelos tipo pi0, el tamaño y la ausencia de preentrenamiento a gran escala.

## Limitaciones y advertencias

- Especialización extrema: entrenada para una única instrucción y un único robot (`seeed_b601_dm_follower`); no funciona con otras morfologías sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito medida, por lo que no puede recomendarse para producción sin una validación propia en el entorno real.
- Sensibilidad al entorno: cambios de iluminación, posiciones de objetos, fondos o calibración de cámaras pueden degradar el rendimiento; el dataset no documenta variabilidad controlada.
- Dependencia de las tres cámaras: los nombres y la resolución de las cámaras deben coincidir exactamente con las claves de observación (`wrist`, `top`, `side`), lo que limita la portabilidad.
- Riesgo de sobreajuste: 190 episodios y 50.000 pasos sobre una tarea simple; la generalización a nuevas disposiciones no está demostrada.
- Sin capacidades lingüísticas ni de razonamiento simbólico: no admite tool calling, agentes ni instrucciones en lenguaje natural más allá de la cadena de tarea fija.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene conservar la atribución del paper y de LeRobot.
- Datos de entrenamiento no auditados: no se documentan sesgos del dataset ni condiciones de recogida, lo que dificulta evaluar su robustez fuera del laboratorio del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marko863/act_bin_picking
- Dataset de entrenamiento: https://huggingface.co/datasets/marko863/bin_picking_3cam
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=marko863/bin_picking_3cam
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rapida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
