# cormort/sherpa-sensevoice

## Resumen

cormort/sherpa-sensevoice es un repositorio de distribucion que empaqueta el modelo de reconocimiento automatico del habla SenseVoiceSmall (en cuantizacion int8 y formato ONNX) junto con los artefactos WebAssembly necesarios para ejecutarlo directamente en el navegador mediante sherpa-onnx. No se trata de un modelo entrenado por el autor del repositorio: el modelo original es SenseVoiceSmall, desarrollado por Alibaba Group / Tongyi Lab y publicado a traves de los proyectos FunAudioLLM/SenseVoice y modelscope/FunASR. La conversion a ONNX int8 la realiza el proyecto k2-fsa/sherpa-onnx, y este repositorio la reempaqueta sin modificaciones dentro de un fichero `.data` de Emscripten.

El problema que resuelve es la dificultad de desplegar ASR multilingue en el cliente sin infraestructura de servidor: al compilar el runtime sherpa-onnx a WebAssembly y embeber el modelo int8 en un paquete Emscripten, la inferencia ocurre en el propio navegador, con la consiguiente reduccion de latencia de red y de costes de backend, y sin que el audio abandone el dispositivo. Es relevante para desarrolladores que quieran integrar dictado o transcripcion en aplicaciones web con requisitos de privacidad estrictos.

El repositorio es pequeno (0,3 GB) y esta orientado a un caso de uso muy concreto: servir como assets del motor SenseVoice de la aplicacion cormort/voice_to_text. Cubre cinco idiomas (chino mandarin, ingles, japones, coreano y cantonés) y se distribuye bajo la FunASR Model Open Source License Agreement v1.1, mientras que los binarios WebAssembly de sherpa-onnx quedan bajo Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseVoiceSmall (encoder transformer no autorregresivo con CTC, segun la implementacion de FunASR); empaquetado como ONNX para sherpa-onnx |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada determinada por el frontend de features, no documentada en la informacion disponible) |
| Tipos de cuantizacion | int8 (fichero `model.int8.onnx`); no se distribuyen otras variantes en este repo |
| Idiomas soportados | zh (mandarin), en, ja, ko, yue (cantonés) |
| Licencia | FunASR Model Open Source License Agreement v1.1 (pesos); Apache-2.0 para los binarios sherpa-onnx |
| Formato de pesos | ONNX int8 embebido en un fichero `.data` de Emscripten; runtime WebAssembly (`.wasm`, `.js`) |

## Arquitectura y entrenamiento

El modelo subyacente es SenseVoiceSmall, un sistema de reconocimiento del habla de la familia SenseVoice desarrollada por Alibaba Group / Tongyi Lab. Segun la documentacion publica del proyecto FunAudioLLM/SenseVoice, se trata de un modelo no autorregresivo que emplea CTC sobre un encoder transformer, lo que permite decodificacion en paralelo y latencias bajas en comparacion con enfoques autorregresivos encoder-decoder. La model card de este repositorio no aporta detalles sobre el volumen de datos de entrenamiento, la composicion del corpus ni si hubo etapas de ajuste fino supervisado adicionales; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica relevante en este repositorio no esta en el modelo sino en el pipeline de despliegue: la conversion a ONNX en precision int8 realizada por k2-fsa/sherpa-onnx reduce el peso y permite ejecucion en CPU dentro del navegador, y el empaquetado con Emscripten integra los pesos y el fichero `tokens.txt` en un unico `.data` que el runtime WebAssembly carga junto con el modulo de deteccion de actividad de voz (VAD) y ASR offline. El unico cambio respecto al build original de sherpa-onnx es la lista de ficheros embebidos, redirigida a los artefactos de este repositorio.

## Capacidades

- Reconocimiento automatico del habla (ASR) offline en cinco idiomas: mandarin, ingles, japones, coreano y cantonés.
- Deteccion de actividad de voz (VAD) integrada en el pipeline WebAssembly, que segmenta el audio antes de pasarlo al reconocedor.
- Ejecucion totalmente en el cliente: inferencia en el navegador mediante WebAssembly, sin llamadas a un servidor de inferencia.
- Modo offline/ASR por fichero o flujo de audio, segun el runtime sherpa-onnx empleado.
- No se documentan en la informacion disponible capacidades de traduccion, diarizacion de hablantes, puntuacion automatica ni etiquetado de emociones para esta distribucion concreta.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico; es un modelo exclusivamente de ASR.
- No se documenta capacidad multilingue fuera de los cinco idiomas listados.

## Casos de uso

- Dictado por voz en aplicaciones web: integrar el runtime WebAssembly y el paquete `.data` en una pagina para transcribir la entrada del microfono en tiempo real, sin enviar audio a ningun servidor y sin costes de backend.
- Transcripcion con requisitos de privacidad: en entornos sanitarios, juridicos o financieros donde el audio no puede salir del dispositivo del usuario, la inferencia local en el navegador elimina la exposicion de datos a terceros.
- Subtitulado de reuniones o clases en el navegador: el VAD integrado segmenta el audio y el ASR genera transcripciones en mandarin, ingles, japones, coreano o cantonés, util para equipos multilingues.
- Prototipado rapido de funciones de voz: al no requerir GPU ni servidor, un equipo frontend puede validar una experiencia de voz en horas usando los assets ya compilados.
- Aplicaciones de accesibilidad: conversion de voz a texto en formularios y editores web para usuarios con movilidad reducida, con funcionamiento offline una vez cargados los assets.
- Herramientas de aprendizaje de idiomas: practica de pronunciacion y transcripcion de frases en los cinco idiomas soportados, ejecutandose localmente en el navegador del estudiante.
- Despliegue en entornos con conectividad limitada o redes restringidas: al embeber el modelo en el paquete WebAssembly, la aplicacion puede funcionar tras la primera carga sin depender de servicios externos de ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye metricas de tasa de error de palabra (WER), latencia ni throughput, ni comparaciones con otros sistemas de ASR.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU dentro del navegador mediante WebAssembly, sin uso de GPU.
- GPU recomendadas: no aplica para este formato de despliegue. Para servir el modelo en servidor con sherpa-onnx nativo, se puede ejecutar en CPU; no se documentan requisitos de GPU en la informacion disponible.
- Compatibilidad con GPU de consumo: no aplica en el navegador; el modelo int8 esta pensado para ejecucion en CPU.
- Memoria y almacenamiento en cliente: el repositorio ocupa 0,3 GB; el paquete `.data` con el modelo int8 y los tokens debe descargarse antes de la primera inferencia, por lo que conviene planificar cache en el navegador.
- Opciones de despliegue: sherpa-onnx compilado a WebAssembly (este repositorio); sherpa-onnx nativo para servidor o escritorio; el modelo original puede ejecutarse con FunASR o con el runtime de SenseVoice.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del dispositivo del usuario y del navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| cormort/sherpa-sensevoice (SenseVoiceSmall int8) | no disponible | zh, en, ja, ko, yue | ONNX int8 + WebAssembly (navegador) | FunASR Model License v1.1 | Enfoque no autorregresivo con CTC; VAD incluido en el paquete |
| Whisper small (OpenAI) | ~244 M | multilingue (amplio) | PyTorch, ONNX, GGUF, etc. | MIT | Arquitectura encoder-decoder autorregresiva; ecosistema de despliegue muy amplio, incluido whisper.cpp y variantes WASM |
| Whisper tiny (OpenAI) | ~39 M | multilingue (amplio) | PyTorch, ONNX, GGUF, etc. | MIT | Menor precision esperada que small, pero mucho mas ligero para entornos con recursos limitados |
| Zipformer CTC (k2-fsa) | no disponible | segun modelo (p. ej. zh) | ONNX, WebAssembly | Apache-2.0 (segun build) | Alternativa del mismo ecosistema sherpa-onnx; el build WASM original de este repo usaba un Zipformer CTC en chino |

Los datos de parametros de Whisper corresponden a la informacion publica de OpenAI; no se dispone de cifras de parametros de SenseVoiceSmall en la informacion proporcionada. No se han publicado comparaciones de WER entre estos modelos en la documentacion disponible de este repositorio.

## Limitaciones y advertencias

- Cobertura limitada a cinco idiomas (zh, en, ja, ko, yue); no se documenta soporte de castellano ni de otras lenguas.
- El repositorio no es un modelo entrenado por cormort, sino un reempaquetado de artefactos de terceros; la calidad del ASR depende enteramente de SenseVoiceSmall y de la conversion int8 de sherpa-onnx.
- La cuantizacion int8 puede degradar ligeramente la precision respecto al modelo en punto flotante; no se han publicado mediciones de esa perdida en la informacion disponible.
- Riesgo de errores de transcripcion en audio con ruido, acentos marcados, solapamiento de hablantes o vocabulario tecnico especializado; no se documentan tasas de error.
- No se documentan capacidades de diarizacion, puntuacion, normalizacion de texto ni marcas de tiempo a nivel de palabra para esta distribucion.
- La licencia FunASR Model Open Source License Agreement v1.1 impone condiciones especificas para uso comercial; es necesario revisar el texto completo antes de desplegar en produccion. Los binarios sherpa-onnx quedan bajo Apache-2.0.
- El despliegue en navegador exige descargar un paquete de varios cientos de MB en la primera carga; conviene gestionar cache y versionado de los assets.
- El rendimiento depende del dispositivo del usuario y del soporte de WebAssembly del navegador; no se documentan requisitos minimos.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-11-30), por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cormort/sherpa-sensevoice
- Licencia FunASR Model: https://huggingface.co/cormort/sherpa-sensevoice/blob/main/FunASR-MODEL_LICENSE.txt
- Aplicacion que consume estos assets: https://github.com/cormort/voice_to_text
- Demo de la aplicacion: https://cormort.github.io/voice_to_text/
- Modelo original convertido (csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17): https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- Space de origen del build WebAssembly: https://huggingface.co/spaces/k2-fsa/web-assembly-vad-asr-sherpa-onnx-zh-zipformer-ctc
- Proyecto SenseVoice (FunAudioLLM): https://github.com/FunAudioLLM/SenseVoice
- Proyecto FunASR (ModelScope): https://github.com/modelscope/FunASR
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
