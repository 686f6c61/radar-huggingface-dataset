# CoreEpoch/cohere-transcribe-2.0-nano-kenosis

## Resumen

Cohere Transcribe 2.0 Nano Kenosis es una versión cuantizada y optimizada para CPU del modelo de reconocimiento automático del habla (ASR) Cohere Transcribe 2.0 Nano de Cohere Labs, un modelo de 450 millones de parámetros que cubre 14 idiomas. Lo publica CoreEpoch, que parte del export ONNX en FP32 de Ilya Stupakov (Apache-2.0) y lo recuantiza sin reentrenamiento para reducir el tamaño de los pesos y acelerar la inferencia en CPU.

El paquete ocupa 0,4 GB en el repositorio (448,6 MB de pesos) frente a los 1.830,4 MB del export FP32 original, y mantiene el error de palabra (WER) prácticamente intacto en LibriSpeech. Se integra directamente con `onnx-asr` (versión 0.14.0 o superior) sobre ONNX Runtime y puede ejecutarse también con OpenVINO sin cambios en las entradas y salidas del modelo.

Es relevante para despliegues en el borde y en entornos sin GPU: un clip de 16,84 segundos se transcribe en 489,9 ms con 4 hilos en un Intel Core i5-13420H, es decir, 34,4 veces más rápido que en tiempo real con un modelo de solo 448,6 MB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ASR neural en dos componentes ONNX: encoder (con cabezas de timestamps) y decoder secuencial; arquitectura interna no detallada en la información disponible |
| Parámetros totales | 450 M (según la model card del modelo base) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Cuantización propietaria "Kenosis" aplicada al export FP32; no se detalla el esquema numérico exacto |
| Idiomas soportados | 14: ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder-model.onnx` de 392.451.470 B y `decoder-model.onnx` de 56.113.762 B), más `config.json`, `vocab.txt` y `alignment.json` (0,74 MB adicionales) |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de CohereLabs/cohere-transcribe-2.0-nano, un sistema ASR de 450 M de parámetros con pipeline `automatic-speech-recognition`. El export a ONNX separa el modelo en un encoder que recibe `audio_signal` y `length` (conservando las cabezas de timestamps) y un decoder que recibe `input_ids`, `encoder_embeddings`, `encoder_mask` y `decoder_mems`. No se proporciona información sobre la arquitectura interna del transformer subyacente, la composición del dataset de entrenamiento original ni si hubo etapas de RLHF o DPO.

La conversión Kenosis no implica reentrenamiento: se calibra sobre 32 locuciones disjuntas de LibriSpeech `validation.clean` (dataset `openslr/librispeech_asr`, CC BY 4.0) y se aplica una cuantización que reduce los pesos de 1.830,4 MB a 448,6 MB. Los ficheros `config.json`, `vocab.txt`, `alignment.json` y `LICENSE` se redistribuyen sin modificar desde el export de `istupakov/cohere-transcribe-2.0-nano-onnx`. El modelo conserva la compatibilidad de entrada y salida con el original, lo que permite ejecutarlo en ONNX Runtime y en OpenVINO con el mismo código.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Selección explícita de idioma en la inferencia mediante el parámetro `language` (por ejemplo, `language="en"`).
- Modo de transcripción literal o no literal mediante el parámetro `verbatim` (`verbatim=False` en el ejemplo de la model card).
- Generación de timestamps: el encoder conserva las cabezas de timestamps, y el repositorio incluye `alignment.json` para el alineamiento temporal.
- Decodificación greedy compatible con `whisper-normalizer` para la evaluación de WER.
- Inferencia optimizada para CPU (AVX2 y AVX-VNNI) en ONNX Runtime y OpenVINO.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni visión.

## Casos de uso

- Subtitulado y transcripción de vídeo en servidores sin GPU: con 34,4 veces tiempo real en 4 hilos de un Core i5-13420H, un servidor de CPU puede transcribir horas de audio en minutos y generar timestamps gracias a las cabezas de timestamps y `alignment.json`.
- Aplicaciones de escritorio y herramientas de accesibilidad: el paquete de 448,6 MB y la dependencia única `onnx-asr` permiten dictado por voz y transcripción local en equipos modestos sin enviar audio a la nube.
- Procesamiento por lotes de archivos de audio en el borde (grabadoras, dispositivos IoT): la inferencia en CPU con AVX2 y una huella de 0,4 GB encaja en dispositivos con recursos limitados.
- Transcripción multilingüe de reuniones y llamadas: el soporte de 14 idiomas y la selección explícita de idioma permiten atender equipos internacionales con un solo modelo desplegado.
- Evaluación e investigación en ASR: el repositorio publica hashes SHA-256 verificables de todos los ficheros y una comparativa reproducible frente al FP32 original, INT8 y cuantizaciones Q4/Q4F16 en ONNX Runtime y OpenVINO.
- Integración en pipelines de audio mediante `onnx-asr`: la API `onnx_asr.load_model(...)` y el método `recognize()` permiten incorporar la transcripción a flujos de procesamiento de datos existentes con pocas líneas de código.
- Despliegue portable con OpenVINO: los mismos dos ficheros `.onnx` se compilan con `openvino.Core().compile_model(..., "CPU")`, útil en infraestructura Intel con OpenVINO ya instalado.

## Benchmarks y rendimiento

Calidad: WER (menor es mejor) con `whisper-normalizer`, decodificación greedy y modo clean sobre 200 clips de LibriSpeech en inglés (100 de `test.clean` y 100 de `test.other`). Donde ONNX Runtime y OpenVINO difieren, se muestran ambos como ORT / OV.

| Modelo | WER test.clean | WER test.other | Tamaño |
|---|---:|---:|---:|
| Original (`onnx-asr` FP32) | 1,33% | 3,41% | 1.830,4 MB |
| **Kenosis** | **1,50% / 1,45%** | **3,46% / 3,41%** | **448,6 MB** |
| `onnx-asr` INT8 | 1,24% | 3,50% / 3,46% | 488,6 MB |
| `onnx-community` Q4 | 1,37% | 3,27% / 3,37% | 543,8 MB |
| `onnx-community` Q4F16 | 1,37% | 3,27% / 3,41% | 372,7 MB |

Velocidad: tiempo mediano extremo a extremo para un clip de 16,84 segundos de LibriSpeech en un Intel Core i5-13420H (AVX2 y AVX-VNNI), con ONNX Runtime 1.32.0 y OpenVINO 2026.5.1. Entre paréntesis, múltiplos del tiempo real (RT, mayor es más rápido).

| Runtime | Modelo | 1 hilo | 4 hilos |
|---|---|---:|---:|
| ONNX Runtime | Original (`onnx-asr` FP32) | 2.468,4 ms (6,8x) | 1.095,7 ms (15,4x) |
| ONNX Runtime | **Kenosis** | **943,5 ms (17,8x)** | **489,9 ms (34,4x)** |
| ONNX Runtime | `onnx-asr` INT8 | 1.470,7 ms (11,5x) | 747,0 ms (22,5x) |
| ONNX Runtime | `onnx-community` Q4 | 3.292,7 ms (5,1x) | 1.035,4 ms (16,3x) |
| ONNX Runtime | `onnx-community` Q4F16 | 3.405,2 ms (4,9x) | 1.083,8 ms (15,5x) |
| OpenVINO | Original (`onnx-asr` FP32) | 2.494,9 ms (6,7x) | 1.052,2 ms (16,0x) |
| OpenVINO | **Kenosis** | **1.017,7 ms (16,5x)** | **515,6 ms (32,7x)** |
| OpenVINO | `onnx-community` Q4F16 | 1.370,0 ms (12,3x) | 660,1 ms (25,5x) |
| OpenVINO | `onnx-community` Q4 | 1.333,6 ms (12,6x) | 662,4 ms (25,4x) |
| OpenVINO | `onnx-asr` INT8 | 2.673,9 ms (6,3x) | 1.204,8 ms (14,0x) |

En resumen, Kenosis es aproximadamente 2,2 veces más rápido que el FP32 original en ONNX Runtime con 4 hilos y 2 veces más rápido que INT8, con un WER ligeramente superior al original en `test.clean` (1,50% frente a 1,33%) y virtualmente idéntico en `test.other` con OpenVINO (3,41% frente a 3,41%).

## Requisitos de hardware

- VRAM estimada: no aplica en modo CPU; en GPU, el tamaño de pesos es de 448,6 MB (menos de 1 GB de VRAM en cuantización de 8 bits), aunque no se publican requisitos oficiales de GPU.
- GPU recomendadas: no hay datos de rendimiento en GPU; el modelo está optimizado y evaluado para CPU.
- Cabe en cualquier CPU de consumo; la medición publicada usa un Intel Core i5-13420H de gama de entrada con AVX2 y AVX-VNNI. No hay GPU de consumo evaluada.
- Opciones de despliegue: `onnx-asr` >= 0.14.0 sobre ONNX Runtime (CPU) o compilación directa con OpenVINO (`openvino.Core().compile_model(..., "CPU")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 943,5 ms (17,8x RT) con 1 hilo y 489,9 ms (34,4x RT) con 4 hilos en ONNX Runtime para un clip de 16,84 s; 1.017,7 ms (16,5x RT) y 515,6 ms (32,7x RT) respectivamente en OpenVINO.

## Comparativa con modelos similares

No hay datos de benchmarks de otros modelos ASR externos en la información disponible. La siguiente tabla compara con las variantes del mismo modelo base evaluadas en la model card.

| Modelo | Parámetros | Tamaño de pesos | WER test.clean / test.other | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Cohere Transcribe 2.0 Nano original (FP32 ONNX) | 450 M | 1.830,4 MB | 1,33% / 3,41% | Apache-2.0 | `istupakov/cohere-transcribe-2.0-nano-onnx` |
| **Kenosis** | 450 M | 448,6 MB | 1,50% / 3,46% (1,45% / 3,41% en OV) | Apache-2.0 | `CoreEpoch/cohere-transcribe-2.0-nano-kenosis` |
| `onnx-asr` INT8 | 450 M | 488,6 MB | 1,24% / 3,50% | Apache-2.0 | export de `onnx-asr` |
| `onnx-community` Q4 | 450 M | 543,8 MB | 1,37% / 3,27% | no disponible | repositorio `onnx-community` |
| `onnx-community` Q4F16 | 450 M | 372,7 MB | 1,37% / 3,27% | no disponible | repositorio `onnx-community` |

No se ha encontrado información sobre modelos ASR de otros fabricantes comparables en la información proporcionada.

## Limitaciones y advertencias

- El WER del modelo se ha medido únicamente en inglés sobre LibriSpeech; no hay datos de precisión publicados para los otros 13 idiomas declarados.
- La cuantización introduce una degradación pequeña pero medible: el WER en `test.clean` pasa de 1,33% (FP32) a 1,50% (Kenosis en ONNX Runtime).
- La calibración se hizo con 32 locuciones de LibriSpeech `validation.clean`; no se documenta su robustez frente a audio con ruido, música, acentos no nativos o habla espontánea fuera del dominio de LibriSpeech.
- El modelo es un derivado cuantizado de terceros; no se documentan análisis de sesgos demográficos o lingüísticos.
- Riesgo de alucinación: no evaluado en la información disponible, pero como todo modelo ASR puede generar transcripciones plausibles en audio ininteligible.
- Licencia Apache-2.0: permite uso comercial con atribución; los ficheros `LICENSE` y `NOTICE` se distribuyen en el repositorio y deben conservarse.
- La optimización CPU está orientada a ISA AVX2 y AVX-VNNI; en CPU sin estas extensiones el rendimiento y la compatibilidad de la cuantización no están documentados.
- La integración requiere `onnx-asr` >= 0.14.0; versiones anteriores pueden no ser compatibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que el soporte comunitario es mínimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CoreEpoch/cohere-transcribe-2.0-nano-kenosis
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Export ONNX FP32 de origen: https://huggingface.co/istupakov/cohere-transcribe-2.0-nano-onnx
- Librería `onnx-asr`: https://github.com/istupakov/onnx-asr
- Web de Kenosis: https://coreepoch.dev/kenosis/
- Benchmarks de runtime: https://github.com/CoreEpoch/kenosis-runtime-benchmarks
- Perfil de CoreEpoch en Hugging Face: https://huggingface.co/CoreEpoch
- Dataset de evaluación: https://huggingface.co/datasets/openslr/librispeech_asr
