# Ekuthon2026/smolvla_chocoramo_5

## Resumen

SmolVLA es un modelo compacto de tipo vision-language-action (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y del estado de las articulaciones. Esta ficha concreta, `Ekuthon2026/smolvla_chocoramo_5`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un conjunto de datos propio de 52 episodios y 32.466 fotogramas grabados a 50 FPS para la tarea "chocoramo" sobre un robot `so_arm101` (SO-ARM101). El modelo tiene 450.046.176 parámetros y se distribuye en formato safetensors con licencia Apache 2.0.

El problema que resuelve es el de la imitación de tareas de manipulación concretas con hardware asequible: en lugar de entrenar un VLA desde cero, se parte de un modelo base preentrenado y se especializa con un dataset reducido. Esto lo hace relevante para laboratorios y aficionados que quieren desplegar políticas robóticas en GPUs de consumo, algo que arquitecturas VLA de mayor tamaño no permiten.

La información pública disponible es limitada: la model card no incluye resultados de evaluación, no detalla la composición del dataset más allá del número de episodios y no especifica los idiomas soportados. La ficha refleja esa escasez indicando explícitamente "no disponible" donde corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, según el paper SmolVLA (arXiv:2506.01844); detalles internos de capas no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del VLA compacto SmolVLA, presentado en el paper arXiv:2506.01844, que combina un codificador visual con un modelo de lenguaje y un cabezal de acciones para producir comandos motores directamente a partir de imágenes y del estado de las articulaciones. La model card no detalla el número de capas, la dimensión oculta ni el mecanismo de atención, por lo que esos datos se consideran no disponibles.

El entrenamiento se realizó con LeRobot 0.6.0 durante 20.000 pasos, con tamaño de lote 32, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. El dataset `Ekuthon2026/chocoramoez-merged` contiene 52 episodios, 32.466 fotogramas a 50 FPS y una única tarea etiquetada como "chocoramo". No se indica si hubo RLHF, DPO ni ninguna fase de alineación; al tratarse de aprendizaje por imitación, lo esperable es entrenamiento supervisado sobre pares observación-acción, aunque la model card no lo confirma explícitamente.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones a partir de tres cámaras (muñeca y estática, con entradas de 3×256×256) y del estado de 6 articulaciones.
- Aprendizaje por imitación: reproduce la tarea "chocoramo" sobre el robot SO-ARM101 tal como se grabó en el dataset.
- Entrada multimodal: procesa simultáneamente imágenes de varias cámaras y el estado propioceptivo del robot.
- Inferencia en hardware de consumo: el tamaño de 450 M de parámetros y el diseño compacto del VLA base permiten ejecutarlo en GPUs no empresariales.
- Integración con LeRobot: se ejecuta mediante `lerobot-rollout` y se reentrena con `lerobot-train`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual general ni multilingüismo.

## Casos de uso

- Automatización de una celda de pick-and-place: el modelo recibe las imágenes de las cámaras y el estado de las articulaciones y emite las 6 acciones conjuntas para recoger y colocar objetos, replicando la tarea "chocoramo" grabada.
- Prototipado rápido de políticas en el SO-ARM101: al ser un ajuste fino sobre `lerobot/smolvla_base`, sirve como punto de partida para que un equipo grabe su propio dataset y reentrene con `lerobot-train` en pocas horas.
- Docencia e investigación en aprendizaje por imitación: con 52 episodios y 32.466 fotogramas, el caso ilustra el flujo completo de LeRobot (grabación, entrenamiento, rollout) con un coste computacional bajo.
- Despliegue en laboratorios con GPUs de consumo: los 450 M de parámetros permiten ejecutar la política en una estación de trabajo convencional, sin clúster.
- Evaluación comparativa de VLA compactos: sirve como referencia para medir cuánto rinde un ajuste fino con pocos datos frente al modelo base sin especializar.
- Reproducción de experimentos: la configuración de entrenamiento (pasos, lote, tasa de aprendizaje, semilla) está documentada, lo que facilita replicar el ajuste con el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja la tabla de éxito por tarea vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros, en fp32 serían unos 1,8 GB de pesos y en fp16 unos 0,9 GB, a lo que hay que sumar el coste del codificador visual y de las tres cámaras de 256×256.
- GPU recomendadas: no especificadas en la model card; por tamaño, una RTX 4090, RTX 3090 o incluso GPUs de gama media deberían ser suficientes, aunque no hay confirmación del autor.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no está verificado en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=Ekuthon2026/smolvla_chocoramo_5`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de acción robótica.
- Latencia y throughput: no disponibles. El dataset se grabó a 50 FPS, pero no se indica la frecuencia de control efectiva en inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_chocoramo_5 | 450.046.176 | no disponible | Manipulación robótica (SO-ARM101) | Apache 2.0 | Hugging Face, 22 descargas |
| lerobot/smolvla_base | no disponible en esta ficha | no disponible | VLA base preentrenado | Apache 2.0 | Hugging Face, modelo base oficial |
| Políticas de imitación tipo ACT/DP en LeRobot | no disponible | no disponible | Manipulación robótica | variable | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sin resultados de evaluación: no hay tasa de éxito publicada, por lo que se desconoce la fiabilidad real de la política.
- Dataset muy reducido: 52 episodios y una sola tarea ("chocoramo") limitan la generalización a variaciones de objeto, iluminación o posición.
- Dependencia de hardware concreto: entrenado para el robot `so_arm101` con cámaras `wrist` y `static`; los nombres e índices de cámara deben coincidir con las claves de observación del entrenamiento.
- Riesgo de sobreajuste al entorno de grabación: cambios en la disposición de las cámaras o en la mesa pueden degradar el comportamiento.
- Idiomas no documentados: no se especifica ningún soporte lingüístico más allá de la etiqueta de tarea.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Repositorio con pocas descargas (22) y ningún "me gusta": no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ekuthon2026/smolvla_chocoramo_5
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Ekuthon2026/chocoramoez-merged
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ekuthon2026/chocoramoez-merged
