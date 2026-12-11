# advanced-control/act_piper_pour_rice_pour

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora las tasas de éxito en tareas de manipulación robótica. Este repositorio concreto, `advanced-control/act_piper_pour_rice_pour`, es una política entrenada con LeRobot sobre un conjunto de datos de teleoperación de 96 episodios para una tarea de vertido de arroz con un robot Piper.

El modelo consume tres cámaras (mano, pecho y vista superior) a resolución 360x640 junto con el estado articular de 7 dimensiones, y produce una acción de 7 dimensiones. Con 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para inferencia en tiempo real sobre hardware de robot real, no para despliegue en servidores de gran escala.

Es relevante como ejemplo de política de imitación lista para usar con el ecosistema LeRobot (versión 0.6.1), con licencia Apache 2.0 y pesos en safetensors. No obstante, al ser un modelo específico de tarea y robot, su utilidad fuera del entorno Piper y de la tarea de vertido es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer que combina un codificador de imágenes (procesa tres cámaras de 3x360x640) con un codificador del estado articular de 7 dimensiones y un decodificador que genera un chunk de acciones de 7 dimensiones. La innovación principal del método es predecir varios pasos de acción de forma conjunta, lo que mitiga el problema de acumulación de errores típico de las políticas paso a paso y permite un control más suave.

El entrenamiento se realizó con LeRobot 0.6.1 durante 100.000 pasos, con batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset `advanced-control/piper_pour_rice_pour` contiene 96 episodios y 96.124 fotogramas a 15 FPS, capturados mediante teleoperación. No se especifica en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este paradigma de imitación).

## Capacidades

- Control robótico de manipulación: genera acciones de 7 dimensiones (posición/orientación y pinza) a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: integra tres vistas simultáneas (mano, pecho, superior) para robustez ante oclusiones.
- Aprendizaje por imitación: reproduce la tarea de vertido de arroz aprendida de demostraciones teleoperadas.
- Predicción de chunks de acción: salida conjunta de varios pasos para un control más estable.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni generación de texto.

## Casos de uso

- Vertido de arroz automatizado en un robot Piper: la política ejecuta la tarea concreta para la que fue entrenada, usando las tres cámaras y el estado articular como entrada.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de una política ACT entrenada con LeRobot para comparar variantes de arquitectura o datasets.
- Prototipado de pipelines de manipulación: permite validar el flujo completo de LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas más complejas.
- Evaluación de robustez visual: al emplear tres vistas, es útil para estudiar cómo afectan cambios de iluminación o posición de cámara al éxito de la tarea.
- Base para fine-tuning: puede servir como punto de partida para reentrenar con nuevos datasets de vertido o tareas similares en el mismo robot.
- Docencia y demostraciones: ejemplo compacto (0,2 GB) para ilustrar el ciclo de vida de una política robótica en entornos académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 millones de parámetros y pesos safetensors, la huella es reducida (del orden de cientos de MB en precisión de entrenamiento).
- GPU recomendadas: no especificadas en la información disponible; por el tamaño del modelo, una GPU consumer moderna es suficiente en principio.
- Cabe en GPU consumer: probablemente sí, dado el reducido número de parámetros, aunque no se confirma en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=advanced-control/act_piper_pour_rice_pour`), con soporte de `--policy.device=cuda`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_piper_pour_rice_pour (este) | 51,67 M | no aplica | Vertido de arroz con robot Piper | apache-2.0 | Hugging Face |
| Otras políticas ACT en LeRobot Hub | variable | no aplica | Manipulación genérica | variable | Hugging Face |
| Políticas Diffusion Policy | variable | no aplica | Manipulación genérica | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de tarea y robot: entrenado únicamente para vertido de arroz con un Piper y tres cámaras concretas; no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito en robot real.
- Dependencia de la configuración de cámaras: los nombres y resoluciones de cámara deben coincidir con los del entrenamiento (`camera_hand`, `camera_chest`, `camera_top` a 360x640).
- Riesgo de sobreajuste al dataset: 96 episodios y 96.124 fotogramas son un volumen modesto; puede degradarse ante cambios de iluminación, posición de objetos o variaciones del entorno.
- Sin capacidades de lenguaje ni razonamiento simbólico: no apto para tareas que requieran comprensión de instrucciones en lenguaje natural.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Sin información sobre sesgos: al no procesar datos humanos textuales, los sesgos relevantes serían los del dataset de teleoperación, no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_pour
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_pour
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
