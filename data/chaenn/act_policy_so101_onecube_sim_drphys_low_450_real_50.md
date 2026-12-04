# Chaenn/act_policy_so101_onecube_sim_drphys_low_450_real_50

## Resumen

El modelo `act_policy_so101_onecube_sim_drphys_low_450_real_50` es una política de imitación basada en Action Chunking with Transformers (ACT), publicada por el usuario Chaenn en Hugging Face y entrenada con la librería LeRobot de Hugging Face. ACT predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y suele lograr tasas de éxito elevadas en tareas de manipulación robótica aprendidas a partir de datos de teleoperación.

La política está especializada en una única tarea: recoger un cubo rojo y colocarlo dentro de un límite negro ("Pick up the red cube and place it inside the black boundary"). Se ha entrenado sobre un dataset mixto de simulación y realidad (450 episodios de simulación con dominio aleatorizado físico y 50 episodios reales, 500 episodios en total y 218.703 fotogramas a 30 FPS) para el robot SO-101 (tipo `so_follower`), con dos cámaras: lateral (`side`) y de muñeca (`wrist`).

Con 51.668.614 parámetros y un repositorio de solo 0,2 GB, es un modelo compacto pensado para inferencia en tiempo real en hardware de consumo. Su relevancia radica en que ejemplifica el flujo actual de LeRobot para transferir políticas de simulación a realidad (sim-to-real) mediante aleatorización de dominio, un patrón cada vez más habitual en robótica de bajo coste con el brazo SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (6,), `observation.images.side` (3, 480, 640), `observation.images.wrist` (3, 480, 640) |
| Salidas | `action` (6,) |
| Tipo de robot | `so_follower` (SO-101) |
| Camaras | `side`, `wrist` |
| Frecuencia de datos | 30 FPS |
| Pasos de entrenamiento | 170.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.2 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT combina un codificador visual (que procesa las dos cámaras RGB de 480x640) con un transformer que aprende a predecir secuencias de acciones (chunks) en lugar de acciones individuales. Esta formulación, introducida en el paper "Learning Fine-Grained Bimanual Manipulation with Low-Cost Hardware" (arXiv:2304.13705), mitiga el problema de la varianza en la predicción paso a paso y permite un control más suave y consistente. La política recibe el estado articular de 6 dimensiones y las dos imágenes, y emite un vector de acción de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.2 durante 170.000 pasos con batch size 8, AdamW y learning rate 1e-5. El dataset contiene 500 episodios (218.703 fotogramas a 30 FPS) repartidos en 450 episodios de simulación con aleatorización de dominio física (`drphys`) y 50 episodios reales, lo que sugiere una estrategia de sim-to-real para mejorar la robustez ante variaciones físicas. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo de imitación robótica.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para el brazo SO-101.
- Percepción visual multimodal: procesa simultáneamente una cámara lateral y una cámara de muñeca.
- Ejecución de una tarea concreta de pick-and-place: recoger un cubo rojo y depositarlo dentro de un límite negro.
- Predicción de chunks de acción, lo que aporta suavidad y reduce el error acumulado en trayectorias.
- Inferencia en tiempo real mediante `lerobot-rollout` a 30 FPS.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta la tarea de recoger el cubo rojo y colocarlo en el límite negro sobre un SO-101, adecuada para validar pipelines de imitación en entornos controlados.
- Transferencia sim-to-real: sirve como referencia para estudiar cómo el entrenamiento mixto (450 episodios simulados con aleatorización física + 50 reales) afecta al rendimiento en el robot físico.
- Benchmark de políticas ACT en LeRobot: útil como baseline para comparar nuevas políticas sobre el mismo dataset y robot.
- Prototipado de manipulación de bajo coste: el tamaño compacto (51,7 M de parámetros, 0,2 GB) permite iterar rápidamente en hardware asequible.
- Docencia e investigación en imitación robótica: ejemplo reproducible de entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`.
- Pruebas de robustez ante variaciones visuales: al usar dos cámaras (lateral y muñeca), permite evaluar la contribución de cada vista en tareas de agarre.
- Integración en flujos de evaluación de datasets: combinado con el visualizador de datasets de LeRobot para inspeccionar episodios y correlacionarlos con el comportamiento de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (51,7 M de parámetros en safetensors, repo de 0,2 GB), es esperable que quepa en GPUs de consumo con pocos GB, aunque el dato no está confirmado.
- GPU recomendadas: no disponible. El comando de ejemplo usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: probable por el tamaño del modelo, pero no confirmado en la documentación.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) para ejecución en robot; `lerobot-train` para reentrenamiento. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; los datos se capturan a 30 FPS, pero no se especifica el rendimiento de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_policy_so101_onecube_sim_drphys_low_450_real_50 (este) | 51,7 M | no aplica | Pick-and-place cubo rojo en SO-101 | apache-2.0 | Hugging Face |
| Otras políticas ACT en LeRobot | no disponible | no aplica | Manipulación genérica | habitualmente apache-2.0 | Hugging Face (varias) |
| Políticas Diffusion Policy en LeRobot | no disponible | no aplica | Manipulación genérica | habitualmente apache-2.0 | Hugging Face (varias) |
| Políticas VLA (p. ej. pi0, OpenVLA) | cientos de millones a miles de millones | variable | Manipulación generalista | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea y un único robot (SO-101); no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Sin resultados de evaluación: la model card no reporta tasas de éxito en robot real, por lo que el rendimiento real es desconocido.
- Dependencia de calibración: requiere que las cámaras `side` y `wrist` estén configuradas con los nombres e índices correctos y a 640x480 y 30 FPS, tal como en el entrenamiento.
- Riesgo de sobreajuste al entorno: aunque incluye aleatorización física en simulación, cambios de iluminación, posiciones de objetos o distracciones pueden degradar el comportamiento.
- Sin capacidades lingüísticas ni de razonamiento: no debe usarse como modelo de lenguaje, agente conversacional ni para tool calling.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la procedencia de los datos de entrenamiento antes de un despliegue en producción.
- Sin datos de sesgos: no se documentan sesgos conocidos, aunque al ser un modelo visual puede verse afectado por condiciones de captura sesgadas en el dataset.
- Fecha de creación futura en los metadatos (2026-11-29): conviene verificar la integridad y vigencia del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chaenn/act_policy_so101_onecube_sim_drphys_low_450_real_50
- Dataset de entrenamiento: https://huggingface.co/datasets/Chaenn/so101_onecube_sim_drphys_low_450_real_50
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Chaenn/so101_onecube_sim_drphys_low_450_real_50
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
