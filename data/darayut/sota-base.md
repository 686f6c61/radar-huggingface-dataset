# Darayut/sota-base

## Resumen

Darayut/sota-base es un modelo de reconocimiento automatico del habla (ASR) publicado en Hugging Face bajo el identificador `Darayut/sota-base`. Se trata de un modelo CTC de 71,26 millones de parametros derivado de `facebook/omniASR-CTC-300M`, cuyo encoder ha sido podado estructuralmente hasta una esparsidad aproximada del 80 %. Esta especializado en khmer (km) e ingles (en), y su rasgo mas distintivo es que funciona de forma nativa en streaming: procesa el audio por bloques de 160 ms a 1,28 s (640 ms por defecto) contra una cache acotada, de modo que el coste por bloque se mantiene constante independientemente de la duracion de la sesion.

El modelo resuelve el problema de la transcripcion en tiempo real de bajo coste en un idioma con pocos recursos como el khmer, manteniendo a la vez un rendimiento razonable en ingles. Se ejecuta sobre ONNX Runtime mediante el paquete `netra-karna`, sin necesidad de PyTorch, y esta pensado para desplegarse en CPU. Un unico conjunto de pesos sirve tanto para transcripcion offline de ficheros completos como para streaming en vivo.

Es relevante ahora porque combina tres elementos poco habituales en modelos de este tamano: licencia Apache 2.0, ejecucion en CPU sin dependencias de GPU y un modo streaming con latencia de asentamiento de aproximadamente 0,46 s. La contrapartida es que parte de los corpus de entrenamiento tienen terminos de licencia sin resolver, lo que exige cautela antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer CTC (encoder podado estructuralmente, ~80 % de esparsidad) derivado de facebook/omniASR-CTC-300M |
| Parametros totales | 71.261.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por bloques de 160 ms a 1,28 s; contexto izquierdo de hasta 2,56 s en streaming) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | khmer (km) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |
| Libreria | ONNX Runtime (`netra-karna`) |
| Tamano del repo | 1,8 GB |
| Modelo base | facebook/omniASR-CTC-300M |
| Metricas declaradas | CER, WER |

## Arquitectura y entrenamiento

El modelo es un sistema CTC (Connectionist Temporal Classification) construido sobre un encoder transformer procedente de `omniASR-CTC-300M`, al que se ha aplicado una poda estructural que deja aproximadamente un 80 % de esparsidad en el encoder, reduciendo el total a 71,26 M de parametros. No emplea decodificador autorregresivo: la salida se obtiene mediante decodificacion greedy CTC sin modelo de lenguaje en la configuracion por defecto, aunque el paquete permite opcionalmente beam search con un modelo de caracteres.

El entrenamiento se realizo con dynamic chunk training sobre aproximadamente 2.200 horas de audio en khmer e ingles, con aumentacion de ruido, reverberacion y condiciones telefonicas. Los corpus empleados incluyen Digital-Divide-Data/khmer-speech-dataset, google/fleurs, openslr/librispeech_asr, NTQAI/nxkmer-tts-450, rinabuoy/khm-asr-open, seanghay/khmer_grkpp_speech, sengtha/iany-khmer-voice, seanghay/km-speech-corpus y openslr/openslr. La innovacion tecnica principal es el streaming nativo con cache acotada: cada bloque de audio se codifica una sola vez contra un estado de tamano fijo, de forma que el texto se asienta aproximadamente medio segundo despues de pronunciarse y nunca se reescribe en el modo nativo.

## Capacidades

- Reconocimiento automatico del habla en khmer e ingles con un unico conjunto de pesos.
- Transcripcion offline de ficheros completos con contexto completo (1,7 % CER en DDD, 10,0 % WER en LibriSpeech test-clean).
- Streaming nativo por bloques con latencia de asentamiento de ~0,46 s y cero reescrituras de texto.
- Modo de rescoring por enunciado (`final="rescore"`) que redecodifica cada frase cerrada con contexto completo para mayor precision.
- Ajuste de tamano de bloque como control de latencia (160, 320, 640 o 1.280 ms).
- Normalizacion de entrada adaptativa ante cambios de nivel (`norm_tau_s`).
- Decodificacion greedy CTC y, opcionalmente, beam search con modelo de caracteres.
- Ejecucion en CPU sobre ONNX Runtime sin PyTorch.
- Servicio HTTP mediante `karna serve` con endpoint `/v1/stream`.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Subtitulado en directo de contenido en khmer: el modo streaming nativo con bloques de 640 ms permite generar subtitulos que se asientan en torno a medio segundo, sin reescrituras, adecuado para retransmisiones y video en vivo.
- Transcripcion por lotes de archivos de audio en ingles y khmer: el modo offline con contexto completo ofrece el mejor CER/WER y puede ejecutarse en CPU sin GPU dedicada, lo que abarata el procesamiento masivo.
- Atencion al cliente telefonica en khmer: el modelo esta entrenado con aumentacion telefonica y mantiene un CER de 24,8 % en condiciones de ruido en FLEURS-km, lo que permite transcribir llamadas para analitica o asistencia en tiempo real.
- Indexacion y busqueda de archivos de voz: la transcripcion offline de grabaciones largas con coste constante por bloque facilita generar transcripciones buscables de archivos de audio de cualquier duracion.
- Despliegue en dispositivos sin GPU: al ejecutarse sobre ONNX Runtime en CPU con 0,043 s de computo por segundo de audio en streaming nativo, es viable en servidores modestos o entornos edge.
- Sistemas de accesibilidad para hablantes de khmer: la transcripcion en tiempo real con baja latencia permite generar subtitulos para personas con discapacidad auditiva en reuniones o clases.
- Prototipado rapido de pipelines ASR: la instalacion via `pip install "netra-karna[cpu]"` y la API `karna.load_model` / `asr.stream` permiten integrar ASR en aplicaciones Python con pocas lineas.

## Benchmarks y rendimiento

Resultados sobre conjuntos de test retenidos, en porcentaje, menor es mejor. Decodificacion greedy CTC sin modelo de lenguaje.

| Conjunto de test | Enunciados | Metrica | Contexto completo | 1.280 ms | 640 ms | 320 ms | 160 ms |
|---|---:|---|---:|---:|---:|---:|---:|
| DDD | 1.993 | CER | 1,7 | 1,8 | 2,0 | 2,4 | 3,0 |
| FLEURS-km | 771 | CER | 10,7 | 12,2 | 13,2 | 14,9 | 17,4 |
| km-speech-corpus | 581 | CER | 18,3 | 18,9 | 18,4 | 19,3 | 22,4 |
| iany | 166 | CER | 9,0 | 8,9 | 11,1 | 12,8 | 15,6 |
| OpenSLR 42 | 224 | CER | 6,6 | 5,9 | 7,1 | 8,8 | 10,5 |
| khm-asr-open | 753 | CER | 11,2 | 12,8 | 13,9 | 15,3 | 17,8 |
| grkpp | 40 | CER | 5,7 | 6,2 | 7,5 | 8,1 | 9,4 |
| nxkmer | 187 | CER | 6,3 | 4,7 | 5,0 | 5,7 | 7,2 |
| FLEURS-en | 647 | WER | 26,7 | 31,2 | 34,4 | 38,6 | 44,8 |
| LibriSpeech test-clean | 2.620 | WER | 10,0 | 11,8 | 13,7 | 16,8 | 21,4 |
| LibriSpeech test-other | 2.939 | WER | 21,6 | 25,4 | 28,3 | 32,8 | 38,8 |

Benchmark de streaming simulado (sesiones de 10 minutos, CPU con 4 hilos, reloj simulado):

| Modo | FLEURS-km limpio CER | ruido | lejano | LibriSpeech test-other limpio WER | lejano | Retardo asentado (limpio) | Reescrituras | Computo CPU por s de audio |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Streaming nativo (640 ms) | 12,8 | 24,8 | 39,9 | 30,2 | 68,2 | 0,46 s | 0 | 0,043 s |
| Nativo + contexto completo por enunciado | 11,4 | 21,3 | 37,1 | 23,8 | 55,7 | 4,5 s | 0,8 | 0,079 s |
| + beam search y LM de caracteres | 10,3 | 18,4 | 34,4 | 17,3 | 46,9 | 4,4 s | 0,8 | 0,085 s |

Datos adicionales: karna-large (217 M, solo offline, greedy) alcanza 1,33 % CER en DDD, 10,20 % CER en FLEURS-km y 5,44 % WER en LibriSpeech test-clean.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta disenado para ejecucion en CPU sobre ONNX Runtime, sin requerir GPU.
- GPU recomendadas: no aplica segun la documentacion; no se documenta despliegue en GPU.
- Cabe en GPU de consumo: no disponible (el modelo se distribuye para CPU).
- Opciones de despliegue: paquete `netra-karna` (instalacion via `pip install "netra-karna[cpu]"`, version 1.4.0 o superior), ONNX Runtime, servicio HTTP `karna serve` con endpoint `/v1/stream`, imagen Docker (que segun la model card aun no incluye streaming nativo).
- Latencia y throughput: en streaming nativo, retardo de asentado de ~0,46 s y 0,043 s de computo CPU por segundo de audio con 4 hilos; en modo rescoring, 0,079 s por segundo de audio y retardo de 4,5 s.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darayut/sota-base (karna-base) | 71,26 M | km, en | Streaming nativo, bloques 160-1.280 ms | Apache 2.0 | Hugging Face |
| facebook/omniASR-CTC-300M | ~300 M (encoder) | Multilingue (no detallado) | no disponible | no disponible | Hugging Face |
| karna-large | 217 M | km, en | Solo offline | no disponible | Hugging Face (Netra-Lab/karna-large) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Dos corpus de entrenamiento tienen terminos de licencia sin resolver: khm-asr-open no declara licencia y grkpp es solo para investigacion. Fueron usados bajo responsabilidad de los mantenedores; hay que verificar antes de un uso comercial pese a la licencia Apache 2.0 del modelo.
- El rendimiento en ingles es notablemente inferior al de khmer: 26,7 % WER en FLEURS-en y 10,0 % / 21,6 % WER en LibriSpeech test-clean/test-other en contexto completo.
- En condiciones de ruido y campo lejano el error se dispara: en streaming nativo, FLEURS-km pasa de 12,8 % a 24,8 % (ruido) y 39,9 % (lejano); LibriSpeech test-other pasa de 30,2 % a 68,2 % (lejano).
- El modo streaming nativo no reescribe texto, pero el modo rescoring si puede reescribir lineas al cerrarse un enunciado, con mayor latencia (4,5 s).
- El tamano de bloque es un compromiso: reducir a 160 ms incrementa el error relativo un 65 % frente a contexto completo en FLEURS-km dev.
- Algunos conjuntos de test de los corpus khmer anadidos son in-domain (sus splits de entrenamiento estan en la mezcla), por lo que las cifras pueden ser optimistas.
- La imagen Docker no incluye aun el streaming nativo.
- No se documentan sesgos especificos ni tasas de alucinacion; como sistema CTC greedy sin LM, los errores tipicos son sustituciones y omisiones a nivel de caracter.
- Solo cubre khmer e ingles; no hay soporte multilingue general.

## Enlaces

- Hugging Face: https://huggingface.co/Darayut/sota-base
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-300M
- GitHub del proyecto: https://github.com/netra-ai-lab/Karna
- PyPI: https://pypi.org/project/netra-karna/
- Imagen Docker: https://github.com/netra-ai-lab/Karna/pkgs/container/karna
- karna-large: https://huggingface.co/Netra-Lab/karna-large
