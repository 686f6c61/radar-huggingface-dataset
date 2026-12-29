# litert-community/LFM3-Audio-2B-LiteRT

## Resumen

LFM3-Audio-2B-LiteRT es la conversion a LiteRT del modelo multimodal de audio LFM3-Audio-2B de Liquid AI, publicada por la comunidad litert-community para ejecucion en dispositivo (on-device) en telefonos Android, Macs y CPUs sin conexion a red. El modelo acepta texto o voz como entrada y produce texto o voz como salida, cubriendo reconocimiento automatico del habla (ASR), sintesis de voz (TTS), conversacion por voz y llamadas a herramientas.

La distribucion usa el formato `.litertlm` de la libreria litert-lm, con un decodificador cuantizado en int4, embedder int8 y codificador de audio con pesos lineales fp16. En su variante principal ocupa 1,53 GB y trabaja con una ventana de contexto de 2.048 tokens. La generacion de voz no la realiza LiteRT-LM por si solo: requiere grafos LiteRT adicionales (proyeccion de profundidad, pasos del decodificador de profundidad, decoder de codec de audio y embedder de frames) y un bucle implementado en la aplicacion.

Su relevancia radica en que demuestra inferencia multimodal de audio totalmente local en hardware movil. En la model card se reportan 40,6 tokens por segundo en GPU de Galaxy S26 y 0,40 s para generar un segundo de habla; en Pixel 8a se valido la salida de voz. El modelo base declara 18 idiomas para transcripcion, sintesis y traduccion, pero la conversion LiteRT solo se ha verificado en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base LFM3-Audio-2B de Liquid AI; decodificador de texto con cabeza de profundidad y codec de audio de 12 codebooks) |
| Parametros totales | 2B (segun nombre del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | 2.048 tokens (c2048 en los nombres de fichero) |
| Tipos de cuantizacion | int4 (decodificador), int8 (embedder y paso de profundidad), fp16 (pesos lineales del codificador de audio), fp32 (decoder de codec y paso de profundidad) |
| Idiomas soportados | Ingles (verificado en la conversion); el modelo base declara 18 idiomas para transcripcion, sintesis y traduccion |
| Licencia | LFM 1.0 (license: other) |
| Formato de pesos | LiteRT (.litertlm) y TensorFlow Lite (.tflite) |

## Arquitectura y entrenamiento

No hay informacion detallada sobre la arquitectura interna ni el proceso de entrenamiento del modelo base en la informacion proporcionada. A partir de los artefactos publicados se deduce que la conversion LiteRT combina un decodificador de texto autoregresivo (int4), un embedder de tokens (int8) y un codificador de audio con pesos lineales en fp16, todo empaquetado en un fichero `.litertlm` junto con el tokenizer y la plantilla de chat.

La generacion de voz se implementa como un pipeline de varios grafos: `lfm3_audio_depth_proj_r4b.tflite` proyecta el estado oculto del decodificador una vez cada 80 ms; `lfm3_audio_depth_pass_r4b.tflite` (o su version int8 o AOT preparada para NPU) ejecuta tres pasos para obtener los 12 codigos de cada frame; `lfm3_audio_frame_embed_f32.tflite` convierte esos 12 codigos en la siguiente entrada del decodificador; y `lfm3_audio_codec_decoder_f12_r4b2.tflite` decodifica 12 frames (0,96 s) a audio de 24 kHz. Se indica que los ids generados en modo voz son embeddings (suma de 12 embeddings de codebook), lo que impide a LiteRT-LM inyectarlos directamente y obliga a un bucle en la aplicacion. No consta informacion sobre dataset, tokens de entrenamiento ni tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto a partir de texto o de voz (transcripcion y respuestas).
- Reconocimiento automatico del habla (ASR).
- Sintesis de voz (TTS) mediante los grafos adicionales y un bucle en la aplicacion.
- Conversacion por voz en ingles.
- Preguntas sobre grabaciones de audio.
- Llamadas a herramientas (tool calls), segun la model card del modelo base.
- Procesamiento multimodal de audio (any-to-any segun el pipeline declarado).
- Inferencia totalmente local y sin red en Android y Mac.

## Casos de uso

- Asistentes de voz sin conexion en Android: el modelo transcribe voz y genera respuestas de texto a 40,6 tokens/s en GPU de Galaxy S26, con un fichero de 1,53 GB y sin depender de red.
- Dictado y accesibilidad: accesibilidad por voz en dispositivos Pixel 8a, donde se valido la salida de voz, para usuarios que necesitan interacciones habladas.
- Transcripcion local de reuniones y notas: ASR integrado en aplicaciones con contexto de 2.048 tokens para resumir fragmentos cortos de audio sin enviar datos a la nube.
- Respuestas habladas en un asistente: TTS en 0,40 s por segundo de audio en Galaxy S26, adecuado para conversacion de baja latencia en ingles.
- Preguntas sobre grabaciones: consultas sobre el contenido de audio corto mediante el modo any-to-any del modelo base.
- Automatizacion mediante tool calls: integracion en agentes moviles que interpretan voz y ejecutan funciones locales, segun la capacidad declarada de tool calls.
- Despliegue en NPU de movil: los paquetes AOT para Snapdragon SM8850 (Galaxy S26) y Google Tensor G6 permiten ejecutar el paso de profundidad en la NPU del telefono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son operativos: 40,6 tokens/s en GPU de Galaxy S26, 0,40 s por segundo de habla generada y salida de voz verificada en Pixel 8a.

## Requisitos de hardware

- Almacenamiento/tamano en runtime: fichero `.litertlm` de 1,53 GB (variante int4) o 2,03 GB (variante int8 para CPU).
- Grafos adicionales de voz: de ~84 MB (`lfm3_audio_depth_pass_r4b_int8.tflite`) a ~334 MB (`lfm3_audio_depth_pass_r4b.tflite`), mas `lfm3_audio_depth_proj_r4b.tflite` (~100 MB), `lfm3_audio_frame_embed_f32.tflite` (~198 MB) y `lfm3_audio_codec_decoder_f12_r4b2.tflite` (~152 MB).
- Ejecucion en CPU: usa `LFM3-Audio-2B_int8_ekv2048.litertlm` (2,03 GB) y el paso de profundidad int8.
- Ejecucion en GPU de movil: Galaxy S26 (GPU, int4) y Pixel 8a (GPU, int4); 40,6 tokens/s en Galaxy S26.
- Ejecucion en Mac: CPU y GPU; el fichero `gpu_composite_v0210` requiere LiteRT-LM 0.21.0 o superior y solo produce texto.
- Ejecucion en NPU: Snapdragon SM8850 (Galaxy S26) con `lfm3_audio_depth_pass_r5b_aot.tflite`; tambien se listan paquetes AOT para Google Tensor G6.
- Software: LiteRT-LM 0.18.1 para el flujo general; LiteRT 2.3.0 para ejecucion; runtime litert-lm.
- No se dispone de VRAM especifica ni de opciones vLLM, llama.cpp o TGI; el despliegue es mediante LiteRT-LiteRT-LM en dispositivo.
- Latencia de voz: 0,40 s por segundo de audio en Galaxy S26.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables con datos de parametros, contexto, rendimiento y licencia que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Solo se ha validado el ingles en la conversion; aunque el modelo base declara 18 idiomas, el soporte multilingue no esta verificado en esta version LiteRT.
- La salida de voz (TTS) no funciona con LiteRT-LM de forma autonoma: requiere cinco grafos `.tflite` adicionales y un bucle en la aplicacion, y el fichero `gpu_composite_v0210` no puede usarlo.
- El fichero `gpu_composite_v0210` requiere LiteRT-LM 0.21.0 o superior y solo devuelve texto.
- La cuantizacion int4/int8 puede degradar la calidad respecto al modelo base de Liquid AI.
- Licencia LFM 1.0: es necesario revisar las condiciones antes de uso comercial en produccion.
- No se dispone de datos de sesgos, tasa de alucinacion ni evaluaciones de calidad en la informacion proporcionada.
- Los resultados de rendimiento corresponden a un dispositivo concreto (Galaxy S26) y una fecha de medicion (29-10-2026); otros dispositivos pueden variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT/blob/main/LICENSE
- Fichero int4 principal: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT/blob/main/lfm3-audio-2b_int4_b128_c2048_h30.litertlm
- Fichero GPU composite: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT/blob/main/lfm3-audio-2b_int4_b128_c2048_gpu_composite_v0210.litertlm
