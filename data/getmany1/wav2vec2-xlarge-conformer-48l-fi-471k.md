# GetmanY1/wav2vec2-xlarge-conformer-48l-fi-471k

## Resumen

El modelo `wav2vec2-xlarge-conformer-48l-fi-471k` es un extractor de características de voz auto-supervisado desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en tecnología del habla de la Universidad Aalto (Finlandia). Se trata de un modelo wav2vec 2.0 de escala X-Large que sustituye el encoder Transformer original por un encoder Conformer de 48 capas, con una dimensión de modelo de 1024 y dimensión feed-forward de 2768, sumando 965 millones de parámetros. Fue preentrenado sobre 471 000 horas de audio en finlandés, un volumen de datos muy superior al habitual en modelos de habla auto-supervisados.

El modelo forma parte de la familia publicada junto al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL", que explora el filtrado por confianza y el análisis arquitectónico a gran escala. No es un sistema ASR listo para usar: carece de tokenizer y de cabeza CTC, por lo que su función es servir como base preentrenada para ajuste fino posterior en tareas de reconocimiento automático del habla (ASR) u otras tareas de habla en finlandés.

Su relevancia actual radica en dos factores: la disponibilidad de un modelo de habla de casi mil millones de parámetros entrenado con un corpus masivo específicamente en finlandés, un idioma de bajos recursos relativos, y la comparación arquitectónica rigurosa con alternativas Transformer y E-Branchformer del mismo tamaño, publicada con resultados de WER en seis conjuntos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con encoder Conformer (48 capas, dim. modelo 1024, dim. feed-forward 2768) |
| Parametros totales | 962 864 256 (≈965 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y checkpoint fairseq original (`fairseq/checkpoint.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura wav2vec 2.0 con un encoder basado en Conformer en lugar del Transformer estándar. El Conformer combina bloques de auto-atención con convoluciones, lo que en el dominio del habla captura tanto dependencias globales como patrones locales de la señal acústica. El encoder tiene 48 capas con dimensión de modelo 1024 y dimensión feed-forward 2768, resultando en 965 millones de parámetros. La entrada es audio mono a 16 kHz con normalización (`do_normalize=True`).

El preentrenamiento utilizó 471 000 horas de habla en finlandés procedentes del Archivo de Radio y Televisión de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. A partir de 2,1 millones de horas de audio de radiodifusión en bruto se aplicó detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza de ASR (umbral τ = −0,10). El entrenamiento se realizó durante 400 000 actualizaciones con tasa de aprendizaje 1e-4, procesando aproximadamente un minuto de audio por GPU en 512 GPUs. El modelo requiere código de modelado personalizado para reproducir el encoder de fairseq y debe cargarse con `trust_remote_code=True`.

## Capacidades

- Extracción de representaciones latentes de audio de habla en finlandés (tarea `feature-extraction`).
- Base para ajuste fino en reconocimiento automático del habla (existe una versión ya ajustada para ASR finlandés).
- Aprendizaje auto-supervisado: no requiere transcripciones para el preentrenamiento.
- Capacidad de servir como encoder para tareas posteriores de habla (no limitado a ASR, aunque no se documentan otras tareas evaluadas).
- No incluye tokenizer ni cabeza CTC, por lo que no genera transcripciones directamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no, monolingüe en finlandés.
- Capacidades especiales (modo thinking, visión, audio): solo audio; sin visión ni texto generativo.

## Casos de uso

- Reconocimiento automático del habla en finlandés: ajustando el modelo con datos transcritos (o partiendo de la versión fine-tuned) se obtiene un sistema ASR con WER competitivo en dominios como habla parlamentaria, Common Voice y radiodifusión real.
- Transcripción de archivos audiovisuales de radiodifusión: el preentrenamiento con datos de KAVI y KUVI hace que el modelo esté especialmente adaptado a audio de radio y televisión finlandesa, con ruido y variabilidad de locutores propios de ese dominio.
- Sistemas de subtitulado automático para medios públicos finlandeses: la ventana de contexto y la robustez en habla espontánea lo hacen adecuado como encoder base para pipelines de subtitulado.
- Investigación en tecnologías del habla para lenguas de bajos recursos: sirve como punto de partida para estudiar transferencia desde finlandés a otras lenguas urálicas o finesas.
- Extracción de embeddings de audio para tareas downstream (diarización, clasificación de emociones, detección de palabras clave) mediante ajuste fino ligero sobre las representaciones congeladas.
- Evaluación comparativa de arquitecturas de encoder (Conformer vs. Transformer vs. E-Branchformer) en condiciones controladas de parámetros y datos, útil para grupos de investigación que diseñan nuevos encoders de habla.
- Base para modelos de habla en producción que requieran licencia permisiva (Apache 2.0) sin restricciones de uso comercial.

## Benchmarks y rendimiento

Resultados de WER (%) de los modelos X-Large ajustados para ASR, según la Tabla III del artículo. LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice 16.1, KAVI = habla de radiodifusión real.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 48 capas (línea base previa, 158K horas) | 965,5 M | 16,37 | 7,81 | 6,43 | 5,42 | 9,96 | 22,42 |
| Transformer, 48 capas | 965,5 M | **16,27** | 7,83 | **6,26** | 3,85 | 9,37 | **19,54** |
| **Conformer, 48 capas (este modelo)** | 964,7 M | 17,13 | 7,78 | 6,45 | **3,68** | **9,08** | 20,75 |
| E-Branchformer, 48 capas | 965,6 M | 16,74 | **7,63** | 6,38 | 4,45 | 9,13 | 19,96 |

El modelo Conformer obtiene el mejor WER en Common Voice (3,68) y FLEURS (9,08), mientras que el Transformer es mejor en Lahjoita puhetta y KAVI, y el E-Branchformer en FP'16. Las diferencias entre arquitecturas son moderadas, lo que sugiere que a este escala el impacto de la arquitectura es secundario frente al volumen de datos.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 3,9 GB solo para pesos, más activaciones; en la práctica se recomienda al menos 8-12 GB.
- En fp16/bf16: alrededor de 2 GB para pesos, más memoria de activaciones según la longitud del audio de entrada.
- GPU recomendadas: A100, H100 o V100 para entrenamiento y ajuste fino a escala; RTX 4090, RTX 3090 o RTX A6000 para ajuste fino con lotes pequeños.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4070, RTX 4080, RTX 4090, siempre que se use precisión mixta y lotes reducidos.
- Opciones de despliegue: transformers con `trust_remote_code=True` (obligatorio por el código de modelado personalizado); fairseq mediante el fork del autor para el checkpoint original. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no a este encoder de audio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / datos | Rendimiento (WER CV) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conformer 48 capas (este modelo) | 964,7 M | 471K h finlandés | 3,68 | Apache 2.0 | Hugging Face |
| Transformer 48 capas (misma familia) | 965,5 M | 471K h finlandés | 3,85 | Apache 2.0 | Hugging Face |
| E-Branchformer 48 capas (misma familia) | 965,6 M | 471K h finlandés | 4,45 | Apache 2.0 | Hugging Face |
| Transformer 48 capas (línea base previa) | 965,5 M | 158K h finlandés | 5,42 | Apache 2.0 | Hugging Face |

La comparación más directa es con las otras arquitecturas de la misma familia, todas con recuento de parámetros equiparable y entrenadas con los mismos datos. Frente a modelos wav2vec 2.0 multilingües de menor tamaño (p. ej., XLS-R), este modelo está especializado en finlandés y no se dispone de comparación directa publicada en la información proporcionada.

## Limitaciones y advertencias

- Modelo monolingüe: solo finlandés; su uso en otros idiomas no está soportado ni evaluado.
- No es un sistema ASR listo para usar: carece de tokenizer y cabeza CTC; requiere ajuste fino con datos transcritos.
- Requiere `trust_remote_code=True` para cargarse, lo que implica ejecutar código personalizado del autor; conviene revisar el código antes de usarlo en producción.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el ajuste fino posterior puede producir transcripciones incorrectas en audio con ruido, acentos no representados o solapamiento de hablantes.
- Sesgos potenciales derivados del corpus: predominio de habla de radiodifusión, parlamentaria y de dominio público finlandés, lo que puede infrarepresentar variedades dialectales, habla infantil o registros coloquiales.
- El filtrado por confianza de ASR (τ = −0,10) durante el preentrenamiento puede haber descartado segmentos con características acústicas atípicas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los corpus de origen si redistribuye datos derivados.
- El repo pesa 7,7 GB e incluye el checkpoint fairseq original, lo que puede ser excesivo para entornos con almacenamiento limitado.
- No se documentan resultados de benchmarks fuera de ASR (diarización, emoción, etc.), por lo que su rendimiento en otras tareas es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-xlarge-conformer-48l-fi-471k
- Versión ajustada para ASR: https://huggingface.co/GetmanY1/wav2vec2-xlarge-conformer-48l-fi-471k-finetuned
- Artículo: https://arxiv.org/abs/2610.13102
- Repositorio de código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq del autor: https://github.com/Getmany1/fairseq
- Perfil de Hugging Face del autor: https://huggingface.co/GetmanY1
- LinkedIn de Yaroslav Getman: https://www.linkedin.com/in/yaroslav-getman/
- LinkedIn de Tamas Grosz: https://www.linkedin.com/in/tam%C3%A1s-gr%C3%B3sz-950a049a/
