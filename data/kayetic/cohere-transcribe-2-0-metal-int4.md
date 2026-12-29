# Kayetic/cohere-transcribe-2.0-metal-int4

## Resumen

Kayetic/cohere-transcribe-2.0-metal-int4 es una cuantizacion a 4 bits del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0 (2B parametros), desarrollada por Kayetic y optimizada especificamente para Apple Silicon. El paquete ocupa 1,13 GB y combina matrices en INT4 con GPTQ, un cabezal CTC de borrador para decodificacion especulativa y un formato de pesos alineado a 256 bytes pensado para los aceleradores neuronales de las GPU M5 y superiores.

El modelo resuelve dictado en ingles en local en Mac, con latencias de 22,1 ms de mediana por clip en un M5 Pro (frente a 48,0 ms en la version anterior INT8) y una tasa de error de palabras (WER) de 2,61 % en LibriSpeech y AMI, practicamente identica a la del motor anterior. Su relevancia radica en que demuestra que un modelo de transcripcion de 2B puede ejecutarse con calidad casi intacta en un portatil con 1,23 GB de memoria en un M2 Pro.

Es importante senalar que no es un checkpoint de Transformers ni de MLX: solo funciona con el motor Metal propio de Super (worker y kernels incluidos en su repositorio), lo que limita su portabilidad a otros entornos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con atencion cruzada (base: CohereLabs/cohere-transcribe-2.0) |
| Parametros totales | 2B (modelo base); no disponible el desglose exacto del checkpoint cuantizado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con una escala por fila, redondeo GPTQ (encoder, decoder y atencion cruzada); embeddings, normas y frontend en FP16/FP32 |
| Idiomas soportados | Ingles (en); salida limitada a tokens de alfabeto latino |
| Licencia | Apache 2.0 |
| Formato de pesos | `weights.bin` (tensores alineados a 256 bytes), `index.json`, `vocab.json`; no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base es un encoder-decoder con atencion cruzada propenso a transcripcion de audio. Sobre el, Kayetic aplico POST-training quantization: las matrices del encoder, decoder y atencion cruzada pasan a INT4 con una escala por fila mediante GPTQ, mientras que embeddings, capas de normalizacion y frontend de audio permanecen en FP16 o FP32.

La innovacion principal es un cabezal CTC de borrador ("draft head") de tres capas convolucionales y 6,6 MB que predice la transcripcion completa a partir de la salida del encoder; el decoder verifica esa hipotesis en una sola pasada y tiene la ultima palabra sobre cada token, de modo que una prediccion mala cuesta tiempo pero no precision. Los cabezales de timestamps se eliminaron. El cabezal borrador se entreno con salidas del propio modelo sobre AMI Meeting Corpus (CC BY 4.0) y grabaciones privadas de dictado en ingles, y el mismo tipo de audio guio el redondeo de 4 bits; no se incluyen audios ni transcripciones. No se especifican tokens de entrenamiento del modelo original ni detalles de RLHF/DPO.

## Capacidades

- Reconocimiento automatico del habla en ingles (pipeline `automatic-speech-recognition`).
- Dictado en dispositivo (on-device) integrado en la aplicacion Super.
- Decodificacion especulativa con cabezal CTC de borrador, que reduce la latencia de transcripcion.
- Funcionamiento en GPU Apple Silicon (acelerador neuronal de M5) y en M2 en cualquier variante.
- No soporta tool calling, agentes, vision, audio generativo ni otros idiomas.
- No genera timestamps (los cabezales se eliminaron en esta version).

## Casos de uso

- Dictado en local en macOS: integracion en aplicaciones de escritorio que transcriben voz a texto en tiempo real sin enviar audio a la nube, gracias a 1,23 GB de memoria en M2 Pro y 22,1 ms de mediana por clip en M5 Pro.
- Notas de reuniones en ingles: transcripcion de grabaciones de reuniones (entrenado, entre otros, con AMI Meeting Corpus) en portatil, con WER de 2,69-2,61 % en AMI y LibriSpeech.
- Accesibilidad: subtitulado y voice-to-text para personas con movilidad reducida en equipos Apple silicon sin conexion.
- Procesamiento de audio en privacidad: transcripcion de dictados medicos o legales en ingles donde el audio no puede salir del dispositivo.
- Prototipado de pipelines ASR: base para experimentos de evaluacion en local con GPU Apple antes de escalar a infraestructura mayor.
- Transcripcion de archivos de voz en lotes: procesado de clips cortos con latencia por debajo de 200 ms en M2 Pro, adecuado para colas de trabajo interactivas.

## Benchmarks y rendimiento

Resultados publicados por el autor (M5 Pro, 16 nucleos GPU, frente al motor anterior de Super con encoder INT8 y decoder paso a paso):

| Metrica | Antes | Esta version |
|---|---:|---:|
| Tiempo mediano por clip tras grabacion, 54 clips | 48,0 ms | 22,1 ms |
| WER, LibriSpeech y AMI, 360 clips | 2,69 % | 2,61 % |
| WER, dictados privados, 181 clips | 1,22 % | 1,23 % |

En M2 Pro: 1,23 GB de memoria frente a 2,13 GB, mediana de 151 ms frente a 177 ms tras grabacion (21 clips publicos), mismo numero de errores que en M5. El autor indica que las diferencias de precision estan dentro del ruido. No se publican MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- Memoria: 1,23 GB en M2 Pro (la version anterior usaba 2,13 GB); tamano del repo 1,1 GB.
- Hardware: Mac con macOS 27 y un M2 (cualquier variante) o un M5 o posterior; optimizado para los aceleradores neuronales de M5.
- No cabe en GPU CUDA (A100, H100, RTX 4090) ni en consumer GPU convencionales porque el motor es exclusivo de Metal/Apple Silicon.
- Motor de ejecucion: solo el engine Metal de Super (worker `CohereMetalWorker` y kernels `CohereMetalAssets`); no es compatible con vLLM, llama.cpp, Ollama, TGI, Transformers ni MLX.
- Latencia: mediana de 22,1 ms por clip en M5 Pro (16 nucleos GPU) y 151 ms en M2 Pro tras grabacion.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kayetic/cohere-transcribe-2.0-metal-int4 | 2B (INT4) | no disponible | WER 2,61 % LibriSpeech/AMI; 22,1 ms en M5 Pro | Apache 2.0 | HF, solo Metal/Apple Silicon |
| CohereLabs/cohere-transcribe-2.0 (base) | 2B | no disponible | no disponible en esta ficha | Apache 2.0 | HF, ecosistema general |
| Motor anterior de Super (INT8 encoder, decoder paso a paso) | 2B (INT8) | no disponible | WER 2,69 %; 48,0 ms en M5 Pro; 2,13 GB en M2 Pro | Apache 2.0 | integrado en Super |
| Otros ASR (Whisper, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo funciona con el motor Metal propio de Super; no hay interoperabilidad con Transformers, MLX, GGUF ni herramientas ASR convencionales.
- Requiere macOS 27 y un M2 (cualquier variante) o un M5 o posterior; sin soporte para GPU CUDA.
- Ingles unicamente: otros idiomas no se probaron y la salida se limita a tokens de alfabeto latino.
- No incluye cabezales de timestamps, por lo que no produce marcas temporales por palabra o segmento.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el WER reportado (2,61-2,69 % publico, 1,22-1,23 % privado) es la unica medida de error.
- Las diferencias de precision entre versiones estan dentro del ruido segun el autor.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, igual que el modelo original; el uso comercial esta permitido bajo los terminos de Apache 2.0, pero el despliegue queda acoplado al engine de Super.
- Repositorio recien creado (24 de diciembre de 2026, 0 descargas, 0 likes): ecosistema de soporte minimo.

## Enlaces

- Hugging Face: https://huggingface.co/Kayetic/cohere-transcribe-2.0-metal-int4
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio Super: https://github.com/nocdn/super
- Worker Metal: https://github.com/nocdn/super/tree/main/CohereMetalWorker
- Kernels Metal: https://github.com/nocdn/super/tree/main/CohereMetalAssets
- Documentacion de rendimiento: https://github.com/nocdn/super/blob/main/Docs/cohere-performance.md
