# Chaenn/act_policy_so101_onecube_sim_drvis_low_450_real_50

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación robótica. Este repositorio concreto, `Chaenn/act_policy_so101_onecube_sim_drvis_low_450_real_50`, es una política entrenada con LeRobot para el robot seguidor SO-101 en una única tarea: coger un cubo rojo y colocarlo dentro de un límite negro.

El modelo consume el estado de las articulaciones (vector de 6 dimensiones) y dos cámaras RGB de 480x640 (vista lateral y vista de muñeca), y produce un vector de acción de 6 dimensiones. Se entrenó sobre un dataset híbrido de 500 episodios y 218.753 fotogramas a 30 FPS, combinando 450 episodios de simulación con 50 episodios reales, lo que sugiere un esfuerzo de transferencia sim-a-real mediante domain randomization (drvis en el nombre del dataset).

Con 51,6 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo ligero pensado para inferencia en tiempo real sobre hardware modesto. Su relevancia radica en ser un ejemplo reproducible de política visuomotora entrenada con LeRobot 0.6.2 y publicada con licencia Apache 2.0, útil como referencia para pipelines de imitación en robótica de bajo coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación por chunk de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visuomotor, no linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que procesa observaciones multimodales (imágenes de dos cámaras y estado proprioceptivo de 6 dimensiones) y genera un chunk de acciones de forma paralela. La innovación principal del método es predecir varios pasos de acción a la vez, lo que mitiga el error compounding típico de las políticas paso a paso y permite un control más suave. El repositorio sigue la implementación de LeRobot 0.6.2.

El entrenamiento se realizó durante 170.000 pasos con batch size 8, optimizador AdamW y learning rate 1e-5, semilla 1000. El dataset combina 450 episodios de simulación con domain randomization y 50 episodios reales sobre el robot SO-101, totalizando 218.753 fotogramas a 30 FPS. La tarea única es "Pick up the red cube and place it inside the black boundary". No se documenta el uso de RLHF, DPO ni técnicas de refinamiento posteriores; es aprendizaje por imitación supervisado puro sobre demostraciones teleoperadas.

## Capacidades

- Generación de acciones motoras de 6 dimensiones para el robot SO-101 (seguidor).
- Percepción visual multimodal mediante dos cámaras: vista lateral y vista de muñeca.
- Ejecución de una tarea de manipulación concreta: recoger un cubo rojo y depositarlo dentro de un límite negro.
- Política de imitación entrenada con datos híbridos simulación + realidad, con capacidad potencial de transferencia sim-a-real.
- Inferencia en tiempo real a 30 FPS compatible con el bucle de control de LeRobot.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades lingüísticas.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Manipulación pick-and-place en laboratorio: la política ejecuta la tarea de recoger el cubo rojo y colocarlo en el límite negro sobre un SO-101 real, sirviendo como banco de pruebas para validar el pipeline de LeRobot de extremo a extremo.
- Transferencia sim-a-real: al haberse entrenado con 450 episodios simulados y 50 reales, es útil para estudiar cuánto domain randomization (drvis) es necesario para que una política funcione en hardware físico con pocas demostraciones reales.
- Base para fine-tuning en tareas similares: el checkpoint puede reentrenarse con `lerobot-train` sobre nuevos datasets de pick-and-place para adaptar la política a otros objetos o posiciones.
- Referencia docente en robótica de imitación: sirve como ejemplo mínimo y reproducible (51,6 M de parámetros, 0,2 GB) para cursos y tutoriales sobre ACT y LeRobot.
- Evaluación de robustez ante cambios de iluminación o posición: al ser una política de una sola tarea, permite medir de forma controlada cómo afectan las variaciones de dominio al éxito de la manipulación.
- Integración en pipelines de investigación comparativa: útil como baseline ACT frente a otras políticas (Diffusion Policy, VQ-BeT) en el mismo robot y dataset.
- Despliegue en hardware de bajo coste: su tamaño reducido permite ejecutarlo en GPUs de consumo junto al robot, sin necesidad de servidores dedicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en precisión completa (51,6 M de parámetros en safetensors, repo de 0,2 GB); con overhead de las dos cámaras y el bucle de control, un entorno típico requiere menos de 4 GB.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo no aprovecha GPUs de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), integración directa en Python con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput: no disponibles de forma oficial; el dataset y el control están a 30 FPS, por lo que la política debe inferir por debajo de 33 ms por paso para operar en tiempo real, algo holgadamente alcanzable con este tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este repo) | 51,6 M | chunk de acciones (no disponible) | Imitación con transformer | apache-2.0 | Hugging Face (lerobot) |
| Diffusion Policy | no disponible | horizonte de acciones configurable | Imitación generativa por difusión | no disponible | Repositorios de investigación |
| VQ-BeT | no disponible | no disponible | Imitación con discretización de acciones | no disponible | Repositorios de investigación |
| Otras políticas LeRobot ACT | variable (decenas de M) | chunk de acciones | Imitación con transformer | apache-2.0 habitualmente | Hugging Face (lerobot) |

No se dispone de datos de rendimiento comparativo publicados para este checkpoint concreto, por lo que la comparación se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo ejecuta "Pick up the red cube and place it inside the black boundary"; fuera de ese escenario su comportamiento no está validado.
- Sin resultados de evaluación en robot real: la model card declara explícitamente que no se han aportado métricas de éxito, por lo que se desconoce la tasa real de acierto.
- Dependencia fuerte del dominio: cambios en iluminación, posición de objetos, fondo o calibración de cámaras pueden degradar el rendimiento; el entrenamiento con domain randomization no garantiza robustez total.
- Sesgos de datos: el dataset procede de un único operador, robot y entorno, lo que puede introducir sesgos de trayectoria y limitar la generalización.
- Riesgo de alucinación motora: como toda política de imitación, puede generar acciones fuera de distribución ante observaciones novedosas, con riesgo para el robot y el entorno.
- Limitaciones de idioma: no aplica, es un modelo visuomotor sin capacidades lingüísticas.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni soporte.
- Requiere hardware específico: robot SO-101, dos cámaras configuradas con los nombres `side` y `wrist`, y calibración correcta; no es un modelo de propósito general.
- Repositorio con muy poca tracción (40 descargas, 0 likes) y sin demo visual ni documentación adicional más allá de la plantilla de LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chaenn/act_policy_so101_onecube_sim_drvis_low_450_real_50
- Dataset de entrenamiento: https://huggingface.co/datasets/Chaenn/so101_onecube_sim_drvis_low_450_real_50
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Chaenn/so101_onecube_sim_drvis_low_450_real_50
