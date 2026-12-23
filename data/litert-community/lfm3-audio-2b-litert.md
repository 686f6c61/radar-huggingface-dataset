# litert-community/LFM3-Audio-2B-LiteRT

## Resumen

LFM3-Audio-2B-LiteRT es la conversión a formato LiteRT (`.litertlm` y grafos `.tflite`) del modelo multimodal de audio LFM3-Audio-2B de Liquid AI, publicada por la comunidad litert-community. El modelo base acepta texto o voz como entrada y produce texto, voz o ambos: reconocimiento de voz (ASR), síntesis de voz (TTS), chat por voz, preguntas sobre grabaciones y llamadas a herramientas. Esta versión está optimizada para ejecución local en dispositivos Android y Mac sin conexión de red, mediante LiteRT-LM 0.18.1 y LiteRT 2.3.0.

La conversión cuantiza el decoder a int4 y el embedder a int8, con un contexto de 2.048 tokens, en un único archivo `.litertlm` de 1,53 GB. La salida de voz requiere además cuatro grafos LiteRT adicionales (proyección de estado oculto, depth decoder, frame embed y codec decoder) y un bucle de inferencia gestionado por la aplicación, ya que LiteRT-LM no puede alimentar embeddings directamente. El modelo está verificado únicamente en inglés y su rendimiento medido en un Galaxy S26 alcanza 40,61 tokens/s en decodificación de texto y un factor de tiempo real de 0,44 en síntesis de voz.

Su relevancia radica en que demuestra que un modelo any-to-any de audio de 2B de parámetros puede ejecutarse íntegramente en un smartphone con aceleración GPU y NPU, abriendo la puerta a asistentes de voz, transcripción y accesibilidad completamente offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de Liquid AI; la conversión usa decoder int4, embedder int8 y encoder de audio con pesos lineales fp16) |
| Parametros totales | 2B (según nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | Decoder int4, embedder int8, encoder de audio fp16; grafos de voz en fp32, int8 y AOT NPU |
| Idiomas soportados | Inglés (verificado); el modelo base declara 18 idiomas para transcripción, síntesis y traducción, y solo inglés para chat por voz |
| Licencia | lfm1.0 (other) |
| Formato de pesos | `.litertlm` (LiteRT-LM) y `.tflite` (grafos LiteRT) |

## Arquitectura y entrenamiento

No se dispone de detalles de entrenamiento del modelo base en la información proporcionada (no hay datos sobre número de tokens, composición del dataset ni si hubo RLHF o DPO). La conversión a LiteRT se realizó con litert-torch y litert-lm-builder 0.18.1, y se ejecuta con LiteRT 2.3.0. El archivo principal `.litertlm` (1.531.297.792 bytes) contiene el decoder cuantizado a int4, el embedder a int8, el encoder de audio con pesos lineales en fp16, el tokenizer (idéntico byte a byte al `tokenizer.json` del repositorio original) y la plantilla de chat.

La innovación técnica más destacable es el esquema de salida de voz: el modelo genera tokens de audio representados como 12 códigos por frame de 80 ms. Como LiteRT-LM solo alimenta token ids y no embeddings, la aplicación debe ejecutar un bucle propio con cuatro grafos: `lfm3_audio_depth_proj_r4b.tflite` (proyecta el estado oculto del decoder), `lfm3_audio_depth_pass_r4b*.tflite` (depth decoder, tres pasadas revelan los 12 códigos de un frame), `lfm3_audio_frame_embed_f32.tflite` (convierte los 12 códigos en la siguiente entrada del decoder) y `lfm3_audio_codec_decoder_f12_r4b2.tflite` (decodifica 12 frames, 0,96 s, a audio de 24 kHz). Existen variantes int8 (84,5 MB) y AOT compilada para NPU Snapdragon SM8850 (169,6 MB), además de paquetes AOT para Google Tensor G6 y CPU dinámico int8.

## Capacidades

- Reconocimiento de voz (ASR) en inglés verificado, con ventana de audio de 30 s procesada en 94,4 ms en Galaxy S26.
- Síntesis de voz (TTS) con codec de audio a 24 kHz y factor de tiempo real de 0,44 en Galaxy S26.
- Chat por voz y preguntas sobre grabaciones de audio.
- Generación de texto y razonamiento a partir de texto o voz.
- Llamadas a herramientas (tool calling) según la model card del modelo base.
- Modalidad any-to-any: entrada de texto o voz, salida de texto, voz o ambas.
- El modelo base declara 18 idiomas para transcripción, síntesis y traducción; esta conversión solo se ha verificado en inglés.
- Ejecución offline en Android y Mac, con aceleración GPU y NPU (SM8850).

## Casos de uso

- Asistente de voz offline en Android: el modelo procesa voz en entrada y genera respuestas habladas mediante el bucle de grafos LiteRT, sin conexión de red, con un factor de tiempo real de 0,44 en un Galaxy S26, lo que permite conversación fluida en movilidad.
- Transcripción de notas de voz y reuniones: el encoder de audio procesa ventanas de 30 s en 94,4 ms (3,1 ms por segundo de audio), adecuado para transcribir grabaciones largas en el propio dispositivo sin enviar datos a la nube.
- Accesibilidad para personas con discapacidad visual: la combinación de ASR y TTS permite leer en voz alta documentos o mensajes y dictar respuestas en un teléfono de gama alta con NPU.
- Preguntas sobre grabaciones (audio QA): el modelo responde a preguntas sobre el contenido de un audio, útil para búsqueda en archivos de voz o revisión de entrevistas.
- Integración en aplicaciones de mensajería con tool calling: el modelo puede invocar funciones (calendario, contactos, envío de mensajes) a partir de comandos de voz, aprovechando el soporte de llamadas a herramientas del modelo base.
- Prototipado de interfaces de voz en Mac: con 167,88 tokens/s en GPU (WebGPU) y 64,19 tokens/s en CPU, permite desarrollar y depurar aplicaciones de voz localmente antes de desplegar en Android.
- Traducción y síntesis multilingüe (con reservas): el modelo base declara 18 idiomas para transcripción, síntesis y traducción, aunque esta conversión solo está verificada en inglés, por lo que cualquier uso multilingüe requiere validación adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de inferencia en dispositivo:

| Dispositivo | Tarea | Resultado |
|---|---|---|
| Galaxy S26 (SM8850, GPU) | Texto: prefill 1.024 tokens, decode 256 tokens | Prefill 1.295,4 tokens/s, decode 40,61 tokens/s, primer token 0,81–0,82 s |
| Galaxy S26 (GPU) | Audio input: ventana de 30 s | 94,4 ms por ventana (3,1 ms por segundo de audio) |
| Galaxy S26 (app Android) | Salida de voz | 0,40 s por segundo de voz, RTF 0,44, primer audio 0,71 s |
| Pixel 8a (Tensor G3, GPU) | Texto: respuestas cortas | Decode 12,95 tokens/s, primer token 1,14 s |
| Pixel 8a (GPU) | Audio input: ventana de 30 s | 360,7 ms por ventana (12 ms por segundo de audio) |
| Pixel 8a (app Android) | Salida de voz | 0,81 s por segundo de voz, RTF 0,88, primer audio 1,50 s |
| Mac (Apple M4 Max, GPU WebGPU) | Texto: prefill 1.024, decode 256 | Prefill 3.898 tokens/s, decode 167,88 tokens/s, primer token 0,27 s |
| Mac (Apple M4 Max, CPU) | Texto: prefill 1.024, decode 256 | Prefill 354 tokens/s, decode 64,19 tokens/s, primer token 2,90 s |

## Requisitos de hardware

- VRAM/memoria: el archivo `.litertlm` ocupa 1,53 GB; los grafos de voz suman aproximadamente 1,05 GB en fp32 (o 0,62 GB usando la variante int8 del depth pass y el codec en GPU). En total, alrededor de 2,2–2,6 GB de memoria para el modo voz completo.
- GPU recomendadas: GPU integrada de Snapdragon SM8850 (Galaxy S26) y Tensor G3 (Pixel 8a) con aceleración LiteRT; Apple M4 Max con WebGPU; NPU SM8850 para el depth pass AOT.
- Cabe en GPU de consumo: sí, en móviles de gama alta (Galaxy S26, Pixel 8a) y en Mac con Apple Silicon; no se dispone de datos para GPU de escritorio NVIDIA.
- Opciones de despliegue: LiteRT-LM 0.18.1 (CPU o GPU) para texto y entrada de audio; bucle propio en la aplicación Android para salida de voz con los grafos `.tflite`; paquetes AOT precompilados para NPU SM8850, Google Tensor G6 y CPU int8 dinámico.
- Latencia y throughput: ver tabla de benchmarks; en Galaxy S26 el primer token tarda 0,81–0,82 s y el primer audio 0,71 s; en Pixel 8a, 1,14 s y 1,50 s respectivamente.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. Como referencia cualitativa, el modelo base LiquidAI/LFM3-Audio-2B es la alternativa directa (sin cuantizar y sin optimización LiteRT), pero no se han publicado métricas comparativas en esta ficha. Tampoco se dispone de comparativas con otros modelos de audio on-device (por ejemplo, familia Whisper para ASR o modelos TTS ligeros), por lo que se indica "no disponible".

## Limitaciones y advertencias

- Solo verificado en inglés: aunque el modelo base declara 18 idiomas, esta conversión no se ha validado en otros idiomas; el chat por voz del modelo base es solo inglés.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- La salida de voz no funciona solo con LiteRT-LM: requiere implementar un bucle de inferencia propio con cuatro grafos adicionales, lo que aumenta la complejidad de integración.
- El depth pass AOT para NPU solo funciona en Snapdragon SM8850; en otros dispositivos se usa la variante int8 o fp32 en CPU, con mayor latencia.
- Riesgo de alucinación en transcripción y respuestas, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Licencia lfm1.0 (other): es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial; no se detallan las restricciones en la información proporcionada.
- El repositorio ocupa 32,0 GB por los múltiples paquetes AOT y variantes de grafos; el despliegue debe seleccionar solo los archivos necesarios.
- Medido en 2026-10-29 (y salida de voz en Pixel 8a el 2026-10-31); el rendimiento puede variar con versiones de LiteRT y condiciones térmicas del dispositivo.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Licencia: https://huggingface.co/litert-community/LFM3-Audio-2B-LiteRT/blob/main/LICENSE
