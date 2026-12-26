# Fleurrr/OpenHumaniom-HumanoidArena

## Resumen

OpenHumaniom-HumanoidArena es una política robótica de un solo cuerpo articulado (joint policy) publicada por el usuario Fleurrr en Hugging Face, obtenida mediante fine-tuning del modelo base jasonzhango/OpenHumaniom-base. Su propósito es controlar un robot humanoide Unitree G1 en las siete tareas del benchmark HumanoidArena, entre ellas la tarea HOI_football que aparece en el ejemplo de evaluación de la model card.

El modelo recibe como entrada una imagen RGB frontal, un vector de estado de 64 dimensiones y una instrucción en lenguaje natural, y devuelve 20 poses de referencia SONIC de anchura 40 a una frecuencia de 50 Hz. El repositorio ocupa 11,2 GB en formato safetensors y se distribuye con pipeline de tipo robotics, lo que lo sitúa como un checkpoint de uso específico en robótica humanoide y no como un modelo de lenguaje generativo.

Su relevancia radica en que una única política cubre siete tareas del benchmark HumanoidArena con una tasa de éxito publicada del 82,38 % y una tasa de caída del 6,19 %, lo que simplifica el despliegue al evitar mantener un checkpoint independiente por tarea. No obstante, la información pública disponible es muy limitada: no consta licencia, idiomas, arquitectura interna ni detalles de entrenamiento más allá del modelo base y de los enlaces al repositorio SuperHuman del grupo LogosRoboticsGroup.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política robótica; salida de 20 poses SONIC de anchura 40 a 50 Hz) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el prompt incluye instrucción en lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Entrada | Imagen RGB frontal, vector de estado de 64 dimensiones e instrucción en lenguaje natural |
| Salida | 20 poses de referencia SONIC de anchura 40 a 50 Hz |
| Plataforma objetivo | Robot humanoide Unitree G1 |
| Tamano del repositorio | 11,2 GB |
| Modelo base | jasonzhango/OpenHumaniom-base |
| Pipeline | robotics |
| Fecha de creacion | 2026-12-26 |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un fine-tuning de jasonzhango/OpenHumaniom-base con la etiqueta humanoidarena, orientado a un único controlador conjunto para siete tareas del benchmark HumanoidArena sobre el robot Unitree G1. La interfaz multimodal combina una observación visual RGB frontal, un vector de estado de 64 dimensiones y una instrucción textual, y produce una secuencia de 20 poses de referencia SONIC de anchura 40 que el sistema de control ejecuta a 50 Hz.

No se especifica en la model card la arquitectura interna del modelo base (transformer, política de difusión, red de flujo, etc.), el número de parámetros, el volumen de datos de entrenamiento, la composición del dataset ni si se emplearon técnicas de optimización como RLHF, DPO o refuerzo por simulación. Tampoco se detallan innovaciones técnicas adicionales. La model card remite a la documentación del repositorio SuperHuman para el proceso de fine-tuning y evaluación, pero los detalles no están recogidos en la información proporcionada. Hay que conservar el processor y los ficheros de normalización junto al checkpoint, lo que sugiere que la política depende de una normalización específica de observaciones y acciones definida en el repositorio.

## Capacidades

- Control robótico de un robot humanoide Unitree G1 mediante una única política conjunta para las siete tareas de HumanoidArena.
- Procesamiento de observación visual: utiliza la imagen RGB frontal como entrada perceptiva.
- Procesamiento de estado propioceptivo: consume un vector de 64 dimensiones.
- Seguimiento de instrucciones en lenguaje natural como parte de la entrada del modelo.
- Generación de trayectorias de referencia: devuelve 20 poses SONIC de anchura 40 a 50 Hz.
- Ejecución de tareas del benchmark HumanoidArena, incluida HOI_football, a través del script `tools.evaluation.humanoid_arena`.
- No dispone de capacidades de generación de texto, razonamiento general, visión genérica, código, matemáticas ni tool calling, al tratarse de un modelo de robótica.

## Casos de uso

- Evaluación en el benchmark HumanoidArena: el modelo se ejecuta con el script `tools.evaluation.humanoid_arena` sobre cada una de las siete tareas para reproducir las métricas publicadas (82,38 % de éxito, 6,19 % de caída) y comparar variantes del modelo base.
- Control de tareas de manipulación de objetos con intervención humana (HOI), como HOI_football: la política usa la imagen RGB frontal y la instrucción para generar las poses de referencia SONIC que alimentan el controlador del Unitree G1.
- Prototipado de agentes humanoides en simulación: al recibir una instrucción en lenguaje natural y una observación visual, permite probar cambios de instrucción sin reentrenar una política distinta por tarea.
- Investigación en aprendizaje de políticas multimodales: sirve como punto de partida para estudiar cómo una imagen RGB, un vector de estado de 64 dimensiones y una instrucción se combinan para producir 20 poses SONIC de 40 valores a 50 Hz.
- Despliegue embarcado en Unitree G1 con una única política: reduce la complejidad de gestión de checkpoints frente a disponer de siete políticas separadas, siempre que se copien también el processor y los ficheros de normalización.
- Base para fine-tuning en tareas propias dentro del repositorio SuperHuman: el checkpoint puede tomarse como inicialización para nuevas tareas humanoides reutilizando el pipeline de entrenamiento documentado por LogosRoboticsGroup.

## Benchmarks y rendimiento

| Benchmark | Exito (%) | Caida (%) |
|---|---:|---:|
| HumanoidArena · 7 tasks | 82,38 | 6,19 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, desglose por tarea, MMLU, HumanEval o GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 11,2 GB en safetensors, por lo que el peso en memoria estará en ese orden de magnitud como mínimo, pero no se detalla la precisión de almacenamiento ni el tamaño de los tensores.
- GPU recomendadas: no disponible. El pipeline es de robótica y la política genera salidas a 50 Hz, lo que implica requisitos de latencia estrictos en el sistema de control, pero no se especifican modelos de GPU concretos.
- Encaje en GPU de consumo: no disponible. No hay información que confirme si la política se ejecuta en memorias de gama de consumo como RTX 4090.
- Opciones de despliegue: la model card únicamente documenta la descarga con `hf download` y la evaluación con el módulo Python `tools.evaluation.humanoid_arena`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no serían aplicables a una política robótica de este tipo.
- Latencia y throughput estimados: no disponibles. Solo se conoce la frecuencia de salida nominal de las poses, 50 Hz (20 poses de anchura 40 por ejecución).

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otras políticas humanoides, y no se dispone de datos sobre modelos alternativos en la información suministrada.

## Limitaciones y advertencias

- No se declara licencia en el repositorio ni en la model card; el uso comercial queda sin regularizar hasta que el autor especifique términos.
- La información pública es escasa: no consta arquitectura interna, número de parámetros, dataset ni avisos sobre sesgos o alucinación. En robótica, el fallo se manifiesta como caída o ejecución incorrecta de la tarea (6,19 % de caídas en el benchmark), no como texto incorrecto.
- El modelo está acotado a un robot concreto (Unitree G1) y a un benchmark también concreto (HumanoidArena, siete tareas); no se documenta generalización fuera de ese ámbito.
- Depende de la observación visual RGB frontal y de un vector de estado de 64 dimensiones; cambios en la cámara o en el formato de estado pueden invalidar la política.
- Es imprescindible copiar junto al checkpoint el processor y los ficheros de normalización; omitirlos puede producir acciones erróneas sin aviso.
- La frecuencia de salida de 50 Hz exige un lazo de control en tiempo real y una latencia de inferencia compatible con ese periodo; no se publican mediciones de latencia.
- No se dispone de desglose por tarea de la tasa de éxito del 82,38 %, por lo que se desconoce si alguna tarea concreta concentra los fallos.
- El repo fue creado y actualizado el 2026-12-26, con 0 descargas y 0 likes; no existe aún validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fleurrr/OpenHumaniom-HumanoidArena
- Documentación de fine-tuning y evaluación de HumanoidArena: https://github.com/LogosRoboticsGroup/SuperHuman/blob/data/humanoid-open/doc/benchmarks/humanoid_arena.md
- Resultados del benchmark: https://github.com/LogosRoboticsGroup/SuperHuman/blob/data/humanoid-open/doc/benchmarks/humanoid_arena.md#results
- Modelo base: https://huggingface.co/jasonzhango/OpenHumaniom-base
