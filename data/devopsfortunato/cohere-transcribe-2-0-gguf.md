# devopsfortunato/cohere-transcribe-2.0-GGUF

## Resumen

Cohere Transcribe 2.0 es un modelo de reconocimiento automático del habla (ASR) desarrollado por Cohere Labs, distribuido originalmente en pesos BF16 bajo licencia Apache 2.0. Esta ficha describe la versión cuantizada en formato GGUF publicada por el usuario devopsfortunato, pensada para su uso con el runtime `transcribe.cpp` de handy-computer. El modelo base cuenta con 2.147 millones de parámetros y cubre 14 idiomas con marcas de tiempo a nivel de palabra con resolución de 10 ms.

La relevancia de esta publicación reside en la estrategia de cuantización de precisión mixta selectiva: mantiene la mayor parte de los tensores en Q8_0 y rebaja únicamente las 48 proyecciones lineales SwiGLU de las FFN Macaron del encoder a Q4_K, logrando una compresión de 2,64x respecto al BF16 sin degradación medible de WER ni de deriva en las marcas de tiempo. Adicionalmente se ofrecen variantes estándar Q4_K_M, Q8_0 y BF16, además de una variante "nano" de 456 millones de parámetros.

El resultado es un paquete de cuantizaciones Apache 2.0 que permite desplegar un sistema ASR multilingüe de alta calidad en hardware modesto, con marcas de tiempo exactas y compatibilidad con el ecosistema GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer encoder (48 bloques) + decoder Transformer (8 bloques) con bridge encoder-decoder, subsampling Conv2d y cabezas duales de alineamiento (CTC y boundary) |
| Parámetros totales | 2.147.302.279 (2,15B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (16,18 bpw), Q8_0 (8,76 bpw), Q8_0-FFN-Q4_K mixta (6,13 bpw), Q4_K_M (5,23 bpw); variante nano BF16 (16,52 bpw) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo base es un sistema ASR de arquitectura Conformer: un encoder de 48 bloques con atención self-attention, convoluciones Conformer (pointwise y depthwise) y FFN Macaron con activación SwiGLU, más un decoder de 8 bloques con embeddings atados. La entrada de audio pasa por 8 capas Conv2d de subsampling (`enc.pre_encode.*`). Las marcas de tiempo a nivel de palabra con resolución de 10 ms se obtienen mediante dos cabezas de alineamiento duales (`ts.ctc.*` y `ts.boundary.*`, 33 tensores, 21,2M parámetros) que el loader `cohere_v2` de transcribe.cpp requiere en F32 para evitar deriva temporal.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos corresponden a la model card del modelo base y no se incluyen en la información proporcionada. La innovación destacable de esta publicación es la cuantización de precisión mixta selectiva: se parte del GGUF BF16 de referencia y se aplica una regla regex `--tensor-type` que convierte únicamente los 288 tensores de las 48 FFN Macaron SwiGLU (1.415,6M parámetros) a Q4_K, manteniendo el resto en Q8_0. Las cabezas de alineamiento y las LayerNorm se conservan en F32.

## Capacidades

- Reconocimiento automático del habla (transcripción) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Generación de marcas de tiempo a nivel de palabra con resolución de 10 ms y deriva nula (0,0 ms mediana y p95) respecto al BF16 en los 14 idiomas.
- Procesamiento por lotes (`--batch`) en LibriSpeech y FLEURS mediante transcribe.cpp.
- Cuantización selectiva por tipo de tensor para preservar precisión en componentes sensibles.
- Compatibilidad con CUDA FlashAttention (probado en `sm_120a`).
- Capacidades de tool calling, agentes, visión o audio más allá de ASR: no disponibles.

## Casos de uso

- Transcripción de reuniones y actas: el modelo genera marcas de tiempo por palabra con precisión de 10 ms, lo que permite alinear la transcripción con el audio para generar subtítulos o índices navegables en herramientas de documentación corporativa.
- Subtitulado automático multilingüe: con soporte para 14 idiomas y timestamps exactos, se puede integrar en pipelines de generación de subtítulos SRT/VTT para plataformas de vídeo, manteniendo la sincronización sin deriva incluso tras la cuantización Q4_K.
- Atención al cliente basada en voz: la variante Q8_0-FFN-Q4_K ocupa 1,53 GiB y alcanza 94,1x RTFx en una RTX PRO 6000 Blackwell, lo que permite transcribir llamadas en tiempo real en servidores con GPU de gama media.
- Investigación lingüística y corpus multilingües: la cobertura de 14 idiomas y las marcas de tiempo a nivel de palabra facilitan la anotación automática de corpus de habla para estudios fonéticos o de alineamiento.
- Despliegue en hardware de consumo: la variante Q4_K_M (1,31 GiB) y la nano BF16 (0,88 GiB) permiten ejecutar transcripción en GPUs de consumo o incluso en entornos con recursos limitados mediante transcribe.cpp.
- Archivado y búsqueda de audio: la transcripción con timestamps permite indexar grandes volúmenes de grabaciones (podcasts, entrevistas, archivos históricos) y habilitar búsqueda por palabra con salto directo al instante exacto del audio.
- Integración en pipelines de accesibilidad: generación de transcripciones en directo para personas con discapacidad auditiva en entornos educativos o institucionales, con latencia baja gracias al throughput medido.

## Benchmarks y rendimiento

Evaluación realizada con transcribe.cpp (`fcdf11c`, CUDA FlashAttention) sobre 628 clips (~106,5 minutos de audio) en una NVIDIA RTX PRO 6000 Blackwell (`sm_120a`).

Conjunto oficial de 14 idiomas (28 clips, 488,4 s de audio):

| Variante | WER | CER | Delta vs ref (pp) | Exact match | RTFx | ms/clip | Deriva word-TS (med / p95 ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2.0-BF16 | 10,33% | 6,52% | ref | 100,0% | 90,7x | 183 | — |
| 2.0-Q8_0 | 10,33% | 6,52% | +0,00 [+0,00, +0,00] | 96,4% | 96,9x | 171 | 0,0 / 0,0 |
| 2.0-Q8_0-FFN-Q4_K | 10,33% | 6,52% | +0,00 [+0,00, +0,00] | 92,9% | 94,1x | no disponible | 0,0 / 0,0 |

Tamaños de las variantes:

| Variante | Tamaño (MiB) | Tamaño (GiB) | Compresión vs ref |
|---|---:|---:|---:|
| 2.0-BF16 | 4142,1 | 4,045 | 1,00x |
| 2.0-Q8_0 | 2243,4 | 2,191 | 1,85x |
| 2.0-Q8_0-FFN-Q4_K | 1568,4 | 1,532 | 2,64x |
| 2.0-Q4_K_M | 1339,6 | 1,308 | 3,09x |
| 2.0-nano-BF16 | 898,3 | 0,877 | 4,61x |

Los resultados de LibriSpeech `test-clean` (200 clips, 1.563,5 s), `test-other` (200 clips, 1.354,1 s) y FLEURS italiano `it_it` (200 clips, 2.983,6 s) se mencionan como parte de la evaluación, pero sus valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,31 GiB (Q4_K_M), 1,53 GiB (Q8_0-FFN-Q4_K), 2,19 GiB (Q8_0), 4,04 GiB (BF16) y 0,88 GiB (nano BF16), más overhead del runtime y buffers de activación.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (`sm_120a`) es la plataforma de referencia de los benchmarks; cualquier GPU NVIDIA con soporte CUDA y FlashAttention es compatible con transcribe.cpp.
- Cabe en GPU de consumo: sí; las variantes Q4_K_M y Q8_0-FFN-Q4_K caben en GPUs con 2-4 GB de VRAM, y la nano BF16 en menos de 1 GB.
- Opciones de despliegue: `transcribe.cpp` (handy-computer), con soporte de CUDA FlashAttention y modo `--batch`. No se mencionan otras opciones como vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput medidos: 90,7x RTFx (BF16), 96,9x RTFx (Q8_0) y 94,1x RTFx (Q8_0-FFN-Q4_K) en RTX PRO 6000 Blackwell; 183 ms/clip (BF16) y 171 ms/clip (Q8_0).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Tamaño mínimo | Notas |
|---|---:|---|---|---|---:|---|
| Cohere Transcribe 2.0 (esta ficha) | 2,15B | 14 | GGUF | Apache 2.0 | 1,31 GiB (Q4_K_M) | Timestamps de palabra a 10 ms, deriva 0,0 ms |
| Cohere Transcribe 2.0 nano | 456M | no disponible | GGUF | Apache 2.0 | 0,88 GiB (BF16) | Variante reducida del mismo modelo base |
| Cohere Transcribe 2.0 BF16 (referencia) | 2,15B | 14 | GGUF | Apache 2.0 | 4,04 GiB | Referencia sin cuantizar |

No se dispone de datos de benchmarks de modelos ASR alternativos (Whisper, etc.) en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa con ellos.

## Limitaciones y advertencias

- Los benchmarks se han ejecutado sobre un conjunto limitado: 28 clips para los 14 idiomas (488,4 s), 400 clips de LibriSpeech y 200 de FLEURS italiano; los resultados pueden no generalizar a otros dominios, acentos o condiciones acústicas.
- La variante Q8_0-FFN-Q4_K muestra un 92,9% de coincidencia exacta con la referencia BF16, frente al 96,4% de Q8_0; aunque el WER agregado no cambia, existe una pequeña fracción de clips con diferencias textuales.
- Las cabezas de alineamiento deben mantenerse en F32 para preservar los timestamps de 10 ms; cuantizarlas degradaría la precisión temporal.
- El modelo está diseñado exclusivamente para ASR; no se documentan capacidades de traducción, diarización de hablantes ni detección de idioma automática.
- No se detallan sesgos conocidos ni tasas de alucinación en la información proporcionada; como todo sistema ASR, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o con solapamiento de hablantes.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo base CohereLabs/cohere-transcribe-2.0 y del runtime transcribe.cpp.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria independiente.
- El soporte de `--tensor-type` en `transcribe-quantize` requiere un parche (`scripts/patch_transcribe_quantize_tensor_type.py`), lo que añade complejidad al proceso de reproducción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/devopsfortunato/cohere-transcribe-2.0-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- GGUF BF16 de referencia: https://huggingface.co/handy-computer/cohere-transcribe-2.0-gguf
- GGUF nano de referencia: https://huggingface.co/handy-computer/cohere-transcribe-2.0-nano-gguf
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Parche de cuantización por tipo de tensor: scripts/patch_transcribe_quantize_tensor_type.py (incluido en el repositorio)
