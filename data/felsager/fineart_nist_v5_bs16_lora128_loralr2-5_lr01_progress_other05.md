# felsager/fineart_nist_v5_bs16_lora128_loralr2.5_lr01_progress_other05

## Resumen

FineART-VLA es una política robótica de extremo a extremo desarrollada por Scale AI y Hugging Face que extiende el modelo π₀.₅ con una cabeza de lenguaje entrenada: predice su siguiente subtarea en lenguaje (System 2) y la ejecuta mediante un experto de acciones con flow matching (System 1), empleando aislamiento de conocimiento para proteger el VLM preentrenado. Esta ficha concreta corresponde a un fine-tuning de `lerobot/pi05_base` publicado por el usuario `felsager`, entrenado sobre el dataset `felsager/isaac_nist_v5` con 2300 episodios y 1.816.651 fotogramas a 30 FPS.

El modelo está orientado a tareas de ensamblaje bimanual sobre un robot `ur5e_hand_e` con dos cámaras (`top` y `wrist`), consumiendo estado de 10 dimensiones e imágenes de 480x640 y produciendo acciones de 10 dimensiones. Es relevante porque combina razonamiento de subtareas en lenguaje con control motor continuo en un único modelo, y porque se distribuye a través de LeRobot con un flujo de entrenamiento y despliegue reproducible.

El repositorio ocupa 201,9 GB y los metadatos del Hub indican 4.300.302.097 parámetros en los pesos completos. No se han publicado resultados de evaluación ni benchmarks para esta política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en π₀.₅: VLM con cabeza de lenguaje y experto de acciones con flow matching |
| Parametros totales | 4.300.302.097 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | ur5e_hand_e |
| Camaras | top, wrist |
| Entrada | observation.state (10,), observation.images.top (3, 480, 640), observation.images.wrist (3, 480, 640) |
| Salida | action (10,) |
| Libreria | lerobot (version 0.6.2) |
| Tamano del repositorio | 201,9 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La política sigue el esquema de dos sistemas de FineART-VLA. El System 2 es un VLM que genera el siguiente subtarea en lenguaje natural, mientras que el System 1 es un experto de acciones entrenado con flow matching que traduce las observaciones visuales y de estado en comandos motores continuos. El mecanismo de aislamiento de conocimiento (knowledge insulation) evita que el entrenamiento de la cabeza de lenguaje degrade las representaciones del VLM preentrenado. El modelo parte de `lerobot/pi05_base`, que a su vez extiende π₀.₅, y ha sido ajustado sobre el dataset densamente anotado con subtareas FineART.

El fine-tuning concreto de esta ficha se realizó sobre `felsager/isaac_nist_v5`: 2300 episodios, 1.816.651 fotogramas a 30 FPS, con cinco tareas de ensamblaje ("assemble the medium gear", "assemble the largest square peg", "assemble the largest round peg", "assemble the large gear", "assemble the small gear"). La configuración de entrenamiento fue de 30000 pasos, batch size 16, optimizador AdamW, learning rate 5e-05 y semilla 0. El nombre del repositorio sugiere el uso de LoRA con rango 128 y learning rate de LoRA 2.5, aunque estos hiperparámetros no aparecen detallados en la model card. No se especifica el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Control robótico de extremo a extremo: genera acciones de 10 dimensiones a partir de estado propioceptivo e imágenes de dos cámaras.
- Razonamiento de subtareas en lenguaje: la cabeza de lenguaje predice el siguiente subtarea antes de ejecutarla (System 2).
- Ejecución motora continua mediante flow matching (System 1).
- Política bimanual: entrenada sobre el dataset bimanual FineART y configurada para el robot `ur5e_hand_e`.
- Percepción visual con dos vistas simultáneas (`top` y `wrist`) a resolución 480x640.
- Aprendizaje por imitación: el flujo de LeRobot permite grabar episodios y reentrenar la política.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible más allá del esquema System 2 / System 1 descrito.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no disponible (no se documentan modos de pensamiento, visión adicional ni audio).

## Casos de uso

- Ensamblaje de engranajes en línea de producción: la política ejecuta las tareas "assemble the small gear", "assemble the medium gear" y "assemble the large gear" sobre un `ur5e_hand_e`, usando las vistas `top` y `wrist` para localizar las piezas y el estado de 10 dimensiones para cerrar el lazo de control.
- Ensamblaje de piezas de precisión (peg-in-hole): las tareas "assemble the largest square peg" y "assemble the largest round peg" del dataset de entrenamiento corresponden a inserciones con tolerancia estrecha, un escenario típico de benchmark de manipulación.
- Investigación en aprendizaje por imitación: el modelo sirve como punto de partida para comparar políticas VLA con y sin cabeza de lenguaje, ya que el repositorio expone la configuración completa de entrenamiento (30000 pasos, batch 16, AdamW, lr 5e-05).
- Reentrenamiento con datos propios: mediante `lerobot-train --policy.path=lerobot/pi05_base` se puede ajustar la política a un nuevo dataset y robot, reutilizando el pipeline de LeRobot 0.6.2.
- Despliegue en laboratorio con `lerobot-rollout`: el comando documentado permite ejecutar la política durante una duración fija (por ejemplo, `--duration=60`) con `--strategy.type=base`, sin grabar episodios, para validar el comportamiento antes de integrarlo en un pipeline de recogida de datos.
- Evaluación de robustez visual: al depender de dos cámaras con resolución fija de 480x640, el modelo es adecuado para estudiar el efecto de cambios de iluminación, oclusiones o posiciones de objeto en tareas de ensamblaje.
- Generación de datos sintéticos o aumentados: el dataset de entrenamiento (`felsager/isaac_nist_v5`) y el modelo pueden combinarse para estudiar transferencia entre entornos simulados y reales, aunque no se documenta si el dataset es simulado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Con 4.300.302.097 parámetros, una estimación en fp16 rondaría los 8,6 GB solo de pesos, pero no se ha publicado la huella real de inferencia ni el tamaño de las activaciones para las dos cámaras de 480x640.
- GPU recomendadas: no disponible en la documentación. El comando de entrenamiento de LeRobot usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada. El repositorio ocupa 201,9 GB, lo que sugiere múltiples checkpoints; no se indica el tamaño de un checkpoint individual.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política robótica de este tipo.
- Latencia y throughput: no disponible. La frecuencia de control del dataset es de 30 FPS, pero no se especifica si la política alcanza ese régimen en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fineart_nist_v5_bs16_lora128_loralr2.5_lr01_progress_other05 | 4.300.302.097 | no disponible | gemma | Hugging Face (0 descargas, 0 likes) | Fine-tuning de `lerobot/pi05_base` sobre `felsager/isaac_nist_v5` |
| lerobot/pi05_base | no disponible | no disponible | no disponible | Hugging Face | Modelo base π₀.₅ del que parte este fine-tuning |
| FineART-VLA (original, Scale AI y Hugging Face) | no disponible | no disponible | no disponible | no disponible | Método que extiende π₀.₅ con cabeza de lenguaje y knowledge insulation |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado evaluaciones en robot real ni tasas de éxito; la model card deja la tabla de evaluación vacía.
- La política está entrenada específicamente para el robot `ur5e_hand_e` y para las cámaras `top` y `wrist`; los nombres e índices de cámara deben coincidir con las claves de observación usadas en entrenamiento.
- El espacio de acciones es de 10 dimensiones y el de estado de 10 dimensiones; no es directamente transferible a robots con otra cinemática sin reentrenamiento.
- La resolución de entrada está fijada en 480x640 para ambas cámaras.
- La licencia es `gemma`, con las restricciones de uso que impone la Gemma Terms of Use; conviene revisar las condiciones antes de un uso comercial.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación; en una política robótica, el riesgo principal es la ejecución de acciones incorrectas, agravado por la ausencia de métricas de seguridad o de parada.
- El repositorio ocupa 201,9 GB, lo que implica requisitos de almacenamiento considerables.
- El número de descargas y likes es 0, y el modelo se creó y actualizó el 22 de diciembre de 2026; no hay evidencia de uso en producción.
- Los hiperparámetros de LoRA sugeridos por el nombre del repositorio (rango 128, lr 2.5) no están confirmados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/fineart_nist_v5_bs16_lora128_loralr2.5_lr01_progress_other05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/isaac_nist_v5
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v5
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía FineART-VLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/fineart_vla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
