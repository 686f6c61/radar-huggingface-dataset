# MakinoKF/rebot_pick_multiple_bolt_relative2_wrist_groot-n1.7-v1

## Resumen

`rebot_pick_multiple_bolt_relative2_wrist_groot-n1.7-v1` es una política robótica de imitación publicada por el usuario MakinoKF en Hugging Face, entrenada con la librería LeRobot sobre la arquitectura GR00T N1.7 de NVIDIA. Su propósito concreto es ejecutar la tarea "pick the bolt" (recoger un perno) sobre un robot `rebot_b601_follower`, tomando como entrada el estado articular de 7 dimensiones y una imagen de cámara de 480x640 píxeles, y produciendo una acción de 7 dimensiones a 30 FPS.

El modelo se construye sobre el backbone Cosmos-Reason2/Qwen3-VL junto con un transformer de acciones con flow matching, que predice acciones condicionadas por visión, lenguaje y propriocepción. Los pesos completos ocupan unos 3.144 millones de parámetros y el repositorio pesa 25,2 GB, lo que refleja el tamaño del backbone multimodal más la cabeza de acciones.

Su relevancia es acotada pero clara: es un ejemplo reproducible de ajuste fino de un modelo fundacional de robótica open source para una tarea industrial de precisión (manipulación de tornillería), con licencia Apache 2.0 y un flujo de entrenamiento y despliegue totalmente documentado mediante comandos de LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (backbone Cosmos-Reason2/Qwen3-VL + transformer de acciones con flow matching) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo recibe instrucciones de tarea en texto, p. ej. "pick the bolt.") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 25,2 GB) |

Datos adicionales de la política: tipo de robot `rebot_b601_follower`, cámaras `top` y `right`, entrada `observation.state` de forma `(7,)` y `observation.images.right` de forma `(3, 480, 640)`, salida `action` de forma `(7,)`.

## Arquitectura y entrenamiento

GR00T N1.7 es un modelo fundacional cross-embodiment de NVIDIA para razonamiento y habilidades robóticas generalizadas. Combina un backbone de visión-lenguaje Cosmos-Reason2/Qwen3-VL con un transformer de acciones entrenado con flow matching, que genera las acciones condicionadas por la observación visual, la instrucción en lenguaje natural y el estado proprioceptivo del robot. En esta ficha concreta, el modelo ha sido ajustado para una sola tarea y una sola morfología de robot.

El ajuste se realizó con LeRobot 0.6.0 sobre el dataset `MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2`, compuesto por 159 episodios y 41.540 frames a 30 FPS, todos etiquetados con la tarea "pick the bolt.". La configuración de entrenamiento fue de 140.000 pasos, batch size 1, optimizador AdamW, learning rate 1e-4 y semilla 42. No se documenta en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset original de GR00T ni si hubo fases de RLHF o DPO.

## Capacidades

- Control robótico por imitación: genera acciones de 7 grados de libertad a partir de estado articular e imagen.
- Condicionamiento por lenguaje: acepta una instrucción de tarea en texto ("pick the bolt.") como parte de la entrada.
- Percepción visual: procesa imágenes RGB de 480x640 desde cámara `right` (la model card declara también cámara `top` en la configuración del robot).
- Política de un solo paso por frame a 30 FPS, adecuada para control en tiempo real.
- Soporte de despliegue mediante `lerobot-rollout` con estrategia `base`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión generalista, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Recogida automatizada de pernos en línea de montaje: el modelo ejecuta la tarea "pick the bolt." sobre el robot `rebot_b601_follower` con control a 30 FPS, integrándose en una celda de ensamblaje donde la posición del perno varía entre ciclos.
- Punto de partida para ajuste fino en tareas de manipulación de tornillería: el repositorio sirve como checkpoint base para entrenar variantes con nuevos objetos, posiciones o cámaras usando `lerobot-train --policy.type=groot`.
- Validación de pipelines de imitación en laboratorio: permite reproducir de extremo a extremo el flujo grabar datos, entrenar y desplegar con LeRobot, útil para comparar configuraciones de cámaras o tasas de muestreo.
- Investigación en modelos fundacionales cross-embodiment: sirve como referencia de cómo se adapta GR00T N1.7 a una morfología concreta y a una tarea estrecha con 159 episodios.
- Benchmark interno de precisión de agarre: al estar acotado a una tarea y un robot, facilita medir tasas de éxito y tiempos de ciclo frente a políticas entrenadas desde cero.
- Despliegue en entornos de bajo presupuesto de datos: con 41.540 frames y 140.000 pasos de entrenamiento, demuestra que un ajuste fino de un backbone multimodal grande puede abordar una tarea industrial específica sin un dataset masivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 3.144 millones de parámetros en safetensors, la inferencia en precisión completa requeriría del orden de 6-12 GB solo para pesos, más activaciones del backbone visual, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. El entrenamiento se realizó con `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio (25,2 GB) sugiere que la carga completa no cabe en GPUs de consumo de gama media sin cuantización, pero no se documentan opciones de cuantización.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path`), y entrenamiento con `lerobot-train --policy.type=groot`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la política está pensada para operar a 30 FPS según la tasa de captura del dataset.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas evaluadas en el mismo entorno, por lo que la comparación cuantitativa no está disponible. A nivel cualitativo, las alternativas de la misma categoría son:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GR00T N1.7 ajustado) | 3.144 M | no disponible | sin evaluación publicada | Apache 2.0 | Hugging Face, 38 descargas |
| GR00T N1.7 base (NVIDIA) | no disponible | no disponible | no disponible | no disponible en esta ficha | Isaac-GR00T en GitHub |
| Políticas de imitación LeRobot (ACT, Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | Hugging Face / LeRobot |

## Limitaciones y advertencias

- Tarea única: la política está entrenada exclusivamente para "pick the bolt." y no se documenta generalización a otros objetos o instrucciones.
- Morfología fija: solo se ha validado (según la model card) para el robot `rebot_b601_follower` con las cámaras `top` y `right`; cambiar el robot o la configuración de cámaras invalida la política.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Dataset pequeño: 159 episodios y 41.540 frames pueden provocar sobreajuste a posiciones, iluminación y distractor concretos del entorno de grabación.
- Riesgo de alucinación motora: al ser una política de imitación sin modelo explícito de incertidumbre, puede generar acciones fuera de distribución ante situaciones no vistas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del backbone subyacente (Cosmos-Reason2/Qwen3-VL y GR00T) debe verificarse por separado antes de desplegar en producción.
- Idiomas: no se documenta el conjunto de idiomas soportados para la instrucción textual; la tarea está en inglés.
- Repositorio de gran tamaño (25,2 GB): la descarga y el almacenamiento en caché pueden ser problemáticos en entornos con espacio limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_multiple_bolt_relative2_wrist_groot-n1.7-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2
- GR00T N1.7 (NVIDIA Isaac-GR00T): https://github.com/NVIDIA/Isaac-GR00T
- LeRobot: https://github.com/huggingface/lerobot
- Guía de GR00T en LeRobot: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
