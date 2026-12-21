# ArifiLabs/Cohere-Transcribe-2.0-GGUF

## Resumen

Cohere Transcribe 2.0 (GGUF) es una cuantizacion en formato GGUF del modelo de reconocimiento automatico de voz (ASR) CohereLabs/cohere-transcribe-2.0, desarrollado originalmente por Cohere Labs y convertido por ArifiLabs para su uso con el runtime nativo en C++20 llama-voice.cpp. Se trata de un modelo de transcripcion de voz a texto de aproximadamente 2.147 millones de parametros (2B) que cubre 14 idiomas, entre ellos el espanol, y que emplea una arquitectura con decodificacion CTC dispersa que permite generar marcas de tiempo a nivel de palabra con una resolucion de 10 ms.

La relevancia de esta version radica en que elimina por completo la dependencia de Python: el archivo GGUF de 1,40 GiB (cuantizacion Q5_0) se ejecuta sobre ggml-vulkan en C++20, alcanzando segun el autor una velocidad de transcripcion por lotes de 57,7 veces el tiempo real y un WER del 6,5 %. El modelo esta pensado para dictado en escritorio, transcripcion de reuniones y despliegues en entornos donde no se desea arrastrar un stack de Python, y se distribuye bajo licencia Apache-2.0 para los pesos, con un runtime propio bajo una licencia MITNC-1.0 (MIT con una exclusion para Anthropic/Claude).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo ASR con decodificacion CTC dispersa (sparse CTC); arquitectura interna de la red no detallada en la informacion disponible |
| Parametros totales | 2.147.056.119 (aprox. 2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_0 (archivo principal de 1,40 GiB); no se listan otras cuantizaciones en este repo |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko (14 idiomas) |
| Licencia | Apache-2.0 (pesos); runtime y convertidores bajo MITNC-1.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 1,5 GB |
| Modelo base | CohereLabs/cohere-transcribe-2.0 |
| Pipeline | automatic-speech-recognition |
| Runtime | llama-voice.cpp (C++20, ggml-vulkan) |

## Arquitectura y entrenamiento

El modelo original es un sistema ASR de 2B parametros de Cohere Labs disenado para transcripcion multilingue en 14 idiomas. La version GGUF emplea decodificacion CTC dispersa, lo que permite obtener marcas de tiempo a nivel de palabra con una resolucion de 10 ms sin necesidad de un modelo de alineamiento adicional. La cuantizacion Q5_0 reduce el peso a 1,40 GiB manteniendo, segun el autor de la conversion, un WER del 6,5 % y un 3,4 % de error en nombres propios personalizados.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la arquitectura interna de la red (tipo de encoder/decoder, atencion, etc.) mas alla de la mencion a la decodificacion CTC dispersa. La innovacion tecnica destacable de esta version es la conversion a GGUF y la implementacion de un runtime nativo en C++20 con backend ggml-vulkan, que habilita la inferencia sin Python y con procesamiento por lotes a 57,7 veces el tiempo real.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, arabe, vietnamita, chino, japones y coreano.
- Generacion de marcas de tiempo a nivel de palabra con resolucion de 10 ms mediante CTC dispersa.
- Transcripcion por lotes (batched) con un rendimiento reportado de 57,7 veces el tiempo real en Vulkan.
- Ejecucion en runtime nativo C++20 sin dependencia de Python (llama-voice.cpp).
- Descarga e inferencia mediante dos comandos de la CLI (`llama-voice-cli --download` y `--stt`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio generativo; es un modelo exclusivamente ASR.

## Casos de uso

- Dictado en escritorio: el modelo Q5_0 de 1,40 GiB se ejecuta en local con llama-voice.cpp y permite dictar texto en cualquiera de los 14 idiomas soportados sin conexion ni runtime Python, ideal para entornos de productividad personal.
- Transcripcion de reuniones: gracias a las marcas de tiempo a nivel de palabra (10 ms) y a la velocidad de 57,7x en modo por lotes, es adecuado para generar actas o subtitulos sincronizados de reuniones largas en espanol, ingles u otros idiomas soportados.
- Subtitulado y postproduccion de video: la salida con timestamps por palabra facilita la alineacion de subtitulos y la edicion en herramientas de video, con un WER reportado del 6,5 %.
- Atencion al cliente basada en voz: puede transcribir llamadas o mensajes de voz en tiempo real en varios idiomas para alimentar sistemas de analitica o CRM, aprovechando el procesamiento por lotes para volumen alto.
- Despliegue en entornos sin Python: al ser un binario C++20 con backend Vulkan, encaja en servidores o equipos restringidos donde no se permite instalar stacks de Python, manteniendo la transcripcion local.
- Reconocimiento de nombres propios en dominios especificos: el autor reporta un 3,4 % de error en nombres personalizados, lo que lo hace util en transcripcion de llamadas comerciales, registros medicos o atencion telefonica donde los nombres propios son frecuentes.
- Smart-home y dispositivos siempre activos: aunque el autor recomienda la variante Nano para este escenario, la version 2B puede usarse en equipos con 8-16 GB de RAM para transcripcion continua en el hogar.

## Benchmarks y rendimiento

| Metrica | Valor reportado |
|---|---|
| WER (word error rate) | 6,5 % |
| Error en nombres personalizados | 3,4 % |
| Velocidad de transcripcion por lotes | 57,7x tiempo real (Vulkan) |
| Resolucion de timestamps | 10 ms (nivel de palabra) |
| Tamano del archivo Q5_0 | 1,40 GiB (1,43 GiB segun el autor) |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, LibriSpeech, Common Voice, etc.) ni comparaciones numericas con otros modelos ASR. Los datos anteriores son los reportados por el autor de la conversion en la model card.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q5_0 ocupa 1,40 GiB, por lo que se requiere aproximadamente 1,5-2 GB de memoria para cargar los pesos, mas el overhead del runtime y del buffer de audio.
- GPU recomendadas: el backend es ggml-vulkan, por lo que funciona en GPUs compatibles con Vulkan (AMD, NVIDIA, Intel). No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, dado el tamano de 1,40 GiB es viable en GPUs consumer con 4 GB o mas de VRAM (por ejemplo, gama RTX xx60 o superior) y tambien en modo CPU.
- Opciones de despliegue: llama-voice.cpp (runtime nativo C++20 con ggml-vulkan) mediante `llama-voice-cli`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 57,7x tiempo real en transcripcion por lotes con Vulkan segun el autor; no se detallan latencias por segmento ni throughput en CPU.
- Equipos de 8-16 GB de RAM: el autor indica que la variante Nano es la recomendada para portatiles de 8-16 GB y smart-home; la version 2B se orienta a dictado en escritorio y transcripcion de reuniones de alta precision.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 GGUF (este) | ~2B | 14 | GGUF (Q5_0) | Apache-2.0 (pesos) / MITNC-1.0 (runtime) | Runtime C++20, 57,7x RT, timestamps 10 ms |
| Cohere Transcribe 2.0 Nano GGUF | no disponible | no disponible | GGUF | Apache-2.0 (pesos) | Variante recomendada para 8-16 GB y smart-home |
| CohereLabs/cohere-transcribe-2.0 (original) | ~2B | 14 | safetensors (no confirmado) | Apache-2.0 | Modelo base sin cuantizar |
| Whisper (referencia de la categoria) | no disponible | no disponible | no disponible | no disponible | No se aportan datos comparativos en la informacion disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada, por lo que la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Riesgo de alucinacion en transcripcion: como todo modelo ASR, puede generar texto plausible en segmentos con ruido, silencios o audio de baja calidad; no se documentan tasas de alucinacion.
- Cobertura linguistica limitada a 14 idiomas; no se garantiza rendimiento en idiomas fuera de esa lista.
- No se dispone de informacion sobre sesgos demograficos, acentuales o de dominio del modelo base.
- La licencia de los pesos es Apache-2.0, permisiva para uso comercial; sin embargo, el runtime y los convertidores de ArifiLabs usan MITNC-1.0, que excluye a Anthropic/Claude de usar el trabajo. Equipos con escaneres de cumplimiento que marquen `LicenseRef-MITNC-1.0` deben contactar con el autor para confirmacion.
- Solo se ofrece una cuantizacion Q5_0 en este repositorio; no hay variantes Q4, Q8 u otras que permitan ajustar el compromiso precision/memoria.
- El modelo es exclusivamente ASR: no soporta generacion de texto, razonamiento, tool calling ni vision.
- La longitud de contexto y el comportamiento con audios muy largos no estan documentados; el procesamiento por lotes puede requerir segmentacion manual.
- Dependencia de Vulkan para el maximo rendimiento; en entornos sin GPU compatible el rendimiento en CPU no esta cuantificado.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-GGUF
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Runtime llama-voice.cpp: https://github.com/ArifiLabs/llama-voice.cpp
- Licencia del runtime: https://github.com/ArifiLabs/llama-voice.cpp/blob/main/LICENSE
- Coleccion de Voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product hub: https://arifilabs.com/llama-voice-cpp/
