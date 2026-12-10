# ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF

## Resumen

Cohere Transcribe 2.0 Nano (GGUF) es una cuantización en formato GGUF del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por ArifiLabs para su motor de inferencia nativo en C++20 sobre ggml, llama-voice.cpp. El modelo original lo desarrolla CohereLabs y esta disenado para transcripcion de voz (STT/ASR) multilingue en 14 idiomas, con soporte de diarizacion de hablantes. Esta version GGUF resuelve el problema de ejecutar ASR de calidad en hardware modesto: CPU sin GPU, mini-PC de 8 GB o iGPU de consumo, sin dependencias de Python.

El modelo base cuenta con 455.944.695 parametros (aproximadamente 456 M) y se distribuye bajo licencia Apache-2.0. Las cuantizaciones publicadas ocupan entre 273 MiB (Q4_K) y 467 MiB (Q8_0), lo que permite desplegarlo en entornos con recursos muy limitados, incluidos dispositivos de domotica y asistentes de voz locales.

Su relevancia actual radica en la combinacion de tamano reducido, latencia baja (170 ms por turno de voz en iGPU Vulkan, segun la model card) y soporte de 14 idiomas, lo que lo hace adecuado para pipelines de voz en produccion donde no se quiere depender de APIs en la nube ni de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento automatico del habla; la model card no detalla la arquitectura interna) |
| Parametros totales | 455.944.695 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q5_0, Q8_0 (GGUF) |
| Idiomas soportados | en, fr, de, it, es, pt, el, nl, pl, ar, vi, zh, ja, ko (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La model card de esta cuantizacion no proporciona detalles sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). El modelo se presenta como un sistema de reconocimiento automatico del habla (pipeline automatic-speech-recognition) con soporte de diarizacion de hablantes y marcas de tiempo a nivel de palabra.

La innovacion tecnica destacable de esta publicacion no esta en el modelo en si, sino en el empaquetado: cuantizaciones GGUF nativas para el motor llama-voice.cpp, escrito en C++20 sobre ggml, que permiten inferencia sin Python y con huella de memoria muy reducida (desde 273 MiB). La model card menciona el uso conjunto con DPDFNet en modo Natural para reduccion de ruido, alcanzando un 3,4% de WER en condiciones de ruido de campana extractora a -6 dB (dato declarado por el autor).

## Capacidades

- Transcripcion de voz a texto (STT/ASR) en 14 idiomas: ingles, frances, aleman, italiano, espanol, portugues, griego, neerlandes, polaco, arabe, vietnamita, chino, japones y coreano.
- Generacion de marcas de tiempo a nivel de palabra (word timestamps), segun el ejemplo de quickstart de la model card.
- Diarizacion de hablantes (segun los tags y la referencia a un flujo de diarizacion multihablante en la model card).
- Orientado a comandos de voz y domotica (smart-home), con integracion mencionada con Home Assistant Wyoming.
- Ejecucion en CPU sin GPU (0 VRAM) y en iGPU de consumo mediante Vulkan.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo; el modelo es exclusivamente de reconocimiento del habla.

## Casos de uso

- Transcripcion local en portatiles sin GPU: con la cuantizacion Q4_K (273 MiB) el modelo se ejecuta en CPU con AVX-512 a 39,5x tiempo real segun el autor, lo que permite transcribir reuniones o notas de voz sin conexion ni servicios en la nube.
- Asistente de voz para domotica: la cuantizacion Q5_0 (315 MiB) esta pensada para Home Assistant Wyoming y comandos de voz, con una latencia media de 170 ms por turno en iGPU Vulkan, adecuada para respuestas interactivas.
- Diarizacion de reuniones: el modelo soporta identificacion de hablantes y marcas de tiempo por palabra, lo que permite generar transcripciones etiquetadas por participante para actas o subtitulado.
- Subtitulado y transcripcion multilingue: con 14 idiomas soportados, se puede usar para generar subtitulos en ingles, espanol, frances, aleman, arabe, chino, japones, etc., en pipelines de postproduccion.
- Pipeline de voz en mini-PC de 8 GB: la cuantizacion Q4_K cabe en equipos de bajos recursos y permite desplegar STT en kioscos, terminales de atencion o dispositivos empotrados.
- Preprocesado de audio en entornos ruidosos: combinado con DPDFNet en modo Natural (segun la model card), el modelo mantiene un WER del 3,4% con ruido de fondo fuerte, lo que lo hace util para cocinas, talleres o entornos industriales.
- Transcripcion de comandos en vehiculos o dispositivos empotrados: al no requerir VRAM y tener un binario C++ sin Python, se puede integrar en sistemas con recursos restringidos.

## Benchmarks y rendimiento

Los datos disponibles en la model card son mediciones del autor sobre las cuantizaciones, no benchmarks estandar publicados del modelo base:

| Metrica | Q4_K | Q5_0 | Q8_0 |
|---|---|---|---|
| Tamano | 273,4 MiB | 315,2 MiB | 467,1 MiB |
| WER declarado | 7,0% | 7,1% | no disponible |
| Rendimiento | 39,5x tiempo real en CPU AVX-512 | 170 ms por turno en iGPU Vulkan | no disponible |
| VRAM | 0 | 0 (iGPU) | no disponible |

Dato adicional declarado: 3,4% de WER con ruido de campana extractora a -6 dB usando DPDFNet Natural Mode. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: 0 VRAM en configuracion CPU; en iGPU se comparte memoria del sistema (Q5_0 ocupa 315 MiB de pesos).
- GPU recomendadas: no requiere GPU dedicada; funciona en iGPU AMD Radeon 780M, Apple Silicon y NVIDIA mediante Vulkan, segun la model card.
- Cabe en GPU de consumo: si, y tambien en CPU sin GPU; la cuantizacion Q4_K esta pensada para portatiles y mini-PC de 8 GB.
- Opciones de despliegue: llama-voice.cpp (motor nativo C++20 sobre ggml) mediante llama-voice-cli; la model card no menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato especifico.
- Latencia y throughput: 39,5x tiempo real en CPU AVX-512 con Q4_K y 170 ms por turno de voz en iGPU Vulkan con Q5_0 (datos declarados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (GGUF) | 455,9 M | no disponible | 14 | Apache-2.0 | GGUF |
| Cohere Transcribe 2.0 (GGUF) | no disponible (el autor lo describe como 2B para dictado) | no disponible | no disponible | Apache-2.0 (segun enlace del autor) | GGUF |
| Whisper (variantes) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La model card solo referencia como alternativa de mayor precision a ArifiLabs/Cohere-Transcribe-2.0-GGUF (descrito como modelo de 2B para dictado de maxima precision). No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de WER y latencia proceden de mediciones del autor en su propio motor (llama-voice.cpp) y condiciones concretas; no son resultados de benchmarks independientes.
- La model card no detalla la arquitectura interna, el proceso de entrenamiento ni la composicion del dataset, lo que limita la evaluacion tecnica del modelo base.
- Riesgo de alucinacion y errores en audio ruidoso o con acentos no cubiertos; el WER sube del 3,4% (con denoising) al 7,0-7,1% en las cuantizaciones Q4_K y Q5_0.
- La cuantizacion Q4_K y Q5_0 introduce perdida de precision respecto a Q8_0 y al modelo en F16; para maxima fidelidad se recomienda Q8_0.
- Solo se soportan los 14 idiomas listados; no hay datos sobre rendimiento en idiomas no incluidos.
- El soporte de despliegue esta ligado al motor llama-voice.cpp; no se documenta compatibilidad con otros runtimes ASR.
- Licencia Apache-2.0 en el modelo base y en la cuantizacion, lo que permite uso comercial, pero conviene verificar los terminos del modelo base CohereLabs/cohere-transcribe-2.0-nano antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-Nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Motor de inferencia: https://github.com/ArifiLabs/llama-voice.cpp
- Version de maxima precision (2B): https://huggingface.co/ArifiLabs/Cohere-Transcribe-2.0-GGUF
- Denoising complementario: https://huggingface.co/ArifiLabs/DPDFNet-GGUF
- Bundle para domotica: https://huggingface.co/ArifiLabs/llama-voice-gguf
