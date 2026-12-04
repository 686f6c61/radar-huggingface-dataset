# litert-community/Fun-ASR-Nano-2512

## Resumen

Fun-ASR-Nano-2512 en formato LiteRT-LM es la conversion del modelo de reconocimiento automatico del habla Fun-ASR-Nano-2512 de Tongyi Lab (Alibaba) al runtime LiteRT-LM de Google, empaquetado como un unico fichero `.litertlm` de 1,26 GB para inferencia en dispositivo (on-device) y entornos edge. El modelo original es un sistema ASR end-to-end que combina un codificador de audio SenseVoice SAN-M de 70 capas con un adaptador de 2 capas que alimenta un modelo de lenguaje Qwen3-0.6B, encargado de emitir la transcripcion. Esta version mantiene los pesos intactos y solo reescribe los grafos de prefill y decode para ejecutarse en GPU.

La relevancia de esta ficha radica en que demuestra un pipeline ASR completo (audio a texto) ejecutable en movil sin dependencias de servidor: audio de entrada, texto de salida, un solo fichero. Cubre chino (con 7 dialectos y 26 acentos regionales), ingles y japones, y admite listas de hotwords en el prompt para sesgar el reconocimiento hacia vocabulario especifico.

Arquitectura encoder-decoder con LM Qwen3-0.6B, contexto de audio fijo de 30,24 s por ventana, licencia Apache-2.0 y cuantizacion int8 en los pesos del LM y en la tabla de embeddings, con el codificador de audio en fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR: codificador de audio SenseVoice SAN-M (70 capas) + adaptador (2 capas) + LM Qwen3-0.6B |
| Parametros totales | 0,6 mil millones (LM Qwen3-0.6B); parametros del codificador de audio no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 30,24 s (504 frames de 960 muestras a 16 kHz, hasta 63 embeddings); contexto de texto del LM no disponible |
| Tipos de cuantizacion | LM int8 dinamico (pesos) con tabla de embeddings int8 y activaciones fp32 para GPU; codificador de audio fp16 (pesos) con computo fp32 |
| Idiomas soportados | Chino (7 dialectos, 26 acentos regionales), ingles, japones |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); modelo base original en safetensors/PyTorch |

## Arquitectura y entrenamiento

El modelo es un sistema ASR end-to-end. Un front-end fbank con LFR alimenta un codificador SAN-M (SenseVoice) de 70 capas; un adaptador de 2 capas proyecta las representaciones de audio al espacio del modelo de lenguaje Qwen3-0.6B, que genera la transcripcion token a token. El fichero LiteRT-LM se divide en cinco secciones: `tf_lite_audio_encoder_hw` (473 MB, front-end + encoder + adaptador), `tf_lite_prefill_decode` (622 MB, Qwen3-0.6B int8), `tf_lite_embedder` (159 MB, tabla de embeddings int8), `HF_Tokenizer_Zlib` (2,1 MB) y `LlmMetadataProto` (1,7 KB, plantilla de prompt, tokens de parada y ajustes de audio).

El runtime LiteRT-LM trocea el PCM de 16 kHz en frames de 60 ms, ejecuta el codificador de audio del fichero e inserta los embeddings de audio en un prompt ChatML, sin necesidad de modificar el runtime ni el conversor. La version del 17 de noviembre de 2026 reescribio los grafos de prefill/decode para GPU manteniendo todos los pesos sin cambios. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto (ASR) end-to-end para chino, ingles y japones.
- Cobertura de 7 dialectos chinos y 26 acentos regionales.
- Soporte de hotwords en el prompt para sesgar el reconocimiento hacia nombres o terminos concretos.
- Instrucciones de tarea en el mensaje: transcripcion por defecto, transcripcion sin normalizacion de texto inversa (ITN) y transcripcion forzada a un idioma (`中文`, `英文`, `日文`).
- Procesamiento de audio de hasta 30 s por mensaje; clips mas largos se trocean en ventanas.
- Ejecucion on-device en GPU y CPU mediante LiteRT-LM, con demo web en navegador.
- Sin marcas de tiempo: el checkpoint no incluye pesos de decodificador CTC, por lo que no hay rama CTC.

## Casos de uso

- Subtitulado y transcripcion en movil: la app graba audio y lo envia en trozos de hasta 30 s a conversaciones nuevas, uniendo los textos; el modelo corre en el dispositivo sin enviar audio a un servidor, lo que preserva la privacidad.
- Dictado por voz en aplicaciones de productividad: el modelo transcribe en tiempo real en GPU (51,45 tokens/s en Galaxy S26) y permite dictar notas o correos en chino, ingles o japones.
- Reconocimiento de vocabulario especializado con hotwords: en entornos medicos o legales se inyecta una lista de terminos en el prompt para corregir nombres propios y jerga, como demuestra el caso "John Collier" frente a "Joan Collier".
- Asistentes de voz para atencion al cliente en dispositivos edge: transcripcion local de consultas de usuarios en dialectos chinos, sin coste de infraestructura en la nube.
- Accesibilidad: conversion de voz a texto para personas con discapacidad auditiva en aplicaciones moviles, con inferencia local y latencia baja.
- Procesamiento por lotes de archivos de audio en servidores modestos: con el runtime LiteRT-LM en Python (por ejemplo, Apple M4 Max) se pueden transcribir lotes de clips de hasta 30 s con una calidad cercana a la referencia fp32.
- Investigacion en ASR multilingue on-device: banco de pruebas para evaluar tecnicas de cuantizacion int8 y ejecucion en GPU movil sobre un pipeline encoder-LM.

## Benchmarks y rendimiento

Datos de la model card (25 clips: 5 de ejemplo zh/en/ja/ko/yue y 20 de LibriSpeech dev-clean, 448 palabras; referencia = modelo original en `funasr` 1.4.16, fp32, decodificacion greedy):

| Runtime | Backend LM | Mismo texto que la referencia | WER ingles |
|---|---|---|---|
| Referencia: `funasr`, fp32 PyTorch | — | — | 4,46 % (20/448) |
| LiteRT-LM 0.17.1 (Python), Apple M4 Max | CPU | 21/25 | 4,24 % (19/448) |

Rendimiento en Galaxy S26 (prefill de 1.024 tokens, LiteRT-LM v0.19.0):

| Backend | Fichero actual (tokens/s) | Fichero anterior (tokens/s) |
|---|---|---|
| GPU | 51,45 y 51,43 (dos ejecuciones) | 26,75 y 26,76 |
| CPU | 21,43 a 22,66 (cuatro ejecuciones) | no disponible |

Pruebas adicionales de la model card: con instruccion sin ITN, 20 clips de LibriSpeech dieron WER ingles de 17/448 (modelo original: 16/448; 16 de 20 transcripciones identicas). Con hotwords, un clip paso de WER 10/68 a 8/68 (original: 11/68 a 6/68). En un clip de 60,2 s enviado como una sola ventana, WER 83/143; troceado en dos conversaciones separadas, WER 10/143 (igual que el original); en dos turnos de una misma conversacion, WER 22/143.

## Requisitos de hardware

- VRAM/RAM estimada: fichero de 1,26 GB; el codificador de audio ocupa 473 MB, el LM int8 622 MB y la tabla de embeddings 159 MB.
- GPU recomendadas: no hay lista oficial; validado en GPU movil (Galaxy S26) y CPU Apple M4 Max. Para escritorio, cualquier GPU con soporte LiteRT-LM.
- Cabe en GPU de consumo: si, al tratarse de un modelo de 0,6 mil millones de parametros cuantizado a int8; validado en un telefono de gama alta.
- Opciones de despliegue: runtime LiteRT-LM (Python y movil), demo web en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 51,45 tokens/s en GPU de Galaxy S26 y 21,43-22,66 tokens/s en CPU del mismo dispositivo, tras un prefill de 1.024 tokens. Solo probado con LiteRT-LM 0.19.0 a 0.19.2; runtimes anteriores no se probaron con este fichero.
- Nota de despliegue web: si falla la carga con "Failed to modify graph with delegate", poner Audio en CPU en Experimental.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Fun-ASR-Nano-2512 LiteRT-LM (este) | 0,6 B (LM) + encoder | zh, en, ja | `.litertlm` | Apache-2.0 | On-device, int8, demo web |
| FunAudioLLM/Fun-ASR-Nano-2512 (original) | 0,6 B (LM) + encoder | zh, en, ja | PyTorch/safetensors | Apache-2.0 | Referencia fp32, requiere `funasr` 1.4.16 |
| Whisper (variantes small/medium) | 0,24-0,77 B | multilingue amplio | safetensors, GGUF, etc. | MIT | Datos comparativos no disponibles en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con Whisper u otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de audio fija de 30,24 s: clips mas largos en un solo mensaje se trocean y solo se transcribe la primera ventana; hay que dividir el audio y usar una conversacion nueva por trozo (dos turnos de una misma conversacion provocan repeticiones).
- Sin marcas de tiempo: el checkpoint no incluye pesos de decodificador CTC.
- El codificador toma la longitud del ultimo sample no nulo; el silencio digital al final se trata como padding.
- En MP3, en 3 de 5 muestras oficiales el texto difirio del obtenido decodificando el mismo audio a WAV con ffmpeg; se recomienda enviar WAV PCM mono a 16 kHz.
- Cobertura linguistica limitada a zh, en y ja; los clips de ejemplo incluyen ko y yue, pero los idiomas declarados son tres.
- Sin datos publicados sobre sesgos, riesgo de alucinacion o composicion del dataset de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar los terminos del modelo base original.
- Solo probado con LiteRT-LM 0.19.0 a 0.19.2; versiones anteriores del runtime no se validaron con este fichero.
- La demo web descarga una version anterior del fichero (rama `web`, 1,26 GB) distinta de la de `main`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/Fun-ASR-Nano-2512
- Modelo base original: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Demo web LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Fun-ASR-Nano-2512
