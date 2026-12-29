# Dafisns/cohere-transcribe-2-nano-id-8020

## Resumen

Cohere Transcribe 2 Nano Indonesian es un ajuste fino completo (*full fine-tuning*) del modelo CohereLabs/cohere-transcribe-2.0-nano, desarrollado por el usuario Dafisns, especializado en reconocimiento automático del habla (ASR) en indonesio. El modelo cuenta con 472.762.743 parámetros en precisión bfloat16 y se distribuye en formato safetensors bajo la arquitectura propietaria `cohere_asr_v2` de la librería transformers.

Resuelve la necesidad de transcripción fiable de audio en indonesio, un idioma con menor representación en los modelos ASR generalistas. Su relevancia radica en que, con menos de la tercera parte de parámetros que Whisper Large v3 (1,55B), consigue reducir el WER global en un 13,3% relativo en su panel principal de evaluación, gracias a un corpus de entrenamiento específico de 616,7 horas sin fugas de datos.

Entre sus características técnicas destacan el soporte de modo verbatim y clean, el procesamiento automático de audio de formato largo (más de 35 segundos) y la generación de marcas temporales a nivel de palabra con resolución de 10 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2 (secuencia a secuencia de ASR) |
| Parametros totales | 472.762.743 (aproximadamente 450M a bfloat16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (soporta audio largo-forma automático >35 s) |
| Tipos de cuantizacion | no disponible (entrenado en bfloat16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en el backbone `CohereLabs/cohere-transcribe-2.0-nano`, una arquitectura secuencia a secuencia de ASR (`cohere_asr_v2`) que procesa audio a 16 kHz mono y genera transcripciones junto con logits de alineación para marcas temporales de palabra. El ajuste fino se realizó en dos etapas (*Stage 2A* y *Stage 2B 50:50 Human/Formal Polish*) sobre un corpus curado de 616,7 horas: 537,6 horas de YouTube en indonesio de cinco dominios (revisión `72913a93` del dataset `Dafisns/indonesian-youtube-stt-gemini`, con un 98,81% de filtrado cruzado entre modelos mediante `gemini-transcribe-1`) más 79,1 horas de corpus de referencia humano y formal (WorldSpeech, FLEURS, Common Voice 28 ID, Hari Minggoean, Homostoria y Maleo Emotion). La selección del punto de control final combinó un *uniform FP32 checkpoint soup* (`soup-polish-plus-start`) evaluado sobre un panel de desarrollo `valid.json`, buscando eliminar fugas de datos (*zero leakage*).

La innovación clave del modelo es el equilibrio entre tamaño compacto y precisión específica de idioma: logra mejorar a Whisper Large v3 en varios dominios del panel principal con 472M parámetros frente a 1,55B, lo que permite despliegues mucho más ligeros. El modelo soporta dos modos de transcripción (verbatim y clean), inferencia en modo greedy o con `num_beams=6` para máxima precisión, y decodificación con `return_alignment_logits=True` para recuperar marcas temporales de palabra vía `align_word_timestamps`.

## Capacidades

- Transcripción de voz a texto en indonesio para audio de 16 kHz mono, tanto local como URL o array.
- Modo de transcripción `verbatim` (fiel al audio) o `clean` (normalizado).
- Procesamiento automático de audio de larga duración (más de 35 segundos) fragmentando en chunks.
- Generación de marcas temporales a nivel de palabra con resolución de 10 ms mediante `return_alignment_logits=True`.
- Inferencia con decodificación greedy o beam search (`num_beams=6` recomendado para máxima precisión).
- Compatible con `transformers >= 5.27.0` vía `AutoProcessor`, `AutoModelForSpeechSeq2Seq` y `processing_cohere_asr_v2`.
- No se documentan capacidades de traducción, diarización de hablantes, detección de emociones ni tool calling / agentes.

## Casos de uso

- Subtitulado automático de contenido de YouTube en indonesio: el modelo genera transcripciones con marcas temporales a nivel de palabra (resolución de 10 ms), permitiendo crear archivos SRT/VTT enriquecidos para contenido largo-forma de cinco dominios (noticias, lectura, habla espontánea).
- Generación de actas y transcripciones de reuniones en indonesio: con `transcript_mode="clean"` se obtienen textos legibles y normalizados, adecuados para resúmenes y agendas corporativas.
- Análisis de medios y monitorización de noticias en indonesio: el modelo logra el mayor diferencial frente a Whisper Large v3 en el dominio `berita` (-4,40 pp de WER en el panel principal), lo que lo hace idóneo para pipelines de indexing de medios.
- Despliegue en entornos con recursos limitados: con 472M parámetros y ~0,95 GB en bfloat16, se puede servir en GPUs de consumo, algo inviable para Whisper Large v3 en el mismo presupuesto de VRAM.
- Sistemas de accesibilidad (subtítulos para personas con discapacidad auditiva): la combinación de word timestamps y modo verbatim facilita la sincronización con la reproducción de vídeo.
- Investigación sobre ASR para idiomas de bajos recursos: el modelo sirve de base reproducible bajo Apache 2.0 para experimentos comparativos y ajustes adicionales en lenguas austronesias.
- Transcripción de llamadas y atención al cliente en indonesio: la ventana de audio largo-forma automática (>35 s) evita trocear manualmente grabaciones conversacionales extendidas.

## Benchmarks y rendimiento

Evaluación WER en indonesio (beam 6 para Cohere 2 Nano ID, beam 5 para Whisper Large v3), emparejada sobre el mismo audio y normalización:

Panel principal (2.011 clips humanos, 5 dominios):

| Dominio | Whisper Large v3 | Cohere 2 Nano ID | Δ vs Whisper | 95% CI |
|---|---:|---:|---:|---:|
| Overall (micro) | 18,39% | 15,95% | -2,44 pp (-13,3% rel) | [-3,41, -1,58] |
| rekaman_panjang | 24,17% | 17,58% | -6,59 pp | [-11,29, -2,75] |
| berita | 21,64% | 17,23% | -4,40 pp | [-6,34, -2,75] |
| tuturan_spontan | 18,78% | 17,48% | -1,29 pp | [-2,28, -0,27] |
| ucapan_emosional | 42,96% | 43,60% | +0,64 pp | [-3,13, +4,44] |
| bacaan | 5,76% | 6,97% | +1,21 pp | [+0,45, +2,01] |

Panel adicional (666 clips humanos, 3 dominios):

| Dominio | Whisper Large v3 | Cohere 2 Nano ID | Δ vs Whisper | 95% CI |
|---|---:|---:|---:|---:|
| Overall (micro) | 17,42% | 15,03% | -2,39 pp (-13,7% rel) | [-3,60, -1,37] |
| berita | 22,28% | 18,48% | -3,80 pp | [-6,08, -2,14] |
| tuturan_spontan | 15,89% | 13,67% | -2,22 pp | [-3,19, -1,10] |
| bacaan | 6,70% | 7,95% | +1,26 pp | [-0,87, +3,50] |

Common Voice 28 Indonesia (413 clips, 413 hablantes únicos):

| Dominio | Whisper Large v3 | Cohere 2 Nano ID | Δ vs Whisper | 95% CI |
|---|---:|---:|---:|---:|
| bacaan | 5,38% | 7,82% | +2,44 pp | [+1,09, +3,86] |

Los intervalos de confianza se obtuvieron con bootstrap de 10.000 réplicas y se almacenan en la carpeta `eval/` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: ~1,0 GB para los pesos (472,8M parámetros) más tensores de activación y caché de audio; con un batch de chunks largos, planificar entre 2 y 4 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM (RTX 3050/3060, RTX 4060, L4 o superiores); sin necesidad de A100/H100 para inferencia unitaria.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4070/4080/4090, incluso en portátiles con 6-8 GB.
- Despliegue: soporte nativo vía transformers (`AutoModelForSpeechSeq2Seq`, `AutoProcessor`) con `device_map="auto"`. No se documentan despliegues con vLLM, Ollama, TGI o llama.cpp en la información disponible.
- Latencia y throughput estimados: no se han publicado cifras concretas. El modelo recomienda `num_beams=6` para máxima precisión, lo que incrementa la latencia respecto a greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio largo | WER panel principal (ID) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere 2 Nano ID (este modelo) | 472,8M | Audio largo-forma automático >35 s | 15,95% (beam 6) | Apache 2.0 | Hugging Face (transformers >=5.27.0) |
| openai/whisper-large-v3 | 1,55B | Chunks de 30 s nativos | 18,39% (beam 5) | MIT (según repositorio upstream) | Hugging Face (transformers, faster-whisper) |
| CohereLabs/cohere-transcribe-2.0-nano (base) | ~450M | Igual que el ajuste | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| Whisper-small | no disponible en la información proporcionada | no disponible | no disponible | MIT | Hugging Face |

Comparativa en tamaño: este modelo es aproximadamente 3,3 veces menor que Whisper Large v3 y obtiene mejor WER global en indonesio pese a su menor tamaño. No hay datos de benchmark publicados para el modelo base original en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de corpus: el entrenamiento proviene principalmente de YouTube de cinco dominios; puede degradarse en otros registros (p. ej., dialectos regionales no representados).
- Riesgo de alucinación en segmentos con ruido, música o silencios largos, como es habitual en modelos ASR secuencia a secuencia.
- En el dominio `bacaan` (lectura) y en Common Voice 28 ID, Whisper Large v3 obtiene WER inferior en 1,2–2,4 pp, por lo que este modelo no es universalmente superior.
- En `ucapan_emosional` (habla emocional) el diferencial frente a Whisper es prácticamente nulo (+0,64 pp, con CI que cruza cero).
- Soporta solo indonesio: no realiza detección de idioma ni traducción.
- Compatibilidad: requiere `transformers >= 5.27.0` y registrar manualmente el código de idioma `id` en `processing_cohere_asr_v2.LANGUAGES`.
- Licencia Apache 2.0 (permite uso comercial), pero el modelo base y los corpus de evaluación tienen sus propias condiciones (p. ej., Common Voice); verificar antes de uso comercial las licencias de los datasets de entrenamiento.
- No se documenta cuantización publicada (GGUF, GPTQ, AWQ), por lo que el despliegue ligero depende de bfloat16/float16.
- El autor del repositorio es Dafisns (no CohereLabs), por lo que no existe respaldo ni SLA oficial del modelo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dafisns/cohere-transcribe-2-nano-id-8020
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset de entrenamiento: https://huggingface.co/datasets/Dafisns/indonesian-youtube-stt-gemini
- Carpeta de evaluación (en el repositorio): ./eval
