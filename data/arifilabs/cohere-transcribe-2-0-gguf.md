# ArifiLabs/Cohere-Transcribe-2.0-GGUF

## Resumen

Cohere-Transcribe-2.0-GGUF es la conversion a GGUF, realizada por ArifiLabs, del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0 de Cohere Labs. Se trata de un modelo ASR de aproximadamente 2.147 millones de parametros (2B) que transcribe audio en 14 idiomas y que ArifiLabs distribuye empaquetado en formato GGUF para su ejecucion con el runtime nativo C++20 llama-voice.cpp sobre ggml-Vulkan, sin dependencia de Python.

La relevancia de esta variante radica en el rendimiento en inference local: segun la model card, el fichero Q5_0 de 1,43 GiB alcanza 57,7x tiempo real en transcripcion por lotes sobre Vulkan (52,3x con batch-4 en GPU) y 40,0x en modo single, con marcas de tiempo a nivel de palabra de 10 ms mediante CTC disperso y un 6,5 % de WER en el benchmark propio del autor. El modelo base esta bajo licencia Apache-2.0, lo que facilita su integracion en productos comerciales.

El repositorio ocupa 1,5 GB, acumula 2.775 descargas y fue actualizado el 31 de diciembre de 2026. ArifiLabs advierte de que llama-voice.cpp sera sustituido por un motor de audio Vulkan denominado Sada, aunque el repositorio permanecera como archivo historico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento automatico del habla (ASR) con salida CTC; arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | 2.147.056.119 (aproximadamente 2B, segun metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_0 (1,40-1,43 GiB, recomendada) y Q8_0 (2,2 GiB, con KV cache en F16) |
| Idiomas soportados | 14: en, fr, de, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko |
| Licencia | Apache-2.0 (pesos del modelo); scripts de conversion y runtime de Arifi Labs bajo MITNC-1.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repositorio) |

## Arquitectura y entrenamiento

El modelo base, CohereLabs/cohere-transcribe-2.0, es el modelo ASR insignia de Cohere Labs con aproximadamente 2B de parametros y soporte para 14 idiomas. La model card de la conversion GGUF no detalla la arquitectura interna del transformer ni los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO), por lo que esos datos deben consultarse en el repositorio upstream.

El aporte especifico de esta variante es la cuantizacion a GGUF (Q5_0 y Q8_0) y su integracion en llama-voice.cpp v0.7.3, un runtime C++20 sobre ggml-Vulkan. Segun la model card, la implementacion logra marcas de tiempo a nivel de palabra de 10 ms mediante CTC disperso, un 3,4 % de error en nombres propios personalizados y ejecucion sin runtime Python. El rendimiento reportado incluye 57,7x tiempo real en modo batch sobre Vulkan, 52,3x con batch-4 en GPU, 40,0x en modo single (193,6 ms para 7,75 s de audio) y un consumo de 176,8 MB de RSS en la verificacion del autor.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, arabe, vietnamita, chino, japones y coreano.
- Marcas de tiempo a nivel de palabra con precision de 10 ms mediante CTC disperso.
- Transcripcion por lotes (batch) optimizada para GPU Vulkan.
- Reconocimiento de nombres propios personalizados con un 3,4 % de error reportado.
- Ejecucion 100 % local en C++20 sin dependencia de Python.
- No se documentan capacidades de traduccion, diarizacion de hablantes, vision, tool calling ni modo de razonamiento.

## Casos de uso

- Dictado en escritorio: el fichero Q5_0 de 1,40 GiB permite dictado por voz en tiempo real sobre GPU consumer con Vulkan; la model card menciona un paquete de dictado (--download dictation-pack) orientado a este escenario.
- Actas de reuniones: la transcripcion por lotes a 57,7x tiempo real y las marcas de tiempo de 10 ms por palabra facilitan generar actas con referencias temporales precisas a partir de grabaciones largas.
- Subtitulado automatizado: las marcas de tiempo a nivel de palabra permiten alinear subtitulos en 14 idiomas sin post-procesado adicional.
- Atencion al cliente con grabaciones: la transcripcion local y sin Python simplifica el despliegue en infraestructura propia para analizar llamadas sin enviar audio a terceros.
- Servidores de hogar inteligente: la variante Nano del mismo autor se orienta a servidores always-on y portatiles de 8-16 GB; la variante 2B es adecuada para servidores con GPU dedicada de baja potencia.
- Pipelines de accesibilidad: generacion de transcripciones en tiempo real para contenido audiovisual en los 14 idiomas soportados, ejecutables en el propio dispositivo del usuario final.
- Analisis de contenido multimedia: extraccion de texto con timestamps para indexacion y busqueda en archivos de audio y video de archivo.

## Benchmarks y rendimiento

| Metrica | Resultado reportado (Q5_0, llama-voice.cpp v0.7.3) |
|---|---|
| Throughput batch Vulkan | 57,7x tiempo real |
| Throughput batch-4 GPU | 52,3x tiempo real |
| Throughput single | 40,0x tiempo real (193,6 ms para 7,75 s de audio) |
| WER en verificacion del autor | 0,0 % (verificacion) / 6,5 % (WER general del modelo) |
| Error en nombres propios personalizados | 3,4 % |
| Precision de timestamps | 10 ms (CTC disperso) |
| Memoria residente (RSS) | 176,8 MB |
| Tamano Q5_0 / Q8_0 | 1,43 GiB / 2,2 GiB |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2,0 GiB para Q5_0 (fichero de 1,43 GiB mas KV cache y buffers) y 2,2 GiB para Q8_0 con KV cache en F16.
- GPU recomendadas: cualquier GPU con soporte Vulkan moderno; el autor verifica Vulkan en GPU. No se detallan modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU consumer: si, segun el tamano de 1,43 GiB en Q5_0 cabe en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU mediante ggml.
- Opciones de despliegue: llama-voice.cpp v0.7.3 (runtime oficial de esta conversion, C++20 sobre ggml-Vulkan) y futuramente el motor Sada de ArifiLabs; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 193,6 ms para 7,75 s de audio en modo single (40,0x tiempo real); 57,7x tiempo real en batch Vulkan y 52,3x en batch-4 GPU. RSS de 176,8 MB en la verificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere-Transcribe-2.0-GGUF (ArifiLabs) | ~2B | No disponible | 14 | Apache-2.0 (pesos) / MITNC-1.0 (runtime) | Hugging Face, GGUF para llama-voice.cpp |
| CohereLabs/cohere-transcribe-2.0 (base) | ~2B | No disponible | 14 | Apache-2.0 | Hugging Face, safetensors |
| Cohere-Transcribe-2.0-Nano-GGUF (ArifiLabs) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face, GGUF para llama-voice.cpp; orientado a equipos de 8-16 GB |

La model card menciona comparativas en directo contra 25 modelos en el sitio de ArifiLabs, pero no ofrece tablas con nombres y metricas de los competidores, por lo que la comparativa detallada no esta disponible.

## Limitaciones y advertencias

- El runtime llama-voice.cpp sera sustituido por Sada; el repositorio quedara como archivo historico. Para continuar recibiendo soporte habra que migrar al nuevo motor.
- La licencia de los pesos es Apache-2.0, pero el runtime y los scripts de conversion de Arifi Labs usan MITNC-1.0, cuya (sic) condiciones concretas deben revisarse antes de uso comercial.
- El 6,5 % de WER reportado procede de la model card del autor y corresponde a una evaluacion propia; no se especifica el dataset ni las condiciones de medida, por lo que no es directamente comparable con otros benchmarks ASR publicos.
- Las marcas de tiempo dependen del mecanismo CTC disperso implementado en llama-voice.cpp, no de la arquitectura del modelo base.
- No se dispone de informacion sobre sesgos, alucinaciones o limitaciones especificas de idioma (por ejemplo, rendimiento desigual en arabe, vietnamita, griego o coreano).
- El soporte de los 14 idiomas se declara a nivel de modelo base, pero no se aportan metricas de WER por idioma.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026, por lo que cuenta con muy poca validacion comunitaria fuera del autor.
- No hay datos de contexto maximo ni de duracion maxima de audio soportada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Runtime llama-voice.cpp (v0.7.3): https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio en directo: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space interactivo: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de modelos GGUF de voz (26 modelos): https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Product Hub: https://arifilabs.com/llama-voice-cpp/
