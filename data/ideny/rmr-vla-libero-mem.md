# Ideny/RMR-VLA-LIBERO-Mem

## Resumen

RMR-VLA (Recurrent Memory Reasoning for Vision-Language-Action Models) es un modelo vision-language-action (VLA) para control robótico que incorpora razonamiento con memoria recurrente dentro de un unico backbone VLM, sin depender de un modelo de razonamiento externo. Lo desarrolla el autor Ideny (Yiheng Du y colaboradores segun la cita del paper) y se distribuye como checkpoint de inferencia oficial para el benchmark LIBERO-Mem, construido sobre la arquitectura pi-0.5. El modelo resuelve el problema de las tareas manipulativas de horizonte largo que requieren recordar eventos pasados de la escena: cada 16 pasos de entorno el VLM escribe una traza de razonamiento de cuatro campos (Observation, Event, Memory, Subgoal) y despues condiciona su experto de accion sobre el subobjetivo generado.

La innovacion clave es que solo el estado mantenido y el subobjetivo cruzan el limite de ciclo, de modo que la longitud de contexto permanece constante independientemente de la duracion del episodio. Esto permite mantener memoria a largo plazo sin el coste cuadratico de contexto que sufren los enfoques de memoria por concatenacion.

El checkpoint tiene 3.353.433.872 parametros en bfloat16 (6,71 GB en `model.safetensors`), se publica bajo licencia Apache 2.0 y solo incluye pesos de inferencia. En LIBERO-Mem alcanza un promedio de 90,08 con GRPO y 89,17 en version supervisada, por delante de alternativas como LTM-pi (DreamDojo, 80,5), ActMem-VLA (80,8) y pi-0.5 (65,2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action sobre pi-0.5 (VLM + experto de accion con flow matching) |
| Parametros totales | 3.353.433.872 (3,35B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | constante por diseno; lectura de historial visual de 32 frames a 16 tokens agrupados por frame (512 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (las instrucciones del benchmark LIBERO estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 6,71 GB) |

## Arquitectura y entrenamiento

RMR-VLA parte de pi-0.5, un VLA que combina un modelo vision-lenguaje con un experto de accion entrenado mediante flow matching. Sobre esa base anade un bucle de razonamiento recurrente: cada 16 frames de entorno se ejecuta una pasada de escritura en la que el VLM consume un historial visual de 32 frames (16 tokens agrupados por frame, 512 tokens en total) y genera una traza de cuatro campos (`Observation | Event | Memory | Subgoal`). En la pasada de accion, el mismo VLM y su experto de accion condicionan sobre el subobjetivo generado y producen un chunk de 20 acciones mediante flow matching de 10 pasos, de las cuales se ejecutan 16 por ciclo. El espacio de accion es `OSC_POSE` de 7 grados de libertad, propio del benchmark LIBERO.

El entrenamiento se realizo en dos fases: una version supervisada y una posterior con GRPO (optimizacion de politica por gradiente con refuerzo) que eleva el promedio en LIBERO-Mem de 89,17 a 90,08. El paper no detalla en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset, aunque el benchmark y las tareas evaluadas (movimiento de objetos, secuencias, relaciones y oclusion) corresponden a LIBERO-Mem. La innovacion tecnica central es que solo el estado mantenido y el subobjetivo cruzan el limite de ciclo, lo que mantiene la longitud de contexto constante y evita el crecimiento del contexto con la duracion del episodio.

## Capacidades

- Generacion de acciones roboticas continuas de 7 grados de libertad en el espacio `OSC_POSE` de LIBERO.
- Razonamiento con memoria recurrente: mantiene un estado explicito (Observation, Event, Memory, Subgoal) que persiste entre ciclos de 16 pasos.
- Memoria a largo plazo sin crecimiento de contexto: el contexto se mantiene constante aunque el episodio se alargue.
- Comprension de instrucciones en lenguaje natural combinada con observaciones visuales multi-camara (vista frontal y vista de muneca).
- Procesamiento de historial visual de 32 frames con agrupacion a 16 tokens por frame.
- Generacion de chunks de accion de 20 pasos mediante flow matching de 10 pasos, con ejecucion de 16 pasos por ciclo.
- Tareas de manipulacion con oclusion, relaciones espaciales y secuencias ordenadas.
- No se documenta soporte de tool calling, function calling ni capacidades de audio en la informacion disponible.
- No se documentan capacidades multilingues explicitas; las instrucciones del benchmark estan en ingles.

## Casos de uso

- Manipulacion robotica de horizonte largo en laboratorio: el modelo mantiene un estado de memoria explicito que le permite recordar eventos de la escena a lo largo de episodios extensos, adecuado para tareas de varios minutos donde la memoria por concatenacion de contexto resultaria inviable.
- Tareas con oclusion de objetos: los resultados en T9 y T10 (100,00 y 100,00 con GRPO) muestran que el modelo recupera informacion de objetos que han dejado de ser visibles, util en entornos con obstaculos.
- Manipulacion secuencial ordenada: las tareas T3-T6 exigen completar pasos en un orden concreto; el campo Subgoal de la traza de razonamiento actua como plan intermedio que guia la secuencia.
- Evaluacion de investigación en VLA: el checkpoint sirve como referencia reproducible para comparar metodos de memoria en LIBERO-Mem con el protocolo oficial de 40 episodios por tarea.
- Despliegue en brazos roboticos de laboratorio con control OSC_POSE: la salida de 7 grados de libertad y el chunk de 20 acciones encajan con controladores de posicion y orientacion de efector final.
- Generacion de datos de demostracion y evaluacion offline: el modelo puede ejecutarse en modo cliente/servidor (segun el repositorio) para generar rollouts y analizar el comportamiento de la memoria recurrente.
- Base para ajuste fino con RL: la version con GRPO demuestra que el modelo admite optimizacion por refuerzo sobre el checkpoint supervisado, util para adaptarlo a nuevas tareas.

## Benchmarks y rendimiento

Resultados en LIBERO-Mem (tabla 3 del paper, metodos sin modelo de razonamiento externo, 40 episodios por tarea, media de tres ejecuciones):

| Metodo | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| pi-0 (reproducido por 2AM) | 71,67 | 91,67 | 52,50 | 40,00 | 42,50 | 54,17 | 6,67 | 9,17 | 0,00 | 5,83 | 37,42 |
| pi-0.5 | 76,70 | 90,00 | 51,70 | 40,00 | 81,70 | 35,00 | 25,00 | 51,70 | 100,00 | 100,00 | 65,2 |
| MemoryVLA | 98,30 | 88,30 | 15,00 | 20,00 | 3,30 | 0,00 | 33,30 | 53,30 | 91,70 | 91,70 | 49,5 |
| GMP | 85,00 | 45,00 | 20,00 | 5,00 | 40,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 19,5 |
| MemoryVAM (UNet) | 85,00 | 65,00 | 90,00 | 10,00 | 35,00 | 0,00 | 25,00 | 5,00 | 40,00 | 70,00 | 42,5 |
| MemoryVAM (DiT) | 75,00 | 65,00 | 65,00 | 15,00 | 55,00 | 35,00 | 10,00 | 10,00 | 25,00 | 50,00 | 40,5 |
| LTM-pi (CD-LAM) | 95,00 | 75,00 | 90,00 | 70,00 | 70,00 | 45,00 | 80,00 | 20,00 | 100,00 | 100,00 | 74,5 |
| LTM-pi (DreamDojo) | 95,00 | 75,00 | 100,00 | 90,00 | 90,00 | 65,00 | 65,00 | 25,00 | 100,00 | 100,00 | 80,5 |
| ActMem-VLA | 93,30 | 92,80 | 81,10 | 85,60 | 95,00 | 75,60 | 33,30 | 55,00 | 97,20 | 98,90 | 80,8 |
| SmoLSTM | — | — | — | — | — | — | — | — | — | — | 77,5 |
| STVLA | 95,00 | 0,00 | 90,00 | 0,00 | 70,00 | 40,00 | 5,00 | 5,00 | 25,00 | 80,00 | 41,0 |
| RMR-VLA (supervisado) | 95,83 | 95,00 | 100,00 | 85,83 | 95,83 | 95,00 | 72,50 | 51,67 | 100,00 | 100,00 | 89,17 |
| RMR-VLA + GRPO | 99,17 | 92,50 | 99,17 | 87,50 | 98,33 | 97,50 | 64,17 | 63,33 | 99,17 | 100,00 | 90,08 |

Las tareas T1-T2 corresponden a movimiento de objetos, T3-T6 a secuencias, T7-T8 a relaciones y T9-T10 a oclusion (definiciones en el apendice C del paper). El simbolo † en pi-0 marca exito relajado. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es especifico de robotica.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,7 GB solo para los pesos en bfloat16, mas el estado del historial visual y las activaciones; se recomienda un minimo de 12-16 GB para operar con comodidad.
- GPU recomendadas: A100, H100 o L40S para evaluacion por lotes; una RTX 4090 (24 GB) es suficiente para inferencia en bfloat16.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, A5000). En 8-12 GB requeriria cuantizacion, que no se documenta en la informacion disponible.
- Opciones de despliegue: el repositorio oficial `Ideny42/RMR-VLA` proporciona el paquete `rmr_vla` con `RMRPolicy` y `InferenceConfig`, instalable con `pip install -e ".[policy,hub]"`, y comandos de evaluacion cliente/servidor. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. La pasada de escritura ocurre cada 16 frames y la de accion genera 20 pasos con flow matching de 10 pasos, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / memoria | Media LIBERO-Mem | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RMR-VLA + GRPO | 3,35B | constante (estado recurrente) | 90,08 | Apache 2.0 | Hugging Face (pesos de inferencia) |
| ActMem-VLA | no disponible | no disponible | 80,8 | no disponible | no disponible |
| LTM-pi (DreamDojo) | no disponible | no disponible | 80,5 | no disponible | no disponible |
| pi-0.5 | no disponible | no disponible | 65,2 | no disponible | no disponible |

RMR-VLA es el metodo con mejor media reportada en la tabla del paper entre los que no usan modelo de razonamiento externo. La ventaja principal frente a LTM-pi y ActMem-VLA es la combinacion de mejor media global y contexto constante, aunque pierde en T7 (64,17 frente a 80,00 de LTM-pi CD-LAM) y en T8 (63,33 frente a 55,00 de ActMem-VLA). No se dispone de datos de parametros ni licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se publican pesos de inferencia; no hay checkpoint de entrenamiento ni codigo de entrenamiento en el repositorio de Hugging Face (el codigo de evaluacion esta en GitHub).
- El modelo esta especializado en el benchmark LIBERO-Mem y en el espacio de accion `OSC_POSE` de 7 grados de libertad; no es un modelo general de robotica ni de proposito multiple.
- Los resultados de las lineas base provienen de sus propios protocolos de evaluacion, no de una reevaluacion uniforme, por lo que la comparacion directa debe tomarse con cautela (el propio autor lo advierte).
- El rendimiento en T7 y T8 (relaciones) es notablemente inferior al de T9-T10 (oclusion) y al de algunas alternativas, lo que sugiere debilidad en tareas de relacion espacial compleja.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible; al ser un modelo de accion, el riesgo principal es la ejecucion de acciones incorrectas en el robot.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye sin garantias y el autor no ofrece soporte documentado.
- No se documentan cuantizaciones oficiales; usar pesos en bfloat16 es la unica opcion verificada.
- El modelo requiere el paquete `rmr_vla` y un entorno con acceso a las observaciones del simulador LIBERO (vistas frontal y de muneca, posicion y cuaternion del efector, pinza) para funcionar.

## Enlaces

- Hugging Face: https://huggingface.co/Ideny/RMR-VLA-LIBERO-Mem
- Paper: https://arxiv.org/abs/2611.30145
- Repositorio de codigo y evaluacion: https://github.com/Ideny42/RMR-VLA
