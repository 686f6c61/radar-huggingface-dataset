# acleary/act_vega_pick_and_place_grippers

## Resumen

El modelo `act_vega_pick_and_place_grippers` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), un método presentado en el paper arXiv 2304.13705 que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo desarrolla el usuario acleary y se distribuye a través del ecosistema LeRobot de Hugging Face, que proporciona las herramientas de entrenamiento e inferencia para robótica en tiempo real.

La política está entrenada específicamente para la tarea "pick_and_place" sobre un robot de tipo `vega_1p_follower`, consumiendo observaciones multimodales que incluyen cinco cámaras (dos RGB de cabeza a 600x960, una de profundidad, y dos frontales/traseras a 480x640), el estado de las articulaciones (26 dimensiones) y datos de IMU de la cabeza (10 dimensiones). Produce un vector de acción de 25 dimensiones que controla el robot.

Con 51,7 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para inferencia en el borde, no para despliegue en la nube. Su relevancia radica en ser un ejemplo reproducible de entrenamiento de políticas robóticas con LeRobot 0.6.2, útil para investigadores que quieran replicar el pipeline o adaptarlo a su propio hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.708.569 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; recibe una etiqueta de tarea fija) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que, en lugar de predecir una acción por paso de tiempo, predice un chunk de acciones futuras. Esto reduce el error de acumulación y mejora la estabilidad del control. La arquitectura combina un codificador de imágenes (procesa las cinco cámaras de entrada), un codificador del estado proprioceptivo (26 dimensiones de articulaciones más 10 de IMU) y un decodificador que genera el vector de acción de 25 dimensiones. El modelo se entrenó con 100.000 pasos, batch size 8, optimizador AdamW y learning rate 1e-5, con semilla 1000, usando LeRobot 0.6.2.

El dataset de entrenamiento es `acleary/vega_pick_and_place_grippers`, con 80 episodios, 74.615 frames a 20 FPS, todos correspondientes a la tarea "pick_and_place". No se especifica en la model card si se aplicó RLHF, DPO ni ninguna otra técnica de ajuste posterior; se trata de aprendizaje supervisado por imitación a partir de demostraciones teleoperadas. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico de pick-and-place: genera comandos de acción de 25 dimensiones para un robot `vega_1p_follower`.
- Percepción multimodal: procesa simultáneamente dos cámaras RGB de cabeza (600x960), una cámara de profundidad (600x960), dos cámaras base (480x640) y estado proprioceptivo (26 dimensiones).
- Fusión de IMU: incorpora 10 dimensiones de IMU de cabeza en la observación.
- Predicción de chunks de acción: emite secuencias cortas de acciones en lugar de pasos individuales, lo que mejora la suavidad y reduce el error acumulado.
- Ejecución en tiempo real: diseñado para inferencia a bordo con LeRobot, sin dependencia de servicios en la nube.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües; es una política de control especializada, no un modelo de lenguaje.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: el modelo ejecuta la tarea de recoger y colocar objetos sobre el robot `vega_1p_follower`, usando las cinco cámaras para localizar el objeto y el estado de las articulaciones para planificar el movimiento. Adecuado por su entrenamiento específico en esa tarea y su bajo coste computacional.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para estudiar el efecto del chunking de acciones, el número de cámaras y la inclusión de profundidad e IMU en el rendimiento de políticas ACT.
- Prototipado rápido de políticas robóticas: con LeRobot 0.6.2 y el comando `lerobot-rollout`, se puede desplegar en un robot físico en minutos para validar el pipeline antes de entrenar una política propia.
- Benchmark de hardware robótico: al ser un modelo compacto (51,7 M de parámetros), permite medir latencia y throughput de inferencia en distintas GPUs integradas o de borde para el robot `vega_1p_follower`.
- Base para fine-tuning en tareas similares: el checkpoint puede servir como inicialización para entrenar variantes de pick-and-place con otros objetos o posiciones, reduciendo el número de demostraciones necesarias.
- Docencia y formación en robótica: el repositorio incluye instrucciones completas de instalación, grabación de datos y entrenamiento, lo que lo hace útil como material didáctico para cursos de aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y pesos safetensors, la huella es reducida (del orden de cientos de MB en precisión de entrenamiento), pero no se confirma.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica soporte para GPU NVIDIA, pero no se especifican modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado en la información disponible; por el tamaño del modelo es plausible, pero no se documenta.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_vega_pick_and_place_grippers | 51,7 M | no aplica | Pick-and-place en `vega_1p_follower` | apache-2.0 | Hugging Face (LeRobot) |
| Otras políticas ACT en LeRobot Hub | no disponible | no aplica | Tareas diversas de manipulación | variable | Hugging Face |
| Políticas Diffusion Policy | no disponible | no aplica | Manipulación robótica | variable | Hugging Face / repos académicos |

No se dispone de datos de rendimiento comparativo entre esta política y alternativas, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin resultados de evaluación: la model card no reporta tasas de éxito en robot real, por lo que no se puede verificar su rendimiento fuera del dataset de entrenamiento.
- Especialización estrecha: entrenada únicamente para la tarea "pick_and_place" sobre el robot `vega_1p_follower`; no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Dependencia de hardware específico: requiere las cinco cámaras y la configuración de observación exacta con la que se entrenó; cambios en nombres, resoluciones o número de cámaras rompen la inferencia.
- Dataset limitado: 80 episodios y 74.615 frames pueden ser insuficientes para robustez ante variaciones de iluminación, posiciones de objetos o distracciones.
- Riesgo de sobreajuste al entorno de entrenamiento: al ser aprendizaje por imitación con pocos episodios, es probable que falle ante condiciones no vistas.
- Sin soporte multilingüe ni de lenguaje natural: la tarea se especifica mediante una etiqueta fija ("pick_and_place"), no mediante instrucciones en lenguaje natural.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el usuario asume el riesgo de despliegue.
- Sin datos de sesgos: no se documentan sesgos conocidos, pero al ser un modelo de control robótico el concepto de sesgo aplica de forma distinta (por ejemplo, sesgo hacia posiciones de objeto presentes en el dataset).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/acleary/act_vega_pick_and_place_grippers
- Dataset de entrenamiento: https://huggingface.co/datasets/acleary/vega_pick_and_place_grippers
- Paper ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=acleary/vega_pick_and_place_grippers
