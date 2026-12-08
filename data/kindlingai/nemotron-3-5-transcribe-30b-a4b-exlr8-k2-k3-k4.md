# kindlingai/nemotron-3.5-transcribe-30b-a4b-exlr8-k2-k3-k4

## Resumen

Nemotron-3.5-Transcribe-30B-A4B (exlr8) es una cuantización del modelo NVIDIA Nemotron-3.5-Transcribe-30B-A4B, publicada por kindlingai. Se trata de un modelo de reconocimiento automático del habla (ASR) con capacidades adicionales de traducción de voz, diarización de hablantes y alineamiento temporal mediante CTC. El modelo original lo desarrolla NVIDIA y esta pensado para servir localmente en una única NVIDIA DGX Spark.

La relevancia de esta release radica en el formato de cuantización exlr8, que comprime exclusivamente las 23 capas MoE del backbone mientras mantiene en BF16 el resto de componentes críticos: embeddings, LM head, capas Mamba-2 y GQA, routers, encoder ASR de 32 capas, diarizador Sortformer de 31 capas y capas especulativas MTP. Esto permite reducir el peso del paquete de 42,71 GB a variantes efectivas de entre 15,72 y 23,43 GB según el manifiesto elegido.

La arquitectura subyacente es un hibrido `nemotron_h` de 52 capas que combina 23 capas Mamba-2, 6 capas de atención GQA y 23 capas MoE con activación ReLU² sin gating. El modelo base tiene 30B parámetros totales con aproximadamente 4B activos por token (A4B), lo que lo sitúa en la categoría de modelos MoE eficientes para inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrido `nemotron_h`: 52 capas (23 Mamba-2, 6 GQA, 23 MoE ReLU² sin gating) + encoder ASR de 32 capas + diarizador Sortformer de 31 capas |
| Parametros totales | 30B (modelo base) |
| Parametros activos | ~4B (denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | exlr8 trellis con anchos K2 (2,00 bpw), K3 (3,00 bpw) y K4 (4,00 bpw); solo capas MoE cuantizadas, resto en BF16 |
| Idiomas soportados | no disponible (corpus de calibración multilingüe) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (shards alineados a 64 KiB, con SHA256SUMS y checksums xxhash64) |

## Arquitectura y entrenamiento

El backbone es un transformer hibrido de 52 capas que intercala 23 capas Mamba-2 (atención lineal con estado recurrente), 6 capas de atención GQA (grouped-query attention) y 23 capas MoE con activación ReLU² sin gating. Cada capa MoE contiene 128 expertos enrutados con tamaño intermedio real de 1856 (padding a 1920 en tiles trellis y recorte a 1856 en decodificación) más un experto compartido de 3712. Sobre este backbone se montan un encoder ASR de 32 capas, un diarizador Sortformer de 31 capas, una cabeza CTC de alineamiento temporal y capas especulativas MTP (multi-token prediction) para decodificación especulativa.

La cuantización exlr8 aplica codificación trellis con `mul1` (constante 0x83DCD12D, redondeo E4M3) exclusivamente a los pesos de las 23 capas MoE. El resto de componentes (embeddings, LM head, Mamba-2, GQA, routers, normas, encoder, diarizador, CTC y MTP) permanece en BF16. La calibración se realizó sobre corpus de voz multilingües en Parquet puro que cubren transcripción, formateo, traducción de voz y diarización multi-hablante. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto).
- Traducción de voz (speech translation) entre idiomas soportados.
- Diarización de hablantes mediante el diarizador Sortformer integrado.
- Alineamiento temporal de transcripciones mediante cabeza CTC.
- Decodificación especulativa gracias a las capas MTP incluidas.
- Procesamiento multilingüe (idiomas concretos no disponibles en la información).
- Formateo de transcripciones (puntuación y estructuración).
- Servido local en hardware único (1x NVIDIA DGX Spark).

## Casos de uso

- Transcripción de reuniones con diarización: el diarizador Sortformer de 31 capas permite separar hablantes en grabaciones multi-participante, y la cabeza CTC proporciona marcas temporales para alinear cada intervención con su hablante.
- Subtitulado automático de vídeo: el modelo genera transcripciones con timestamps vía CTC, lo que facilita la creación de subtítulos sincronizados sin post-procesado adicional.
- Traducción de voz en tiempo casi real: la capacidad de speech translation permite convertir audio en un idioma a texto en otro, útil en atención al cliente internacional o en grabaciones de conferencias.
- Actas y resúmenes de reuniones: combinado con un LLM posterior, la transcripción diarizada sirve como entrada para generar actas estructuradas con atribución de intervenciones.
- Archivado y búsqueda de contenido audiovisual: la transcripción con marcas temporales permite indexar y buscar dentro de archivos de audio o vídeo de forma local.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en una única DGX Spark con pesos locales, el audio no sale del perímetro, lo que encaja en sectores regulados (sanidad, legal, administración pública).
- Investigación en ASR multilingüe: las variantes K2/K3/K4 permiten estudiar el compromiso entre huella de memoria y calidad de transcripción sobre el mismo backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: variante K2 con huella de 15,72 GB; K3 con 19,57 GB; K4 con 23,43 GB (solo pesos MoE cuantizados; hay que sumar los componentes BF16, con subtotal dense/audio/diarizer/CTC/MTP de 7,88 GB).
- GPU recomendada por el autor: 1x NVIDIA DGX Spark para las tres variantes.
- Encaje en GPU de consumo: no confirmado; los 15,72-23,43 GB de pesos MoE más 7,88 GB en BF16 sugieren que la variante K2 podría requerir más de 24 GB de VRAM, por lo que probablemente no cabe en RTX 4090 sin offloading.
- Opciones de despliegue: el formato exlr8 requiere el runtime de kindlingai (repositorio `kindlingai/exlr8`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nemotron-3.5-Transcribe-30B-A4B (exlr8, este) | 30B totales / ~4B activos | no disponible | openmdw-1.1 | Hugging Face, formato exlr8 |
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B (original) | 30B totales / ~4B activos | no disponible | openmdw-1.1 | Hugging Face, BF16 |
| Whisper large-v3 | ~1,55B | 30 s de audio | MIT | Amplia (transformers, whisper.cpp, faster-whisper) |
| Parakeet / Canary (NVIDIA) | variable | variable | variable | Hugging Face, NeMo |

La comparativa directa con modelos ASR de NVIDIA se limita a la relación de cuantización: esta release es una versión comprimida del original, no un modelo distinto. Frente a Whisper large-v3, el Nemotron ofrece un backbone mucho mayor y capacidades de diarización y traducción integradas, a costa de un despliegue más complejo y un formato propietario.

## Limitaciones y advertencias

- El formato exlr8 es específico de kindlingai y requiere su runtime; no hay soporte documentado en ecosistemas estándar como transformers, vLLM o llama.cpp.
- La cuantización solo afecta a las capas MoE; el resto del modelo en BF16 eleva el consumo total por encima de la huella indicada por variante.
- No se dispone de información sobre sesgos, tasa de alucinación ni robustez ante acentos o ruido de fondo.
- Los idiomas soportados no están listados; el corpus de calibración es multilingüe pero no se detallan las lenguas cubiertas.
- La licencia openmdw-1.1 se hereda del modelo base; conviene revisar `LICENSE` y `THIRD_PARTY_NOTICES.md` antes de uso comercial.
- El modelo base está fechado en diciembre de 2026 y esta release tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente.
- Al ser una release de cuantización, la calidad de transcripción puede degradarse respecto al BF16 original, especialmente en la variante K2.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/kindlingai/nemotron-3.5-transcribe-30b-a4b-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Repositorio exlr8 (formato y runtime): https://github.com/kindlingai/exlr8
- Especificación del formato (`FORMAT.md`): https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
