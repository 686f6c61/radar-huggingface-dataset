# devpatel19/atlas-tts

## Resumen

atlas-tts es un modelo de síntesis de voz (text-to-speech) en ingles desarrollado por el usuario devpatel19, afinado a partir de oddadmix/tiny-voca-english. Con 945.296 parametros y un paquete de descarga de 8 MB que incluye todo lo necesario, su propuesta es ejecutar TTS de forma integra en CPU, sin GPU, con un consumo de un solo nucleo por instancia y capacidad de streaming.

El modelo destaca por su rendimiento en dispositivos: en un nucleo de Apple M5 Pro genera 2.923 segundos de audio por segundo de computo (2.923x tiempo real) con 0,34 ms hasta la primera muestra, y en un nucleo AMD EPYC 7B12 alcanza 752x con 1,70 ms de latencia inicial. Su naturalidad medida con UTMOS es de 4,54 sobre 5, superior a las alternativas comparadas en la propia model card.

Es relevante porque demuestra que un modelo sub-millonario de parametros puede ofrecer voz inteligible y streaming en hardware de consumo, lo que lo hace adecuado para aplicaciones on-device, asistentes locales y entornos sin acelerador grafico. No obstante, es un modelo muy joven (publicado el 30 de diciembre de 2026, con 0 descargas y 0 likes) y con limitaciones explicitas: solo ingles, una unica voz y una naturalidad inferior a Kokoro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal pequena que predice 135 ajustes acusticos por tramo temporal; sintesis final mediante matematicas simples) |
| Parametros totales | 945.296 (aprox. 0,95 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de sintesis por tramos, no de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (distribucion como wheel de Python: atlas_tts-0.1.0-py3-none-any.whl) |

Datos adicionales de la model card: frecuencia de muestreo de 24 kHz, mono, una sola voz; tamano de descarga 8 MB; modelo base oddadmix/tiny-voca-english (4,54 M de parametros); plataformas soportadas: Apple silicon (macOS 15 o superior) y x86-64 Linux con AVX2 y glibc 2.34 o superior (Ubuntu 22.04, Debian 12).

## Arquitectura y entrenamiento

El pipeline de sintesis se divide en tres etapas segun la model card: primero, un modulo de lectura que convierte numeros, fechas, importes y nombres en las palabras que pronunciaria una persona; segundo, la red neuronal, que para cada pequeno tramo de tiempo predice 135 ajustes (tono, timbre y otros parametros acusticos); y tercero, una capa de matematicas simples que transforma esos ajustes en audio, de modo que la red nunca genera la forma de onda directamente. El motor esta escrito en el lenguaje Blood, con algo de C para productos de matrices, y su codigo fuente esta en el directorio `engine/` del repositorio.

El entrenamiento consistio en imitar los ajustes que el modelo base tiny-voca-english (4,54 M de parametros) elige para una de sus voces. Los datos de texto fueron 411.468 frases procedentes de 34 libros de Project Gutenberg y de Wikipedia, y el entrenamiento se realizo en un unico MacBook con M5 Pro sin grabaciones humanas. No se indica en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion.

## Capacidades

- Sintesis de voz en ingles, mono, a 24 kHz, con una unica voz.
- Normalizacion de texto orientada a habla: conversion de numeros, fechas, importes monetarios, porcentajes y nombres a su forma hablada (la model card incluye ejemplos con "March 14th at 3:45 p.m." y "$1,280.50, including 19% VAT").
- Streaming de audio durante la generacion: la API `stream()` devuelve muestras de 16 bits a 24 kHz en bytes mientras el resto del audio aun se esta produciendo.
- Inferencia en CPU sin GPU: un nucleo por instancia, con paralelismo por procesos (varias instancias `Atlas()` usan varios nucleos).
- Ejecucion autocontenida: no requiere paquetes adicionales ni descargas en tiempo de ejecucion.
- Interfaz por linea de comandos (`python -m atlas_tts`) y API de Python (`from atlas_tts import Atlas`), con guardado a WAV.
- No dispone de tool calling, agentes, vision, audio de entrada ni capacidades multilingues; el modelo es exclusivamente TTS de texto a audio en ingles.

## Casos de uso

- Asistentes de voz locales en portatil: con 0,34 ms hasta la primera muestra y 2.923x tiempo real en un nucleo M5 Pro, el modelo puede empezar a hablar de forma casi imperceptible tras recibir la respuesta de un LLM local, sin depender de GPU ni de nube.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: la generacion en 8 MB y sin dependencias permite integrar TTS como binario o wheel dentro de apps macOS y Linux Ubuntu 22.04/Debian 12 para leer resumenes, recordatorios o mensajes, incluso en equipos sin tarjeta grafica.
- Sintesis en streaming dentro de un pipeline de agentes conversacionales: la API `stream()` entrega bytes de audio mientras se genera el resto, lo que reduce la latencia percibida en respuestas largas de un asistente y permite encadenar generacion de texto y sintesis por frases.
- Normalizacion hablada de datos numericos en sistemas financieros o de agenda: la etiqueta "blood", el modulo de lectura de la model card y los ejemplos con fechas, horas, importes y porcentajes lo hacen util para locutar confirmaciones de citas, totales y condiciones de pago (por ejemplo, "Your appointment is on March 14th at 3:45 p.m.").
- Puntos de venta o quioscos embebidos en x86-64 Linux: un servidor modesto con AVX2 y glibc 2.34 puede ejecutar varias instancias en paralelo (una por nucleo) para atender varios canales de mensajes hablados a 752x tiempo real por nucleo EPYC.
- Generacion masiva de audiolibros o avisos de prueba en CI: al no necesitar GPU ni descargas en ejecucion, se puede incluir en contenedores de integracion continua para generar ficheros WAV deterministas de pruebas sin aprovisionar hardware acelerado.
- Prototipado de speakers y avisos de navegacion en dispositivos empotrados: el bajo tamano (0,95 M de parametros, 8 MB con todo incluido) encaja en el almacenamiento y la memoria de equipos con un solo nucleo disponible.

## Benchmarks y rendimiento

La model card incluye una comparativa propia, medida en un nucleo de M5 Pro (Mac) y en un nucleo AMD EPYC 7B12 (servidor), usando los textos y el codigo de temporizacion del "Small CPU TTS Benchmark" de Eren Golge, con mediana de tres rondas en Mac y cinco en servidor. Segun el autor, son sus cifras y no las de Eren.

| Modelo | Velocidad Mac (x tiempo real) | Primer sonido Mac | Velocidad servidor (x tiempo real) | Primer sonido servidor | Naturalidad (UTMOS) |
|---|---|---|---|---|---|
| atlas-tts | 2.923x | 0,34 ms | 752x | 1,70 ms | 4,54 |
| mesm-tts v5.9 turbo | 1.914x | 0,88 ms | 435x | 4,02 ms | 4,34 |
| mesm-tts v5.9 HQ | 1.472x | 1,10 ms | 323x | 5,09 ms | 4,41 |
| Pingo (pingo-en-edge) | 1.174x | 0,24 ms | 587x | 0,44 ms | 4,25 |
| stealth-tts | 654x | 0,51 ms | 354x | 0,82 ms | 4,18 |

Otras metricas reportadas en la model card: UTMOS 4,54 sobre 5; 4,1% de palabras mal interpretadas por un reconocedor de voz sobre cinco textos cortos (el autor atribuye la mayoria de errores a la forma de escribir numeros); y DNSMOS de 3,93, frente a 4,06-4,09 de mesm-tts y 4,23 de Kokoro. El autor advierte que la puntuacion de 4,54 proviene de cinco textos cortos, por lo que diferencias de centesimas entre modelos tienen poco significado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: el modelo esta disenado para ejecutarse en CPU.
- Plataformas soportadas: Apple silicon (macOS 15 o superior) y x86-64 Linux con AVX2 y glibc 2.34 o superior (Ubuntu 22.04, Debian 12). Python 3.9 o posterior.
- Memoria y almacenamiento: descarga de 8 MB "con todo lo que necesita"; no se detalla la RAM necesaria, aunque al ser un modelo de 945.296 parametros y distribuirse como wheel de 0,0 GB en el repositorio, el consumo esperado es minimo (dato exacto no disponible).
- Rendimiento estimado: 2.923x tiempo real en un nucleo M5 Pro con 0,34 ms hasta la primera muestra; 752x en un nucleo AMD EPYC 7B12 con 1,70 ms; cerca de 10 veces mas trabajo con los 18 nucleos del M5 Pro usando varias instancias. El autor recuerda que la velocidad varia mucho entre procesadores y que solo deben compararse cifras de la misma maquina (Pingo reporta mas de 800x en un Ryzen de escritorio).
- Despliegue: instalacion con `pip install` del wheel desde Hugging Face, uso por CLI (`python -m atlas_tts "texto" salida.wav`) y API Python (`Atlas().save(...)`, `Atlas().stream(...)`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de TTS; el motor propio en Blood se compila con `engine/build.sh`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad Mac (1 nucleo) | Primer sonido Mac | UTMOS | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| atlas-tts | 945.296 | No aplica (TTS) | 2.923x | 0,34 ms | 4,54 | Apache 2.0 | Hugging Face (devpatel19/atlas-tts), wheel + motor Blood |
| mesm-tts v5.9 turbo | No disponible | No aplica (TTS) | 1.914x | 0,88 ms | 4,34 | No disponible | Hugging Face (mesmertech/mesm-tts) |
| mesm-tts v5.9 HQ | No disponible | No aplica (TTS) | 1.472x | 1,10 ms | 4,41 | No disponible | Hugging Face (mesmertech/mesm-tts) |
| Pingo (pingo-en-edge) | No disponible | No aplica (TTS) | 1.174x | 0,24 ms | 4,25 | No disponible | Hugging Face (semfence/pingo-en-edge) |
| stealth-tts | No disponible | No aplica (TTS) | 654x | 0,51 ms | 4,18 | No disponible | Hugging Face (shadow-line/stealth-tts) |
| Kokoro | No disponible | No aplica (TTS) | No medido en la comparativa | No disponible | No disponible (DNSMOS 4,23) | No disponible | No disponible |

En la comparativa del autor, atlas-tts lidera en velocidad en Mac y en UTMOS, mientras que Pingo lidera en latencia al primer sonido en ambas plataformas y en velocidad en servidor por delante de stealth-tts. En DNSMOS, Kokoro supera a atlas-tts (4,23 frente a 3,93). Para el resto de atributos de los modelos comparados (parametros, licencia) no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles y una unica voz; no hay soporte multilingue ni cambio de voz.
- Naturalidad inferior a Kokoro segun el propio autor: DNSMOS de 3,93 frente a 4,23.
- El UTMOS de 4,54 procede de solo cinco textos cortos; las diferencias de centesimas entre modelos no son concluyentes.
- Tasa de palabras mal interpretadas del 4,1% con un reconocedor, concentrada en la forma de escribir numeros; conviene revisar la normalizacion de cifras, fechas e importes antes de usar el audio en produccion.
- Compatibilidad limitada: macOS 15+ en Apple silicon y Linux x86-64 con AVX2 y glibc 2.34+; no se menciona soporte Windows, ARM Linux ni otros procesadores.
- Un unico nucleo por instancia `Atlas()`; el paralelismo se consigue creando varias instancias.
- El repositorio no contiene pesos en formato estandar (safetensors, GGUF) sino un wheel de Python y el motor propio en Blood; no se documentan opciones de cuantizacion.
- Modelo muy reciente y sin adopcion: 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte verificable.
- La licencia Apache 2.0 permite uso comercial, pero los modelos comparados de la tabla tienen condiciones no documentadas en la informacion disponible y deben verificarse antes de integrarlos.
- Las mediciones de velocidad son del autor y en hardware concreto; no deben extrapolarse a otras CPUs.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devpatel19/atlas-tts
- Modelo base: https://huggingface.co/oddadmix/tiny-voca-english
- Muestras de audio: https://huggingface.co/devpatel19/atlas-tts/resolve/main/samples/short.wav, https://huggingface.co/devpatel19/atlas-tts/resolve/main/samples/medium.wav, https://huggingface.co/devpatel19/atlas-tts/resolve/main/samples/numbers.wav, https://huggingface.co/devpatel19/atlas-tts/resolve/main/samples/question.wav, https://huggingface.co/devpatel19/atlas-tts/resolve/main/samples/long.wav
- Paquete de instalacion: https://huggingface.co/devpatel19/atlas-tts/resolve/main/dist/atlas_tts-0.1.0-py3-none-any.whl
- Motor en Blood: https://github.com/anomalyco/blood
- Benchmark de referencia: https://erogol.com/small_tts_bench/
- Comparados en la model card: https://huggingface.co/mesmertech/mesm-tts, https://huggingface.co/semfence/pingo-en-edge, https://huggingface.co/shadow-line/stealth-tts
- Directorios del repositorio: `engine/`, `benchmark/`, `charts/`, `samples/`, `logo/`
