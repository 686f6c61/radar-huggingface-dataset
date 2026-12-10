# Ideny/RMR-VLA-RoboMME

## Resumen

RMR-VLA (Recurrent Memory Reasoning for Vision-Language-Action) es un modelo vision-language-action (VLA) desarrollado por Yiheng Du y colaboradores, publicado en arXiv (2611.30145) y liberado en Hugging Face por el usuario Ideny. El checkpoint disponible, RMR-VLA-RoboMME, es la version de inferencia oficial para el benchmark RoboMME y se distribuye con licencia Apache 2.0. Su proposito es resolver tareas roboticas de manipulacion que requieren memoria a largo plazo: el modelo mantiene un razonamiento recurrente explicito dentro de un unico backbone VLA de tipo pi-0.5, sin depender de un modelo de razonamiento externo.

La innovacion central es un ciclo de escritura/actuacion: cada 16 pasos de entorno el VLM genera una traza de razonamiento de cuatro campos (Observation, Event, Memory, Subgoal) y, a continuacion, el mismo VLM junto con su experto de accion condiciona la generacion de un chunk de acciones continuas sobre el subgoal. Solo el estado mantenido y el subgoal cruzan el limite del ciclo, de modo que la longitud de contexto se mantiene constante independientemente de la duracion del episodio. Esto lo hace relevante para tareas de memoria de largo horizonte donde los enfoques de ventana deslizante pierden informacion.

El modelo cuenta con 3.353.433.872 parametros en bfloat16 (6,71 GB en `model.safetensors`) y se evalua sobre el benchmark RoboMME en tareas de counting, permanence, reference e imitation. La version con GRPO alcanza un promedio del 66,46 %, superando a pi-0.5 (17,93 %), MemoryVLA (7,12 %), SAM2Act+ (21,37 %) y LTM-pi DreamDojo (58,54 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en pi-0.5 con memoria recurrente explicita y experto de accion (flow matching) |
| Parametros totales | 3.353.433.872 (3,35B) en bfloat16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | constante por diseno; lectura de 32 frames de historial visual a 16 tokens agrupados por frame (512 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16) |
| Idiomas soportados | no disponible (las instrucciones son en lenguaje natural, idioma no especificado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 6,71 GB) |

## Arquitectura y entrenamiento

RMR-VLA se construye sobre un backbone VLA pi-0.5 con un experto de accion acoplado. El ciclo de inferencia alterna dos fases: una fase de escritura cada 16 frames, en la que el VLM consume un historial visual de 32 frames (16 tokens agrupados por frame, 512 tokens en total) y produce una traza de razonamiento con cuatro campos (Observation, Event, Memory, Subgoal); y una fase de actuacion, en la que el mismo VLM y su experto de accion generan un chunk de 20 pasos mediante flow matching de 10 pasos, del cual se ejecutan 16 pasos por ciclo. Solo el estado mantenido y el subgoal persisten entre ciclos, lo que mantiene fija la longitud de contexto. El espacio de acciones es `joint_angle` de RoboMME, con 7 articulaciones mas pinza.

El entrenamiento combina una fase supervisada con un refinamiento mediante GRPO (Group Relative Policy Optimization), segun indica la model card al distinguir entre "RMR-VLA (supervised)" y "RMR-VLA + GRPO". No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni detalles del RLHF/DPO mas alla de la mencion a GRPO. El checkpoint publicado contiene unicamente pesos de inferencia; el codigo de inferencia y la suite de evaluacion estan en el repositorio GitHub Ideny42/RMR-VLA.

## Capacidades

- Razonamiento recurrente explicito con traza de cuatro campos (Observation, Event, Memory, Subgoal) generada por el propio VLM.
- Memoria de largo horizonte con contexto constante: el estado mantenido y el subgoal cruzan los ciclos sin crecer en tokens.
- Generacion de acciones continuas de robot: chunk de 20 pasos via flow matching, 16 ejecutados por ciclo, sobre 7 articulaciones mas pinza.
- Percepcion visual multi-frame: lectura de 32 frames de historial a 16 tokens agrupados por frame.
- Entrada multimodal: frames RGB frontal y de muneca (`front_rgb`, `wrist_rgb`) mas estado del robot e instruccion en lenguaje natural.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: si, mediante el bucle escritura/actuacion recurrente.
- Capacidades multilingues: no disponible.
- Modo thinking: si, la traza de razonamiento es explicita y accesible via `trace_lines`.
- Vision y audio: vision si; audio no disponible.

## Casos de uso

- Manipulacion robotica con memoria de largo horizonte: el modelo mantiene un subgoal y un estado resumido a lo largo de episodios largos, lo que le permite resolver tareas de permanencia de objetos (VideoUnmask, ButtonUnmask) donde un VLA sin memoria pierde la referencia tras oclusiones.
- Tareas de counting y secuencias (BinFill, PickXtimes, SwingXtimes): el ciclo de escritura cada 16 pasos permite llevar la cuenta de acciones repetidas sin saturar el contexto, adecuado para picking multiple y llenado de contenedores.
- Tareas de referencia visual (PickHighlight, VideoRepick, VideoPlaceOrder): el historial de 32 frames a 16 tokens por frame permite identificar el objeto referenciado en instrucciones tipo "coge el que estaba a la derecha del boton".
- Investigacion en VLA y memoria: el checkpoint y la suite de evaluacion permiten reproducir los resultados de RoboMME y comparar variantes de memoria recurrente frente a ventanas deslizantes.
- Evaluacion de politicas en simulacion robotica: integracion en pipelines de evaluacion cliente/servidor descritos en el repositorio para medir tasas de exito por tarea.
- Despliegue en brazos roboticos de 7 articulaciones mas pinza: el espacio de acciones `joint_angle` encaja directamente con robots tipo Franka o similares en entornos simulados.
- Fine-tuning sobre dominios propios: al ser Apache 2.0 y pesar 3,35B, es viable ajustar el modelo con datos propios de manipulacion para tareas de memoria especificas.

## Benchmarks y rendimiento

Resultados de la Tabla 2 de arXiv:2611.30145, restringidos a metodos sin modelo de razonamiento externo. Protocolo oficial de 50 episodios por tarea, promediado sobre tareas y tres ejecuciones. Las tareas se agrupan en Counting (BF, PX, SX, SC), Permanence (VU, BU, VUS, BUS), Reference (PH, VR, VPB, VPO) e Imitation (MC, IP, PL, RS).

| Metodo | BF | PX | SX | SC | VU | BU | VUS | BUS | PH | VR | VPB | VPO | MC | IP | PL | RS | Avg. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pi-0.5 | 30,00 | 42,89 | 35,56 | 6,67 | 20,44 | 22,22 | 18,67 | 6,67 | 11,33 | 0,44 | 31,11 | 25,78 | 26,00 | 1,56 | 2,89 | 4,67 | 17,93 |
| MemoryVLA | 10,00 | 17,33 | 1,33 | 0,00 | 16,00 | 8,00 | 4,67 | 4,67 | 7,33 | 0,00 | 13,33 | 4,00 | 14,00 | 0,00 | 12,00 | 1,33 | 7,12 |
| SAM2Act+ | 40,00 | 76,00 | 25,33 | 0,00 | 27,33 | 32,00 | 18,00 | 26,67 | 17,33 | 5,33 | 24,67 | 20,00 | 29,33 | 0,00 | 0,00 | 0,00 | 21,37 |
| FrameSamp+Modul | 39,56 | 87,33 | 92,00 | 42,00 | 32,67 | 25,11 | 24,44 | 18,22 | 22,89 | 30,44 | 60,00 | 32,00 | 77,78 | 7,56 | 53,56 | 66,67 | 44,51 |
| Dual-Stream Memory | 42,00 | 93,33 | 92,67 | 55,33 | 35,00 | 28,00 | 23,00 | 25,00 | 32,67 | 35,00 | 74,00 | 39,56 | 83,33 | 8,00 | 52,00 | 68,67 | 49,22 |
| T2Mem | 60,67 | 91,33 | 90,67 | 70,00 | 88,00 | 59,33 | 29,33 | 20,00 | 50,67 | 38,67 | 35,33 | 30,00 | 80,67 | 36,00 | 50,00 | 78,67 | 56,83 |
| LTM-pi (DreamDojo) | 66,00 | 99,33 | 96,00 | 100,00 | 72,67 | 86,67 | 34,00 | 36,00 | 38,67 | 42,67 | 38,00 | 30,67 | 77,33 | 20,00 | 60,00 | 38,67 | 58,54 |
| RMR-VLA (supervised) | 66,67 | 100,00 | 82,00 | 12,67 | 78,67 | 81,33 | 31,33 | 38,00 | 63,33 | 54,00 | 86,67 | 87,33 | 82,67 | 8,67 | 34,67 | 47,33 | 59,71 |
| RMR-VLA + GRPO | 73,33 | 99,33 | 92,00 | 6,00 | 94,67 | 93,33 | 30,67 | 50,67 | 69,33 | 72,67 | 86,67 | 90,67 | 90,67 | 5,33 | 56,67 | 51,33 | 66,46 |

RMR-VLA + GRPO lidera el promedio (66,46) y destaca en Permanence (VU 94,67; BU 93,33) y Reference (VPB 86,67; VPO 90,67; VR 72,67). Sus puntos debiles son SC (6,00), IP (5,33) y VUS (30,67). T2Mem y LTM-pi superan a RMR-VLA en SC y VUS respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,7 GB solo para pesos, mas overhead de activaciones y del historial visual de 512 tokens; en la practica se recomienda entre 12 y 16 GB para inferencia comoda.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para despliegue en produccion; RTX 3090 o 4080 para pruebas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y previsiblemente en RTX 3090 (24 GB) y RTX 4080 (16 GB) con margen ajustado.
- Opciones de despliegue: el repositorio oficial Ideny42/RMR-VLA expone `RMRPolicy` con `InferenceConfig.for_benchmark("robomme", dtype="bfloat16")` y comandos cliente/servidor. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, dado que el pipeline es `robotics` y requiere integracion con el entorno de simulacion.
- Latencia y throughput: no disponibles en la informacion proporcionada. La cadencia de control es de una escritura cada 16 pasos de entorno y 16 acciones ejecutadas por ciclo, lo que fija la frecuencia de inferencia efectiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria | Avg. RoboMME | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RMR-VLA + GRPO | 3,35B | 512 tokens de historial + estado recurrente constante | 66,46 | Apache 2.0 | Hugging Face (Ideny/RMR-VLA-RoboMME) |
| pi-0.5 | no disponible | sin memoria recurrente explicita | 17,93 | no disponible | no disponible en la informacion |
| MemoryVLA | no disponible | memoria externa al VLA | 7,12 | no disponible | no disponible en la informacion |
| SAM2Act+ | no disponible | sin memoria de largo plazo | 21,37 | no disponible | no disponible en la informacion |
| LTM-pi (DreamDojo) | no disponible | memoria de largo plazo | 58,54 | no disponible | no disponible en la informacion |
| T2Mem | no disponible | memoria de dos niveles | 56,83 | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- El checkpoint contiene unicamente pesos de inferencia; no se publican pesos de entrenamiento ni el pipeline completo de RL.
- El modelo esta especializado en el benchmark RoboMME y en el espacio de acciones `joint_angle` de 7 articulaciones mas pinza; su transferencia a otros robots o espacios de accion no esta documentada.
- Rendimiento desigual por tarea: SC (6,00) e IP (5,33) son muy bajos frente a los mejores metodos, lo que indica fallos sistematicos en tareas de counting con oclusion y de insercion.
- La memoria recurrente depende de la calidad de las trazas generadas; errores en el campo Memory o Subgoal pueden propagarse a lo largo de todo el episodio.
- Riesgo de alucinacion en las trazas de razonamiento: el modelo puede generar descripciones de eventos no observados, lo que afecta al subgoal y a las acciones derivadas.
- Idiomas soportados no documentados; las instrucciones en lenguaje natural se evaluan presumiblemente en ingles, sin garantia para castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y sin evaluacion fuera de simulacion; no hay evidencia de despliegue en robot real.
- No se han publicado datos de sesgos, robustez ante distribuciones fuera de dominio ni latencia en hardware concreto.
- La busqueda web no devuelve informacion tecnica adicional sobre el modelo: los resultados encontrados corresponden a una criptomoneda homonima (IDENY) y no son relevantes.

## Enlaces

- Hugging Face: https://huggingface.co/Ideny/RMR-VLA-RoboMME
- Paper: https://arxiv.org/abs/2611.30145
- Repositorio de codigo y evaluacion: https://github.com/Ideny42/RMR-VLA
- Benchmark RoboMME: no disponible enlace directo en la informacion proporcionada
