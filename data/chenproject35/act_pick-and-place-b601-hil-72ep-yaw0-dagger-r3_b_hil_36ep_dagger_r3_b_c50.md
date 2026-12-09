# chenproject35/act_pick-and-place-b601-hil-72ep-yaw0-dagger-r3_b_hil_36ep_dagger_r3_b_c50

## Resumen

El modelo `act_pick-and-place-b601-hil-72ep-yaw0-dagger-r3_b_hil_36ep_dagger_r3_b_c50` es una política de imitación basada en Action Chunking with Transformers (ACT), publicada por el usuario chenproject35 en Hugging Face Hub mediante la librería LeRobot. No es un modelo de lenguaje: es un controlador visomotor entrenado para ejecutar una tarea robótica concreta de tipo pick-and-place ("Pick up inreach2 and place it in the jig.") sobre un robot `rebot_b601_follower` equipado con dos cámaras (frontal y de muñeca). Su salida es un vector de acción de 7 dimensiones, no texto.

La relevancia de esta ficha es acotada por su naturaleza: se trata de un artefacto de investigación reproducible, con 51.619.463 parámetros y 5,0 GB de repositorio, entrenado durante 29.424 pasos con batch de 32 y optimizador AdamW a una tasa de aprendizaje de 1e-05. El dataset de entrenamiento contiene 119 episodios y 84.570 fotogramas a 30 FPS, e incorpora datos de tipo DAgger/HIL (human-in-the-loop) según se deduce del propio identificador del modelo.

ACT predice trozos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición y permite un control más suave y estable. Este modelo concreto no incluye resultados de evaluación en su model card, por lo que su rendimiento real en el robot no está documentado públicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.619.463 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; ventana de observación limitada al historial de imágenes y estado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural como tarea principal; la instrucción de tarea es una cadena fija) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 5,0 GB, librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone visual (codificador de imágenes tipo ResNet, según el paper original) con un transformer que genera secuencias de acciones (chunks) condicionadas por las observaciones. La política consume `observation.state` de forma `(7,)` y dos imágenes RGB de `(3, 480, 640)` procedentes de `cam_front` y `cam_wrist`, y produce una acción de forma `(7,)`. El entrenamiento se realizó con LeRobot 0.6.2, 29.424 pasos, batch 32, AdamW, LR 1e-05 y semilla 1000.

El dataset asociado (`chenproject35/pick-and-place-b601-hil-72ep-yaw0-dagger-r3_b`) contiene 119 episodios y 84.570 fotogramas a 30 FPS. El nombre del repositorio sugiere una mezcla de datos de teleoperación y de intervención humana (HIL/DAgger) en varias rondas, lo que es coherente con el enfoque de corrección iterativa de políticas. No se documenta el número total de tokens ni la composición exacta del dataset más allá de la tarea única. No se mencionan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control visomotor de un robot `rebot_b601_follower` para la tarea concreta de recoger un objeto ("inreach2") y colocarlo en un utillaje ("jig").
- Predicción de chunks de acción de 7 dimensiones a partir de estado y dos vistas de cámara.
- Aprendizaje por imitación a partir de datos teleoperados y de intervención humana (HIL/DAgger).
- Ejecución de políticas en bucle cerrado mediante `lerobot-rollout` con estrategia base.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto; la "tarea" es una cadena fija.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: el modelo recoge una pieza concreta y la inserta en un utillaje, usando las vistas frontal y de muñeca para corregir la aproximación en bucle cerrado.
- Prototipado rápido de políticas con LeRobot: sirve como referencia reproducible para validar el pipeline `lerobot-train` y `lerobot-rollout` antes de escalar a tareas propias.
- Reentrenamiento con datos propios: al estar entrenado sobre un dataset público concreto, puede usarse como inicialización o comparativa al grabar nuevos episodios con el mismo robot y cámaras.
- Investigación en aprendizaje por imitación con DAgger: el identificador del modelo refleja rondas de intervención humana, útil para estudiar la mejora de políticas con correcciones.
- Evaluación de robustez visomotora: permite medir la sensibilidad a cambios de iluminación, posiciones de objeto o distracciones en un entorno controlado.
- Docencia y divulgación: ejemplo completo de entrenamiento ACT con LeRobot, con comandos de inferencia y entrenamiento documentados, adecuado para talleres prácticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,6 M de parámetros y dos imágenes de 480x640, el coste es moderado y cabe holgadamente en GPUs de consumo, aunque no se documenta una cifra concreta.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para inferencia en fp32/fp16, pero es una estimación, no un dato del autor.
- Cabe en GPU de consumo: probablemente sí (RTX 3060/4060 o superiores), sin confirmación oficial.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), integración con el stack LeRobot; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ACT pick-and-place b601) | 51,6 M | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face Hub |
| ACT original (paper 2304.13705) | no disponible | no aplica | resultados en paper, no en este repo | según implementación | paper + código de referencia |
| Otras políticas LeRobot (p. ej. Diffusion Policy, TDMPC) | variable | no aplica | no comparable sin datos | variable | Hugging Face Hub / LeRobot |

No se dispone de datos objetivos para una comparación cuantitativa con alternativas; la comparativa anterior es meramente descriptiva.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: el éxito real de la política en el robot es desconocido.
- Entrenado para una única tarea y un único tipo de robot (`rebot_b601_follower`); no generaliza a otras tareas, objetos o hardware sin reentrenamiento.
- Depende de la configuración exacta de cámaras (`cam_front`, `cam_wrist`) y de sus índices y resolución; un cambio de montaje o calibración puede degradar el rendimiento.
- Riesgo de sobreajuste al entorno de grabación (iluminación, posiciones, fondo); no se documentan pruebas de robustez.
- No procesa lenguaje natural ni instrucciones libres; la tarea es una cadena fija.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia del dataset asociado antes de reutilizarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación por la comunidad.
- El identificador del modelo es muy largo y específico; conviene fijar la revisión concreta al desplegar para evitar cambios inesperados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenproject35/act_pick-and-place-b601-hil-72ep-yaw0-dagger-r3_b_hil_36ep_dagger_r3_b_c50
- Dataset de entrenamiento: https://huggingface.co/datasets/chenproject35/pick-and-place-b601-hil-72ep-yaw0-dagger-r3_b
- Paper ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=chenproject35/pick-and-place-b601-hil-72ep-yaw0-dagger-r3_b
