# lionellee/Whisper-Large-v3-Turbo-CoreML

## Resumen

Whisper Large v3 Turbo - CoreML es un paquete compilado de CoreML del modelo de reconocimiento automatico del habla (ASR) openai/whisper-large-v3-turbo, preparado por el autor lionellee para su uso en plataformas Apple (iOS, macOS y Apple Silicon) a traves del runtime nativo WhisperASR del proyecto speech-swift. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del bundle CoreML publicado por argmaxinc, empaquetada y verificada para los runtimes del ecosistema soniqo.audio.

El modelo resuelve el problema de ejecutar ASR multilingue de alta calidad de forma local y de baja latencia en hardware Apple, aprovechando el Neural Engine y las GPU integradas mediante CoreML. Frente a depender de APIs en la nube, este bundle permite transcripcion on-device con un artefacto de 1562,56 MiB que se descompone en cuatro programas CoreML: extraccion de mel, codificador de audio, prefill de contexto y decodificador de texto.

Es relevante ahora porque consolida en un unico paquete reproducible las piezas necesarias para ASR en produccion sobre Apple, con benchmarks publicados sobre el split completo de FLEURS y una licencia MIT que facilita su integracion comercial. El modelo base subyacente es la variante turbo de Whisper large-v3, optimizada para reducir el coste de decodificacion manteniendo la cobertura multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), compilado a CoreML `.mlmodelc` |
| Parametros totales | no disponible (heredados del modelo base openai/whisper-large-v3-turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio tipica de Whisper de 30 s por segmento) |
| Tipos de cuantizacion | no disponible (bundle precompilado; pesos en `weight.bin` dentro de cada `.mlmodelc`) |
| Idiomas soportados | multilingue (heredado de Whisper large-v3-turbo) |
| Licencia | MIT |
| Formato de pesos | CoreML compilado (`.mlmodelc`, con `model.mil`, `model.mlmodel` y `weights/weight.bin`) |

## Arquitectura y entrenamiento

El bundle reproduce la arquitectura encoder-decoder de Whisper large-v3-turbo, dividida en cuatro programas CoreML independientes: `MelSpectrogram` (extraccion de caracteristicas mel, 0,36 MB de pesos), `AudioEncoder` (1214,96 MB de pesos), `TextDecoderContextPrefill` (11,72 MB) y `TextDecoder` (328,0 MB). Esta separacion permite que speech-swift cargue cada programa por separado y aproveche el Neural Engine en las fases adecuadas.

No se proporcionan en la informacion disponible datos sobre el entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que se trata de una conversion del modelo base de OpenAI. La innovacion tecnica relevante es el propio pipeline de conversion a CoreML y la particion en programas que habilita el prefill de contexto y la decodificacion de tokens de forma nativa en Apple Silicon, sin dependencias de Python en tiempo de ejecucion.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue sobre audio de hasta segmentos tipicos de Whisper.
- Transcripcion con marcas de tiempo y deteccion de idioma heredadas del modelo base.
- Ejecucion on-device en iOS, macOS y Apple Silicon mediante el runtime WhisperASR de speech-swift.
- Aprovechamiento del Neural Engine y GPU integradas a traves de CoreML.
- Soporte de seleccion explicita de idioma en la CLI (`--language`).
- Integracion en pipelines nativos Swift sin dependencias de Python.
- No soporta tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones en macOS: la CLI de speech-swift permite transcribir ficheros WAV locales con el modelo cargado en el Neural Engine, manteniendo el audio en el dispositivo.
- Subtitulado automatico en apps iOS: el bundle se integra en aplicaciones nativas para generar subtitulos en tiempo casi real, con un RTF medio de 0,065 en ingles segun los benchmarks del autor.
- Dictado por voz en entornos sin conectividad: al ejecutarse on-device, es adecuado para aplicaciones de campo, sanidad o industria donde no se permite enviar audio a la nube.
- Analisis de llamadas multilingues: con cobertura de ingles, frances y arabe verificada en FLEURS, sirve para transcribir y clasificar conversaciones en centros de contacto.
- Accesibilidad: conversion de voz a texto para personas con discapacidad auditiva en dispositivos Apple, con latencia baja gracias al throughput de 12,8x a 16,7x reportado.
- Procesamiento por lotes en estaciones de trabajo Apple Silicon: el throughput superior a 12x permite transcribir grandes volumenes de audio en local sin coste por minuto de API.
- Investigacion en ASR: sirve como baseline reproducible en CoreML para comparar con otras conversiones o variantes de Whisper.

## Benchmarks y rendimiento

Datos publicados por el autor sobre M5 Pro con el benchmark nativo WhisperASR de speech-swift, split completo de test de FLEURS:

| Dataset | WER | CER | RTF medio | Throughput global |
|---|---:|---:|---:|---:|
| `fleurs-en_us` | 5,55% | 2,72% | 0,065 | 16,7x |
| `fleurs-fr_fr` | 6,28% | 2,70% | 0,075 | 14,0x |
| `fleurs-ar_eg` | 16,60% | 5,63% | 0,082 | 12,8x |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval o GSM8K, ya que no son aplicables a un modelo ASR.

## Requisitos de hardware

- Artefacto total de 1562,56 MiB, que debe residir en disco y cargarse en memoria al inicializar el runtime.
- Hardware objetivo: Apple Silicon (M1 en adelante) y dispositivos iOS/macOS compatibles con CoreML y Neural Engine.
- No esta pensado para GPU NVIDIA (A100, H100, RTX 4090): el formato CoreML es especifico de Apple.
- Despliegue mediante el runtime nativo WhisperASR de speech-swift; no soporta vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido en M5 Pro: 16,7x en ingles, 14,0x en frances y 12,8x en arabe; RTF entre 0,065 y 0,082.
- El rendimiento en hardware Apple mas antiguo (M1, M2) no se detalla en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper-Large-v3-Turbo-CoreML (este) | no disponible | segmentos tipicos de 30 s | CoreML `.mlmodelc` | MIT | Hugging Face (lionellee) |
| openai/whisper-large-v3-turbo | no disponible | segmentos tipicos de 30 s | safetensors / PyTorch | MIT | Hugging Face (OpenAI) |
| argmaxinc/whisperkit-coreml | no disponible | segmentos tipicos de 30 s | CoreML | MIT | Hugging Face (Argmax) |
| whisper-large-v3 (no turbo) | no disponible | segmentos tipicos de 30 s | safetensors / PyTorch | MIT | Hugging Face (OpenAI) |

La diferencia principal frente al modelo base de OpenAI y al bundle de Argmax es el empaquetado especifico para los runtimes de soniqo.audio y la publicacion de benchmarks sobre FLEURS con el runtime WhisperASR. La variante no turbo de large-v3 ofrece mayor calidad a costa de mas computo, pero no se dispone de cifras comparativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion, no un modelo entrenado: hereda los sesgos y errores del modelo base Whisper large-v3-turbo.
- Riesgo de alucinacion en audio con ruido, silencios largos o musica, comun en modelos Whisper.
- El WER en arabe egipcio (16,60%) es notablemente superior al de ingles y frances, lo que limita su uso en produccion para ese idioma sin validacion adicional.
- Solo funciona en plataformas Apple con CoreML; no es portable a Linux ni a GPU NVIDIA.
- No se documentan en la informacion disponible los tipos de cuantizacion ni el impacto de la conversion en la precision respecto al modelo original.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y del bundle de Argmax del que deriva.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- Requiere el runtime speech-swift para su uso; no es cargable directamente con transformers ni con otras librerias Python estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lionellee/Whisper-Large-v3-Turbo-CoreML
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Bundle CoreML de origen: https://huggingface.co/argmaxinc/whisperkit-coreml
- Coleccion CoreML Speech Models: https://huggingface.co/collections/aufklarer/coreml-speech-models-69b52fb6987dffb06fd47570
- Sitio web de soniqo.audio: https://soniqo.audio
- Documentacion: https://soniqo.audio/getting-started
- Repositorio speech-swift: https://github.com/soniqo/speech-swift
- Repositorio speech-core: https://github.com/soniqo/speech-core
- Blog: https://soniqo.audio/blog
