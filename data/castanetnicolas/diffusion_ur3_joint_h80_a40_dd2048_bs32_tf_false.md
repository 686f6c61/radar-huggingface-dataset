# castanetnicolas/diffusion_ur3_joint_H80_A40_dd2048_bs32_tf_false

## Resumen

Este repositorio contiene una política de control visuomotor entrenada con el método Diffusion Policy sobre el framework LeRobot de Hugging Face. No es un modelo de lenguaje: es un modelo de imitación para robótica que, a partir de observaciones del estado articular y de dos cámaras, genera trayectorias de acción multimodales y suaves mediante un proceso generativo de difusión. El autor es el usuario castanetnicolas y el modelo está diseñado para un robot UR3 (Universal Robots) con siete dimensiones de acción y estado.

El modelo resuelve el problema de la manipulación robótica rica en contactos, donde las políticas deterministas tienden a colapsar en promedios poco útiles. Al modelar la distribución de acciones como un proceso de difusión, produce trayectorias coherentes y multimodales, adecuadas para tareas de pick-and-place y manipulación fina. Su tamaño es de 277.900.231 parámetros (unos 278 millones) y el repositorio ocupa 1,1 GB.

La relevancia es limitada a nivel de producción: se trata de un experimento de entrenamiento con una única tarea denominada "test", sin resultados de evaluación publicados, cero descargas y cero likes en el momento de la consulta. Resulta útil como referencia técnica de cómo se configura una política Diffusion Policy con LeRobot 0.6.1 sobre un UR3, pero no como un modelo listo para desplegar en un caso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor), implementado en LeRobot |
| Parametros totales | 277.900.231 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje; horizonte de predicción H=80 pasos según el nombre del repo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | UR3 |
| Cámaras | front, wrist |
| Entrada observation.state | STATE, forma (7,) |
| Entrada observation.images.front | VISUAL, forma (3, 240, 320) |
| Entrada observation.images.wrist | VISUAL, forma (3, 240, 320) |
| Salida action | ACTION, forma (7,) |
| Librería | lerobot 0.6.1 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La arquitectura es Diffusion Policy, descrita en el paper arXiv:2303.04137. Se trata de un modelo de difusión condicionado por observaciones (estado articular de 7 dimensiones y dos imágenes RGB de 240x320 píxeles) que genera secuencias de acciones de 7 dimensiones. El nombre del repositorio sugiere un horizonte de predicción de 80 pasos (H80) y una dimensión de difusión de 2048 (dd2048), aunque estos valores no se detallan en la model card. La política está integrada en LeRobot, que actúa como capa de entrenamiento, serialización y despliegue.

El entrenamiento se realizó sobre el dataset castanetnicolas/ur3_50_test_0_joint, compuesto por 100 episodios, 47.701 fotogramas a 30 FPS y una única tarea etiquetada como "test". La configuración reportada incluye 300.000 pasos de entrenamiento, batch size de 32, optimizador Adam, learning rate 0,0001 y semilla 1000. No se documenta el número de tokens ni composición del dataset más allá de lo indicado, y no hay evidencia de RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de imitación. La innovación principal es el propio enfoque de difusión aplicado a control, que evita el colapso multimodal de las políticas deterministas y produce trayectorias suaves.

## Capacidades

- Generación de trayectorias de acción de 7 dimensiones para un robot UR3 a partir de estado articular e imágenes de cámara frontal y de muñeca.
- Control visuomotor multimodal: la difusión permite representar varias soluciones válidas para una misma observación.
- Manipulación rica en contactos, el escenario para el que Diffusion Policy fue diseñado.
- Ejecución en bucle cerrado mediante `lerobot-rollout` con estrategia base, sin grabación de episodios.
- Soporte de tool calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: no hay modo thinking, visión general, audio ni otras funciones fuera del control robótico.

## Casos de uso

- Pick-and-place sobre UR3: la política consume el estado articular y las dos cámaras para generar acciones de agarre y colocación, aprovechando la suavidad de las trayectorias de difusión en tareas de contacto.
- Manipulación fina en laboratorio: útil como punto de partida para experimentos de imitación con un UR3 real, dado que el repositorio incluye la configuración completa de entrenamiento.
- Reproducción de experimentos de Diffusion Policy: sirve como referencia de cómo se entrena y serializa una política de difusión con LeRobot 0.6.1.
- Base para fine-tuning con nuevos datasets: el comando `lerobot-train` documentado permite reentrenar sobre otros conjuntos manteniendo el tipo de política `diffusion`.
- Evaluación comparativa de métodos de imitación: al ser un modelo pequeño (278M parámetros) y con licencia Apache 2.0, se puede usar como baseline frente a ACT, VQ-BeT u otras políticas de LeRobot.
- Docencia y formación en robótica de imitación: el flujo completo (grabación, entrenamiento, rollout) está documentado y es reproducible en hardware de laboratorio.
- Prototipado de pipelines de inferencia en robot real: el comando de rollout con duración configurable permite validar latencia y comportamiento antes de integrar en un sistema mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja la tabla de éxito por tarea sin rellenar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 277,9 millones de parámetros en fp32 se requieren aproximadamente 1,1 GB solo para pesos, más el coste de las dos imágenes de entrada y del proceso de difusión iterativo, que puede elevar el consumo a varios GB según el número de pasos de muestreo.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU consumer moderna (RTX 3060 12 GB o superior) debería ser suficiente para inferencia, y para entrenamiento se recomienda al menos una RTX 4090 o una A100/H100 si se busca throughput alto.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, 4060 Ti, 4070, 4080 y 4090, aunque no hay mediciones publicadas.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), integración con PyTorch; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El proceso de difusión implica varios pasos de denoising por acción, lo que típicamente añade latencia frente a políticas deterministas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castanetnicolas/diffusion_ur3_joint_H80_A40_dd2048_bs32_tf_false | 277,9 M | H=80 (según nombre del repo) | UR3, 7 dims, 2 cámaras | Apache 2.0 | Hugging Face, 0 descargas |
| Políticas ACT en LeRobot | no disponible | no disponible | Imitación visuomotora | según repo | Amplia en el Hub de LeRobot |
| Políticas VQ-BeT en LeRobot | no disponible | no disponible | Imitación visuomotora | según repo | Disponibles en LeRobot |
| Diffusion Policy original (referencia) | no disponible | no disponible | Manipulación general | MIT (código) | Repositorio oficial del paper |

La comparación cuantitativa con alternativas no está disponible porque no se han publicado métricas de éxito para esta política. A nivel cualitativo, Diffusion Policy se distingue de ACT y VQ-BeT por su modelado generativo de la distribución de acciones, lo que suele mejorar en tareas con múltiples modos válidos y contactos ricos, a costa de mayor latencia de inferencia.

## Limitaciones y advertencias

- Sin resultados de evaluación: no hay tasas de éxito ni comparaciones con baselines, por lo que no se puede afirmar que la política funcione correctamente.
- Dataset de una sola tarea ("test") con 100 episodios: la generalización es muy limitada y probablemente solo válida para el entorno exacto de grabación.
- Sesgos conocidos: no documentados, pero al entrenar con un único operador y entorno, la política puede sobreajustarse a posiciones, iluminación y objetos concretos.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de generar trayectorias no válidas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje natural y su "contexto" es el estado y las imágenes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Dependencia de LeRobot 0.6.1: cambios de versión en la librería pueden romper la carga del modelo.
- Hardware específico: el despliegue requiere un UR3 con dos cámaras configuradas con los mismos nombres de observación (`front`, `wrist`); cualquier variación exige reentrenamiento.
- El nombre del repositorio sugiere hiperparámetros (H80, dd2048) que no están confirmados en la model card y no deben tomarse como especificación oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_ur3_joint_H80_A40_dd2048_bs32_tf_false
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/ur3_50_test_0_joint
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware de LeRobot: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos LeRobot: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/ur3_50_test_0_joint
