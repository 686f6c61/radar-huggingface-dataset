# Layton42/act_policy

## Resumen

`Layton42/act_policy` es una política de imitación para robótica basada en el método Action Chunking with Transformers (ACT), publicado en el paper arXiv 2304.13705. El modelo ha sido entrenado y publicado con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robots reales. Su función es controlar un robot bimanual de tipo `dual_so102_client` a partir de observaciones compuestas por el estado de las articulaciones y tres cámaras (superior y dos de muñeca), generando comandos de acción de 14 dimensiones.

El modelo resuelve una tarea concreta: "pick a pen and place it in the box" (coger un bolígrafo y colocarlo en la caja). Se entrenó sobre un dataset propio de 22 episodios y 55.896 fotogramas a 30 FPS, capturados mediante teleoperación. Con 51.685.006 parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de robot, no a despliegue como modelo de lenguaje.

Su relevancia es acotada: no es un modelo fundacional ni generalista, sino una política especializada de un único autor con 43 descargas y sin resultados de evaluación publicados. Resulta útil como ejemplo reproducible de entrenamiento ACT con LeRobot y como punto de partida para tareas de manipulación bimanual con múltiples cámaras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers), aprendizaje por imitación |
| Parametros totales | 51.685.006 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones para esta política) |
| Idiomas soportados | no disponible (no procesa lenguaje; la tarea se especifica como cadena de texto fija) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad del control. La política consume `observation.state` con forma `(14,)` y tres imágenes RGB de `(3, 480, 640)` procedentes de las cámaras `cam_top`, `cam_wrist_left` y `cam_wrist_right`, y produce una acción de `(14,)`. El modelo tiene 51.685.006 parámetros y se distribuye en formato safetensors dentro de la librería LeRobot.

El entrenamiento se realizó sobre el dataset `Layton42/pick_and_place-box`: 22 episodios, 55.896 fotogramas a 30 FPS, con la tarea "pick a pen and place it in the box". La configuración reportada incluye 50.000 pasos de entrenamiento, batch size 16, optimizador AdamW, learning rate 1e-05, semilla 1000 y LeRobot 0.6.0. No se documenta composición del dataset más allá del número de episodios y fotogramas, ni si hubo aumento de datos, RLHF o DPO (no aplicables en este paradigma).

## Capacidades

- Control robótico bimanual: genera comandos de acción de 14 dimensiones para un robot `dual_so102_client`.
- Percepción visual multi-cámara: integra tres flujos de imagen (superior y dos de muñeca) a 480x640.
- Ejecución de una tarea de manipulación específica: coger un bolígrafo y colocarlo en una caja.
- Aprendizaje por imitación a partir de teleoperación: reproduce comportamientos demostrados en el dataset de entrenamiento.
- Predicción por chunks de acción: emite secuencias cortas de acciones en lugar de pasos aislados.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de la tarea de pick-and-place: ejecutar la política sobre un robot `dual_so102_client` calibrado con las tres cámaras para recoger un bolígrafo y depositarlo en una caja, usando `lerobot-rollout` con `--policy.path=Layton42/act_policy`.
- Base para fine-tuning en tareas similares: reentrenar la política con `lerobot-train --policy.type=act` sobre un dataset propio de manipulación bimanual, aprovechando la configuración de referencia (50.000 pasos, batch 16, lr 1e-05).
- Prototipado de pipelines de imitación: usar el repositorio como ejemplo funcional de extremo a extremo (grabación de datos, entrenamiento y despliegue) en el ecosistema LeRobot 0.6.0.
- Evaluación de setups de cámaras: comparar el rendimiento de la política con distintas colocaciones de `cam_top`, `cam_wrist_left` y `cam_wrist_right` para estudiar la sensibilidad a la percepción.
- Docencia y demostraciones: ilustrar el paradigma ACT y el flujo de trabajo de LeRobot en cursos o talleres de robótica con hardware SO-102 dual.
- Benchmark interno de hardware: medir latencia y throughput de una política de 51,7 M de parámetros en GPUs de consumo o embebidas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en fp32 los pesos ocupan aproximadamente 0,2 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA compatible con PyTorch; una RTX 3060 o superior es suficiente para inferencia en tiempo real a 30 FPS, aunque no se documentan cifras oficiales.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (0,4 GB de repositorio).
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de `--policy.device=cuda`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del robot, las cámaras y la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Layton42/act_policy | 51,7 M | no aplica | Pick-and-place bimanual (bolígrafo en caja) | apache-2.0 | Hugging Face, 43 descargas |
| Políticas ACT de referencia en LeRobot | variable | no aplica | Manipulación diversa | según repositorio | Hub de Hugging Face |
| Políticas Diffusion Policy en LeRobot | variable | no aplica | Manipulación diversa | según repositorio | Hub de Hugging Face |

No se dispone de datos de rendimiento comparables entre estas políticas en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: la política solo se ha entrenado para la tarea "pick a pen and place it in the box" y no generaliza a otras tareas sin reentrenamiento.
- Dataset muy reducido: 22 episodios y 55.896 fotogramas, lo que limita la robustez ante variaciones de posición, iluminación, objetos o distractores.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su fiabilidad en producción.
- Dependencia del hardware: requiere un robot `dual_so102_client` y las tres cámaras con los nombres y resoluciones exactos (`cam_top`, `cam_wrist_left`, `cam_wrist_right`, 480x640).
- Riesgo de sobreajuste al entorno de captura: cambios en la iluminación, el fondo o la posición de la caja pueden degradar el comportamiento.
- Sin capacidades de lenguaje, razonamiento ni tool calling; no debe evaluarse como modelo generativo.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene validar el comportamiento antes de cualquier despliegue real.
- No se documentan sesgos específicos, pero al ser una política de imitación puede reproducir sesgos presentes en las demostraciones de teleoperación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Layton42/act_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/Layton42/pick_and_place-box
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Layton42/pick_and_place-box
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
