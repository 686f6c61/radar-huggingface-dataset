# FTruter/fluister-turbo-coreml

## Resumen

Fluister-turbo (WhisperKit / Core ML) es un checkpoint de reconocimiento automatico del habla (ASR) derivado de `openai/whisper-large-v3-turbo` y afinado para afrikaans y ingles sudafricano. Lo publica el usuario FTruter, a partir del trabajo de DigiPhyte (Pty) Ltd., y consiste en los mismos pesos fusionados que las variantes `digiphyte/fluister-turbo` (CTranslate2) y `digiphyte/fluister-turbo-transformers` (safetensors fp16), pero exportados al formato Core ML para su uso con WhisperKit en Apple Silicon (ANE y Metal).

El modelo resuelve la transcripcion de voz en dispositivo (on-device) para afrikaans e ingles sudafricano en el ecosistema Apple, un caso poco cubierto por los checkpoints estandar de Whisper. No es un checkpoint de Transformers, CTranslate2 ni faster-whisper: solo funciona con WhisperKit/Core ML. El repositorio ocupa aproximadamente 1,6 GB sin comprimir y se distribuye bajo licencia MIT, con los pesos base de Whisper sujetos a Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) exportado a Core ML (`MelSpectrogram`, `AudioEncoder`, `TextDecoder`) |
| Parametros totales | no disponible (derivado de `openai/whisper-large-v3-turbo`, tamano exacto no indicado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (exportacion Core ML; el repo ocupa ~1,6 GB sin comprimir) |
| Idiomas soportados | af (afrikaans), en (ingles sudafricano) |
| Licencia | MIT (pesos base Whisper bajo Apache 2.0, ver `LICENSE-whisper-apache-2.0.txt`) |
| Formato de pesos | Core ML (`.mlmodelc`), con `config.json`, `generation_config.json`, `preprocessor_config.json`, `tokenizer.json`, `tokenizer_config.json`, `manifest.json` |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un encoder-decoder transformer de Whisper con decodificador reducido respecto a `large-v3`. Sobre esos pesos se ha realizado un ajuste fino (fine-tuning) para afrikaans e ingles sudafricano, y posteriormente se han fusionado y exportado a Core ML mediante `argmaxinc/whisperkittools`. La exportacion genera tres submodelos Core ML: `MelSpectrogram.mlmodelc`, `AudioEncoder.mlmodelc` y `TextDecoder.mlmodelc`, optimizados para ejecutarse en la Neural Engine (ANE) y la GPU Metal de Apple Silicon.

No se detallan en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El checkpoint `TextDecoderContextPrefill.mlmodelc` (opcional) no esta incluido porque la PSNR de conversion quedo ligeramente por debajo del umbral de verificacion estandar; sin el, los primeros tokens pueden ser mas lentos. Se recomienda forzar el idioma (`"af"` o `"en"`) y desactivar la autodeteccion.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) para afrikaans e ingles sudafricano.
- Ejecucion on-device en Apple Silicon mediante WhisperKit (ANE y Metal).
- Descarga e integracion mediante la API de WhisperKit (`WhisperKit.download` y `WhisperKit(modelFolder:)`).
- Soporte de seleccion manual de idioma (`"af"` o `"en"`).
- No se documentan capacidades de traduccion, diarizacion, tool calling, agentes ni multimodalidad mas alla del audio.

## Casos de uso

- Transcripcion de voz en aplicaciones iOS: integracion directa con WhisperKit en apps nativas para convertir audio en texto sin conexion, aprovechando la aceleracion ANE/Metal en iPhone y Mac.
- Subtitulado y actas en afrikaans: generacion de transcripciones para reuniones, entrevistas o contenido audiovisual en afrikaans, forzando el idioma `"af"` para maximizar la precision.
- Asistentes de voz locales para ingles sudafricano: dictado y comandos de voz en dispositivos Apple sin enviar audio a la nube, reduciendo latencia y preservando la privacidad.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos Apple, con procesamiento local.
- Procesamiento de audio en movilidad: transcripcion de notas de voz en escenarios sin conectividad, gracias al despliegue on-device.
- Pipelines de documentacion en afrikaans: transcripcion de grabaciones para generar borradores de texto en flujos de trabajo internos, con la advertencia de revisar la salida por posible alucinacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: aproximadamente 1,6 GB en disco sin comprimir; dispositivos con ~4 GB de RAM (algunos iPhone) pueden sufrir terminacion por presion de memoria (jetsam), por lo que se recomienda probar en el hardware objetivo.
- GPU recomendadas: Apple Silicon (ANE y Metal) exclusivamente; no es compatible con GPU NVIDIA ni con entornos CUDA.
- Cabe en hardware consumer Apple: iPhone y Mac con chip Apple Silicon; no aplica a GPU consumer de PC.
- Opciones de despliegue: WhisperKit (unica via soportada); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card advierte que los primeros tokens pueden ser mas lentos al faltar `TextDecoderContextPrefill.mlmodelc`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FTruter/fluister-turbo-coreml | no disponible (base `whisper-large-v3-turbo`) | no disponible | sin benchmarks publicados | MIT (base Apache 2.0) | Core ML / WhisperKit (Apple Silicon) |
| digiphyte/fluister-turbo | no disponible | no disponible | sin benchmarks publicados | no disponible en la informacion | CTranslate2 |
| digiphyte/fluister-turbo-transformers | no disponible | no disponible | sin benchmarks publicados | no disponible en la informacion | safetensors fp16 (Transformers) |
| openai/whisper-large-v3-turbo | no disponible en la informacion | no disponible | sin datos en la informacion | Apache 2.0 | Transformers, CTranslate2, etc. |

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con WhisperKit / Core ML; no es un checkpoint de Transformers, CTranslate2 ni faster-whisper.
- `TextDecoderContextPrefill.mlmodelc` no esta incluido; los primeros tokens pueden ser mas lentos.
- Dispositivos con ~4 GB de RAM pueden sufrir jetsam bajo presion de memoria.
- La autodeteccion de idioma no se recomienda; hay que forzar `"af"` o `"en"`.
- Riesgo de alucinacion propio de Whisper en audio ruidoso o silencioso; no se documentan sesgos especificos.
- Cobertura linguistica limitada a afrikaans e ingles sudafricano.
- La licencia MIT del repo convive con los pesos base de Whisper bajo Apache 2.0; revisar `NOTICE` y los ficheros de licencia antes de uso comercial.
- La titularidad hermana bajo `digiphyte/` (junto al build CT2) puede llegar por separado.

## Enlaces

- Hugging Face: https://huggingface.co/FTruter/fluister-turbo-coreml
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Variante CTranslate2: https://huggingface.co/digiphyte/fluister-turbo
- Variante Transformers: https://huggingface.co/digiphyte/fluister-turbo-transformers
- Herramienta de conversion: https://github.com/argmaxinc/whisperkittools
- Demo iOS: https://github.com/ftruter/FluisterDemo/tree/main
- Listado del autor: https://truter.world
