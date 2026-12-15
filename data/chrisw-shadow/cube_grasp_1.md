# chrisw-shadow/cube_grasp_1

## Resumen

`chrisw-shadow/cube_grasp_1` es una política de imitación basada en Diffusion Policy, entrenada con la librería LeRobot de Hugging Face y publicada por el usuario chrisw-shadow. Su objetivo es controlar un robot UR10e equipado con una mano diestra Dexee para ejecutar la tarea "grasp the cube and lift it" (agarrar un cubo y levantarlo), una maniobra de manipulación con contacto rico.

El modelo sigue el enfoque de Diffusion Policy (Chi et al., 2023), que trata el control visuomotor como un proceso generativo de difusión: en lugar de predecir una acción puntual, genera trayectorias de acción multimodales y suaves, lo que mejora el rendimiento en tareas que requieren precisión de contacto. La política consume el estado del robot (39 dimensiones) y tres cámaras RGB de 480x640 (fija y dos de muñeca) y produce un vector de acción de 21 dimensiones a 50 FPS.

El repositorio ocupa 1,2 GB y declara 294.663.677 parámetros en los metadatos del Hub. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a experimentación en robótica más que a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusión para control visuomotor) |
| Parametros totales | 294.663.677 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de robótica; ventana de observación por paso, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | ur10e_dexee |
| Camaras | fixed, wrist_1, wrist_2 |
| Entrada observation.state | STATE, shape (39,) |
| Entradas visuales | VISUAL, shape (3, 480, 640) x 3 camaras |
| Salida action | ACTION, shape (21,) |
| Frecuencia de datos | 50 FPS |
| Tamano del repo | 1.2 GB |
| Version de LeRobot | 0.7.0 |

## Arquitectura y entrenamiento

La arquitectura es Diffusion Policy, un modelo que aprende una distribución sobre secuencias de acciones condicionada por las observaciones (estado del robot e imágenes de las tres cámaras). Durante la inferencia, el modelo parte de ruido y aplica un proceso de denoising iterativo para producir una trayectoria de acción de 21 dimensiones, lo que permite representar múltiples modos de comportamiento válidos y generar movimientos suaves, algo crítico en tareas de agarre con contacto físico.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `chrisw-shadow/ur10e_dexee_cube_grasp_rel`, que contiene 256 episodios, 102.400 frames a 50 FPS y la tarea "grasp the cube and lift it". La configuración de entrenamiento fue de 2.000 pasos, batch size 64, optimizador Adam, learning rate 1e-4 y semilla 1000. No se documenta el número de tokens (no aplica), la composición del dataset más allá de los episodios y frames indicados, ni si hubo etapas de RLHF o DPO (no aplica en este dominio).

## Capacidades

- Generación de trayectorias de acción multimodales para manipulación robótica mediante difusión.
- Control visuomotor a partir de tres cámaras RGB (fija, wrist_1, wrist_2) y estado del robot de 39 dimensiones.
- Ejecución de la tarea concreta "grasp the cube and lift it" en un robot UR10e con mano Dexee.
- Salida de acciones de 21 dimensiones a 50 FPS, adecuada para control en tiempo real.
- Integración nativa con el ecosistema LeRobot: comandos `lerobot-rollout` y `lerobot-train`.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Investigación en manipulación con contacto: reproducir el experimento de agarre de cubo con un UR10e y una mano Dexee para validar el enfoque Diffusion Policy en un banco de pruebas propio.
- Punto de partida para fine-tuning: usar los pesos como inicialización y reentrenar con `lerobot-train` sobre un dataset propio de tareas de pick-and-place, aprovechando la configuración de entrenamiento documentada.
- Benchmark interno de políticas de imitación: comparar el rendimiento de Diffusion Policy frente a otras políticas de LeRobot (ACT, etc.) sobre la misma tarea y robot.
- Docencia y formación en robótica de imitación: el repositorio incluye comandos de rollout y entrenamiento listos para usar, lo que facilita montar prácticas con el stack LeRobot.
- Validación de pipelines de datos: el dataset asociado (256 episodios, 102.400 frames, 50 FPS) sirve para probar herramientas de visualización y curado de datos de LeRobot.
- Prototipado de agarre en laboratorio: ejecutar la política en un UR10e real con las tres cámaras configuradas para evaluar la viabilidad de un flujo de extremo a extremo (grabación, entrenamiento, despliegue).
- Estudio de robustez de políticas de difusión: analizar cómo varía el éxito del agarre ante cambios de posición del cubo, iluminación o distracciones, aunque el autor no ha publicado resultados de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni comparaciones con otras políticas, ni métricas de entrenamiento (loss, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 294,7 M de parámetros en safetensors, una estimación orientativa en fp32 sería de aproximadamente 1,2 GB de pesos, más el coste de las tres cámaras de 480x640 y del proceso de denoising iterativo; no obstante, el autor no publica cifras.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica que se espera una GPU NVIDIA, pero no se especifica modelo.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño de parámetros es plausible en GPUs de consumo con suficiente VRAM, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), que es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El modelo opera a 50 FPS en los datos de entrenamiento, pero no se reporta latencia de inferencia en hardware concreto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa del mismo ecosistema, LeRobot incluye otras políticas (por ejemplo, ACT) que podrían servir de comparación, pero no hay datos de rendimiento de `cube_grasp_1` ni de esas alternativas en la información disponible para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chrisw-shadow/cube_grasp_1 | 294.663.677 | no aplica | sin resultados publicados | no disponible | Hugging Face (0 descargas) |
| Alternativas LeRobot (p. ej. ACT) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al estar entrenado con 256 episodios de una única tarea y un único robot, es probable que generalice mal a otras posiciones, objetos o configuraciones, pero el autor no documenta análisis de sesgo.
- Riesgo de alucinación: no aplica en el sentido de texto; en robótica el riesgo equivalente es generar trayectorias inválidas o inseguras ante observaciones fuera de distribución.
- Limitaciones de contexto o idioma: no aplica (no es un modelo de lenguaje). La política está condicionada a la tarea "grasp the cube and lift it" y a las claves de observación exactas (`observation.images.fixed`, `wrist_1`, `wrist_2`, `observation.state` de 39 dimensiones).
- Restricciones de licencia: la licencia figura como "no disponible" y la model card la marca como "[More Information Needed]". No se debe asumir uso comercial permitido sin consultar al autor.
- Caveats para producción: sin resultados de evaluación en robot real, cero descargas y cero likes, entrenamiento de solo 2.000 pasos y una única tarea. No es un modelo listo para producción; requiere validación propia antes de cualquier despliegue.
- Dependencia fuerte de LeRobot 0.7.0 y del formato de observaciones; cambios en la configuración de cámaras o en el orden de las claves romperían la inferencia.
- El repositorio no incluye demo en vídeo ni GIF (el bloque correspondiente está comentado en la model card).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chrisw-shadow/cube_grasp_1
- Dataset de entrenamiento: https://huggingface.co/datasets/chrisw-shadow/ur10e_dexee_cube_grasp_rel
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=chrisw-shadow/ur10e_dexee_cube_grasp_rel
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
