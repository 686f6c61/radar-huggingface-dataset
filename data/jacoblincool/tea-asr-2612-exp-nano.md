# JacobLinCool/TEA-ASR-2612-exp-Nano

## Resumen
TEA-ASR-2612-exp-Nano es un modelo experimental de reconocimiento automático del habla (ASR), desarrollado por JacobLinCool, especializado en mandarín de Taiwán y en habla con alternancia de idiomas entre mandarín e inglés (code-switching). Es un ajuste fino (fine-tune) del checkpoint CohereLabs/cohere-transcribe-2.0-nano y cuenta con 455.948.663 parámetros en pesos BF16, con una arquitectura basada en el encoder-decoder de Cohere ASR v2 (`cohere_asr_v2`) disponible en la librería Transformers.

El modelo resuelve dos problemas concretos del ASR en mandarín de Taiwán: la salida directa en escritura tradicional (sin necesidad de conversión posterior mediante OpenCC) y la transcripción de fragmentos bilingües donde el inglés debe conservarse en su forma original. Sobre 5.499 clips de evaluación reservados de Common Voice zh-TW, el modelo reporta un error mixto sensible al script del 11,54 %, usando el mismo prompt automático de idioma y modo verbatim que el modelo base para la comparativa.

Su relevancia actual reside en la combinación de tres capacidades poco frecuentes en modelos de este tamaño: transcripción en streaming de baja latencia (P95 de primera visualización de 1,294 s en una A100 tras el calentamiento), aplicación de hotwords personalizadas en tiempo de decodificación y salida incremental con prefijo comprometido frente a texto parcial revisable. El repositorio incluye un runtime propio (`tea_asr`) que añade decodificación contextual e inferencia incremental, además de la carga estándar mediante Transformers para transcripción offline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder `cohere_asr_v2` (familia Cohere Transcribe 2.0); detalles internos de capas y dimensiones de atención no disponibles |
| Parametros totales | 455.948.663 (metadatos del Hub); el 2B de la misma familia no se detalla aquí |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en BF16; no se documentan cuantizaciones GGUF, int8 ni int4) |
| Idiomas soportados | zh (mandarín de Taiwán, escritura tradicional) y en; soporte de code-switching mandarín-inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (checkpoint BF16 autocontenido; tamaño del repositorio 0,9 GB) |

## Arquitectura y entrenamiento
El modelo parte de CohereLabs/cohere-transcribe-2.0-nano (clave de checkpoint `d99838e261282b5198596c33d7a106ca66230ff0`) y hereda la arquitectura `cohere_asr_v2` registrada en el Hub. El ajuste fino se ha realizado sobre un conjunto de datos mixto que combina JacobLinCool/TEA-ASR-Synthetic-Speech (habla sintética en mandarín de Taiwán), JacobLinCool/common_voice_19_0_zh-TW, CAiRE/ASCEND (habla bilingüe espontánea con alternancia mandarín-inglés), openslr/librispeech_asr y google/fleurs. No se documenta el número total de tokens ni horas de audio empleadas, ni si se aplicaron fases de RLHF o DPO.

Las innovaciones técnicas destacables están en el runtime y en el procedimiento de decodificación más que en el encoder o decoder en sí. El runtime `tea_asr` implementa un decodificador que admite hotwords en tiempo de ejecución (refuerza continuaciones plausibles de tokens y suprime refuerzos repetidos; una lista vacía desactiva el sesgo) y produce salida dual en streaming: `committed_delta`, un prefijo que el usuario debe añadir de forma aditiva, y `partial`, un texto revisable que se reemplaza en cada actualización. Además, la decodificación emplea búsqueda con 3 haces, parada temprana y penalización de longitud 0,0, e impide dentro de cada generación que se repita una secuencia de 12 tokens, lo que limita la salida desbocada a costa de bloquear repeticiones legítimas. El modelo también acepta `language=None` para activar el modo automático de idioma y `transcript_mode="verbatim"`, que son las opciones recomendadas por el autor.

## Capacidades
- Transcripción de mandarín de Taiwán con salida directa en escritura tradicional, sin postprocesado OpenCC ni conversión de script.
- Alternancia de idiomas mandarín-inglés dentro de una misma locución, conservando los fragmentos en inglés en su forma original.
- Hotwords personalizadas en tiempo de ejecución (nombres propios, términos técnicos, expresiones cortas) con refuerzo de su probabilidad de decodificación.
- Streaming de baja latencia con dos flujos de salida: prefijo comprometido (`committed_delta`) y texto parcial revisable (`partial`).
- Modo offline sencillo mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor.apply_transcription_request` (WAV o FLAC mono a 16 kHz, float32 al decodificador).
- Entrada por stdin como PCM con signo de 16 bits, mono, little-endian a 16 kHz para transcripción en directo.
- Soporte de modo automático de idioma (`language=None`) y modo verbatim.
- No se documentan capacidades de visión, audio de otro tipo (música, diarización) ni tool calling.

## Casos de uso
- Subtitulado y transcripción de reuniones en Taiwán: el modelo genera escritura tradicional directamente, evitando la conversión OpenCC posterior, y el runtime `tea_asr` admite hotwords como "臺積電" o "新竹科學園區" para nombres propios y productos.
- Transcripción en directo de conferencias y clases: el modo `--stream` con `--cuda-graph --delta` permite consumir PCM de 16 kHz por stdin y publicar un prefijo comprometido estable más un parcial revisable, con un objetivo de primera visualización de 1-2 s (P95 medido de 1,294 s en una A100).
- Atención al cliente con pistas de audio bilingües: escenarios reales en Taiwán mezclan mandarín e inglés en una frase; este modelo transcribe ambos segmentos en la misma locución sin cambiar de modelo.
- Normalización de grabaciones de Contact Center para analítica: el checkpoint BF16 se carga mediante SSH (AutoModelForSpeechSeq2Seq) sin código extra de proyecto, lo que simplifica pipelines batch de transcripción sobre ficheros de gran lote.
- Sistemas de búsqueda y archivado por texto de audio de medios en Taiwán: la salida directa en escritura tradicional permite indexar documentos sin normalización de glifos ni riesgo de inconsistencia entre conversiones OpenCC.
- Evaluación y comparación de ASR para equipos de lingüística: el repositorio publica `evaluation.json` y `provenance.json` con resultados en 5.499 clips reservados de Common Voice zh-TW (error mixto del 11,54 %) y la comparativa frente al modelo base, útil como referencia reproducible.
- Prototipado y demo con sesiones por worker CUDA: el runtime crea sesiones independientes por audio, lo que facilita servidores concurrentes con un recognizer por worker CUDA.

## Benchmarks y rendimiento

| Benchmark | TEA-ASR-2612-exp-Nano | Base Nano + OpenCC s2tw |
|---|---|---|
| Common Voice zh-TW, 5.499 clips reservados, error mixto sensible a script | 11,54 % | Valores no disponibles en la información proporcionada para esta columna |
| Primera visualización en streaming (P95, una A100, tras calentamiento) | 1,294 s | No disponible |
| Objetivo de primera visualización *en diseño* | 1-2 s | No disponible |

Las condiciones de la comparativa indicada en la model card son: mismo prompt automático de idioma, modo verbatim, búsqueda con 3 haces con parada temprana, penalización de longitud 0,0, BF16, lotes de 48 y sin hotwords. No se han publicado resultados de MMLU, GSM8K, HumanEval ni WER numéricos por condición fuera de las cifras anteriores en la información disponible; no se inventan valores.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 1 GB de pesos, más activaciones y el grafo CUDA cuando se habilita (`--cuda-graph`); no se documenta un valor numérico oficial de VRAM total.
- GPU recomendadas: el texto cita rigurosamente una A100 como entorno de referencia para las mediciones de streaming; el modelo debe cargarse con una GPU NVIDIA con soporte BF16. No se documentan H100, RTX 4090 ni otras tarjetas concretas.
- Cabe en GPU de consumo: el tamaño de pesos (0,46 B) sugiere viabilidad en tarjetas con BF16 y al menos 1-2 GB libres, pero el autor no lo confirma explícitamente; no se dispone de dato oficial.
- Opciones de despliegue: `tea_asr` (runtime propio del repositorio) para streaming y hotwords; Transformers 5.27.1 con PyTorch 2.9.1 y CUDA 12.9 para offline; `python -m tea_asr` como CLI. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primera visualización P95 de 1,294 s en una A100 con `--cuda-graph` tras calentamiento; no se documenta throughput (RTF ni factor de tiempo real).
- Restricción práctica: un recognizer por worker CUDA concurrente y una sesión nueva por cada audio; los cortes o `flush` pueden cerrar la locución y las actualizaciones truncadas pueden perder texto (comprobar `event.truncated`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TEA-ASR-2612-exp-Nano (este) | 455.948.663 (BF16) | No disponible | Mandarín de Taiwán + en (code-switching) | Apache-2.0 | Hugging Face, Transformers + `tea_asr` |
| CohereLabs/cohere-transcribe-2.0-nano | No disponible en la información | No disponible | Multilingüe base (variante nano) | Consultar la ficha del base | Hugging Face |
| TEA-ASR-2612-exp-2B (hermano de familia) | No disponible en la información | No disponible | Mandarín de Taiwán + en | Apache-2.0 presumible por familia (no confirmado) | Hugging Face (interfaz compartida) |
| Bases genéricas de ASR para zh-TW | No disponible en la información | No disponible | zh, en | Variable | No disponible |

La comparativa directa más cercana es con el checkpoint base `cohere-transcribe-2.0-nano`, del que este modelo es un ajuste fino. La diferencia medible reportada es la salida directa en escritura tradicional sin OpenCC (con error mixto del 11,54 % en 5.499 clips), además del runtime de streaming y hotwords que el base no documenta. El resto de modelos comparables dentro de la misma categoría (ASR para mandarín de Taiwán en versión reducida) no está documentado con cifras en la información proporcionada.

## Limitaciones y advertencias
- El modelo es experimental ("exp") y su versión corresponde a una revisión de 2026-12-26; el autor no garantiza estabilidad de la interfaz ni del comportamiento.
- El pipeline genérico `automatic-speech-recognition` de Transformers, en la versión probada (5.27.1), omite el prompt de decoder requerido por el modelo. Hay que usar `AutoProcessor.apply_transcription_request` o el runtime `tea_asr`.
- La restricción de no repetir una secuencia de 12 tokens dentro de una generación limita el desbocamiento de salida, pero interfiere con repeticiones legítimas (por ejemplo, listas o locuciones con eco).
- Las actualizaciones truncadas pueden perder texto; en producción hay que comprobar `event.truncated` antes de dar por cerrado un segmento.
- Sesgos por dominios de entrenamiento: los datos mixtos proceden principalmente de corpus sintéticos y de Common Voice zh-TW, ASCEND, LibriSpeech y FLEURS; la cobertura de acentos, jerga, audio con ruido o hablas de otras variedades del chino no está documentada.
- Riesgo de alucinación: el decodificador verbatim y las hotwords pueden inducir a veces tokens plausibles no presentes en el audio; la model card no reporta tasas de alucinación medidas.
- La longitud de contexto no está documentada, lo que impide establecer límites seguros de duración de audio por llamada sin pruebas propias.
- Licencia Apache-2.0 permite uso comercial, pero el checkpoint hereda las obligaciones del modelo base; conviene revisar la ficha de `CohereLabs/cohere-transcribe-2.0-nano` antes de llevarlo a producción.
- El conjunto de datos y los metadatos de evaluación (`evaluation.json`, `provenance.json`) son del propio autor; la comparativa de rendimiento se limita a las condiciones declaradas (sin hotwords, BF16, lotes de 48) y no cubre las condiciones de despliegue que el usuario final vaya a tener.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-Nano
- Modelo hermano 2B: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-2B
- Evaluación del autor: ./evaluation.json (dentro del repositorio del modelo)
- Procedencia de pesos: ./provenance.json (dentro del repositorio del modelo)
- Runtime `tea_asr`: https://huggingface.co/JacobLinCool/TEA-ASR-2612-exp-Nano/tree/main/tea_asr
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano/tree/d99838e261282b5198596c33d7a106ca66230ff0
- Datasets: https://huggingface.co/datasets/JacobLinCool/TEA-ASR-Synthetic-Speech , https://huggingface.co/datasets/JacobLinCool/common_voice_19_0_zh-TW , https://huggingface.co/datasets/CAiRE/ASCEND , https://huggingface.co/datasets/openslr/librispeech_asr , https://huggingface.co/datasets/google/fleurs
