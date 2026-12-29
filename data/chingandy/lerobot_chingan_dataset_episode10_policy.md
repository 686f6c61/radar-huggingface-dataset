# chingandy/lerobot_chingan_dataset_episode10_policy

## Resumen

`chingandy/lerobot_chingan_dataset_episode10_policy` es una política de robótica entrenada con LeRobot mediante el método ACT (Action Chunking with Transformers), un enfoque de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. La desarrolla el usuario `chingandy` y está asociada a un dataset propio de teleoperación con 10 episodios y 2099 fotogramas a 30 FPS para la tarea "Take a tissue".

El modelo consume el estado del robot (vector de 6 dimensiones) y dos cámaras de 640x480 (denominadas `fixed` y `handeye`) para producir un vector de acción de 6 dimensiones sobre un robot `so101_follower`. Con 51.668.614 parámetros en pesos completos, es un modelo compacto orientado a control en tiempo real, no a generación de lenguaje.

Es relevante como ejemplo reproducible de un pipeline completo de imitación en LeRobot 0.7.2, con configuración de entrenamiento documentada (10.000 pasos, batch size 2, AdamW, learning rate 1e-5) y comandos listos para ejecutar en un robot real. No obstante, no incluye evaluación, licencia declarada ni datos de rendimiento, por lo que debe tratarse como un artefacto experimental de un único usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de la política, no contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa; el repo ocupa 0,2 GB) |
| Idiomas soportados | no disponibles (modelo de robótica, sin salida de texto) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | so101_follower |
| Camaras | fixed, handeye (3x480x640 cada una) |
| Entradas | observation.state (6,), observation.images.fixed (3,480,640), observation.images.handeye (3,480,640) |
| Salidas | action (6,) |
| Dataset de entrenamiento | chingandy/lerobot_chingan_dataset_episode10_640x480 (10 episodios, 2099 fotogramas, 30 FPS) |
| Tarea | "Take a tissue" |
| Version de LeRobot | 0.7.2 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers, arXiv:2304.13705) es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso, predice un bloque de acciones futuras (chunk) a partir de las observaciones actuales. La arquitectura combina un codificador de imágenes (dos cámaras de 640x480) con un transformer que fusiona las representaciones visuales y el estado proprioceptivo del robot (6 dimensiones) para emitir el chunk de acciones. Este diseño reduce el error de acumulación típico de los enfoques paso a paso y suele mejorar las tasas de éxito en tareas de manipulación.

El entrenamiento se realizó con LeRobot 0.7.2 sobre 10 episodios teleoperados (2099 fotogramas a 30 FPS) de la tarea "Take a tissue". La configuración documentada es: 10.000 pasos de entrenamiento, batch size 2, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el número total de tokens ni la composición del dataset más allá de los episodios y fotogramas indicados, ni si hubo fases de RLHF o DPO (no aplicables en este paradigma de imitación supervisada). Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 6 dimensiones para un robot `so101_follower` a partir de observaciones visuales y de estado.
- Fusión multimodal de dos cámaras (`fixed` y `handeye`) con el estado proprioceptivo del robot.
- Predicción de chunks de acción (Action Chunking), lo que reduce la frecuencia de replanificación y el error acumulado.
- Ejecución de una única tarea entrenada: "Take a tissue".
- Integración con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión general ni audio.

## Casos de uso

- Automatización de una tarea de manipulación concreta: ejecutar "Take a tissue" en un robot `so101_follower` con dos cámaras configuradas a 640x480 y 30 FPS, usando `lerobot-rollout` con `--strategy.type=base` para rodar la política sin grabar episodios.
- Base para reentrenamiento con nuevos datos: partir de esta configuración (10.000 pasos, batch 2, AdamW, lr 1e-5) y ampliar el dataset con más episodios para mejorar la generalización de la política.
- Prototipado de pipelines de imitación en LeRobot: servir como referencia reproducible de un flujo completo (grabación, entrenamiento, rollout) para equipos que evalúan ACT antes de escalar a tareas más complejas.
- Investigación en Action Chunking: usar el modelo como punto de partida para comparar variantes de chunking, número de cámaras o resolución de entrada.
- Validación de hardware y calibración: probar el robot `so101_follower` y las cámaras `fixed` y `handeye` con una política ya entrenada antes de invertir en nuevos datasets.
- Demostración educativa: ilustrar en talleres o documentación cómo se ejecuta una política de imitación en un robot real con los comandos `lerobot-rollout` y `lerobot-train`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 51,7 millones de parámetros y pesos en safetensors de precisión completa (repo de 0,2 GB), la inferencia cabe holgadamente en GPUs de consumo; una estimación razonable es inferior a 2 GB de VRAM, aunque el dato no está confirmado en la documentación.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica soporte para GPU NVIDIA; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La política está pensada para operar a 30 FPS según la tasa del dataset, pero no se publican mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada políticas comparables de la misma categoría (ACT sobre `so101_follower` para la tarea "Take a tissue") ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Licencia no declarada: la model card indica "More Information Needed", por lo que no se puede asumir uso comercial sin consultar al autor.
- Sin evaluación: no hay tasas de éxito ni número de ensayos, de modo que el rendimiento real en el robot es desconocido.
- Dataset muy pequeño: 10 episodios y 2099 fotogramas para una única tarea ("Take a tissue"); la generalización a nuevas posiciones de objetos, iluminación o distracciones es incierta.
- Especialización extrema: la política solo ejecuta la tarea entrenada y no es un modelo de propósito general.
- Dependencia de hardware concreto: requiere un robot `so101_follower` y dos cámaras con los nombres `fixed` y `handeye` y resolución 640x480 a 30 FPS; los nombres de cámara deben coincidir con las claves de observación.
- Riesgo de sobreajuste y de fallos por deriva: al ser un modelo de imitación con pocos datos, es probable que falle ante condiciones fuera de distribución.
- Sin información sobre sesgos: no aplica en el sentido habitual de modelos de lenguaje, pero no hay análisis de sesgos de comportamiento en la política.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chingandy/lerobot_chingan_dataset_episode10_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/chingandy/lerobot_chingan_dataset_episode10_640x480
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=chingandy/lerobot_chingan_dataset_episode10_640x480
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
