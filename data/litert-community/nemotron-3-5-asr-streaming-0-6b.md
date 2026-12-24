# litert-community/nemotron-3.5-asr-streaming-0.6b

## Resumen

`litert-community/nemotron-3.5-asr-streaming-0.6b` es una conversión a LiteRT del modelo de reconocimiento automático del habla en streaming `nvidia/nemotron-3.5-asr-streaming-0.6b`. El modelo transcribe audio en fragmentos de 320 ms a medida que llegan, con una arquitectura de encoder FastConformer con caché y decoder RNN-T, y soporte para 40 locales de idioma. La conversión está pensada para ejecución en dispositivos móviles (Android) sobre CPU, GPU y NPU.

La relevancia de esta versión radica en que traslada un modelo de ASR de calidad competitiva (~2,63 % WER en un subconjunto de LibriSpeech test-clean) al ecosistema LiteRT/TFLite, con grafos exportados mediante litert-torch 0.10.0 y cuantización con ai-edge-quantizer 0.10.0 para LiteRT 2.3.0. El repositorio incluye los ficheros `.tflite` separados por backend (CPU, GPU, NPU), el frontend log-mel, el subsampling, el decoder RNN-T y un runner de línea de comandos para Android.

El modelo base tiene 0,6 B de parámetros y mantiene el diseño de streaming con lookahead 3, donde las cachés de atención y convolución entran y salen del grafo para que el host gestione el estado entre fragmentos. Esta versión es cuantizada y su licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer cache-aware (24 capas) con decoder RNN-T y language prompt |
| Parametros totales | 0,6 B (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Streaming por fragmentos de 320 ms (5.120 muestras a 16 kHz), 4 frames de encoder por fragmento; cachés de 56 frames de claves/valores por capa |
| Tipos de cuantizacion | float16 (conformer), float32 (conformer y decoder), int8 con escala por canal de salida (decoder RNN-T) |
| Idiomas soportados | 40 locales: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | TFLite (`.tflite`), tokenizer.json, processor_config.json |

## Arquitectura y entrenamiento

El modelo base es un encoder FastConformer con caché para streaming, acoplado a un decoder RNN-T y un language prompt que permite condicionar la transcripción por locale de idioma (el `prompt_dictionary` de `processor_config.json` asigna un id de prompt a cada locale). La conversión mantiene el diseño de streaming con lookahead 3: cada fragmento aporta 5.120 muestras nuevas (320 ms) y produce 4 frames de encoder.

La cadena de inferencia es: audio 16 kHz mono → fragmentos de 320 ms → mel → pre (subsampling 8× con tres cachés de convolución) → conformer (cachés de atención y convolución como entradas y salidas) → RNN-T greedy → texto. Las cachés del conformer son `k_cache` y `v_cache` de forma [24, 8, 56, 128] y `conv_cache` de forma [24, 1024, 8], más una máscara `neg_mask` de [1, 1, 4, 60]. Los grafos son módulos PyTorch que leen los pesos del checkpoint (sin NeMo) y se exportaron con litert-torch. Para el conformer en float16, las entradas de LayerNorm se reescalan para evitar desbordamiento y las matmuls de posición relativa se escriben como capas fully connected para que XNNPACK ejecute la aritmética en float16. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en streaming con fragmentos de 320 ms y lookahead 3.
- Transcripción en 40 locales de idioma, incluyendo inglés, español, alemán, francés, italiano, árabe, japonés, coreano, portugués, ruso, hindi, chino, vietnamita, hebreo, neerlandés y varios idiomas europeos.
- Condicionamiento por idioma mediante language prompt (ids por locale).
- Decodificación greedy RNN-T con tokenizer propio.
- Ejecución en Android sobre CPU, GPU y NPU mediante LiteRT 2.3.0.
- Soporte de cachés de estado explícitas para procesamiento incremental de audio.
- No disponible información sobre tool calling, agentes, visión o audio más allá del ASR.

## Casos de uso

- Dictado en aplicaciones móviles: el modelo transcribe audio en fragmentos de 320 ms con latencia mediana de 25,4 ms en NPU de Galaxy S26, adecuado para entrada de voz en tiempo real en Android.
- Subtitulado en directo en dispositivos: al procesar streaming con lookahead 3, puede generar subtítulos con un retardo acotado sobre audio de micrófono.
- Asistentes de voz offline: la ejecución local en CPU/GPU/NPU con ficheros de 1,2–1,3 GB permite transcripción sin conexión en 40 locales.
- Transcripción de reuniones en movilidad: el estado de caché permite procesar audio continuo sin reprocesar el historial completo.
- Aplicaciones de accesibilidad: reconocimiento de voz en tiempo real para personas con discapacidad motriz, ejecutado en el propio dispositivo.
- Anotación de audio en campo: con el runner de línea de comandos para Android (`nemotron_stream_runner.cc`), se puede transcribir audio grabado en dispositivos sin servidor.
- Integración en pipelines de transcripción multilingüe: el language prompt por locale permite seleccionar el idioma destino sin cambiar de modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER en subconjunto de 655 utterances de LibriSpeech test-clean (criterio Open ASR Leaderboard), NPU Galaxy S26 | 2,630 % |
| WER de referencia float32 PyTorch del modelo original | 2,638 % |
| Latencia mediana por fragmento en Galaxy S26 (NPU, float16) | 25,4 ms |
| Latencia mediana por fragmento en Galaxy S26 (GPU) | 73,3 ms |
| Latencia mediana por fragmento en Galaxy S26 (CPU, float16) | 40,2 ms |
| Latencia mediana por fragmento en Pixel 11 Pro (CPU) | 70,3 ms |
| Medianas sobre 655 utterances (NPU, GPU, CPU f16, Pixel CPU a 5 hilos) | 27,0 / 63,4 / 64,7 / 111,4 ms |

Las medidas de latencia corresponden a ejecuciones cortas de 10 a 25 utterances (medidas el 2026-11-02 y 2026-11-03) y a las medianas sobre 655 utterances con LiteRT 2.3.0 C API. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según configuración:
  - CPU de móvil: `mel` + `pre` + `conformer_f16_cpu` + `decoder_i8` ≈ 1,26 GB.
  - NPU: `mel` + `conformer_pre_f16` + `decoder_i8` ≈ 1,22 GB.
  - GPU: `mel` + `pre` + `conformer_f16` + `decoder_f32` ≈ 1,30 GB.
  - Escritorio (ejemplo Python): `mel` + `pre` + `conformer_f32` + `decoder_f32` ≈ 2,46 GB.
- GPU recomendadas: no se especifican modelos de GPU de escritorio; el diseño está orientado a NPU/GPU/CPU de dispositivos Android (Galaxy S26, Pixel 11 Pro).
- Cabe en GPU consumer: no disponible información específica; el tamaño de los ficheros (1,2–2,5 GB) sugiere que podría ejecutarse en GPUs consumer con suficiente memoria, pero no se confirma en la documentación.
- Opciones de despliegue: LiteRT 2.3.0 C API con el runner de Android incluido (`nemotron_stream_runner.cc`, `build_android.sh`); ejemplo Python para escritorio. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencias medianas por fragmento de 25,4 ms (NPU), 40,2 ms (CPU f16), 70,3 ms (Pixel CPU) y 73,3 ms (GPU) en Galaxy S26; medianas sobre 655 utterances de 27,0 / 63,4 / 64,7 / 111,4 ms. No se proporciona throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| litert-community/nemotron-3.5-asr-streaming-0.6b | 0,6 B | Streaming 320 ms, lookahead 3 | WER 2,630 % (LibriSpeech test-clean subset, NPU) | OpenMDW 1.1 | Hugging Face, TFLite |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6 B | Streaming 320 ms, lookahead 3 | WER 2,638 % (float32 PyTorch) | OpenMDW 1.1 | Hugging Face |
| Otras alternativas de ASR streaming | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo es una conversión cuantizada; los resultados de latencia y WER corresponden exclusivamente a los ficheros `.tflite` de este repositorio ejecutados con LiteRT 2.3.0 C API, no a LiteRT-LM ni a otras conversiones.
- El bucle del snippet de transformers de la model card original se detiene antes del último fragmento parcial del audio; en esta conversión se añaden 5.520 muestras de ceros para procesar el final, lo que debe tenerse en cuenta al integrar.
- Riesgo de alucinación y sesgos: no se proporciona información específica sobre sesgos conocidos ni tasas de alucinación.
- La licencia OpenMDW 1.1 debe revisarse para uso comercial; no se detallan restricciones concretas en la información disponible.
- El soporte de idiomas se limita a los 40 locales listados; no se garantiza cobertura fuera de ellos.
- No se documentan capacidades de puntuación, diarización ni timestamps.
- Las latencias publicadas corresponden a dispositivos concretos (Galaxy S26, Pixel 11 Pro) y pueden variar en otros hardware.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/nemotron-3.5-asr-streaming-0.6b
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia OpenMDW 1.1: fichero `LICENSE` en el repositorio
- Runner Android y script de build: `nemotron_stream_runner.cc`, `build_android.sh` en el repositorio
