# hums1207/smolvla_dual_so102_organize_cloth_80k

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para control robótico mediante imitación y desplegable en hardware de consumo. Esta ficha concreta, `hums1207/smolvla_dual_so102_organize_cloth_80k`, es un fine-tuning del modelo base `lerobot/smolvla_base` sobre el dataset `hums1207/organize_cloth`, orientado a una tarea específica de manipulación textil con un robot bimanual de tipo `dual_so102_client`.

El modelo consume observaciones multimodales (estado articular de 14 dimensiones y tres cámaras RGB de 480x640) y produce acciones continuas de 14 dimensiones, correspondientes a los dos brazos del robot. Con 450 millones de parámetros y un tamaño de repositorio de 1,2 GB, se posiciona como una alternativa ligera frente a VLA de mayor escala, permitiendo inferencia en GPUs consumer y ciclos de entrenamiento asequibles.

Su relevancia radica en demostrar el flujo completo de LeRobot: grabación de datos, entrenamiento de políticas y despliegue en robot real. La tarea aprendida es concreta ("pasar el rodillo quitapelusas sobre la camisa y doblar las mangas"), lo que lo convierte en un ejemplo reproducible de fine-tuning de VLA para manipulación deformable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, SmolVLA |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors sin cuantización publicada) |
| Idiomas soportados | no disponible (instrucciones en inglés en la tarea entrenada) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | dual_so102_client |
| Cámaras de entrada | cam_top, cam_wrist_left, cam_wrist_right |
| Dimensión de estado | (14,) |
| Dimensión de acción | (14,) |
| Resolución de imagen | 480x640, 3 canales |
| Tamaño del repositorio | 1,2 GB |
| Librería | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un codificador de lenguaje y un cabezal de acciones, entrenada para imitación sobre demostraciones de robot. El modelo base `lerobot/smolvla_base` se ha preentrenado sobre datos diversos de manipulación y este checkpoint se ha afinado sobre el dataset `hums1207/organize_cloth`, compuesto por 36 episodios y 72.357 fotogramas a 30 FPS, con la instrucción "Roll the lint roller over the shirt and fold the sleeves."

La configuración de entrenamiento reportada incluye 40.000 pasos, batch size de 4, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.6.1. No se especifican en la información disponible detalles sobre el número total de tokens, composición del dataset de preentrenamiento ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal para este checkpoint concreto.

## Capacidades

- Control robótico bimanual mediante imitación: genera trayectorias de 14 dimensiones a partir de estado articular y tres vistas de cámara.
- Percepción visual multimodal: procesa simultáneamente cámara cenital y dos cámaras de muñeca para guiar la manipulación.
- Ejecución de instrucciones en lenguaje natural: acepta una descripción textual de la tarea como condicionamiento.
- Manipulación de objetos deformables: entrenado específicamente para pasar un rodillo sobre una camisa y doblar mangas.
- Despliegue en hardware de consumo: gracias a sus 450 M de parámetros, es viable en GPUs de gama media.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` y `lerobot-train` para ejecución y reentrenamiento.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, audio ni modo thinking en la información disponible.

## Casos de uso

- Automatización de tareas textiles domésticas: el modelo ejecuta la secuencia de pasar el rodillo quitapelusas y doblar mangas sobre un robot bimanual `dual_so102_client`, aprovechando las tres cámaras para localizar la prenda y coordinar ambos brazos.
- Base para fine-tuning en nuevas tareas de manipulación: al partir de `lerobot/smolvla_base` y usar LeRobot 0.6.1, un equipo puede grabar su propio dataset y reentrenar con `lerobot-train` en pocas horas de GPU.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para estudiar el efecto del número de episodios (36) y pasos (40.000) en el éxito de una política VLA.
- Prototipado rápido en laboratorio: su tamaño (1,2 GB) permite iterar en estaciones de trabajo con una sola GPU consumer, sin infraestructura de clúster.
- Evaluación de pipelines de datos robóticos: el dataset `organize_cloth` (72.357 fotogramas a 30 FPS) y el checkpoint permiten validar herramientas de visualización y anotación de LeRobot.
- Demostración educativa de VLA: adecuado para cursos y talleres donde se quiera mostrar el ciclo completo grabación-entrenamiento-despliegue en robot real.
- Benchmark de manipulación deformable: útil como línea base para comparar políticas VLA en tareas con ropa, donde la geometría del objeto cambia durante la ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito en robot real ni de comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en safetensors (fp32/bf16), el peso ronda 0,9-1,8 GB, por lo que la inferencia cabe holgadamente en GPUs con 8 GB o más, sumando el coste de procesar tres imágenes de 480x640.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); para entrenamiento se recomienda 16 GB o más (RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB en adelante; no se especifica VRAM mínima oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch/CUDA; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles; dependen del robot, de la frecuencia de control (30 FPS en el dataset) y del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_dual_so102_organize_cloth_80k (este) | 450 M | no disponible | Manipulación textil bimanual | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | no disponible | VLA base para fine-tuning | no disponible en la información | Hugging Face |
| Políticas ACT / Diffusion Policy en LeRobot | no disponible | no disponible | Imitación robótica | no disponible | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su robustez fuera del dataset de entrenamiento.
- Dataset muy reducido: 36 episodios y una única tarea ("Roll the lint roller over the shirt and fold the sleeves"), lo que limita la generalización a otras prendas, posiciones o iluminaciones.
- Dependencia del hardware: entrenado para el robot `dual_so102_client` con tres cámaras concretas; no funcionará en otras configuraciones sin reentrenamiento.
- Riesgo de sobreajuste al entorno de grabación: cambios en la disposición de cámaras, iluminación o fondo pueden degradar el comportamiento.
- Sesgos: no documentados, pero al derivar de un dataset pequeño y específico puede heredar sesgos de las demostraciones del operador.
- Alucinación en acciones: como política de imitación, puede generar trayectorias erráticas o inseguras ante observaciones fuera de distribución; requiere supervisión y paradas de seguridad en producción.
- Idiomas: la instrucción de tarea está en inglés; no se documenta soporte multilingüe.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del modelo base y del dataset asociado.
- Fecha de creación futura (2026-12-12) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hums1207/smolvla_dual_so102_organize_cloth_80k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/hums1207/organize_cloth
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot en GitHub: https://github.com/huggingface/lerobot
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=hums1207/organize_cloth
