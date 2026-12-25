# ditord/whisper-large-v3-turbo-armenian-fp16

## Resumen

Whisper Large v3 Turbo Armenian FP16 es una revisión en precisión float16 del modelo de reconocimiento automático del habla (ASR) Whisper Large v3 Turbo ajustado para armenio. El modelo original fue desarrollado por Movses Movsesyan (Chillarmo) y este repositorio, publicado por ditord, solo cambia el formato de almacenamiento y la precisión numérica: no añade entrenamiento nuevo. La conversión reduce el tamaño del repositorio de 3,1 GB (float32) a 1,5 GB, con la misma calidad de salida en GPU, donde la inferencia en Transformers ya convertía a float16 al cargar.

El modelo está pensado para transcripción de voz en armenio (`hy`), con licencia Apache 2.0 y pipeline `automatic-speech-recognition`. Su relevancia ahora es práctica: permite descargar y cargar el modelo el doble de rápido y reduce el consumo de memoria, manteniendo un CER del 3,3 % en la comprobación rápida sobre 20 frases del split de test de Common Voice 20 armenio (frente a 3,3 % en float32, según la model card). No obstante, al haberse fine-tuneado con frases cortas de Common Voice, su rendimiento en audio largo requiere segmentación previa por pausas.

El modelo base subyacente, Whisper Large v3 Turbo, está disponible en OpenAI y el fine-tune en armenio en Chillarmo. Este repositorio es una variante de conveniencia para Transformers, MLX, CTranslate2 y faster-whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder de ASR, base `openai/whisper-large-v3-turbo`) |
| Parametros totales | 808.878.080 (~805 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por chunk (configuración de Whisper); longitud de tokens no disponible |
| Tipos de cuantizacion | FP16 (este repo); se mencionan además MLX 4-bit, MLX 8-bit y CTranslate2 int8 en la model card |
| Idiomas soportados | Armenio (`hy`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float16) |
| Tamano del repo | 1,6 GB |
| Pipeline | automatic-speech-recognition |
| Libreria | transformers |
| Base model | ditord/whisper-large-v3-turbo-armenian (fine-tune de Chillarmo/whisper-large-v3-turbo-armenian) |
| Dataset de entrenamiento | Chillarmo/common_voice_20_armenian (CC0) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper Large v3 Turbo: un transformer encoder-decoder de reconocimiento del habla con aproximadamente 805 millones de parámetros, derivado de `openai/whisper-large-v3-turbo`. El ajuste fino en armenio lo realizó Movses Movsesyan (Chillarmo) sobre el conjunto `Chillarmo/common_voice_20_armenian`, con licencia CC0, y se ha publicado bajo Apache 2.0.

Este repositorio concreto no incorpora entrenamiento adicional: únicamente convierte el modelo a float16 mediante el script `tools/convert_model.py` del proyecto `ditord/youtube-transcriber`. La model card no detalla composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO; esos datos corresponden al modelo original y no se indican aquí. La conversión se validó con una comprobación de sanidad sobre 20 frases de Common Voice 20 armenio (test) que compara CER y WER frente al modelo float32 original.

Un detalle técnico relevante: el fine-tune se entrenó con frases cortas de Common Voice, por lo que en ventanas de 30 s con varias frases tiende a transcribir la primera y detenerse. La model card recomienda segmentar el audio en pausas (por debajo de ~10 s) antes de transcribir, por ejemplo con Silero VAD en faster-whisper.

## Capacidades

- Reconocimiento automático del habla en armenio (`hy`), salida de texto con CER del 3,3 % en la comprobación de 20 frases sobre Common Voice 20 test.
- Transcripción de audio corto (frases individuales) con alta fidelidad.
- Transcripción de audio largo si se segmenta previamente por pausas (la model card aporta una tabla con CER del 4,5–5,5 % en 55 s de voz segmentados).
- Integración directa con `transformers` mediante `pipeline("automatic-speech-recognition")` y soporte de `device="cuda"` o `"mps"`.
- Compatible con despliegue en MLX (4-bit/8-bit) y CTranslate2 int8 (faster-whisper), además de Transformers en FP16.
- No se documentan capacidades de traducción, visión, audio (salida) ni tool calling; se trata de un modelo ASR puro.
- No se documenta soporte multilingüe más allá del armenio.

## Casos de uso

- Transcripción de audios cortos en armenio (entrevistas, notas de voz, mensajes): el modelo está acostumbrado a frases sueltas de Common Voice, así que su punto fuerte es este formato.
- Subtitulado automático de vídeos en armenio si se segmenta el audio con detección de voz (Silero VAD) y se transcriben piezas de ~10 s, como hace la app `youtube-transcriber`.
- Integración en pipelines de aplicaciones web con Transformers: el formato FP16 y los 1,5 GB hacen viables cargas rápidas y menor uso de memoria en GPU.
- Ejecución en Apple Silicon (MPS) para prototipado local: la model card reporta 12,4 s para 55 s de voz con CER del 4,5 % en MPS.
- Despliegue en producción con faster-whisper (CTranslate2 int8): repo de 780 MB, CER del 5,5 % en CPU, útil en entornos sin GPU.
- Archivado y búsqueda de llamadas o reuniones en armenio: segmentación por pausas y transcripción por lotes para indexar contenido.
- Evaluación y benchmarking de ASR en armenio: el repo sirve como referencia FP16 del fine-tune de Chillarmo para comparar CER/WER con otros motores.

## Benchmarks y rendimiento

La model card incluye dos tablas: una comprobación de sanidad de 20 frases y una prueba de audio largo de 55 s.

Comprobación rápida (20 frases cortas de Common Voice 20 test armenio, frente al modelo float32):

| Version | Size | CER % | WER % |
|---|---|---|---|
| original (float32, transformers) | 3,1 GB | 3,3 | 22,0 |
| MLX float16 | 1,5 GB | 3,9 | 25,0 |
| MLX 8-bit | 824 MB | 3,9 | 26,2 |
| MLX 4-bit | 442 MB | 4,5 | 25,0 |
| CTranslate2 int8 (faster-whisper) | 780 MB | 3,8 | 24,4 |

Audio largo: 55 s de voz (8 frases de Common Voice test concatenadas), CER y tiempo de transcripción (Apple M5):

| Setup | CER % | Transcribe time (Apple M5) |
|---|---|---|
| original, transformers en MPS, chunks de 30 s | 8,9 | 21,8 s |
| MLX 4-bit, segmentado en pausas | 4,7 | 3,5 s |
| MLX 8-bit, segmentado en pausas | 5,1 | 4,2 s |
| float16, transformers en MPS, segmentado en pausas | 4,5 | 12,4 s |
| CTranslate2 int8, CPU, segmentado en pausas | 5,5 | 42,7 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,6 GB en FP16 para pesos; con overhead de activaciones y audio, unos 2–3 GB en GPU. En cuantizaciones inferiores (int8 ~780 MB, MLX 8-bit 824 MB, MLX 4-bit 442 MB) baja de 1 GB.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM; funciona bien en RTX 3060/4060/4090, A100/H100 para lotes; en Apple Silicon mediante MPS o MLX.
- Cabe en GPU consumer: sí, incluso en tarjetas de gama media con 4 GB (o en integradas con suficiente memoria compartida para FP16).
- Opciones de despliegue: Transformers (`pipeline` con `dtype=torch.float16`), MLX (4-bit/8-bit), CTranslate2 + faster-whisper (int8), y `chunk_length_s=30` en Transformers para audio largo.
- Latencia y throughput: en Apple M5, 12,4 s para 55 s de voz en MPS FP16 y 3,5 s con MLX 4-bit; en CTranslate2 int8 sobre CPU, 42,7 s. No hay datos de throughput en GPU dedicada.
- En CPU, la model card recomienda usar `dtype=torch.float32` y, para producción, GPU o servidor x86 con CTranslate2 int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Rendimiento armenio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ditord/whisper-large-v3-turbo-armenian-fp16 (este) | ~805 M | chunks de 30 s | CER 3,3 % (20 frases, FP16), CER 4,5 % en 55 s segmentados | Apache 2.0 | Hugging Face (transformers, safetensors) |
| ditord/whisper-large-v3-turbo-armenian (original float32) | ~805 M | chunks de 30 s | CER 3,3 % (20 frases); resultados completos en su card | Apache 2.0 | Hugging Face |
| Chillarmo/whisper-large-v3-turbo-armenian | ~805 M | chunks de 30 s | mismo fine-tune que el original | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | ~809 M | chunks de 30 s | no disponibles para armenio en esta información | MIT / Apache 2.0 (según repo) | Hugging Face / OpenAI |

Los tres primeros son esencialmente el mismo modelo con distinto formato y precisión; la comparativa útil es frente al Whisper Large v3 Turbo base de OpenAI, que no está ajustado específicamente a armenio.

## Limitaciones y advertencias

- El fine-tune se entrenó con frases cortas de Common Voice: en ventanas de 30 s con varias frases tiende a transcribir la primera y detenerse, perdiendo texto en audio largo si no se segmenta por pausas.
- La segmentación recomendada es por debajo de ~10 s y sin timestamps; con timestamps o chunks de 30 s el CER sube al 8,9 % en la prueba de 55 s.
- La comprobación de 20 frases es pequeña y no constituye una evaluación completa; la model card lo advierte explícitamente.
- Riesgo de alucinación típico de Whisper en silencios o audio con ruido; no hay evaluación de sesgos documentada.
- El modelo solo cubre armenio (`hy`); no se documenta multilingüismo ni traducción.
- Licencia Apache 2.0: permite uso comercial, pero el dataset de entrenamiento es CC0 y el fine-tune original es de Chillarmo; conviene respetar la atribución indicada en la model card.
- El repositorio tiene 0 descargas y 0 likes: no hay evidencia comunitaria de uso en producción.
- En CPU, la inferencia con Transformers en float16 no es recomendable (usar float32); la model card sugiere CTranslate2 int8 o GPU.
- No hay datos de benchmarks estándar ni de evaluación sobre otros dominios (acentos, ruido, habla espontánea).

## Enlaces

- Hugging Face: https://huggingface.co/ditord/whisper-large-v3-turbo-armenian-fp16
- Modelo original (float32): https://huggingface.co/ditord/whisper-large-v3-turbo-armenian
- Fine-tune de Chillarmo: https://huggingface.co/Chillarmo/whisper-large-v3-turbo-armenian
- Modelo base de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de entrenamiento: https://huggingface.co/datasets/Chillarmo/common_voice_20_armenian
- Repositorio de la app y scripts de conversión: https://github.com/ditord/youtube-transcriber
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
