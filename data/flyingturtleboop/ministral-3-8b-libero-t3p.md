# flyingturtleboop/ministral-3-8b-libero-t3p

## Resumen

`flyingturtleboop/ministral-3-8b-libero-t3p` es un ajuste fino del modelo multimodal `mistralai/Ministral-3-8B-Instruct-2512-BF16` orientado a control robótico en el simulador LIBERO. Lo publica el usuario `flyingturtleboop` como artefacto de la competición White Circle Halo (pista `ft-mistral`), entrenado con el framework Halo. El modelo actúa como política de un brazo robótico simulado: en cada turno recibe dos fotogramas de cámara junto con el estado del brazo, razona y emite una única acción en formato JSON.

Técnicamente es un transformer multimodal de tipo image-text-to-text (arquitectura `mistral3`) de aproximadamente 8 000 millones de parámetros, derivado del checkpoint Instruct de Ministral 3, con dos pasadas de LoRA fusionadas en los pesos (la primera sobre 3 542 filas LIBERO con factor 0,9 y la segunda sobre 1 453 filas de respuestas correctas del modelo base con factor 0,5). El resultado es una política que mejora la tasa de éxito en LIBERO de 0 % (base) a 9,8 % en 480 ejecuciones, manteniendo además sus capacidades generales de lenguaje, aritmética con herramientas e IFEval.

Su relevancia es acotada pero clara: demuestra que un VLM de 8B puede usarse como política de control de manipulación en un bucle de texto, sin arquitecturas específicas de robótica, y sirve como referencia reproducible (datos, receta y comando de evaluación publicados) para quien quiera replicar o superar el resultado. Todo se ha validado en simulación, sin robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `mistral3` (image-text-to-text) |
| Parametros totales | No disponible (el autor no publica el desglose; el nombre del checkpoint indica 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 17,9 GB) |
| Idiomas soportados | No disponible en la model card; hereda los del modelo base |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer multimodal que procesa texto e imágenes y que aquí se usa como política de control. El bucle de inferencia es de tipo FlashRobo: cada turno consume dos fotogramas de cámara y el vector de estado del brazo, produce razonamiento textual y termina con una acción JSON que el simulador ejecuta. No hay cabeza de política separada ni acción continua: la salida es texto estructurado.

El ajuste se hizo con Halo en dos pasadas de LoRA fusionadas en los pesos finales. La primera usó 3 542 filas de LIBERO (factor de fusión 0,9) generadas por FlashRobo-27B sobre 16 tareas de LIBERO-90 sin solapamiento de objetivo con las tareas de evaluación, incluyendo episodios exitosos propios y tomas de control de episodios iniciados por un estudiante anterior (T2). La segunda pasó 1 453 filas de respuestas correctas del propio modelo base (factor 0,5) para preservar capacidades generales. No se mencionan datos de RLHF, DPO ni número total de tokens de entrenamiento.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de dos fotogramas de cámara y estado del brazo.
- Emisión de acciones robóticas en JSON, una por turno, en un bucle de texto multi-paso.
- Razonamiento de varios pasos dentro de cada episodio (observar, razonar, actuar, reevaluar).
- Capacidades generales de lenguaje conservadas tras el ajuste: IFEval prompt-level strict 0,621, GSM8K 0,920 y MMLU-Pro (subconjunto de 500) 0,652.
- Uso de herramientas para aritmética (0,970 en el conjunto de 300), lo que indica que el modelo mantiene el soporte de tool calling del base.
- Capacidad de recibir imágenes (dos frames por turno) como entrada.
- No se documentan capacidades de audio, visión general fuera del bucle robótico ni modo de pensamiento explícito con etiquetas think.

## Casos de uso

- Investigación en políticas VLM para manipulación: usar el modelo como referencia reproducible en LIBERO con la receta y el comando de evaluación publicados en `competition/libero/` (rama `ft-mistral-submit` del repositorio Halo), y comparar variantes de ajuste sobre el mismo protocolo.
- Control de brazo simulado en tareas de LIBERO-Goal: el modelo alcanza 21,7 % en seeds 0-5 y 16 % en el test held-out de 100 inicios, suficiente para experimentos de curriculum o de arranque de políticas más fuertes.
- Generación sintética de trayectorias: ejecutar el modelo en el simulador para recolectar episodios etiquetados (observación, razonamiento, acción) que alimenten un siguiente ciclo de entrenamiento tipo imitación o DAgger.
- Evaluación de bucle de texto para robótica: medir coste y latencia de un pipeline que serializa estado y frames a JSON y parsea la acción devuelta, antes de invertir en una política dedicada.
- Estudio de olvido catastrófico: comparar las métricas generales del modelo (IFEval, GSM8K, MMLU-Pro, aritmética con herramientas) frente al base para cuantificar el coste de la segunda pasada de LoRA con factor 0,5.
- Punto de partida para fine-tuning en dominios robóticos nuevos: reutilizar el checkpoint con `transformers` y aplicar un LoRA adicional sobre datos propios, aprovechando que la licencia Apache 2.0 permite uso comercial.
- Docencia y prototipado de agentes multimodales: ejemplo completo de agente que percibe imágenes, razona y actúa en un entorno con acciones estructuradas.

## Benchmarks y rendimiento

Resultados publicados en la model card (todos en simulación):

| Evaluación | Base | T2 | Este modelo |
|---|---|---|---|
| LIBERO held-out, 4 suites, seeds 0-5 (480 runs) | 0 | 26 (5,4 %) | 47 (9,8 %) |
| LIBERO held-out, 4 suites, seeds 0-8 (720 runs) | no ejecutado en 6-8 | 44 (6,1 %) | 66 (9,2 %) |
| LIBERO-Pro, seeds 0-5 (288 runs) | 0 | 13 (4,5 %) | 22 (7,6 %) |
| LIBERO-Pro, seeds 0-8 (432 runs) | no ejecutado en 6-8 | 19 (4,4 %) | 32 (7,4 %) |
| LIBERO-Goal, seeds 0-5 (120 runs) | 0 | no disponible | 26 (21,7 %) |
| LIBERO-Goal, seeds 0-8 (180 runs) | no ejecutado en 6-8 | 24 (13,3 %) | 30 (16,7 %) |
| LIBERO-Goal held-out test (100 inicios, una pasada) | 0 | 8 (8 %) | 16 (16 %) |
| IFEval prompt-level strict | 0,597 | 0,619 | 0,621 |
| Aritmética con herramientas (300) | 0,477 | 0,997 | 0,970 |
| GSM8K (1 319) | 0,927 | 0,926 | 0,920 |
| MMLU-Pro subset (500) | 0,644 | 0,620 | 0,652 |

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio pesa 17,9 GB en safetensors, lo que da una cota inferior del orden de 18 GB en BF16 para cargar los pesos; el autor no publica mediciones de VRAM en inferencia.
- GPU recomendadas: no disponibles. Por tamaño de checkpoint (8B en BF16), cabría esperar ejecución cómoda en A100 40/80 GB, H100 y L40S, y ajustada en GPUs consumer de 24 GB solo con cuantización; estos datos no están confirmados por el autor.
- GPU consumer: no confirmado. No se publican pruebas en RTX 4090, 3090 ni similares.
- Opciones de despliegue: el modelo se publica para `transformers` con safetensors y etiqueta `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El bucle FlashRobo implica varias llamadas por episodio (dos frames y estado por turno), pero no se publican tiempos por turno ni por episodio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento LIBERO (seeds 0-5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B Instruct (base) | 8B (según nombre del checkpoint) | no disponible | 0 % | Apache 2.0 | Hugging Face |
| Ministral 3 8B LIBERO T2 | 8B (según nombre del checkpoint) | no disponible | 5,4 % (4 suites), 4,5 % (LIBERO-Pro) | Apache 2.0 | Hugging Face (artefacto de la misma competición) |
| Este modelo (T3') | 8B (según nombre del checkpoint) | no disponible | 9,8 % (4 suites), 7,6 % (LIBERO-Pro) | Apache 2.0 | Hugging Face |

No se dispone de datos de otros VLM usados como políticas en LIBERO (por ejemplo, FlashRobo-27B, que aparece como generador de los datos de entrenamiento) en la información proporcionada, por lo que la comparativa se limita a los tres checkpoints de la misma familia.

## Limitaciones y advertencias

- Validación exclusivamente en simulación: la model card indica explícitamente "Simulation only; no real robot". No hay evidencia de transferencia a hardware físico.
- Tasa de éxito baja en términos absolutos: 9,8 % en LIBERO held-out (4 suites) y 7,6 % en LIBERO-Pro. No es una política lista para producción robótica.
- Entrenado solo con 16 tareas de LIBERO-90 sin solapamiento de objetivo con las de evaluación; el rendimiento fuera de esa distribución no está medido.
- Riesgo de alucinación en la acción: el modelo emite JSON libre, sin restricciones de esquema documentadas; en producción haría falta validación y parseo estricto de la acción antes de enviarla al controlador.
- Sesgos y comportamiento multilingüe: no documentados en la model card; los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones; conviene revisar la licencia de `mistralai/Ministral-3-8B-Instruct-2512-BF16` y del dataset `wc-halo-team/ministral-3-8b-libero-t3p-data`.
- Repositorio con muy poca tracción (38 descargas, 0 likes en el momento de la consulta) y sin revisión externa; el recuento de parámetros no está verificado por la plataforma.
- No se publican datos de contexto máximo, cuantizaciones soportadas ni latencias, lo que dificulta planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flyingturtleboop/ministral-3-8b-libero-t3p
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/wc-halo-team/ministral-3-8b-libero-t3p-data
- Writeup de la competición: https://huggingface.co/spaces/wc-halo-team/ministral-3-8b-libero-writeup
- Framework Halo: https://github.com/whitecircle/halo
- Repositorio con receta y evaluación (rama `ft-mistral-submit`, carpeta `competition/libero/`): https://github.com/Ehdunhackme/halo
