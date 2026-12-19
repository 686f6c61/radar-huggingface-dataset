# drakulavich/kokoro-82m-coreml

## Resumen

`drakulavich/kokoro-82m-coreml` es un espejo (mirror) del repositorio `FluidInference/kokoro-82m-coreml`, mantenido por el autor drakulavich para el proyecto `kesha-voice-kit` con el fin de que sus descargas fijadas (pinned) sobrevivan a cambios en el repositorio original. No contiene pesos nuevos ni entrenamiento propio: aloja, byte a byte, los ficheros que descarga `kesha` en la revision `89102029b6d998c48a76a613805905a9704f1055` del repositorio upstream.

El modelo subyacente es Kokoro-82M, un modelo de sintesis de voz (text-to-speech) de 82 millones de parametros desarrollado por hexgrad, del que este repositorio ofrece conversiones a Apple Core ML para ingles, japones y mandarin. La relevancia de estas conversiones radica en que permiten ejecutar TTS de calidad en hardware Apple (ANE y GPU) con latencias del orden de decenas de milisegundos, algo que los modelos TTS de mayor tamano no consiguen en dispositivo.

El repositorio tiene un tamano aproximado de 0,4 GB y se distribuye bajo licencia Apache 2.0, heredada del proyecto original. La inferencia se realiza mediante el SDK FluidAudio (v0.17.6 o superior), no mediante pipelines estandar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz (TTS) convertida a Apple Core ML; incluye componentes Albert, PostAlbert, Alignment, Prosody, decoder y generador/vocoder |
| Parametros totales | 82M (segun el nombre del modelo original Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el repositorio menciona precision fp32 para `KokoroProsody_v2` y fp16 en versiones previas |
| Idiomas soportados | Ingles, japones y mandarin (variantes `Kokoro-82M` y `Kokoro-82M-v1.1-zh`); se mencionan caches de lexico para espanol y frances |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc`), con variantes ANE v3 y legacy |

## Arquitectura y entrenamiento

Kokoro-82M es un modelo TTS de 82 millones de parametros. La conversion a Core ML divide el grafo en etapas diferenciadas: Albert y PostAlbert (codificacion textual), Alignment, Prosody (prediccion prosodica), decoder enmascarado y un generador rapido con vocoder de respaldo (Fallback Vocoder), ademas de etapas de ruido y cola (Noise/Tail). En la version ANE v3 se anaden buckets fijos para Albert y decoder, procesado DSP nativo en el origen y un generador adaptado para GPU a partir de la conversion de Matt Mireles.

El enrutamiento de computo de la version hibrida asigna `.cpuAndNeuralEngine` a Albert, PostAlbert, Alignment, Prosody y decoder enmascarado, `.cpuAndGPU` al generador rapido, y CPU/Accelerate al procesado de fuente y STFT. Core ML decide la colocacion real dentro de cada politica. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o si se aplicaron tecnicas de RLHF/DPO en la informacion proporcionada; esos datos corresponderian al modelo original de hexgrad.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles, japones y mandarin.
- Soporte de voces nativas y voces de variante por idioma.
- Ejecucion en dispositivo en Apple Silicon mediante Core ML, con aceleracion en Neural Engine y GPU.
- Procesado DSP nativo de la fuente de audio y STFT en CPU/Accelerate.
- Version ANE v3 con buckets fijos para Albert y decoder, orientada a reducir latencia.
- Caches de lexico para britanico (`gb_lexicon_cache.json`) y para espanol y frances (`es_lexicon_cache.json`, `fr_lexicon_cache.json`).
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Lectura de textos en aplicaciones iOS y macOS: el modelo se integra via `KokoroAneManager` del SDK FluidAudio y permite convertir texto a voz en dispositivo con latencias de decenas de milisegundos, sin enviar datos a la nube.
- Asistentes de voz locales en Apple Silicon: al ejecutarse sobre ANE y GPU con un consumo de memoria reducido (repo de 0,4 GB), es adecuado para asistentes que deben responder en tiempo real sin depender de servicios externos.
- Audiolibros y contenido narrado en ingles, japones o mandarin: la calidad de las etapas Prosody y vocoder permite generar narracion de forma reproducible y por lotes.
- Accesibilidad: conversion de texto a voz para lectores de pantalla y aplicaciones de accesibilidad en macOS 15 / iOS 18, con soporte de voces nativas y de variante.
- Sistemas de avisos y notificaciones habladas: la latencia medida (49,45 ms en ingles en M5 Pro) hace viable la sintesis bajo demanda en interfaces conversacionales.
- Prototipado de pipelines TTS en local: el repositorio fijado permite a `kesha-voice-kit` descargar ficheros estables y reproducibles sin depender de cambios upstream.
- Evaluacion comparativa de enrutamiento de computo: las mediciones publicadas (hibrido frente a CPU+ANE) sirven para decidir politicas de ejecucion en distintos dispositivos Apple.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de latencia del SDK FluidAudio en Apple M5 Pro (24 GiB, macOS 27.0), mediana de cinco llamadas tras dos calentamientos, sobre una entrada de demostracion por idioma (3,350 / 3,050 / 3,675 segundos de salida). El cronometro cubre desde tokens/estilo preparados hasta PCM completo, excluyendo procesado de texto, carga y E/S de WAV.

| Politica | Ingles | Japones | Mandarin |
|---|---:|---:|---:|
| Hibrido actual | 49,45 ms | 35,85 ms | 53,97 ms |
| CPU+ANE en todo | 511,40 ms | 474,45 ms | 584,19 ms |
| `.all` en todo | SIGABRT | SIGABRT | SIGABRT |
| CPU+GPU en todo | SIGABRT | SIGABRT | SIGABRT |

En modo demo en vivo, midiendo texto crudo hasta audio completo, se observaron 57,8–79,8 ms en ejecuciones en serie seleccionadas, con speedups individuales de 1,88x / 5,29x / 2,25x frente a legacy. El autor advierte que son comprobaciones exploratorias locales, no resultados de corpus ni entre dispositivos. No se han publicado resultados de benchmarks de calidad (MOS, WER) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0,4 GB; el modelo de 82M parametros cabe holgadamente en memoria unificada de cualquier Apple Silicon.
- GPU recomendadas: Apple Silicon con Neural Engine y GPU (las mediciones publicadas son en M5 Pro con 24 GiB); no se dispone de datos para GPUs NVIDIA o AMD.
- Cabe en hardware de consumo Apple: si, en equipos con macOS 15 / iOS 18 o superior; la inferencia fisica en iOS no estaba validada segun la documentacion.
- Opciones de despliegue: SDK FluidAudio v0.17.6 (`KokoroAneManager` con `version: .v3` o `.legacy`), con rutas Core ML; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS Core ML.
- Latencia y throughput: 49,45 ms (ingles), 35,85 ms (japones) y 53,97 ms (mandarin) en M5 Pro con enrutamiento hibrido; 511,40 / 474,45 / 584,19 ms con CPU+ANE en todo.
- Limitacion de ejecucion: `.all` y CPU+GPU abortan con SIGABRT durante Prosody en el segundo calentamiento (`GPURNNOps: JIT not supported`).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| kokoro-82m-coreml (este repo) | 82M | Ingles, japones, mandarin | Core ML | Apache 2.0 | Hugging Face (espejo de FluidInference) |
| hexgrad/Kokoro-82M | 82M | Ingles, japones | Pesos originales (no Core ML) | Apache 2.0 | Hugging Face |
| hexgrad/Kokoro-82M-v1.1-zh | 82M | Mandarin | Pesos originales (no Core ML) | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que en la informacion proporcionada no se detallan alternativas TTS de otros autores. La diferencia principal de este repositorio frente a los originales de hexgrad es el formato Core ML y las optimizaciones de ejecucion en Apple Silicon; el rendimiento de calidad (MOS, inteligibilidad) no esta cuantificado en los datos disponibles.

## Limitaciones y advertencias

- Es un espejo de terceros: no es el repositorio canonico y su contenido depende de la revision fijada `89102029b6d998c48a76a613805905a9704f1055` del upstream; los cambios y correcciones se publican en FluidInference.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Limitaciones de plataforma: requiere macOS 15 / iOS 18; la inferencia fisica en iOS no estaba validada; `.all` y CPU+GPU abortan en Prosody con `GPURNNOps: JIT not supported`.
- Las mediciones de latencia son exploratorias, sobre una unica entrada de demostracion por idioma y un solo dispositivo (M5 Pro); no constituyen un benchmark representativo.
- El modo demo concurrente incluye contencion de recursos compartidos, por lo que los speedups individuales no deben promediarse.
- La precision fp16 en CPU/ANE corrompia F0/N al inicio de la locucion para T_a >= ~400 (primeras palabras en voz baja); se corrigio con `KokoroProsody_v2` en fp32.
- Los planes de computo y las muestras de potencia de asitop no establecen la ejecucion real por proceso; las estimaciones del plan pueden diferir.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo original de hexgrad y de las voces utilizadas.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica a TTS en el sentido habitual) ni cobertura completa de idiomas mas alla de los indicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/drakulavich/kokoro-82m-coreml
- Upstream Core ML: https://huggingface.co/FluidInference/kokoro-82m-coreml/tree/89102029b6d998c48a76a613805905a9704f1055
- Modelo original Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Variante zh: https://huggingface.co/hexgrad/Kokoro-82M-v1.1-zh
- SDK FluidAudio: https://github.com/FluidInference/FluidAudio
- Documentacion TTS KokoroAne: https://github.com/FluidInference/FluidAudio/blob/d7931323eebea4e39874b0d2e75d1b0e90e13084/Documentation/TTS/KokoroAne.md
- Benchmarks: https://github.com/FluidInference/FluidAudio/blob/d7931323eebea4e39874b0d2e75d1b0e90e13084/Documentation/TTS/Benchmarks.md#kokoro-ane-v3-selected-m5-pro-measurements
- Perfilado ANE: https://github.com/FluidInference/FluidAudio/blob/d7931323eebea4e39874b0d2e75d1b0e90e13084/Documentation/ANE_Profiler.md#kokoro-ane-v3
- Proyecto kesha-voice-kit: https://github.com/drakulavich/kesha-voice-kit
- Issue de kesha-voice-kit: https://github.com/drakulavich/kesha-voice-kit/issues/1740
