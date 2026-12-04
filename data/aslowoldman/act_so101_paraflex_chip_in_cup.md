# aslowoldman/act_so101_paraflex_chip_in_cup

## Resumen

ACT (Action Chunking with Transformers) es una política de imitación para robótica manipulativa que predice secuencias de acciones (chunks) en lugar de acciones individuales, reduciendo el error de composición acumulado en tareas de horizonte largo. Este checkpoint concreto, publicado por el usuario aslowoldman, aplica ACT a un brazo SO-101 equipado con la pinza ParaFlex y ha sido entrenado con LeRobot sobre un dataset propio de 57 demostraciones para una única tarea: coger una patata frita y dejarla en una taza rosa.

El modelo resuelve un problema muy acotado de investigación reproducible: servir como referencia del clip de política aprendida que aparece en el README del proyecto ParaFlex. No es un modelo de propósito general ni un modelo de lenguaje, sino un controlador visual-motor con 51.668.614 parámetros, backbone ResNet-18 preentrenado en ImageNet y un transformer que genera chunks de 100 pasos de acción a partir de dos cámaras RGB de 640 × 480 y del estado articular de 6 grados de libertad.

Es relevante ahora por dos motivos: demuestra el flujo completo de LeRobot para entrenar políticas de imitación en hardware de bajo coste (SO-101) con pinzas impresas en 3D (ParaFlex), y publica la configuración de entrenamiento completa, lo que permite reproducir el pipeline o reutilizarlo como punto de partida. La licencia Apache 2.0 facilita su reutilización sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): backbone ResNet-18 + transformer con decodificación de chunks y VAE |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación por frame, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |
| Entradas | `observation.state` (6 posiciones articulares), `observation.images.top` (640 × 480 RGB), `observation.images.wrist` (640 × 480 RGB) |
| Salidas | `action`: 6 objetivos articulares en chunks de 100 pasos |
| Tamaño del repo | 0,2 GB |
| Dataset de entrenamiento | aslowoldman/so101_paraflex_chip_in_cup_clean (57 episodios, 25.599 frames a 30 fps) |

## Arquitectura y entrenamiento

ACT combina un backbone convolucional ResNet-18 con pesos de ImageNet para extraer características de las dos cámaras, un codificador del estado articular de 6 dimensiones y un transformer que modela la secuencia de acciones. La innovación central es el *action chunking*: en lugar de predecir una acción por paso, el modelo emite un chunk de 100 acciones futuras, lo que mitiga el problema de la varianza en la predicción paso a paso y el error de composición. El modelo incorpora además un VAE (variational autoencoder) sobre las acciones, con el objetivo de modelar la multimodalidad de las demostraciones humanas.

El entrenamiento se realizó con LeRobot durante 50.000 pasos con batch size 8, optimizador AdamW con learning rate 1e-5, weight decay 1e-4 y grad clip 10, semilla 1000. Se usaron 57 demostraciones teleoperadas (25.599 frames a 30 fps) de una única tarea. La configuración usa chunk size de 100 y 100 action steps, VAE activado y sin *temporal ensembling*. No se reporta RLHF ni DPO, al tratarse de aprendizaje por imitación supervisado. La configuración completa está en `train_config.json` del repositorio.

## Capacidades

- Control visuomotor de un brazo SO-101 de 6 grados de libertad con pinza ParaFlex.
- Predicción de chunks de 100 pasos de acción a partir de dos vistas RGB (cámara superior y cámara en la muñeca).
- Ejecución de una tarea concreta de pick-and-place: coger una patata frita y soltarla en una taza rosa.
- Fusión de información visual y propioceptiva (estado articular) en un único transformer.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso simbólico ni capacidades multilingües.
- No dispone de modo *thinking*, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción del clip de referencia de ParaFlex: cargar la política con `--policy.path=aslowoldman/act_so101_paraflex_chip_in_cup` en `lerobot-record` sobre un SO-101 con pinza ParaFlex calibrada y cámaras `top` y `wrist`, replicando las tres rollouts mostradas en el README.
- Punto de partida para fine-tuning: reentrenar el checkpoint con un dataset propio del mismo formato (episodios LeRobot) para adaptarlo a otra tarea de pick-and-place sin partir de cero.
- Validación de un pipeline de imitación completo: usar el repo como referencia para comprobar que la calibración del seguidor, la colocación de cámaras y la configuración de `train_config.json` son correctas antes de escalar a más demostraciones.
- Docencia y divulgación en robótica de bajo coste: ilustrar el flujo ACT + LeRobot + SO-101 en cursos o talleres, ya que el modelo es pequeño (0,2 GB) y la tarea es fácil de montar.
- Benchmark interno de hardware: medir latencia de inferencia y estabilidad de la política en distintas GPU o configuraciones de cámara para comparar con otras políticas del mismo brazo.
- Prueba de robustez frente a variaciones controladas: evaluar cómo degrada el éxito al cambiar iluminación, posición de la taza u objeto, documentando los límites de un baseline entrenado con 57 demostraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se midió tasa de éxito y que el README solo muestra tres rollouts consecutivos en la configuración de entrenamiento, recolocando la patata a mano entre ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros y pesos en fp32 el modelo ocupa aproximadamente 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son más que suficientes. La latencia vendrá dominada por el preprocesado de las dos imágenes de 640 × 480 y por el control del robot, no por el modelo.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida para el runtime de PyTorch.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), PyTorch nativo; no se han publicado variantes GGUF, Ollama, vLLM ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y del bucle de control del SO-101.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_paraflex_chip_in_cup (este) | 51,7 M | 2 cámaras 640 × 480 + estado 6-DoF | Pick-and-place patata → taza | Apache 2.0 | Hugging Face |
| Otros checkpoints ACT para SO-101 en LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |
| Diffusion Policy (referencia genérica) | no disponible | imágenes + estado | Manipulación por imitación | no disponible | Repos de investigación |

No se dispone de datos de benchmarks ni de checkpoints comparables publicados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Baseline para una única configuración: entrenado con 57 demostraciones de un solo brazo, un par de cámaras y una habitación concreta. Se espera que falle en otro brazo, otra colocación de cámara, otra iluminación u otros objetos.
- Sin tasa de éxito medida: la model card advierte que no se evaluó cuantitativamente; el clip muestra solo tres rollouts en la configuración de entrenamiento.
- Requiere recalibrar el seguidor para la pinza ParaFlex antes de usarlo, siguiendo el README de ParaFlex.
- Sin capacidades de lenguaje, razonamiento simbólico ni tool calling; no es un modelo de propósito general.
- Riesgo de sobreajuste a la posición de la taza rosa y a la apariencia de la patata del dataset.
- Sin variantes cuantizadas publicadas; el despliegue está pensado para PyTorch/LeRobot.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de robustez desaconseja su uso en producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aslowoldman/act_so101_paraflex_chip_in_cup
- Dataset de entrenamiento: https://huggingface.co/datasets/aslowoldman/so101_paraflex_chip_in_cup_clean
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de imitación de LeRobot: https://huggingface.co/docs/lerobot/il_robots
- Pinza ParaFlex: https://github.com/FrederikHasecke/paraflex-gripper
- Instrucciones de software de ParaFlex: https://github.com/FrederikHasecke/paraflex-gripper#software-setup-lerobot
