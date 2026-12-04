# Chaenn/act_policy_so101_onecube_sim_drphys_mid_450_real_50

## Resumen

`act_policy_so101_onecube_sim_drphys_mid_450_real_50` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada en Hugging Face Hub mediante la librería LeRobot. La desarrolla el usuario Chaenn y resuelve una tarea concreta de manipulación: coger un cubo rojo y depositarlo dentro de un límite negro. El modelo consume el estado articular del robot (vector de 6 dimensiones) y dos cámaras (vista lateral y vista de muñeca, 480x640) y produce comandos de acción de 6 dimensiones.

Técnicamente es un transformer pequeño, con 51.668.614 parámetros (~51,7 M) en formato safetensors, pensado para control en bucle cerrado a 30 FPS. No es un modelo de lenguaje: es una política visuomotora que aprende de datos teleoperados y predice chunks de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y estabiliza el control.

Su relevancia es práctica: ilustra el flujo completo de LeRobot para entrenar y desplegar políticas sobre el robot SO-101 (tipo `so_follower`), con un dataset mixto de simulación con domain randomization física y 50 episodios reales. Es un artefacto de referencia para quien quiera reproducir el pipeline o adaptarlo a su propia tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control; ventana de observación por paso, no contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visuomotora que predice chunks de acciones (varios pasos futuros por inferencia) en lugar de una acción por paso. La política recibe `observation.state` de forma `(6,)` y dos imágenes RGB de `(3, 480, 640)` (`side` y `wrist`), y emite un vector `action` de `(6,)`. El método se describe en el paper arXiv:2304.13705 y se implementa en LeRobot.

El entrenamiento usó el dataset `Chaenn/so101_onecube_sim_drphys_mid_450_real_50`: 500 episodios, 218.076 frames a 30 FPS, con una tarea única ("Pick up the red cube and place it inside the black boundary"). Según el nombre del dataset, combina 450 episodios de simulación con domain randomization física y 50 episodios reales. Configuración: 170.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000, LeRobot 0.6.2. No se documenta RLHF/DPO ni otras fases de alineamiento, algo coherente con una política de imitación supervisada.

## Capacidades

- Control visuomotor de manipulación robótica sobre el robot SO-101 (`so_follower`).
- Predicción de chunks de acciones de 6 dimensiones a partir de estado articular y dos vistas de cámara.
- Ejecución de una tarea concreta: coger un cubo rojo y colocarlo dentro de un límite negro.
- Inferencia en bucle cerrado a 30 FPS mediante `lerobot-rollout`.
- Aprendizaje por imitación a partir de datos teleoperados (no requiere definición manual de recompensas).
- Entrenamiento reproducible con `lerobot-train` y seguimiento opcional en W&B.
- No soporta tool calling, agentes multi-paso, ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Replicación del pipeline LeRobot: sirve como referencia para entrenar una política ACT desde cero con `lerobot-train` y verificar la configuración completa (dataset, checkpoints, rollout).
- Pick-and-place industrial sencillo: el modelo demuestra la viabilidad de coger un objeto y soltarlo en una zona delimitada, patrón base para tareas de clasificación o empaquetado.
- Transferencia sim-to-real: al incluir 450 episodios simulados con domain randomization y 50 reales, es útil para estudiar cómo el ajuste fino con pocos datos reales mejora la robustez en el robot físico.
- Prototipado en laboratorio con SO-101: permite validar hardware, calibración de cámaras y ports antes de invertir en datasets mayores.
- Benchmark interno de imitación: sirve como línea base para comparar variantes de ACT (tamaño de chunk, resolución, número de cámaras) en una tarea controlada.
- Docencia y formación: ejemplo didáctico completo de imitación visuomotora con dos cámaras y estado de 6 dimensiones, adecuado para cursos de robótica con aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real (tabla de éxitos vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~51,7 M de parámetros y pesos en safetensors, el modelo cabe holgadamente en GPUs de consumo (estimación orientativa por debajo de 1 GB en fp32, sin contar memoria de activaciones ni buffers de imagen).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060/4060/4090, A100 o H100 son más que suficientes. También puede ejecutarse en CPU para pruebas, aunque la latencia a 30 FPS puede no sostenerse.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de gama media o superior.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de CUDA o CPU vía `--policy.device`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles de forma medida. El sistema opera a 30 FPS por requisito del dataset y del control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Chaenn/act_policy_so101_onecube_sim_drphys_mid_450_real_50` | 51,7 M | estado (6,) + 2 imagenes 480x640 | Pick-and-place de cubo rojo | Apache 2.0 | Hugging Face Hub |
| Políticas ACT de referencia en LeRobot (p. ej. `lerobot/act_aloha_*`) | del orden de decenas de millones (no verificado) | estado + varias camaras | Tareas ALOHA (bi-manual) | Apache 2.0 | Hugging Face Hub |
| Políticas Diffusion Policy en LeRobot | no disponible | estado + imagenes | Manipulacion diversa | Apache 2.0 | Hugging Face Hub |

No se dispone de datos comparativos de rendimiento entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea y un único robot (SO-101); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- Dependencia de la configuración de cámaras: los nombres `side` y `wrist` y las resoluciones (480x640, 30 FPS) deben coincidir exactamente con los del entrenamiento; cambios de calibración o montaje degradan el comportamiento.
- Sensibilidad a iluminación, posiciones de objetos y distractores no documentada; el domain randomization en simulación mitiga parcialmente este riesgo, pero no lo elimina.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existe riesgo de acciones erróneas o inseguras en el robot físico; se recomienda supervisión y límites de seguridad.
- Sesgos: no evaluados; el dataset es pequeño (500 episodios) y de un solo operador, lo que puede introducir sesgos de estilo de teleoperación.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de evaluación implica que cualquier despliegue en producción requiere validación propia.
- No es un modelo de lenguaje: no soporta texto, tool calling ni razonamiento simbólico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chaenn/act_policy_so101_onecube_sim_drphys_mid_450_real_50
- Dataset de entrenamiento: https://huggingface.co/datasets/Chaenn/so101_onecube_sim_drphys_mid_450_real_50
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Chaenn/so101_onecube_sim_drphys_mid_450_real_50
