# KTrox/qwen3.5-0.8B-attunz

## Resumen

Qwen3.5 0.8B Attunz (`KTrox/qwen3.5-0.8B-attunz`) es un modelo de lenguaje de texto puro ultra ligero (menos de 1 GB) derivado de `Qwen/Qwen3.5-0.8B` (licencia Apache-2.0), afinado a parametro completo en BF16 y cuantizado por Attunz para tareas de refinamiento de dictado (puntuacion, limpieza de muletillas, correccion de homofonos y vocabulario personalizado) en Macs de 8 GB y flujos de trabajo sensibles a la bateria.

El modelo parte de un backbone de 0.8B parametros al que se le ha retirado la torre de vision para dejar solo el componente `qwen3_5_text`, y se ha empaquetado como checkpoint MLX con cuantizacion mixta 4/8 bits (517 MB) mas un sidecar opcional de Multi-Token Prediction (`mtp.safetensors`, 40.9 MB) para decodificacion especulativa sin perdida. Segun la model card, el afinado casi duplica la puntuacion del modelo base en un benchmark interno de 549 casos de dictado (38.36 -> 73.59) y supera a Gemma 4 E4B (71.75) con un espacio en disco de 558 MB.

Es relevante ahora porque demuestra que un modelo de menos de 1 GB puede ejecutarse de forma residente en Apple Silicon con latencias de primer token por debajo de 15 ms y velocidades de decodificacion superiores a 430 tok/s, lo que habilita asistencia local instantanea sin presion de memoria en equipos de gama de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante `qwen3_5_text`, sin torre de vision) con Multi-Token Prediction (MTP) opcional |
| Parametros totales | 0.8B (heredados del modelo base Qwen/Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4/8 bits mixta (MLX); capas criticas en 8 bits, resto en 4 bits |
| Idiomas soportados | Chino (zh), ingles (en), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (517 MB) + `mtp.safetensors` (40.9 MB) |

## Arquitectura y entrenamiento

El modelo es un transformer de 0.8B parametros derivado de Qwen3.5-0.8B al que se le ha eliminado la torre de vision para dejar unicamente el backbone de texto (`qwen3_5_text`). Sobre ese backbone se ha realizado un afinado a parametro completo en BF16 (no solo adaptadores) con datos multilingues curados de limpieza de dictado, correccion de homofonos, vocabulario personalizado y defensa frente a inyeccion de prompts. Posteriormente se cuantizo a 4/8 bits mixtos en formato MLX, manteniendo precision de 8 bits en las capas mas sensibles.

Como innovacion destacable, el release incluye un sidecar oficial de Multi-Token Prediction (`mtp.safetensors`, 15 tensores, 40.9 MB) que actua como decodificacion especulativa sin perdida: con profundidad 5 y prefill W4A8, la decodificacion pasa de 312.7 a 438.7 tok/s (452.0 tok/s en secuencias largas) y la latencia end-to-end con cache de prefijo cae de 115.5 a 74.6 ms, manteniendo una salida 100% identica bit a bit. No se especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto y conversacion en chino, ingles y multilingue.
- Refinamiento de dictado: puntuacion, eliminacion de muletillas, correccion de homofonos y ajuste a vocabulario personalizado.
- Defensa frente a inyeccion de prompts (evaluada en un conjunto de 349 casos con 99.1% de exito).
- Decodificacion especulativa mediante MTP integrado, con ganancia de rendimiento sin cambios en la salida.
- Ejecucion local en Apple Silicon con MLX, con huella de memoria reducida.
- No dispone de capacidades de vision (torre eliminada en este release).
- No se menciona soporte explicito de tool calling ni de modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Refinamiento de dictado en tiempo real en macOS: el modelo recibe transcripciones ASR en bruto y devuelve texto puntuado y limpio con latencias de primer token de 14.8 ms, adecuado para integrarse en flujos de escritura por voz donde la respuesta debe ser percibida como instantanea.
- Asistente residente en Macs de 8 GB: con 0.72 GB de RSS activo, el modelo puede permanecer cargado en memoria junto a navegador, IDE o videollamadas sin provocar presion de memoria ni swapping.
- Correccion de homofonos y vocabulario personalizado: util en dominios con jerga tecnica o nombres propios donde los ASR genericos fallan, ya que el afinado cubre vocabulario personalizado.
- Post-procesado de subtitulos y transcripciones: limpieza de muletillas y puntuacion en lotes de transcripciones, aprovechando los 438.7 tok/s de decodificacion para procesar volumenes grandes en local.
- Filtrado defensivo de prompts: el modelo puede actuar como capa previa que detecta intentos de inyeccion en entradas de usuario antes de pasarlas a un modelo mayor, respaldado por el 99.1% en el conjunto `valid349`.
- Respuestas conversacionales cortas en movilidad: con menos de 75 ms end-to-end por turno, es adecuado para interacciones breves en portatiles con bateria limitada donde minimizar el tiempo de GPU activa es prioritario.
- Prototipado de pipelines de decodificacion especulativa: el sidecar MTP y los datos de rendimiento publicados sirven como referencia reproducible para evaluar tecnicas de speculative decoding en MLX.

## Benchmarks y rendimiento

| Metrica | Qwen3.5-0.8B base | Qwen3.5 0.8B Attunz | Mejora |
|---|---:|---:|---|
| Puntuacion ponderada 549 casos (dictado) | 38.36 | 73.59 | +35.23 (1.92x) |
| Puerta de seguridad multilingue (`valid349`) | no disponible | 99.1% | sin fugas de etiquetas think |
| Decodificacion (tok/s) | 312.7 | 438.7 (452.0 en secuencias largas) | +40% |
| Latencia end-to-end con cache de prefijo (ms) | 115.5 | 74.6 | -35% |
| Time-to-first-token con prefill hit (ms) | 17.6 | 14.8 | -16% |
| Tamano en disco (MB) | ~550 | 558 (517 + 40.9 MTP) | +8 MB |
| RSS activo en runtime (GB) | 0.52 | 0.72 (con MTP) | +0.20 GB |

Las mediciones de rendimiento se realizaron en un Apple M5 Max. El benchmark de dictado es interno de Attunz (549 casos con juez ciego Gemini 4 Neon XHigh); no se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 0.72 GB de RSS activo con MTP habilitado; 0.52 GB para el modelo base sin MTP.
- Tamano en disco: 558 MB (517 MB de pesos + 40.9 MB de sidecar MTP).
- GPU recomendadas: Apple Silicon (medido en M5 Max); el formato MLX esta orientado a chips de Apple. No se proporcionan datos para GPUs NVIDIA o AMD.
- Cabe en GPU consumer: si, en cualquier Mac con Apple Silicon, incluidos equipos de 8 GB de memoria unificada.
- Opciones de despliegue: libreria MLX (formato nativo del release), app Attunz para macOS con descarga y activacion en un clic. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 14.8 ms de time-to-first-token con prefill hit, 74.6 ms end-to-end, 438.7 tok/s de decodificacion (452.0 tok/s en secuencias largas) en Apple M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en benchmark de dictado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5 0.8B Attunz | 0.8B | no disponible | 73.59 (549 casos) | Apache-2.0 | Hugging Face (MLX) |
| Qwen3.5-0.8B base | 0.8B | no disponible | 38.36 (549 casos) | Apache-2.0 | Hugging Face |
| Gemma 4 E4B | no disponible | no disponible | 71.75 (549 casos) | no disponible | no disponible |

La comparativa se limita a los datos publicados en la model card; no se dispone de informacion sobre contexto, licencia o disponibilidad de Gemma 4 E4B en la informacion proporcionada.

## Limitaciones y advertencias

- El benchmark principal es interno de Attunz (549 casos con juez Gemini 4 Neon XHigh), por lo que los resultados no son directamente comparables con evaluaciones estandar de la comunidad.
- El modelo esta especializado en refinamiento de dictado; su rendimiento en tareas generales de razonamiento, codigo o matematicas no esta documentado y probablemente sea limitado por el tamano de 0.8B.
- La torre de vision se ha eliminado, por lo que no admite entradas multimodales.
- La longitud de contexto no se especifica; no se recomienda para tareas que requieran ventanas largas sin verificacion previa.
- El formato MLX limita el despliegue a Apple Silicon; no hay pesos GGUF ni safetensors estandar para otros backends en la informacion disponible.
- El uso de MTP incrementa el RSS de 0.52 a 0.72 GB; en equipos de 8 GB con mucha carga concurrente conviene valorar si merece la pena la ganancia de velocidad.
- Aunque la licencia Apache-2.0 permite uso comercial, el modelo base y los datos de afinado provienen de terceros; conviene revisar las condiciones del modelo Qwen3.5-0.8B upstream.
- Riesgo de alucinacion en correcciones de vocabulario personalizado no documentado; se recomienda validacion en produccion para dominios sensibles.

## Enlaces

- Hugging Face: https://huggingface.co/KTrox/qwen3.5-0.8B-attunz
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Sitio oficial de Attunz: https://attunz.com/
