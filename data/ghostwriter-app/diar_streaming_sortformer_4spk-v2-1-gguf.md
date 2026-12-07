# ghostwriter-app/diar_streaming_sortformer_4spk-v2.1-gguf

## Resumen

Diar_streaming_sortformer_4spk-v2.1 es un modelo de diarizacion de hablantes en streaming desarrollado originalmente por NVIDIA. Su funcion es responder a "quien habla y cuando" en audio, distinguiendo hasta cuatro hablantes simultaneos, sin transcribir el contenido. Se trata de una version cuantizada en formato GGUF del modelo original `nvidia/diar_streaming_sortformer_4spk-v2.1`, preparada por el usuario `ghostwriter-app` para su uso con el runtime `transcribe.cpp`.

Arquitectonicamente combina un encoder FastConformer con una cabeza Transformer de 18 capas que emite probabilidades de actividad de hablante por fotograma. El modelo opera de forma online mediante un mecanismo de cache de hablantes por orden de llegada (AOSC) mas una cola FIFO, lo que permite procesar audio en tiempo real sin necesidad de disponer de la grabacion completa. Con 117,7 millones de parametros, es un modelo compacto orientado a produccion.

La relevancia actual de esta ficha reside en que ofrece una implementacion ligera y ejecutable en CPU o Metal (Apple Silicon) para una tarea tradicionalmente costosa como la diarizacion, con el atractivo de conservar una calidad cercana a la referencia NeMo (14,59% DER frente a 14,83% en el conjunto AMI IHM test). Es, sin embargo, un modelo exclusivamente de diarizacion: no genera texto y solo soporta ingles como idioma declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + cabeza Transformer de 18 capas |
| Parametros totales | 117.711.368 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (operacion streaming con AOSC + FIFO) |
| Tipos de cuantizacion | F32, F16, Q8_0 |
| Idiomas soportados | en |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una version streaming del diarizador Sortformer, que resuelve el problema de permutacion de hablantes siguiendo el orden de llegada temporal en lugar de una asignacion arbitraria. La arquitectura consta de un encoder FastConformer que extrae representaciones acusticas por fotograma y una cabeza Transformer de 18 capas que produce probabilidades de actividad para cada uno de los cuatro hablantes posibles. Para el modo streaming se emplea un Arrival-Order Speaker Cache (AOSC) que almacena embeddings de los hablantes ya observados, combinado con una cola FIFO que gestiona la ventana deslizante de audio.

El modelo base fue entrenado por NVIDIA; los detalles concretos sobre volumen de datos, composicion del dataset y uso de RLHF/DPO no estan disponibles en la informacion proporcionada. La version GGUF fue portada desde el commit upstream `fafaab5` (fijado el 2026-07-19) y validada contra la referencia NeMo en el commit `d42c3bb` de transcribe.cpp el 2026-07-22. La politica de cuantizacion de esta familia solo distribuye niveles cercanos a la referencia (F32, F16, Q8_0); los niveles k-quant fueron retirados segun la documentacion de transcribe.cpp.

## Capacidades

- Diarizacion de hablantes en streaming: identifica segmentos (inicio, fin, id de hablante en orden de llegada) para hasta 4 hablantes.
- Procesamiento online: no requiere el audio completo, gracias al mecanismo AOSC + FIFO.
- Deteccion de actividad de voz (VAD) implicita en las probabilidades por fotograma.
- Entrada de audio: WAV mono a 16 kHz.
- Punto de operacion configurable (latencia/precision) mediante la extension `sortformer.h` de transcribe.cpp.
- No realiza transcripcion de texto, traduccion ni deteccion de idioma.
- No soporta tool calling ni razonamiento multi-paso (no es un LLM).
- Capacidad multilingue: no, solo ingles declarado.

## Casos de uso

- Analisis de reuniones: procesar grabaciones de reuniones de hasta cuatro participantes para generar un registro de quien hablo en cada momento, util para actas automaticas o analitica de participacion. El modo streaming permite procesar la reunion en directo.
- Subtitulado con etiquetas de hablante: combinar la salida de diarizacion con un sistema ASR independiente para producir subtitulos que indiquen el hablante, algo habitual en accesibilidad y en documentacion de entrevistas.
- Atencion al cliente y centros de llamadas: segmentar conversaciones entre agente y cliente para calcular tiempos de habla, silencios y solapamientos, con la ventaja de que el modelo corre en CPU sin GPU dedicada.
- Investigacion cualitativa: transcripcion de entrevistas y grupos focales con identificacion de turnos de palabra, facilitando el analisis posterior por participante.
- Edicion de podcasts y video: deteccion automatica de cambios de hablante para agilizar el corte y la mezcla de pistas de audio en produccion.
- Sistemas de vigilancia de audio o domotica: deteccion en tiempo real de actividad de voz y cambios de hablante en entornos con hasta cuatro personas, con despliegue ligero en dispositivos de borde.
- Transcripcion de reuniones en Apple Silicon: gracias al soporte Metal (RTF 141,79 en M4), puede integrarse en aplicaciones de escritorio para macOS sin infraestructura de servidor.

## Benchmarks y rendimiento

| Metrica | F32 | F16 | Q8_0 | Referencia NeMo |
|---|---:|---:|---:|---:|
| DER AMI IHM test (%) | 14,59 | 14,23 | 14,73 | 14,83 |
| JER AMI IHM test (%) | 19,51 | no disponible | no disponible | 19,89 |

| Metrica de velocidad | CPU | Metal (M4) |
|---|---:|---:|
| RTF (real-time factor) | 76,34 | 141,79 |

Las cifras de DER se calcularon sobre el split completo AMI IHM test (16 reuniones), con RTTM de alineamiento forzado, post-procesado dihard3-dev, collar 0.0, solapamiento puntuado y el punto de operacion `very_high_latency`. Los numeros de DER varian segun la fuente de RTTM y el post-procesado, por lo que deben compararse en condiciones equivalentes. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; puede ejecutarse en CPU. En GPU el consumo es minimo dado el tamano (139 MB en Q8_0, 237 MB en F16, 471 MB en F32).
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en cualquier consumer GPU (RTX 3060 en adelante, o incluso integradas).
- Cabe en consumer GPU: si, sin restricciones practicas por memoria.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli` o API C con rol `DIARIZE`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: RTF de 76,34 en CPU y 141,79 en Metal M4 (cuanto mayor, mejor). El modo streaming permite latencia baja configurable mediante el punto de operacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | DER AMI IHM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| diar_streaming_sortformer_4spk-v2.1 (GGUF) | 117,7 M | Streaming, 4 hablantes | 14,59% (F32) | NVIDIA Open Model License | GGUF via transcribe.cpp |
| diar_streaming_sortformer_4spk-v2.1 (NeMo original) | 117,7 M | Streaming, 4 hablantes | 14,83% | NVIDIA Open Model License | NeMo |
| Sortformer (no streaming) | no disponible | Offline | no disponible | no disponible | no disponible |
| Otros diarizadores end-to-end | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otros diarizadores comerciales o de codigo abierto no esta disponible en la informacion proporcionada; la referencia mas cercana es la propia version NeMo del mismo modelo, con la que la version GGUF es numericamente equivalente.

## Limitaciones y advertencias

- Solo diariza: no transcribe, no traduce y no detecta idioma. Requiere un ASR separado si se necesita texto.
- Limite de cuatro hablantes simultaneos; no esta disenado para reuniones multitudinarias.
- Idioma declarado unicamente ingles; el rendimiento en otros idiomas no esta documentado.
- Entrada restringida a WAV mono a 16 kHz; es necesario convertir el audio previamente con ffmpeg u otra herramienta.
- Riesgo de confusion de hablantes en condiciones de solapamiento alto, ruido o hablantes con voces similares; el DER de referencia (~14,6%) implica una tasa de error no despreciable.
- El punto de operacion `very_high_latency` es el evaluado; configuraciones de menor latencia pueden degradar la precision.
- Licencia NVIDIA Open Model License: es necesario revisar los terminos para uso comercial, ya que no es una licencia permisiva estandar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; la version GGUF es una conversion de terceros, no oficial de NVIDIA.
- Solo se distribuyen cuantizaciones cercanas a la referencia (F32, F16, Q8_0); no hay versiones k-quant.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/diar_streaming_sortformer_4spk-v2.1-gguf
- Modelo base en NVIDIA: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- Commit upstream fijado: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1/commit/fafaab5
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion: https://github.com/handy-computer/transcribe.cpp/tree/d42c3bb
- Documentacion del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/diar_streaming_sortformer_4spk-v2.1.md
- Paper Sortformer: https://arxiv.org/abs/2409.06656
- Paper Streaming Sortformer: https://arxiv.org/abs/2507.18446
- Paper FastConformer: https://arxiv.org/abs/2305.05084
- Paper relacionado (referencia adicional): https://arxiv.org/abs/2408.13106
- Paper relacionado (referencia adicional): https://arxiv.org/abs/2310.12371
- Paper relacionado (referencia adicional): https://arxiv.org/abs/2507.09226
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Texto de licencia en el repo: https://huggingface.co/handy-computer/diar_streaming_sortformer_4spk-v2.1-gguf/blob/main/LICENSE
- NOTICE del repo: https://huggingface.co/handy-computer/diar_streaming_sortformer_4spk-v2.1-gguf/blob/main/NOTICE
