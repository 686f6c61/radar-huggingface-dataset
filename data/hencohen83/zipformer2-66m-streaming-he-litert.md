# hencohen83/zipformer2-66m-streaming-he-litert

## Resumen

Zipformer2 66M streaming Hebrew para LiteRT es una conversión del modelo de reconocimiento automático del habla (ASR) en hebreo `ivrit-ai/zipformer2-66m-streaming-he`, desarrollado originalmente por Yakov Kolani para ivrit.ai, a formato LiteRT (`.tflite`). El objetivo es ejecutar el modelo en la CPU de un teléfono Android mediante LiteRT desde Google Play Services, sin necesidad de incluir un runtime propio en la aplicación. Esta conversión la firma el usuario hencohen83 y mantiene la licencia CC-BY-4.0 del modelo original.

Se trata de un modelo de arquitectura transducer (RNN-T) con encoder Zipformer2 en modo streaming, causal y con chunk-size de 64, pensado para transcripción en tiempo real. Con aproximadamente 66 millones de parámetros y un encoder cuantizado a int8 de 68,7 MB, está diseñado para caber y ejecutarse en dispositivos móviles de gama media sin acelerador dedicado.

Su relevancia práctica radica en que demuestra un pipeline completo de exportación de un modelo de icefall (ONNX streaming wrappers) a LiteRT mediante `litert-torch` 0.10 y `ai-edge-quantizer`, con verificación numérica frente al export ONNX original. Es un caso concreto de despliegue de ASR en producción móvil para hebreo, un idioma con relativamente pocos modelos ASR abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transducer / RNN-T), encoder causal con chunk-size 64 y left-context-frames 256 |
| Parametros totales | no disponible (el modelo base se denomina "66M") |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming: chunk de 128 frames de encoder, 40 ms por frame de encoder) |
| Tipos de cuantizacion | int8 dynamic range en pesos del encoder (activaciones float32); decoder y joiner en float32 |
| Idiomas soportados | hebreo (he) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | TFLite / LiteRT (`.tflite`): `encoder.int8.tflite`, `decoder.tflite`, `joiner.tflite`, más `tokens.txt` |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer2 en configuración streaming, exportado desde `model.pt` del checkpoint `ee769a2a13b887f91572eec349458bfb0fe79e7a` de `ivrit-ai/zipformer2-66m-streaming-he`. La configuración del encoder es `--num-encoder-layers 2,2,3,4,3,2 --feedforward-dim 512,768,1024,1536,1024,768 --encoder-dim 192,256,384,512,384,256 --encoder-unmasked-dim 192,192,256,256,256,192 --causal 1 --chunk-size 64 --left-context-frames 256`. Se compone de tres grafos separados: encoder, decoder y joiner, cada uno con una única firma `serving_default`.

La conversión se realizó con los wrappers ONNX streaming de icefall (`export-onnx-streaming.py`, con `OnnxEncoder`, `OnnxDecoder` y `OnnxJoiner`, trazados mediante `convert_scaled_to_non_scaled`), pasados por `litert-torch` 0.10 de Google. Posteriormente, los pesos del encoder se cuantizaron a int8 dynamic range con `ai-edge-quantizer`. La verificación numérica comparó los grafos float32 frente al export ONNX de icefall sobre entradas aleatorias, con `encoder_out` dentro de 1.3e-5; en habla real en hebreo, el encoder int8 altera algunas palabras respecto a float32. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni procesos de RLHF o DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en hebreo en modo streaming, con latencia de chunk.
- Entrada de características Kaldi 80-band fbank (16 kHz, ventanas de 25 ms cada 10 ms, sin dither, `snip_edges` desactivado, calculadas como en sherpa-onnx).
- Decodificación greedy: por cada frame de encoder (40 ms) se toma el token más probable del joiner; si no es blank (índice 0), se conserva y se ejecuta el decoder sobre los dos últimos tokens.
- Vocabulario de 1493 tokens, idéntico al del modelo original; los tokens que empiezan por "▁" marcan inicio de palabra.
- Gestión de estado de streaming: 98 entradas de estado en el encoder (estados por capa más `embed_states` y `processed_lens`), inicializadas a cero.
- Ejecución en CPU de Android mediante LiteRT desde Google Play Services, sin runtime embebido en la aplicación.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada distinto de fbank ni modo de razonamiento explícito.

## Casos de uso

- Transcripción de notas de voz en aplicaciones Android: el encoder int8 de 68,7 MB y los grafos de decoder y joiner de pocos MB permiten transcribir audio en hebreo en local, sin enviar datos a un servidor.
- Subtitulado en tiempo real de conversaciones o reuniones: el modo streaming con chunks de 128 frames de encoder (40 ms por frame de encoder) posibilita ir generando texto conforme llega el audio.
- Dictado por voz en teclados y asistentes: la decodificación greedy y el vocabulario de 1493 tokens simplifican la integración en un servicio de entrada de texto.
- Funciones de accesibilidad para personas con discapacidad auditiva: transcripción en dispositivo de conversaciones presenciales en hebreo, sin dependencia de conectividad.
- Indexación y búsqueda de audio grabado: transcripción por lotes de archivos de audio en hebreo para generar índices de texto consultables.
- Aplicaciones de mensajería con transcripción de mensajes de voz: el caso citado en la model card, "Write out my missed pushes", ilustra la transcripción de notificaciones de voz perdidas dentro de una app.
- Prototipado e investigación en ASR móvil: sirve como referencia reproducible de exportación icefall a LiteRT con cuantización int8 y verificación frente a ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la verificación numérica de la conversión: `encoder_out` float32 dentro de 1.3e-5 respecto al export ONNX de icefall sobre entradas aleatorias, y que el encoder int8 modifica algunas palabras frente a float32 en habla real en hebreo.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU. El encoder int8 ocupa 68,7 MB, el decoder 4,1 MB y el joiner 3,1 MB, más 17 KB de `tokens.txt`, con un repositorio total de 0,1 GB.
- GPU: no se requieren GPU dedicadas; el destino es la CPU de un teléfono Android con LiteRT desde Google Play Services.
- Cabe en dispositivos móviles de consumo; no se especifican modelos concretos de teléfono ni requisitos mínimos de RAM.
- Opciones de despliegue: LiteRT / TFLite en Android (runtime proporcionado por Google Play Services). El modelo original de ivrit.ai puede desplegarse con sherpa-onnx u otras herramientas compatibles con icefall, pero esa información no se detalla en la model card de esta conversión.
- Latencia y throughput: no disponibles. Como referencia de diseño, cada frame de encoder corresponde a 40 ms de audio y se avanza de 128 en 128 frames por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| hencohen83/zipformer2-66m-streaming-he-litert | ~66M (denominación del base) | streaming, chunk 64 | he | CC-BY-4.0 | TFLite / LiteRT |
| ivrit-ai/zipformer2-66m-streaming-he | ~66M (denominación) | streaming, misma configuración | he | CC-BY-4.0 | PyTorch (`model.pt`) / ONNX |
| Otros modelos ASR en hebreo | no disponible | no disponible | he | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría (ASR en hebreo para móvil) no está disponible en la información proporcionada. El modelo base es la referencia natural: misma arquitectura y pesos, pero en formato PyTorch/ONNX en lugar de LiteRT.

## Limitaciones y advertencias

- La cuantización int8 del encoder introduce cambios en algunas palabras respecto a la versión float32 en habla real en hebreo; no es una conversión numéricamente idéntica.
- Solo soporta hebreo; no hay capacidades multilingües.
- Es un modelo ASR puro: no genera texto libre, no razona, no hace tool calling ni soporta agentes.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni tasas de alucinación o error del modelo original.
- El rendimiento depende de que las características fbank se calculen exactamente como en sherpa-onnx (16 kHz, 80 bandas, ventanas de 25 ms cada 10 ms, sin dither, `snip_edges` desactivado); desviaciones en el preprocesado degradan la transcripción.
- La licencia CC-BY-4.0 permite uso comercial con atribución a ivrit.ai y Yakov Kolani; es necesario conservar la atribución y los avisos de licencia.
- El modelo se apoya en LiteRT desde Google Play Services; en dispositivos sin esa versión de Play Services puede no ejecutarse.
- Repositorio con pocas descargas (40) y ningún "like" en el momento de la consulta; no hay evidencia de validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hencohen83/zipformer2-66m-streaming-he-litert
- Modelo base: https://huggingface.co/ivrit-ai/zipformer2-66m-streaming-he
- icefall (framework de entrenamiento y export ONNX): https://github.com/k2-fsa/icefall
- sherpa-onnx (runtime compatible con el modelo base): https://github.com/k2-fsa/sherpa-onnx
- litert-torch: https://github.com/google-ai-edge/litert-torch
- ai-edge-quantizer: https://github.com/google-ai-edge/ai-edge-torch
- LiteRT: https://ai.google.dev/edge/litert
