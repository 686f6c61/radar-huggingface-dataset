# AmaLS367/Qwen3-TTS-12Hz-0.6B-Base-AmaFloat

## Resumen

Qwen3-TTS-12Hz-0.6B-Base-AmaFloat es una redistribucion del modelo de sintesis de voz Qwen3-TTS-12Hz-0.6B-Base del equipo Qwen, publicado por el usuario AmaLS367 con los pesos reempaquetados en el formato propietario AmaFloat. No es un finetune ni una cuantizacion: el autor afirma que la descompresion devuelve los ficheros originales byte a byte, por lo que la calidad de sintesis es identica a la del modelo base.

El modelo base es un sistema text-to-speech de 0.6B parametros con una tasa de 12 Hz, disenado para clonar una voz a partir de una grabacion corta de 3 a 15 segundos y sintetizar discurso en diez idiomas (chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano). No incluye voces predefinidas: la voz se aporta siempre como audio de referencia.

Su relevancia practica reside en el ahorro de almacenamiento y VRAM que introduce el formato AmaFloat: segun las cifras del autor, los pesos pesan un 69,6% del original (1,75 GB frente a 2,51 GB) y la ocupacion en VRAM baja un 30% (735 MiB frente a 1056 MiB en BF16), sin perdida de calidad de audio. La contrapartida es que los ficheros `.amaf` no se cargan directamente en `transformers` ni en `qwen-tts`: requieren el motor `amafloat-tts`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS del equipo Qwen, tasa 12 Hz) |
| Parametros totales | 0,6B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no es cuantizacion; compresion sin perdida en formato AmaFloat (`.amaf`) sobre BF16/F32 |
| Idiomas soportados | zh, en, ja, ko, de, fr, ru, pt, es, it |
| Licencia | Apache-2.0 |
| Formato de pesos | AmaFloat (`.amaf`, formato propietario); original en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. La model card indica que se trata de un sistema text-to-speech con una tasa de 12 Hz, con un componente separado de tokenizador de habla (`speech_tokenizer/model`, almacenado en F32) y los pesos principales en BF16. El modelo funciona por clonacion de voz: recibe un audio de referencia (WAV de 3 a 15 segundos) junto con su transcripcion exacta y un texto objetivo, y genera el audio en la voz de la referencia.

El repositorio no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO. El unico proceso aplicado por el autor del repositorio es la recompresion sin perdida de los pesos originales con la herramienta AmaFloat, implementada en Rust. Segun el autor, `--hz` y BF16 producen el mismo audio byte a byte en tres grabaciones comparadas.

## Capacidades

- Sintesis de voz (text-to-speech) en diez idiomas: chino, ingles, japones, coreano, aleman, frances, ruso, portugues, espanol e italiano.
- Clonacion de voz a partir de una grabacion corta (3 a 15 segundos) con su transcripcion.
- Modo sin transcripcion (`--ref-text` omitido): captura solo el caracter de la voz, con menor parecido.
- Generacion en streaming con primer audio en aproximadamente 450 ms (modo `--hz`) o 422 ms (BF16) en una Tesla T4.
- Servidor compatible con la API de audio de OpenAI (`/v1/audio/speech`).
- No incluye voces predefinidas: toda sintesis requiere una referencia de voz.

## Casos de uso

- Audiolibros y narracion de contenido largo: el modelo puede sintetizar texto en la voz clonada de un narrador concreto, manteniendo consistencia entre capitulos a partir de una unica grabacion de referencia.
- Doblaje y localizacion multilingue: con soporte para diez idiomas, permite generar el mismo guion en espanol, ingles, frances, aleman, etc. manteniendo el timbre de la voz original.
- Asistentes de voz y atencion al cliente: el servidor expone una API compatible con OpenAI, lo que facilita integrar la sintesis en pipelines existentes de agentes conversacionales.
- Accesibilidad y lectura de pantalla: conversion de texto a voz para personas con discapacidad visual, con la ventaja de poder clonar la voz del propio usuario.
- Prototipado de personajes y videojuegos: generacion rapida de lineas de dialogo con voces distintas a partir de grabaciones breves, sin necesidad de un actor de doblaje por cada personaje.
- Generacion de contenido en entornos con VRAM limitada: gracias a la compresion AmaFloat, el modelo ocupa 735 MiB en VRAM en modo `--hz`, lo que permite desplegarlo en GPUs de gama media o compartir GPU con otros servicios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de sintesis (MOS, WER, etc.) en la informacion disponible. El autor si publica metricas de rendimiento y almacenamiento en Tesla T4, una peticion a la vez:

| Metrica | BF16 | `--hz` | Diferencia |
|---|---:|---:|---:|
| Pesos en VRAM (MiB) | 1056 | 735 | -30% |
| Velocidad (x tiempo real) | 2,58 | 2,39 | no aplica |
| Primer audio en streaming (ms) | 422 | 450 | no aplica |

| Fichero | Original (GB) | `.amaf` (GB) | Ratio |
|---|---:|---:|---:|
| `model` (BF16) | 1,829 | 1,231 | 67,3% |
| `speech_tokenizer/model` (F32) | 0,682 | 0,516 | 75,6% |
| Total | 2,51 | 1,75 | 69,6% |

## Requisitos de hardware

- VRAM estimada: 735 MiB con `--hz` y 1056 MiB en BF16 en Tesla T4 (pesos en VRAM, segun el autor).
- GPU recomendadas: el autor ha probado en Tesla T4; requiere CUDA exclusivamente.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo, pero el consumo de VRAM (menos de 1 GB) es compatible con GPUs NVIDIA de gama media.
- Despliegue: motor `amafloat-tts` y servidor `amafloat-serve` compilados desde fuente en Rust con `--features cuda`; no es compatible con vLLM, llama.cpp, Ollama ni TGI en formato `.amaf`.
- Latencia y throughput: 2,39x tiempo real en modo `--hz` y 2,58x en BF16; primer audio en streaming a 450 ms y 422 ms respectivamente, medidos en Tesla T4 con una peticion simultanea.
- Para usar el modelo en `transformers` o `qwen-tts` es necesario descomprimir previamente (`amafloat decompress model.amaf model.safetensors`).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-Base | 0,6B | 10 | Apache-2.0 | safetensors | Modelo original, mismo rendimiento de audio |
| Qwen3-TTS-12Hz-0.6B-Base-AmaFloat | 0,6B | 10 | Apache-2.0 | AmaFloat (`.amaf`) | Mismo modelo comprimido sin perdida; -30% VRAM, -30% disco |
| Otras alternativas TTS open source | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo funciona con CUDA; no hay soporte para CPU ni otros aceleradores documentado.
- Los ficheros `.amaf` no se cargan directamente en `transformers` ni en `qwen-tts`; hay que descomprimirlos primero.
- La version 0.3.0 del motor AmaFloat no incluye sintesis de voz: es necesario compilar desde fuente.
- Si la transcripcion de la grabacion de referencia no coincide exactamente con el audio, el modelo puede generar habla sin fin, igual que el modelo original.
- Sin `--ref-text`, la clonacion captura solo el caracter de la voz y el parecido es menor.
- No incluye voces predefinidas; toda sintesis exige una grabacion de referencia.
- Riesgo etico y legal en clonacion de voz: el autor advierte explicitamente de clonar solo voces para las que se tenga permiso.
- No se documentan sesgos, tasas de alucinacion ni calidad subjetiva de la sintesis en la informacion disponible.
- Licencia Apache-2.0 con las mismas condiciones que el modelo original; solo cambia el formato de almacenamiento de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AmaLS367/Qwen3-TTS-12Hz-0.6B-Base-AmaFloat
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Proyecto AmaFloat (GitHub): https://github.com/AmaLS367/AmaFloat
- Documentacion de sintesis de voz: https://github.com/AmaLS367/AmaFloat/blob/master/docs/speech.md
