# GetmanY1/wav2vec2-xlarge-conformer-48l-fi-471k-finetuned

## Resumen

El modelo `GetmanY1/wav2vec2-xlarge-conformer-48l-fi-471k-finetuned` es un sistema de reconocimiento automático del habla (ASR) para finlandés, desarrollado por Yaroslav Getman y colaboradores del grupo de investigación en tecnologías del habla de la Universidad Aalto (con la participación de Tamas Grosz, Tommi Lehtonen y Mikko Kurimo). Se trata de un modelo wav2vec 2.0 de escala X-Large con encoder Conformer, preentrenado de forma autosupervisada sobre 471 000 horas de audio en finlandés y posteriormente ajustado con CTC para transcripción. Forma parte de la familia de modelos publicados junto al artículo "From 2.1M Hours of Raw Broadcast Audio to Finnish Speech SSL".

El modelo resuelve el problema de la transcripción de voz en finlandés, un idioma con relativamente pocos recursos ASR en comparación con el inglés, aprovechando grandes volúmenes de audio de archivo broadcast (radio y televisión) junto con corpus parlamentarios y de donación de voz. Su relevancia radica en el uso de arquitecturas modernas (Conformer) a gran escala (965M parámetros) y en la validación empírica de que el filtrado por confianza de ASR sobre datos sin etiquetar permite explotar horas masivas de audio.

El modelo tiene 962,9 millones de parámetros reales según los pesos en safetensors, una ventana de entrada de audio de 16 kHz mono y se distribuye bajo licencia Apache 2.0. Requiere `trust_remote_code=True` porque incluye código de modelado personalizado para reproducir el encoder de fairseq.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 con encoder Conformer (48 capas, dim. de modelo 1024, dim. feed-forward 2768) |
| Parametros totales | 962.899.106 (≈965M segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; entrada de 16 kHz mono, sin ventana de texto definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 7,7 GB); incluye checkpoint original fairseq en `fairseq/checkpoint.pt` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura wav2vec 2.0 en la que el encoder Transformer original se sustituye por un Conformer de 48 capas con dimensión de modelo 1024 y dimensión feed-forward 2768, sumando aproximadamente 965M de parámetros. El preentrenamiento autosupervisado se realizó sobre 471 000 horas de audio finlandés provenientes del archivo de radio y televisión de la Agencia Finlandesa de Arte y Cultura (KUVI, antes KAVI), junto con los conjuntos de entrenamiento de Finnish VoxPopuli, el corpus del Parlamento finlandés y Lahjoita puhetta. El pipeline de datos aplicó detección de actividad de voz, deduplicación basada en transcripciones y filtrado por confianza de ASR con umbral τ = −0,10 sobre las 2,1M de horas de audio broadcast en bruto.

El preentrenamiento se extendió durante 400 000 actualizaciones con tasa de aprendizaje 1e-4, procesando aproximadamente un minuto de audio por GPU en 512 GPUs. Posteriormente se realizó un ajuste fino con CTC sobre 4 600 horas de voz transcrita (Parlamento finlandés y Lahjoita puhetta) durante 45 000 actualizaciones, congelando el encoder de características CNN y usando 128 GPUs. La entrada es audio mono a 16 kHz con `do_normalize=True`. El modelo incluye código de modelado personalizado para replicar el encoder de fairseq, por lo que debe cargarse con `trust_remote_code=True`.

## Capacidades

- Reconocimiento automático del habla (ASR) en finlandés mediante decodificación CTC.
- Transcripción de audio de 16 kHz mono con normalización de entrada.
- Manejo de habla espontánea y de dominio broadcast (radio, televisión, parlamento).
- Robustez ante audio del mundo real (evaluado en el conjunto KAVI de habla broadcast).
- No soporta tool calling ni function calling (es un modelo puramente acústico-ASR).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al finlandés.
- No dispone de modo thinking, visión ni audio generativo; solo transcripción.

## Casos de uso

- Transcripción de archivos audiovisuales de radio y televisión: el modelo está entrenado sobre audio broadcast finlandés y obtiene WER de 20,75% en KAVI, lo que lo hace adecuado para digitalizar y buscar en archivos de medios públicos.
- Subtitulado automático de contenido en finlandés: permite generar subtítulos para vídeo bajo demanda o emisiones en directo con un pipeline CTC de bajo coste computacional.
- Análisis de sesiones parlamentarias: con WER de 7,78% en FP'16 y 6,45% en FP'20, es útil para transcribir debates legislativos y generar actas buscables.
- Investigación lingüística y corpus orales: facilita la creación de corpus transcritos a gran escala para estudios fonéticos o sociolingüísticos en finlandés.
- Asistentes de voz para atención al ciudadano: puede integrarse en sistemas de atención telefónica en finlandés para transcribir consultas y derivarlas a un agente o a un sistema de clasificación posterior.
- Evaluación de modelos ASR y experimentación acústica: sirve como baseline fuerte de 965M parámetros para comparar arquitecturas (Transformer, Conformer, E-Branchformer) en finlandés.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenido finlandés.

## Benchmarks y rendimiento

Resultados de WER (%) en test de los modelos X-Large ajustados (Tabla III del artículo), con recuento de parámetros equiparable. LP = Lahjoita puhetta, FP = Parlamento finlandés, CV = Common Voice 16.1, KAVI = habla broadcast real.

| Modelo | Parametros | LP | FP'16 | FP'20 | CV | FLEURS | KAVI |
|---|---|---|---|---|---|---|---|
| Transformer, 48 capas (baseline previo, 158K horas) | 965,5M | 16,37 | 7,81 | 6,43 | 5,42 | 9,96 | 22,42 |
| Transformer, 48 capas | 965,5M | **16,27** | 7,83 | **6,26** | 3,85 | 9,37 | **19,54** |
| **Conformer, 48 capas (este modelo)** | 964,7M | 17,13 | 7,78 | 6,45 | **3,68** | **9,08** | 20,75 |
| E-Branchformer, 48 capas | 965,6M | 16,74 | **7,63** | 6,38 | 4,45 | 9,13 | 19,96 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,9 GB solo para pesos (965M × 4 bytes), más activaciones y buffers de audio; en la práctica se recomienda al menos 8 GB.
- En fp16/bf16: aproximadamente 2 GB para pesos, con margen para activaciones; cabe en GPUs consumer de gama media.
- GPU recomendadas: NVIDIA A100 o H100 para procesamiento por lotes a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual o lotes pequeños.
- Cabe en GPUs consumer: sí, en RTX 3060 (12 GB) o superiores con cuantización o fp16; en GPUs de 8 GB puede requerir fp16 y lotes pequeños.
- Opciones de despliegue: `transformers` con `AutoModelForCTC` y `trust_remote_code=True`; también es posible exportar a ONNX o usar fairseq con el checkpoint original. No se documenta soporte nativo en vLLM, llama.cpp u Ollama (son para modelos de texto).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | WER (KAVI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conformer 48L (este modelo) | 964,7M | audio 16 kHz mono | 20,75 | Apache 2.0 | Hugging Face |
| Transformer 48L (misma familia) | 965,5M | audio 16 kHz mono | 19,54 | Apache 2.0 | Hugging Face |
| E-Branchformer 48L (misma familia) | 965,6M | audio 16 kHz mono | 19,96 | Apache 2.0 | Hugging Face |
| wav2vec 2.0 XLS-R (multilingüe, referencia externa) | ~964M (XLS-R 1B) | audio 16 kHz mono | no disponible para finlandés en esta comparativa | MIT / Apache 2.0 (según variante) | Hugging Face |

La comparativa se limita a la familia publicada en el mismo artículo, ya que no se dispone de datos de WER en finlandés para otros modelos en la información proporcionada. El Transformer de 48 capas de la misma familia obtiene el mejor WER en KAVI (19,54), mientras que el Conformer destaca en Common Voice (3,68) y FLEURS (9,08).

## Limitaciones y advertencias

- Modelo monolingüe: solo transcribe finlandés; no soporta otros idiomas.
- Sesgos potenciales derivados del corpus de entrenamiento (audio broadcast, parlamentario y de donación de voz), que puede sobrerrepresentar determinados registros, acentos o edades.
- Riesgo de alucinación en ASR: en pasajes con ruido, música o habla solapada puede generar transcripciones plausibles pero incorrectas; el WER en KAVI (20,75%) indica un margen de error considerable en audio real.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de usarlo en producción.
- El checkpoint original en fairseq requiere un fork específico del repositorio para cargarse.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda citar el artículo y revisar las condiciones de los corpus de origen (algunos pueden tener restricciones adicionales).
- No apto para tareas de texto, razonamiento, código o visión; es exclusivamente un modelo ASR.
- No se documentan tasas de error por subgrupos demográficos ni evaluaciones de robustez ante acentos no estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GetmanY1/wav2vec2-xlarge-conformer-48l-fi-471k-finetuned
- Modelo base (preentrenamiento): https://huggingface.co/GetmanY1/wav2vec2-xlarge-conformer-48l-fi-471k
- Artículo (arXiv): https://arxiv.org/abs/2610.13102
- Repositorio de código y configuraciones: https://github.com/aalto-speech/large-scale-monolingual-speech-foundation-models
- Fork de fairseq para el checkpoint original: https://github.com/Getmany1/fairseq
- Perfil del autor en Hugging Face: https://huggingface.co/GetmanY1
- Perfil de Tamas Grosz en Hugging Face: https://huggingface.co/Grosy
