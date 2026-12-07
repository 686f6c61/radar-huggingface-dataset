# FluidInference/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de 450 millones de parametros publicado por Cohere bajo licencia Apache 2.0 el 7 de diciembre de 2026. Esta ficha concreta, publicada por FluidInference, no es el modelo original de Cohere sino una conversion del mismo a Core ML para su uso en FluidAudio, el stack de audio de FluidInference orientado a dispositivos Apple. La conversion preserva los pesos originales y solo altera la precision numerica, ofreciendo variantes en FP16 e INT8.

El modelo resuelve transcripcion de voz multilingue en 14 idiomas con deteccion automatica de idioma, soporte de transcripcion literal (verbatim) o limpia (clean) y ventanas de audio de hasta 35 segundos. Su interes practico radica en que permite ejecutar ASR de calidad en hardware Apple (CPU, Neural Engine y GPU) sin depender de servicios en la nube, con un consumo de memoria del orden de 40-50 MB en ejecucion y velocidades de 64x a 85x tiempo real en un M5 Pro.

La arquitectura subyacente es un encoder FastConformer seguido de un decodificador autorregresivo de 4 capas con atencion GQA y cache KV estatica de 256 posiciones. La exportacion a Core ML incluye ajustes numericos especificos para mantener la fidelidad en FP16, dado que el flujo residual alcanza magnitudes cercanas a 850-920 que exceden el rango cuadratico de FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decodificador autorregresivo de 4 capas con GQA |
| Parametros totales | 450 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventanas de audio de 35 s; cache KV de 256 posiciones (maximo 251 tokens de salida por ventana) |
| Tipos de cuantizacion | INT8 por canal simetrico (q8) y FP16 (f16) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc` y `.mlpackage`); vocabulario en `vocab.json` (SentencePiece, 16.384 entradas) |

## Arquitectura y entrenamiento

El modelo base es Cohere Transcribe 2.0 Nano, un sistema ASR con encoder FastConformer y decodificador transformer autorregresivo de 4 capas con atencion de consultas agrupadas (GQA). La entrada es un log-mel de 128 bins con ventana de 25 ms, salto de 10 ms y preenfasis de 0.97, normalizado por media y varianza sobre los fotogramas validos. El encoder proyecta a un ancho de decodificador de 1024 dimensiones y produce hasta 438 fotogramas validos por ventana de 35 s. El decodificador usa RoPE y una cache KV estatica de 256 posiciones compartida entre prompt y salida.

La conversion a Core ML se realizo con `transformers` 5.27.0 (arquitectura `cohere_asr_v2`), `coremltools` 9.0 y `torch` 2.15. Se introdujeron tres cambios en tiempo de exportacion para mantener exactitud en FP16: las RMSNorm escalan por `max|x|` antes de elevar al cuadrado (el flujo residual alcanza |x| ≈ 850 en el encoder y ≈ 920 en el decodificador, fuera del rango cuadratico de FP16), el decodificador obtiene cos/sin de RoPE desde tablas FP32 indexadas por `position_id`, y la atencion del encoder se reexpresa con formas estaticas. La cuantizacion INT8 usa `linear_quantize_weights` de coremltools con simetria por canal. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Deteccion automatica de idioma mediante el token `<|unklang|>` o seleccion explicita mediante IDs de idioma.
- Dos modos de transcripcion: literal (verbatim) y limpia (clean), seleccionables mediante tokens de control en el prompt.
- Procesamiento de audio en ventanas de 35 segundos, con hasta 251 tokens de salida por ventana.
- Decodificacion greedy determinista.
- Inferencia en dispositivo con soporte de Neural Engine, GPU y CPU mediante Core ML.
- Integracion con FluidAudio a traves de `CoherePipeline` con `model: .transcribe2Nano`.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa ventanas de 35 s con deteccion automatica de idioma, lo que permite transcribir reuniones multilingues sin enviar audio a la nube, con un footprint de 40-50 MB en memoria.
- Subtitulado de video en macOS e iOS: con velocidades de 64x a 85x tiempo real en un M5 Pro, un clip de 147 s se transcribe en 1,72 s, lo que hace viable generar subtitulos en tiempo de exportacion dentro de una app nativa.
- Dictado por voz en aplicaciones Apple: la variante q8 (345 MB de encoder + 160 MB de decoder) cabe en dispositivos con Neural Engine desde iOS 17 / macOS 14, permitiendo dictado offline con baja latencia.
- Transcripcion de notas de voz y podcasts: el modo clean elimina muletillas y produce texto legible, adecuado para indexar contenido de audio en sistemas de busqueda o resumen.
- Atencion al cliente con analisis de llamadas: la transcripcion literal permite conservar fielmente lo dicho para auditoria y analisis posterior, con soporte de 14 idiomas para operaciones internacionales.
- Procesamiento por lotes de archivos de audio en servidores macOS: el CLI de FluidAudio permite transcribir grandes volumenes de audio en hardware Apple sin GPU dedicada, con throughput de 65x a 85x tiempo real.
- Accesibilidad: conversion de voz a texto en tiempo real para personas con dificultades auditivas, ejecutandose integramente en el dispositivo sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible. La model card incluye una prueba de paridad frente a `transformers` 5.27.0 en FP32 con decodificacion greedy sobre 28 clips de test de FLEURS (dos por idioma, idioma indicado):

| Encoder | Unidades de computo | Clips identicos a token |
|---|---|---|
| f16 | CPU + Neural Engine | 26 / 28 |
| q8 | CPU + Neural Engine | 26 / 28 |
| q8 | all (GPU encoder) | 26 / 28 |

Las dos discrepancias consisten en un punto final omitido en un clip en ingles en ambas variantes; f16 ademas escribe `τον` por `το` una vez en un clip griego de 177 tokens, y q8 termina un clip frances dos palabras antes.

Datos de velocidad en M5 Pro con macOS 27:

| Medicion | Valor |
|---|---|
| Encoder q8 en Neural Engine | 41 ms por ventana de 35 s |
| Encoder q8 en GPU | 141 ms por ventana de 35 s |
| Decoder | 3,1 ms por token |
| Clip de 23,7 s (CLI completo con mel) | 0,37 s (64x tiempo real) |
| 147 s de ingles | 1,72 s (85x tiempo real) |
| 107 s de japones | 1,64 s (65x tiempo real) |
| Footprint de proceso tras tres llamadas | ~40-50 MB |

## Requisitos de hardware

- VRAM/memoria: encoder q8 de 345 MB y decoder de 160 MB (unos 505 MB en disco); encoder f16 de 685 MB y decoder de 160 MB (unos 845 MB). El footprint en ejecucion es de aproximadamente 40-50 MB tras varias llamadas.
- Hardware objetivo: dispositivos Apple con Neural Engine, GPU o CPU. Requiere iOS 17 / macOS 14 como minimo.
- GPU dedicadas tipo A100, H100 o RTX 4090: no aplican, ya que el formato es Core ML y esta orientado a hardware Apple.
- Cabe en hardware de consumo Apple: si, en cualquier Mac o dispositivo iOS compatible con iOS 17 / macOS 14.
- Opciones de despliegue: Core ML nativo, FluidAudio (`CoherePipeline`, `model: .transcribe2Nano`), CLI de FluidAudio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 41 ms de encoder q8 por ventana de 35 s en Neural Engine, 3,1 ms por token de decoder, y 64x-85x tiempo real en el CLI completo en un M5 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Core ML) | 450 M | Ventanas de 35 s | 14 | Apache 2.0 | Core ML |
| Cohere Transcribe 2.0 Nano (original) | 450 M | Ventanas de 35 s | 14 | Apache 2.0 | Pesos transformers |
| cohere-transcribe-03-2026-coreml (FluidInference) | no disponible | no disponible | no disponible | no disponible | Core ML |

La model card indica que los nombres de fichero coinciden con el repo `cohere-transcribe-03-2026-coreml` para que un mismo host pueda cargar ambos checkpoints. No se dispone de datos de rendimiento comparativo con otros sistemas ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Las ventanas de audio estan limitadas a 35 segundos; audios mas largos requieren segmentacion y concatenacion externa, con riesgo de errores en las fronteras.
- La salida por ventana esta acotada a 251 tokens, lo que puede truncar transcripciones densas en ventanas de 35 s.
- La decodificacion es greedy y determinista; no se documenta beam search ni estrategias de rescoring.
- Se observaron discrepancias menores frente a la referencia FP32: un punto final omitido en un clip en ingles en ambas variantes, un error de una palabra en un clip griego (f16) y un truncamiento de dos palabras en un clip frances (q8).
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni composicion del dataset de entrenamiento en la informacion proporcionada.
- El modelo esta empaquetado exclusivamente para Core ML; no es utilizable directamente en entornos Linux con CUDA ni en pipelines basados en PyTorch sin recurrir al modelo base original.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base de Cohere y citar adecuadamente.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion en produccion por terceros es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- FluidAudio: https://github.com/FluidInference/FluidAudio
- Codigo de conversion: https://github.com/Alex-Wengg/model-lab/tree/main/models/cohere-transcribe-2.0-coreml
- Issue FluidAudio #49: https://github.com/FluidInference/FluidAudio/issues/49#issuecomment-7488092745
- Pull request FluidAudio #1234: https://github.com/FluidInference/FluidAudio/pull/1234
- Repo Core ML relacionado: https://huggingface.co/FluidInference/cohere-transcribe-03-2026-coreml
- Commit q8: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml/commit/dc066bf4cafdb54044d0584666a125deb5859087
- Commit f16: https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml/commit/1d33d98ac3369b9feef899f28b9a988f33d050f9
