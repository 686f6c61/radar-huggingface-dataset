# litert-community/parakeet-redux

## Resumen

parakeet-redux for LiteRT es una conversión del modelo de reconocimiento automático de voz `moondream/parakeet-redux` (a su vez basado en `nvidia/parakeet-tdt-0.6b-v3` con un encoder ternario) a LiteRT/TFLite, publicada por la comunidad `litert-community`. El objetivo es ejecutar transcripción de voz a texto en un teléfono Android, aprovechando los backends CPU, GPU y NPU que ofrece LiteRT.

El modelo transcribe audio de 16 kHz mono en 25 idiomas europeos (incluido el español) y, según la model card, alcanza 99× tiempo real en la NPU de un Galaxy S26, 52× en GPU y 29× en CPU, con una tasa de error de palabra del 1,977 % en LibriSpeech test-clean (frente al 1,968 % de la ejecución float32 en PyTorch). La conversión utiliza `litert-torch` 0.9.4 y `ai-edge-quantizer` 0.10.0, y el repositorio ocupa 4,8 GB con variantes de encoder para ventanas de 10, 20 y 30 segundos en 4 bits y float16.

La arquitectura subyacente es un encoder Transformer con pesos ternarios (−1, 0, +1) y un decodificador TDT (Token-and-Duration Transducer), un enfoque común en modelos de ASR de NVIDIA. Es relevante porque demuestra que un modelo de 0,6B de parámetros puede ejecutarse en tiempo real en hardware consumer Android mediante cuantización agresiva y aceleración NPU, con pérdida de precisión mínima respecto a la referencia float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Transformer con pesos ternarios + decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | ~0,6B (según base `parakeet-tdt-0.6b-v3`; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 30 s de audio (479.840 muestras a 16 kHz); no es un modelo de texto con contexto token-based |
| Tipos de cuantizacion | i4 (4 bits con escala por 128 pesos; 240 de 264 capas lineales ternarias), f16 (float16), i8 (decodificador) |
| Idiomas soportados | en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt (25 idiomas) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | TFLite (`.tflite`); tokenizer en `tokenizer.json`; runner en C++ |

## Arquitectura y entrenamiento

El modelo es una conversión de `moondream/parakeet-redux`, que a su vez deriva de `nvidia/parakeet-tdt-0.6b-v3` con un encoder cuyos pesos son ternarios (−1, 0 o +1). El encoder procesa características log-mel (128 bins Slaney, STFT de 512 puntos, ventana Hann de 400 muestras, hop 160) y produce una secuencia de embeddings de 640 dimensiones. De las 264 capas lineales, 240 son ternarias y se han cuantizado a enteros de 4 bits con una escala por cada 128 pesos; las 24 proyecciones de posición relativa se pliegan en constantes float32 junto con la tabla de posiciones.

El decodificador TDT se compone de una red de predicción (`predict`, estado h/c de 640 dimensiones) y una red conjunta (`joint`) que emite 8.198 logits: 8.193 tokens (8.192 = blank) más 5 logits de duración (0–4 frames). La decodificación es greedy con arg-max de token y duración, y se detiene al llegar al último frame válido o a los 3.750 pasos. El modelo base fue entrenado originalmente por NVIDIA; no se dispone de información detallada sobre el número de tokens de entrenamiento, composición del dataset ni si se usó RLHF/DPO en esta conversión de la model card.

## Capacidades

- Transcripción automática de voz a texto en 25 idiomas europeos, con soporte nativo de español.
- Procesamiento por ventanas de hasta 30 segundos con bucketing automático (gráficos de 10, 20 y 30 s para evitar trabajo de padding).
- Ejecución en CPU, GPU y NPU de dispositivos Android mediante LiteRT 2.3.0.
- Decodificación TDT greedy en el host (C++) con cuantización int8 del decodificador.
- Front-end de extracción de características log-mel incluido como grafo TFLite independiente.
- Tokenizador compatible byte a byte con el de `nvidia/parakeet-tdt-0.6b-v3` (`tokenizer.json`).
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- No incluye detección de actividad de voz (pausa): los cortes son fijos a 30 s.

## Casos de uso

- Transcripción de audio en dispositivos Android sin conexión: el modelo se ejecuta completamente en el dispositivo con LiteRT y los gráficos TFLite, con 99× tiempo real en NPU de gama alta.
- Grabación de reuniones o notas de voz en apps móviles: ventanas de 30 s con bucketing de 10/20/30 s permiten transcribir en streaming por bloques sin enviar audio a servidores.
- Subtitulado y transcripción en directo de contenido en español, francés, alemán, etc.: el soporte de 25 idiomas cubre la mayoría de lenguas europeas con un único modelo.
- Integración en pipelines de accesibilidad: reconocimiento de voz para personas con discapacidad motora u otras necesidades, ejecutado localmente para preservar la privacidad.
- Procesamiento por lotes de archivos WAV en servidores con CPU (variante `i4`, 1,14 GB total): el runner C++ acepta un índice de archivos y transcribe un directorio completo, útil para transcripciones masivas.
- Reconocimiento de comandos de voz en aplicaciones de campo: la baja latencia (29×–99× tiempo real) permite respuestas interactivas incluso en CPU.
- Evaluación de modelos ASR en entornos de investigación con restricciones de GPU: la variante `i4` cabe en CPU y permite reproducir resultados con 1,977 % WER en LibriSpeech test-clean sin GPU.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| LibriSpeech test-clean (WER) | 1,977 % (NPU) | 655 utterances, LiteRT 2.3.0, Galaxy S26, 2026-10-21 |
| LibriSpeech test-clean (WER) | 1,968 % (referencia float32 PyTorch) | Mismas ventanas |
| Velocidad (NPU) | 99× tiempo real | Galaxy S26 |
| Velocidad (GPU) | 52× tiempo real | Galaxy S26 |
| Velocidad (CPU) | 29× tiempo real | Galaxy S26 |

No se han publicado resultados de MINDS-14, Common Voice u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: 1,14 GB en total con el set `i4` (encoder + mel + decoder) para CPU; 3,68 GB con el set `f16` (encoder + mel + decoder) para GPU/NPU.
- GPU recomendadas: no especificadas por el autor; orientado a móviles con GPU/NPU Android (Galaxy S26 como referencia). En escritorio, puede ejecutarse vía LiteRT C API en CPU.
- Cabe en GPU consumer: sí, los gráficos `f16` (1,19 GB para 10 s) caben en GPUs de portátil; la variante `i4` (345 MB para 10 s) cabe ampliamente.
- Opciones de despliegue: LiteRT (TFLite) con runners C++ (`redux_asr_runner_b.cc`), `build_android.sh` para Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a ASR).
- Latencia y throughput: 99× tiempo real en NPU, 52× en GPU, 29× en CPU (Galaxy S26, LiteRT 2.3.0).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/parakeet-redux | ~0,6B | Ventanas de 30 s de audio | 1,977 % WER en LibriSpeech test-clean | CC-BY-4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6B | Ventanas de audio (longitud no indicada) | Base del anterior; rendimiento de referencia float32 | No disponible en la información | Hugging Face |
| moondream/parakeet-redux | ~0,6B (encoder ternario) | Ventanas de audio | Base de la conversión LiteRT | No disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El modelo es una conversión cuantizada: la precisión puede degradarse ligeramente respecto a float32 en dominios distintos de LibriSpeech (comprobado solo en test-clean).
- No tiene cabeza de detección de actividad de voz convertida: el audio largo se corta a los 30 s sin respetar pausas, por lo que palabras que crucen un corte pueden perderse o dividirse.
- El bucket de ventana más corta no implica menor error: en float32 los gráficos de 10/20/30 s dieron los mismos tokens en el subconjunto de 82 utterances, pero no hay garantía en otros datos.
- La decodificación es greedy con arg-max: no hay búsqueda en haz ni re-scoring, lo que puede limitar la precisión en audio ruidoso.
- Licencia CC-BY-4.0: permite uso comercial con atribución; revisar los términos de atribución exigidos.
- No se indica el tamaño exacto del modelo base ni la composición del dataset de entrenamiento; el uso en producción en idiomas distintos de los 25 listados no está soportado.
- El ID de token 3 (`<|endoftext|>`) no está marcado como especial en `tokenizer.json`, lo que podría imprimir ese literal si una ventana termina en ese token (no ocurrió en las pruebas del autor).
- Soporte de ejecución limitado a LiteRT/TFLite: no hay integración con frameworks de servidor estándar como vLLM o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/parakeet-redux
- Modelo base: https://huggingface.co/moondream/parakeet-redux
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
