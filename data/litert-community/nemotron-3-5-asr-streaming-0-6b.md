# litert-community/nemotron-3.5-asr-streaming-0.6b

## Resumen

El modelo `litert-community/nemotron-3.5-asr-streaming-0.6b` es una conversión a LiteRT (formato `.tflite`) del modelo `nvidia/nemotron-3.5-asr-streaming-0.6b` de NVIDIA, un sistema de reconocimiento automático del habla (ASR) en streaming. Lo mantiene la comunidad litert-community usando `litert-torch 0.10.0` y `ai-edge-quantizer 0.10.0` para LiteRT 2.3.0, y está orientado a la ejecución en dispositivos Android con aceleración por NPU, GPU y CPU.

El modelo transcribe audio en fragmentos de 320 ms conforme llegan, mediante un codificador FastConformer con caches y un decodificador RNN-T con prompt de idioma. Con 0,6 mil millones de parámetros, soporta 40 configuraciones de idioma, lo que lo hace relevante para aplicaciones de dictado y transcripción en tiempo real directamente en el dispositivo móvil, sin necesidad de enviar audio a servidores externos.

Según la model card, en un subconjunto de 655 utterances de LibriSpeech test-clean, el modelo en NPU de un Galaxy S26 logra un error de palabra (WER) del 2,630 %, prácticamente idéntico al 2,638 % del modelo original en PyTorch float32, con una mediana de 27,0 ms por fragmento sobre ese conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con caches de streaming (24 capas) + decodificador RNN-T (red de predicción y red conjunta) + prompt de idioma |
| Parametros totales | ~0,6 mil millones (segun el nombre del modelo; no se desglosa el reparto exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de streaming por fragmentos de 320 ms (4,040 muestras iniciales + 5,120 muestras nuevas por fragmento); caches de atencion de 56 marcos por capa |
| Tipos de cuantizacion | Peso float16 con reescalado de LayerNorm (conformer NPU/GPU/CPU), float32 (conformer y decoder para desktop), int8 con una escala por canal de salida (decoder) |
| Idiomas soportados | 40 configuraciones de idioma: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | openmdw-1.1 (OpenMDW License Agreement version 1.1) |
| Formato de pesos | `.tflite` (LiteRT); tokenizer en JSON |

## Arquitectura y entrenamiento

El modelo original de NVIDIA es un codificador FastConformer cache-aware con decodificador RNN-T y prompt de idioma. La conversión mantiene el diseño de streaming con lookahead 3 (fragmentos de 320 ms): el particionado y los caches siguen la generación en streaming de `Nemotron3_5AsrForRNNT` de la librería `transformers`, y cada cache es una entrada y salida del grafo, de modo que el host transporta el estado de un fragmento al siguiente.

El pipeline de inferencia es: audio mono a 16 kHz, fragmentado en bloques de 320 ms, front-end log-mel, submuestreo 8x con tres caches de convolución, conformer de 24 capas con caches de atencion y convolución, decodificación RNN-T voraz y conversión de tokens a texto. Los grafos son módulos PyTorch que leen los pesos del checkpoint (sin NeMo) y se exportaron con `litert-torch`. La versión float16 reescala las entradas de LayerNorm para evitar desbordamientos y reescribe las matrices de posición relativa como capas totalmente conectadas para que XNNPACK ejecute la aritmética en float16. La model card no detalla los datos de entrenamiento (número de tokens, composición del dataset en el original, ni si hubo RLHF/DPO).

## Capacidades

- Reconocimiento automático del habla en streaming: transcribe audio conforme llega, en fragmentos de 320 ms con lookahead 3.
- Soporte multilingüe: 40 configuraciones de idioma, seleccionables mediante el prompt de idioma definido en `prompt_dictionary` de `processor_config.json`.
- Decodificación RNN-T voraz con red de predicción y red conjunta.
- Ejecución en dispositivo con tres backends: NPU, GPU y CPU, con grafos `.tflite` específicos para cada uno.
- Gestión explícita de estado entre fragmentos: caches de atención (56 marcos por capa, 24 capas), caches de convolución y máscara `neg_mask` pasadas como entradas y salidas.
- Tokenización y postprocesado en host mediante `tokenizer.json` y el script `rnnt_text.py`.
- Runner de línea de comandos para Android (`nemotron_stream_runner.cc`) con la API C de LiteRT.
- No incluye, según la información disponible, capacidades de visión, audio más allá del reconocimiento, tool calling ni razonamiento multi-paso.

## Casos de uso

- **Dictado en el móvil sin conexión**: el modelo procesa audio en bloques de 320 ms con latencias medianas de 27 a 65 ms por fragmento según backend, adecuado para una experiencia de dictado en tiempo real en un teléfono Android.
- **Subtitulado en directo de reuniones o clases**: la transcripción incremental de audio mono a 16 kHz permite generar subtítulos al vuelo con un retraso asociado al lookahead de 3 fragmentos.
- **Transcripción multilingüe en aplicaciones de viaje o atención presencial**: el prompt de idioma permite cambiar entre las 40 configuraciones de idioma soportadas, cubriendo conversaciones en español, inglés, alemán, japonés y demás sin salir del dispositivo.
- **Asistentes de voz integrados en apps Android**: la ejecución en NPU deja la CPU libre para el resto de la aplicación y evita el envío de audio a la nube, lo que simplifica el cumplimiento de privacidad.
- **Accesibilidad para personas con discapacidad auditiva**: transcripción en directo de conversaciones cara a cara con latencia de decenas de milisegundos por fragmento.
- **Notas de voz en apps de productividad**: transcripción continua de grabaciones en segundo plano usando la variante CPU (1,26 GB de grafos) cuando no hay NPU disponible.
- **Prototipado rápido en escritorio**: la variante float32 con el ejemplo en Python (2,46 GB) permite validar y depurar el flujo completo sin un dispositivo Android.

## Benchmarks y rendimiento

La model card reporta resultados de WER sobre un subconjunto de 655 utterances de LibriSpeech test-clean, puntuado igual que el Open ASR Leaderboard:

| Metrica | Valor |
|---|---|
| WER en NPU (Galaxy S26) | 2,630 % |
| WER del original en PyTorch float32 | 2,638 % |

Latencia por fragmento (mediana, en ms) sobre el Galaxy S26:

| Backend | Series cortas (10–25 utterances) | Serie completa (655 utterances) |
|---|---|---|
| NPU | 25,4 | 27,0 |
| GPU | 73,3 | 63,4 |
| CPU (float16) | 40,2 | 64,7 |

Las mediciones son del 2026-11-02 y 2026-11-03, ejecutando los ficheros `.tflite` de este repositorio con la API C de LiteRT 2.3.0. No hay otros benchmarks publicados en la información disponible.

## Requisitos de hardware

- **Tamaño en memoria de los grafos**: la combinación para CPU de móvil (`mel`, `pre`, `conformer_f16_cpu`, `decoder_i8`) suma 1,26 GB; la de NPU (`mel`, `conformer_pre_f16`, `decoder_i8`) 1,22 GB; la de GPU (`mel`, `pre`, `conformer_f16`, `decoder_f32`) 1,30 GB; la de escritorio en Python (`mel`, `pre`, `conformer_f32`, `decoder_f32`) 2,46 GB.
- **Aceleradores**: el modelo incluye variantes específicas para NPU, GPU y CPU; las latencias reportadas se midieron en un dispositivo Galaxy S26.
- **GPU de escritorio**: no se reportan requisitos ni latencias para GPUs de escritorio como A100, H100 o RTX 4090 en la información disponible.
- **Despliegue**: LiteRT 2.3.0 usando la API C en Android (runner incluido `nemotron_stream_runner.cc` con `build_android.sh`) o el ejemplo en Python para escritorio. No se menciona soporte con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: mediana de 25,4–27,0 ms por fragmento de 320 ms en NPU, 63,4–73,3 ms en GPU y 40,2–64,7 ms en CPU, según series cortas o completas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/nemotron-3.5-asr-streaming-0.6b (este) | ~0,6B | Streaming 320 ms por fragmento | 2,630 % WER (NPU) en subconjunto LibriSpeech test-clean; 27,0 ms/fragmento | openmdw-1.1 | Hugging Face, LiteRT |
| nvidia/nemotron-3.5-asr-streaming-0.6b | ~0,6B | Streaming (lookahead 3) | 2,638 % WER en PyTorch float32 | openmdw-1.1 | Hugging Face, pesos del original |
| Otros modelos ASR de ~0,6B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de benchmarks de otros modelos ASR comparables (por ejemplo, Whisper o Conformer de tamaño similar) para completar la comparativa.

## Limitaciones y advertencias

- Es una conversión cuantizada del modelo original de NVIDIA; los resultados de WER reportados corresponden a un subconjunto de 655 utterances de LibriSpeech test-clean en inglés, no a los 40 idiomas declarados.
- Las latencias reportadas son específicas del Galaxy S26 (2026-11-02/03) y de la API C de LiteRT 2.3.0; no se trasladan a otros dispositivos ni a LiteRT-LM u otras conversiones.
- El bucle del snippet de `transformers` de la model card original detiene la decodificación antes del último fragmento parcial; la conversión añade 5.520 muestras de ceros al final del audio para cubrir ese tramo, lo que hay que replicar en cualquier integración. En concreto, el bucle se detiene antes del último fragmento parcial y, sin el relleno de ceros, el final del audio no se transcribe.
- La licencia es `openmdw-1.1` (categoría `other` en Hugging Face); deben revisarse las condiciones de uso comercial del archivo `LICENSE` antes de integrar el modelo en producto.
- La model card no detalla sesgos, composición del dataset de entrenamiento ni datos sobre alucinación; no hay evidencia publicada en la información disponible.
- El repositorio pesa 6,1 GB por contener múltiples variantes del conformer (float16 y float32 para distintos backends, además del decoder); no es necesario desplegar todos los ficheros en el dispositivo.
- El modelo de decodificación RNN-T voraz no admite historial de frases ni revisión lingüística posterior en el propio grafo; se aplica en el host mediante `rnnt_text.py`.

## Enlaces

- [Hugging Face: litert-community/nemotron-3.5-asr-streaming-0.6b](https://huggingface.co/litert-community/nemotron-3.5-asr-streaming-0.6b)
- [Hugging Face: modelo base nvidia/nemotron-3.5-asr-streaming-0.6b](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b)
- Ficheros del repositorio: `nemotron_asr_mel.tflite`, `nemotron_asr_pre.tflite`, `nemotron_asr_conformer_f16_cpu.tflite`, `nemotron_asr_conformer_pre_f16.tflite`, `nemotron_asr_conformer_f16.tflite`, `nemotron_asr_conformer_f32.tflite`, `nemotron_asr_decoder_i8.tflite`, `nemotron_asr_decoder_f32.tflite`, `tokenizer.json`, `processor_config.json`, `nemotron_stream_runner.cc`, `build_android.sh`, `rnnt_text.py`, `LICENSE` (todos en la página de Hugging Face del repositorio)
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios ni demos.
