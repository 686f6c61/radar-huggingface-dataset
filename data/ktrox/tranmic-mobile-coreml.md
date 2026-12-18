# KTrox/tranmic-mobile-coreml

## Resumen

TranMic Mobile CoreML es un repositorio de paquetes de pesos compilados en formato CoreML (`.mlmodelc`) para la aplicación iOS TranMic Mobile, diseñada para ejecutarse en el Apple Neural Engine con iOS 26. No es un modelo único, sino un conjunto de cuatro archivos AppleArchive `.aar` comprimidos con LZFSE que la aplicación descarga bajo demanda en el primer arranque, ordenados por prioridad: aislamiento de voz y detección de actividad vocal, conversión de voz en tiempo real, síntesis de voz con clonación offline y reconocimiento automático del habla en chino e inglés.

El repositorio agrupa modelos convertidos de varios proyectos open source: DPDFNet para reducción de ruido, Silero VAD para detección de voz, MeanVC2 con vocoder Vocos para conversión de voz, Qwen3-ASR-0.6B para ASR y MOSS-TTS-Nano-100M para TTS. El peso total comprimido es de 867,90 MB (938,82 MB descomprimidos), y la aplicación base que los consume ocupa unos 8 MB.

Su relevancia radica en que demuestra un patrón de despliegue de IA de voz completamente offline en dispositivos Apple, con verificación de integridad mediante SHA-256 en streaming y extracción nativa con `AppleArchive`, sin dependencias de terceros ni envío de audio a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de redes neuronales compiladas a CoreML (DPDFNet, Silero VAD, MeanVC2 con DiT y Vocos, Qwen3-ASR-0.6B, MOSS-TTS-Nano-100M) |
| Parametros totales | No disponible (Qwen3-ASR: 0,6B; MOSS-TTS-Nano: 100M; resto no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Embeddings de tokens cuantizados en int8 (`qwen3_asr_embed_int8.bin`); cuantizacion del resto no disponible |
| Idiomas soportados | Chino e ingles (ASR); TTS y VC: no disponible |
| Licencia | Apache-2.0 (repositorio); componentes upstream con Apache-2.0 y MIT |
| Formato de pesos | `.mlmodelc` (CoreML compilado) empaquetados en `.aar` (AppleArchive con compresion LZFSE, bloques de 4 MB) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado de forma unificada, sino artefactos convertidos a CoreML de cinco proyectos upstream. El paquete `iso` incluye DPDFNet16k, una red de filtrado profundo de doble ruta para reduccion de ruido en streaming a 16 kHz, junto con Silero VAD para deteccion de actividad vocal. El paquete `vc` contiene FastU2pp160ms (codificador de conversion de voz en streaming con ventana de 160 ms), MeanVC2DiT120ms (Diffusion Transformer de 120 ms) y Vocos16k (vocoder neuronal a 16 kHz). El paquete `tts` incluye MossTTSGlobal, MossTTSLocal y MossAudioDecoder, derivados de MOSS-TTS-Nano-100M. El paquete `asr` contiene Qwen3ASREncoder, Qwen3ASRDecoder y una tabla de embeddings int8, derivados de Qwen3-ASR-0.6B.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion de los datasets ni si se aplicaron tecnicas de RLHF o DPO en los modelos upstream. La innovacion tecnica destacable del repositorio es el mecanismo de distribucion: los pesos se empaquetan con `/usr/bin/aa` en archivos `.aar` con compresion LZFSE en bloques de 4 MB, se verifican con `CryptoKit.SHA256` en streaming y se extraen de forma atomica con `AppleArchive` en `<Application Support>/TranMicModels/`, marcados con `isExcludedFromBackup = true`.

## Capacidades

- Reduccion de ruido y mejora de voz en streaming a 16 kHz (DPDFNet16k).
- Deteccion de actividad vocal (Silero VAD).
- Conversion de voz en tiempo real con seis timbres (FastU2pp160ms, MeanVC2DiT120ms, Vocos16k).
- Sintesis de voz offline con clonacion de voz (MOSS-TTS-Nano-100M).
- Reconocimiento automatico del habla offline en chino e ingles (Qwen3-ASR-0.6B).
- Ejecucion en el Apple Neural Engine bajo iOS 26.
- Procesamiento completamente local sin envio de audio a servidores.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla del audio.

## Casos de uso

- Transcripcion offline en dispositivos iOS: el paquete `asr` con Qwen3-ASR-0.6B permite dictado y transcripcion en chino e ingles sin conexion, adecuado para aplicaciones de notas de voz o reuniones con requisitos de privacidad.
- Limpieza de audio en llamadas y grabaciones: DPDFNet16k y Silero VAD procesan audio a 16 kHz en streaming, utiles para eliminar ruido de fondo antes de enviar la senal a un ASR o a un codificador de voz.
- Cambio de voz en tiempo real: los modelos MeanVC2 con ventana de 120-160 ms y el vocoder Vocos permiten modificar la voz del usuario durante llamadas o grabaciones con seis timbres predefinidos.
- Sintesis de voz con clonacion: MOSS-TTS-Nano-100M permite generar voz a partir de un texto y una referencia de hablante, aplicable a lectores de pantalla personalizados o audiolibros.
- Asistentes de voz integrados en apps iOS: la combinacion de VAD, ASR, TTS y mejora de voz cubre el ciclo completo de un asistente conversacional offline en el dispositivo.
- Herramientas de accesibilidad: conversion de texto a voz y reconocimiento de habla local para usuarios con discapacidad visual o motora, sin depender de servicios en la nube.
- Pipelines de procesamiento de audio en servidor macOS: los `.mlmodelc` pueden extraerse con `aa extract` y ejecutarse en macOS con CoreML para procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 867,90 MB comprimidos y 938,82 MB descomprimidos en el dispositivo.
- Memoria y VRAM: no disponible en la informacion proporcionada; al ejecutarse en Apple Neural Engine, el consumo depende del chip y del paquete cargado simultaneamente.
- GPU recomendadas: Apple Neural Engine de chips Apple con iOS 26; no se especifican modelos concretos de iPhone o iPad.
- Compatibilidad con GPU de consumo: disenado exclusivamente para hardware Apple; no hay soporte documentado para GPU NVIDIA o AMD.
- Opciones de despliegue: aplicacion iOS nativa con `AppleArchive` y `CryptoKit`; en macOS, extraccion con `aa extract` y ejecucion con CoreML. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; los nombres de los modelos sugieren ventanas de 120-160 ms para conversion de voz, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TranMic Mobile CoreML | Suite de modelos de voz en CoreML | Qwen3-ASR 0,6B; MOSS-TTS 100M; resto no disponible | No disponible | Apache-2.0 (con componentes MIT) | Hugging Face, solo para iOS/macOS |
| Whisper (OpenAI) | ASR | 39M a 1,55B | 30 s por ventana | MIT | Multiplataforma, formatos GGUF/CoreML/ONNX |
| Silero VAD | Deteccion de voz | No disponible | No disponible | MIT | Multiplataforma |
| Qwen3-ASR-0.6B (upstream) | ASR | 0,6B | No disponible | Apache-2.0 | Hugging Face, pesos originales |

La comparativa directa con alternativas no es posible porque TranMic Mobile CoreML es un empaquetado especifico para iOS de modelos upstream ya existentes; para ASR, el componente principal (Qwen3-ASR-0.6B) puede compararse con Whisper, pero no se dispone de datos de rendimiento en este repositorio.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado propio: es un empaquetado de pesos convertidos; los sesgos y limitaciones son los de los modelos upstream.
- No se incluyen bancos de voces ni grabaciones de referencia; la clonacion de voz requiere que el usuario aporte su propia referencia.
- El ASR solo cubre chino e ingles segun la documentacion; otros idiomas no estan soportados.
- La licencia Apache-2.0 del repositorio convive con componentes MIT (Silero VAD, Vocos) y otros bajo Apache-2.0/MIT; es necesario revisar las condiciones de cada upstream antes de uso comercial.
- La ejecucion esta restringida a iOS 26 y al Apple Neural Engine; no hay soporte documentado para otras plataformas.
- No se han publicado benchmarks ni cifras de latencia, por lo que el rendimiento en produccion debe validarse empiricamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.
- Riesgo de alucinacion en ASR y TTS no cuantificado en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KTrox/tranmic-mobile-coreml
- Silero VAD (upstream): https://github.com/snakers4/silero-vad
- Qwen3-ASR (upstream): https://huggingface.co/Qwen/Qwen3-ASR
- MOSS-TTS (upstream): https://huggingface.co/OpenMOSS/MOSS-TTS
- Vocos (upstream): https://github.com/gemelo-ai/vocos
