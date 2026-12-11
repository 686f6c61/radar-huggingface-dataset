# Ishaan-codes11/act_combo11_pol

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición acumulado en tareas de manipulación robótica. Este repositorio concreto, `Ishaan-codes11/act_combo11_pol`, es una política entrenada con LeRobot sobre un robot `so_follower` para la tarea "Pick up the glass cup and place it in the red area", a partir de 50 episodios de teleoperación (14 235 fotogramas a 30 FPS).

El modelo es relevante como ejemplo práctico de pipeline de imitación end-to-end: consume estado articular de 6 dimensiones y tres cámaras (frontal, muñeca y polarización) a 480x640, y emite un vector de acción de 6 dimensiones. Con 51 668 614 parámetros en formato safetensors y licencia Apache 2.0, es un modelo pequeño y desplegable en hardware modesto, pensado para ejecutarse en el propio robot.

No es un modelo de lenguaje: no procesa texto ni mantiene conversación, y su ámbito se limita a la política entrenada para una tarea y un robot concretos. Cualquier uso fuera de esa configuración requiere reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51 668 614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de una política de imitación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer que combina un codificador de imágenes (observaciones visuales de tres cámaras a 480x640 y 3 canales) con un codificador del estado articular (vector de 6 dimensiones), y un decodificador que genera un chunk de acciones de 6 dimensiones. La innovación central del método es predecir varios pasos de acción de forma conjunta, lo que mitiga el error de composición típico de las políticas que predicen un único paso. El paper de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323`: 50 episodios, 14 235 fotogramas a 30 FPS, una única tarea ("Pick up the glass cup and place it in the red area"). La configuración fue de 30 000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta composición adicional del dataset ni uso de RLHF o DPO (no aplica en imitación supervisada).

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot `so_follower`.
- Percepción visual multimodal: integra tres cámaras simultáneas (frontal, muñeca y polarización) a 480x640.
- Aprendizaje por imitación: reproduce la tarea de recoger un vaso de cristal y colocarlo en una zona roja.
- Predicción de chunks de acción: emite secuencias cortas de acciones en lugar de pasos aislados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- Sin capacidades multilingües: no procesa ni genera lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control motor.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta la tarea de recoger un vaso y depositarlo en una zona designada, adecuada para prototipos de manipulación con el robot `so_follower`.
- Base para fine-tuning en tareas similares: al estar entrenada con LeRobot, se puede reentrenar con nuevos datasets de teleoperación para variantes de la misma tarea.
- Evaluación de pipelines de imitación: sirve como referencia para medir la calidad de un flujo de captura de datos, entrenamiento y despliegue con LeRobot 0.6.2.
- Investigación en percepción con múltiples cámaras: el uso de tres vistas (incluida polarización) permite estudiar el impacto de la información visual redundante en el éxito de la política.
- Docencia y formación en robótica: ejemplo reproducible de entrenamiento ACT con 50 episodios y 30 000 pasos, útil para cursos prácticos de aprendizaje por imitación.
- Despliegue en robot físico con hardware de consumo: sus 51,7 M de parámetros permiten ejecución en el propio robot o en una GPU de gama media, sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en precisión completa el peso ronda los 0,2 GB, por lo que la inferencia cabe en GPUs de gama baja.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 3060 o superior es suficiente para ejecutar la política, y el entrenamiento se realizó con `--policy.device=cuda`.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de cámaras OpenCV a 640x480 y 30 FPS.
- Latencia y throughput estimados: no disponibles; dependen del robot, las cámaras y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_combo11_pol (este) | 51,7 M | no aplica | Pick-and-place de vaso con `so_follower` | Apache 2.0 | Hugging Face (0 descargas) |
| Otras políticas ACT en LeRobot Hub | variable | no aplica | Manipulación genérica | variable (habitualmente Apache 2.0) | Hugging Face |
| Políticas Diffusion Policy | no disponible | no aplica | Manipulación por imitación | no disponible | Repositorios de investigación |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Ámbito muy restringido: entrenada para una única tarea y un único tipo de robot (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: la model card no reporta tasas de éxito ni condiciones de prueba, por lo que se desconoce su fiabilidad real.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir con las claves de observación (`front`, `wrist`, `polarization`); un cambio de montaje o calibración puede degradar el comportamiento.
- Riesgo de sobreajuste al dataset: con solo 50 episodios y una tarea, es probable que la política sea sensible a cambios de iluminación, posición de objetos o distractores.
- Sin capacidades lingüísticas ni de razonamiento simbólico: no debe presentarse como un modelo de lenguaje ni usarse para tareas de texto.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar en el robot objetivo antes de producción.
- Sin datos de sesgos, alucinación o multilingüismo aplicables, al no ser un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/act_combo11_pol
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
