# failed09/bashkir-gigaam-v2-lite

## Resumen

Bashkir GigaAM v2 Lite es una familia de modelos de reconocimiento automático del habla (ASR) para bashkir, derivada mediante compresión del modelo multilingüe `ai-sage/GigaAM-Multilingual-v2` de ai-sage, sin reentrenamiento. El autor (failed09) publica cinco encoders ONNX autocontenidos que comparten un mismo decodificador RNN-T FP32 de doble cabeza, reduciendo el footprint desde 806,60 MB hasta un rango de 362 a 702 MB según la variante elegida. El objetivo es claro: hacer viable el ASR de una lengua de bajos recursos como el bashkir en entornos de CPU sin GPU dedicada.

La relevancia del modelo radica en su enfoque de compresión multi-técnica: cuantización INT4 mediante `MatMulNBits` con block size 64, cuantización dinámica per-channel `QUInt8` en INT8, eliminación de capas redundantes por similitud coseno (drop de bloques no adyacentes) y compresión PCA tipo LiteASR. Todo ello sobre una arquitectura Zapformer de 25 capas distribuidas en tres stacks (7@1024 + 12@1280 + 6@1024), con 774,55M de parámetros en el encoder completo.

El modelo base alcanza un 6,90% de WER sobre un benchmark held-out de 712 clips en bashkir, más del doble de precisión que el anterior modelo CTC de 220M (15,15% WER). Las variantes comprimidas degradan ese rendimiento de forma controlada, ofreciendo un abanico de compromisos entre tamaño, velocidad y precisión que va desde el 6,98% WER del `quality_int4` hasta el 11,18% del `compact_int4`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer (Conformer-like) con encoder de 3 stacks (7@1024 + 12@1280 + 6@1024) y decodificador RNN-T dual-head |
| Parámetros totales | 774,55M (encoder completo, 25 capas); variantes reducidas: 687,62M (balanced), 669,14M (quality_int8), 563,31M (compact_int4), 527,79M (compact_int8) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Segmentos de audio ≤ 20 s (entrada 16 kHz mono PCM) |
| Tipos de cuantización | INT4 `MatMulNBits` RTN block_size=64; INT8 dinámico per-channel `QUInt8`; decoder FP32 |
| Idiomas soportados | Bashkir (`ba`, slot 9); el modelo base es multilingüe con 32 slots de idioma |
| Licencia | MIT |
| Formato de pesos | ONNX (un único archivo `.onnx` autocontenido por encoder, sin sidecar `.onnx.data`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Zapformer del base `ai-sage/GigaAM-Multilingual-v2`, un encoder de 25 capas organizado en tres stacks con dimensiones ocultas de 1024, 1280 y 1024. La condicionamiento de idioma se realiza mediante un vector one-hot de forma `[B, 32]`, donde el bashkir ocupa el índice 9 en la lista `["auto", "ru", "en", "kk", "ky", "uz", "be", "fr", "es", "ba", ...]`. La salida de doble cabeza produce `head_outputs` con forma `[2, B, enc_len, 320]`, permitiendo dos modos de decodificación: `e2e` (con puntuación y mayúsculas, tokenizer SentencePiece de 4.027 tokens) y `raw` (minúsculas sin formato, tokenizer de 2.027 tokens).

No se ha realizado reentrenamiento: todas las variantes son el resultado de aplicar técnicas de compresión post-entrenamiento sobre el modelo base. Las técnicas empleadas incluyen cuantización INT4 con `MatMulNBits` (RTN, block_size=64, `accuracy_level=4`), cuantización INT8 dinámica per-channel `QUInt8`, eliminación de bloques de encoder no adyacentes seleccionados por redundancia coseno (`drop_3` = [3,5,8]; `drop_4` = [3,5,8,11]) y compresión PCA LiteASR con umbrales τ=0,985 o τ=0,980 según variante. El frontend de audio es determinista: ventana Hann de 320 muestras, filterbank mel de 161×64, hop de 160, produciendo espectrogramas log-mel de 64 bins.

## Capacidades

- Reconocimiento automático del habla offline para bashkir, con dos modos de salida: `e2e` (texto con puntuación y mayúsculas) y `raw` (texto en minúsculas sin formato).
- Decodificación RNN-T con decodificador dual-head compartido entre las cinco variantes de encoder.
- Procesamiento de segmentos de audio de hasta 20 segundos, con entrada de 16 kHz mono PCM.
- Condicionamiento explícito de idioma mediante slot `ba` (índice 9), lo que permite al modelo base multilingüe operar en modo específico de bashkir.
- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción de archivos de audio en bashkir en servidores sin GPU: la variante `balanced_int4` (426,97 MB totales) cabe en memoria RAM modesta y permite procesar lotes de grabaciones con ONNX Runtime en CPU.
- Subtitulado automático de vídeo en bashkir: el modo `e2e` genera texto con puntuación y mayúsculas, adecuado para publicación directa de subtítulos sin post-procesado intensivo.
- Digitalización de archivos orales y patrimonio lingüístico: el modo `raw` facilita la transcripción literal en minúsculas para corpus lingüísticos y anotación posterior.
- Aplicaciones de dictado en dispositivos de gama baja: la variante `compact_int8` (559,33 MB) prioriza velocidad en CPU (19,2× RT) para transcripción casi en tiempo real en portátiles convencionales.
- Investigación en lenguas de bajos recursos: el modelo sirve como baseline reproducible para experimentos de ASR en bashkir con licencia MIT y pesos ONNX auditables.
- Integración en pipelines de procesamiento batch: los archivos ONNX autocontenidos simplifican el despliegue en contenedores y sistemas de colas sin dependencias de frameworks de deep learning pesados.
- Evaluación comparativa de técnicas de compresión: las cinco variantes permiten medir el impacto de INT4 vs INT8, drop de capas y PCA sobre el WER en un mismo idioma y benchmark.

## Benchmarks y rendimiento

Resultados sobre el benchmark held-out de 712 clips en bashkir del autor:

| Variante | Tamaño total | WER | CER | RT (CPU) |
|---|---:|---:|---:|---:|
| Baseline INT8 (806,60 MB) | 806,60 MB | 6,90% | no disponible | no disponible |
| `quality_int4` | 477,03 MB | 6,98% | 4,36% | no disponible |
| `balanced_int4` (por defecto) | 426,97 MB | 8,16% | 4,77% | 8,3× |
| `compact_int4` | 362,32 MB | 11,18% | 6,06% | 9,1× |
| `quality_int8` | 702,06 MB | 7,27% | 4,45% | 15,4× |
| `compact_int8` | 559,33 MB | 10,32% | 5,45% | 19,2× |
| CV25 Baseline (referencia) | no disponible | ~15% (implícito) | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR; los datos disponibles son WER y CER sobre el benchmark propio del autor.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU mediante ONNX Runtime.
- RAM estimada: entre 362 MB y 702 MB según variante, más overhead del runtime ONNX.
- GPU: no requerida; opcionalmente puede ejecutarse en GPU con ONNX Runtime, pero no se documentan requisitos ni rendimiento en GPU.
- Cabe en cualquier equipo consumer: desde dispositivos de gama baja hasta servidores, dado el rango de 362 a 702 MB.
- Despliegue: ONNX Runtime (librería declarada), con archivos `.onnx` autocontenidos y bundle `shared/` para frontend, tokenizers y decodificador.
- Throughput: 8,3× RT (`balanced_int4`), 9,1× RT (`compact_int4`), 15,4× RT (`quality_int8`), 19,2× RT (`compact_int8`) en CPU; las variantes INT8 son entre 1,6 y 2,9 veces más rápidas que las INT4 en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto audio | WER (bashkir) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Bashkir GigaAM v2 Lite (`balanced_int4`) | 687,62M | ≤20 s | 8,16% | MIT | ONNX |
| GigaAM-Multilingual-v2 (base) | 774,55M | ≤20 s | 6,90% | no disponible en la información | ONNX / otros |
| `failed09/bashkir-gigaam-liteasr` (Conformer-CTC) | no disponible | no disponible | no disponible | no disponible | `.tflite` (<155 MB) |
| Modelo CTC 220M anterior | 220M | no disponible | 15,15% | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en bashkir; no se garantiza buen rendimiento en otros idiomas pese a heredar un base multilingüe.
- El WER se degrada de forma notable en las variantes más comprimidas: `compact_int4` (11,18%) casi duplica el error del baseline (6,90%).
- Los benchmarks proceden de un conjunto de 712 clips del propio autor; no hay validación independiente publicada.
- Segmentos de audio limitados a 20 segundos; audios más largos requieren segmentación manual.
- No se redistribuyen grabaciones, identificadores de hablante ni transcripciones de entrenamiento/evaluación, lo que limita la reproducibilidad completa.
- Riesgo de alucinación inherente a modelos ASR en audio ruidoso o con acentos no representados en el corpus de evaluación.
- Licencia MIT permite uso comercial, pero se recomienda revisar `NOTICE` y `META.json` para atribuciones del modelo base.
- Las variantes INT4 pueden presentar mayor sensibilidad a cuantización en dominios acústicos alejados del benchmark.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/failed09/bashkir-gigaam-v2-lite
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Baseline ONNX INT8 del base: https://huggingface.co/AigizK/GigaAM-Multilingual-v2-ONNX-INT8
- Variante Conformer-CTC ultra-ligera: https://huggingface.co/failed09/bashkir-gigaam-liteasr
