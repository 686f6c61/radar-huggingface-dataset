# Dafisns/cohere-transcribe-2-nano-id-8020

## Resumen
`Dafisns/cohere-transcribe-2-nano-id-8020` es un ajuste fino completo del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0-nano` (arquitectura `cohere_asr_v2`, 472,8 millones de parametros) especializado en transcripcion de audio en indonesio. Lo publica el usuario Dafisns en Hugging Face el 26 de diciembre de 2026, bajo licencia Apache 2.0, y esta pensado para tareas de speech-to-text (STT) en ese idioma con un tamano reducido que permite desplegarlo en hardware modesto.

El ajuste se ha realizado sobre un corpus de YouTube en indonesio transcrito con `gemini-transcribe-1` (141.976 segmentos, 537,6 horas, con un 98,81 % de ese etiquetado), filtrado frente a fugas y mezclado con datos humanos y formales de anclaje procedentes de FLEURS, Common Voice 28, WorldSpeech, Hari Minggoean, Homostoria y Maleo Emotion. El autor declara un entrenamiento en dos fases (fase completa mas pulido con tasa de aprendizaje baja 50:50), SpecAugment ligero y seleccion de checkpoint mediante promediado uniforme sobre `valid.json`.

Su relevancia practica esta en que, segun los datos publicados por el autor, el modelo supera a `openai/whisper-large-v3` en WER agregado sobre dos paneles de evaluacion independientes (15,95 % frente a 18,39 % y 15,03 % frente a 17,42 % en modo single, y 15,32 % y 14,68 % en modo ensemble), con un tamano de parametros muy inferior al de Whisper Large v3. Ademas soporta tres modos de transcripcion (`verbatim`, `clean` y `consensus`), lo que anade flexibilidad frente a un ajuste convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `cohere_asr_v2` (transformer para reconocimiento automatico del habla) |
| Parametros totales | 472.762.743 (segun metadatos del Hub; la model card indica "450M" de forma aproximada) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo se publica en safetensors; no se documentan variantes GGUF, int8 ni int4) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura `cohere_asr_v2` del modelo base `CohereLabs/cohere-transcribe-2.0-nano`, una red de tipo transformer para transcripcion de audio. El ajuste publicado es un *full fine-tuning* de los 472,8 millones de pesos, no un adaptador (no se registran LoRA ni PEFT en las etiquetas ni en el README). El resultado se distribuye en safetensors (repo de 1,9 GB) y es compatible con el pipeline `automatic-speech-recognition` de `transformers`.

El entrenamiento empleo el corpus `Dafisns/indonesian-youtube-stt-gemini` (revision `72913a93`, 141.976 segmentos y 537,6 horas), etiquetado en un 98,81 % con `gemini-transcribe-1` y filtrado mediante comprobaciones cruzadas entre modelos y controles de fuga. Ese material se mezclo con datos humanos y formales de anclaje (FLEURS, Common Voice 28, WorldSpeech, Hari Minggoean, Homostoria y Maleo Emotion). El procedimiento se estructura en dos fases, una primera fase de entrenamiento completo y una segunda de pulido con tasa de aprendizaje reducida y reparto 50:50, complementadas con SpecAugment ligero. La seleccion del checkpoint final se hizo mediante promediado uniforme (*uniform checkpoint soup*) evaluado sobre `valid.json`; el checkpoint elegido se denomina `soup-polish-plus-start` (pasos 3600/3600). El autor no documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades
- Transcripcion de voz a texto en indonesio (ASR / STT) con salida de texto plano.
- Tres modos de generacion: `verbatim` (transcripcion literal), `clean` (limpieza de disfluencias y normalizacion superficial) y `consensus` (opcionalmente con ensemble y modelo de lenguaje).
- Decodificacion con busqueda por haz (*beam search*): el autor reporta resultados con beam 6 en modo single y ensemble frente a beam 5 en Whisper Large v3.
- Manejo de audio de dominios diversos: lectura (`bacaan`), noticias (`berita`), habla espontanea (`tuturan_spontan`), habla emocional (`ucapan_emosional`) y grabaciones largas (`rekaman_panjang`).
- Integracion directa con `transformers` mediante `pipeline("automatic-speech-recognition")`.
- No se documentan capacidades de traduccion, diarizacion de hablantes, puntuacion selectiva, tool calling, agentes ni vision. No se documenta modo de razonamiento ni etiquetas de razonamiento.

## Casos de uso
- **Transcripcion de contenido de YouTube en indonesio**: el modelo se ha entrenado sobre un corpus de YouTube en indonesio y soporta el dominio `rekaman_panjang` (grabaciones largas) con un WER del 17,58 % en modo single, por debajo del 24,17 % de Whisper Large v3 en el mismo panel. Es adecuado para generar subtitulos o indices de busqueda de videos.
- **Actas y notas de reunion en indonesio**: el modo `clean` elimina disfluencias y produce texto legible para actas; al ser un modelo de 473 M de parametros puede ejecutarse en servidores modestos con latencia baja.
- **Subtitulado de medios en tiempo cuasi-real**: el tamano reducido (frente a Whisper Large v3, con 1.550 M de parametros) facilita el despliegue en perifericos y servidores con GPU consumidoras, y reduce coste por minuto de audio.
- **Transcripcion de atencion al cliente y *contact center***: el dominio de habla espontanea (`tuturan_spontan`) es uno de los mejores cubiertos por el ajuste (17,48 % single frente a 18,78 % de Whisper Large v3), por lo que sirve para transcribir llamadas y alimentar sistemas de analitica de conversaciones.
- **Evaluacion y transcripcion de conjuntos de datos de audio**: la variante `consensus` permite obtener dos o mas transcripciones candidatas (single y ensemble) y comparar la coherencia entre decodificaciones, util en tareas de anotacion asistida y control de calidad.
- **Pipelines de subtitulado en CI/CD para podcasts y boletines**: al ser Apache 2.0 y compatible con `transformers`, se puede integrar en scripts automatizados que descarguen audio (por ejemplo, con `hf download`), invoquen `transcribe.py --mode verbatim` y generen archivos de texto versionados.
- **Procesamiento de audio en entornos con restricciones de VRAM**: con cuantizacion (aunque no documentada oficialmente) y un modelo sub-1B, cabe en GPU de 8 GB para inferencia en lotes pequenos, lo que permite desplegarlo en estaciones de trabajo sin GPUs de datacenter.

## Benchmarks y rendimiento

Los datos que siguen son los publicados por el autor en la model card; no se han reproducido de forma independiente. Todas las comparaciones se realizan sobre audio idéntico, referencias humanas y normalizaciones idénticas. Las diferencias negativas indican mejora de WER respecto a Whisper Large v3.

### Panel principal (2.011 clips, 5 dominios, referencia humana)

| Dominio | Whisper Large v3 (beam 5) | Nano inicial (`pilot250`) | Nano final (single, beam 6) | Δ single vs Whisper | Nano final (ensemble) | Δ ensemble vs Whisper |
|---|---:|---:|---:|---:|---:|---:|
| Overall (micro) | 18,39 % | 17,35 % | 15,95 % | -2,44 pp | 15,32 % | -3,07 pp |
| `bacaan` | 5,76 % | 7,00 % | 6,97 % | +1,21 pp | 5,54 % | -0,23 pp |
| `berita` | 21,64 % | 18,37 % | 17,23 % | -4,40 pp | 17,01 % | -4,63 pp |
| `tuturan_spontan` | 18,78 % | 19,78 % | 17,48 % | -1,29 pp | 16,84 % | -1,93 pp |
| `ucapan_emosional` | 42,96 % | 47,41 % | 43,60 % | +0,64 pp | 40,87 % | -2,09 pp |
| `rekaman_panjang` | 24,17 % | 19,82 % | 17,58 % | -6,59 pp | 17,76 % | -6,41 pp |

### Panel adicional (666 clips, 3 dominios, referencia humana)

| Dominio | Whisper Large v3 (beam 5) | Nano inicial (`pilot250`) | Nano final (single, beam 6) | Δ single vs Whisper | Nano final (ensemble) | Δ ensemble vs Whisper |
|---|---:|---:|---:|---:|---:|---:|
| Overall (micro) | 17,42 % | 16,40 % | 15,03 % | -2,39 pp | 14,68 % | -2,74 pp |
| `bacaan` | 6,70 % | 8,12 % | 7,95 % | +1,26 pp | 6,70 % | +0,00 pp |
| `berita` | 22,28 % | 20,04 % | 18,48 % | -3,80 pp | 18,39 % | -3,89 pp |
| `tuturan_spontan` | 15,89 % | 15,39 % | 13,67 % | -2,22 pp | 13,41 % | -2,48 pp |

### Common Voice 28 Indonesia (413 clips, 413 hablantes unicos)

| Dominio | Whisper Large v3 (beam 5) | Nano inicial (`pilot250`) | Nano final (single, beam 6) | Δ single vs Whisper | Nano final (ensemble) | Δ ensemble vs Whisper |
|---|---:|---:|---:|---:|---:|---:|
| Overall (micro) | 5,38 % | 8,36 % | 7,82 % | +2,44 pp | 5,50 % | +0,12 pp |
| `bacaan` | 5,38 % | 8,36 % | 7,82 % | +2,44 pp | 5,50 % | +0,12 pp |

El autor indica que los intervalos de confianza al 95 % calculados por bootstrap estan en los archivos `benchmark-8020-*.paired.json` del repositorio. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo es de ASR.

## Requisitos de hardware
- **VRAM estimada para inferencia**: no disponible de forma oficial. A partir del tamano de pesos (472,8 M de parametros; 1,9 GB en safetensors en precision de almacenamiento del repo), es razonable esperar menos de 2 GB en precision reducida y algo mas con margen para activaciones y batching; el autor no publica cifras medidas de VRAM.
- **GPU recomendadas**: no hay recomendacion oficial. Por tamano, el modelo es ejecutable en GPU consumidoras como RTX 4060, RTX 4070, RTX 4080 o RTX 4090 y en GPUs de datacenter como A10, L4, A100 o H100; el modelo base equivalente y el Whisper Large v3 son las referencias habituales.
- **Cabe en GPU consumidora**: si, dado que el modelo tiene 473 M de parametros; no obstante, no se han publicado mediciones especificas de latencia ni consumo en GPU consumidoras.
- **Opciones de despliegue**: integracion nativa con `transformers` mediante `pipeline("automatic-speech-recognition")` y con el script `transcribe.py` incluido en el repo. No se ha confirmado soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; el repo incluye `requirements.txt` y un comando `hf download` explicito.
- **Latencia y throughput**: no disponibles. El autor no reporta mediciones de RTF (real-time factor), throughput ni latencia por minuto de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER en panel principal (autor) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Dafisns/cohere-transcribe-2-nano-id-8020` | 472,8 M | no disponible | 15,95 % single / 15,32 % ensemble | Apache 2.0 | Hugging Face, descargas 0 |
| `openai/whisper-large-v3` | 1.550 M | 30 s (ventana fija de audio) | 18,39 % (beam 5) | MIT | Hugging Face, ampliamente usado |
| `CohereLabs/cohere-transcribe-2.0-nano` (base) | 472,8 M | no disponible | no disponible en el repo del autor | Apache 2.0 | Hugging Face |
| Nano inicial (`pilot250`) del mismo autor | 472,8 M | no disponible | 17,35 % single | Apache 2.0 | no disponible publicamente |

El punto de comparacion mas relevante es Whisper Large v3, con el que el autor compara en todos los paneles. En el panel principal el ajuste mejora el WER global en 2,44 pp en single y 3,07 pp en ensemble, y en el panel adicional en 2,39 pp y 2,74 pp respectivamente. En Common Voice 28 Indonesia, sin embargo, Whisper Large v3 sigue siendo mejor (5,38 % frente a 7,82 % single), aunque el modo ensemble iguala practicamente el rendimiento (5,50 %). No se han publicado comparaciones con otros modelos de ASR en indonesio (por ejemplo, MMS, SeamlessM4T ni variantes de Whisper ajustadas).

## Limitaciones y advertencias
- **Dominio**: el rendimiento es desigual por dominio. En `bacaan` (lectura) y `ucapan_emosional` el modo single queda por detras de Whisper Large v3 (6,97 % frente a 5,76 % y 43,60 % frente a 42,96 %, respectivamente). En Common Voice 28 Indonesia pierde 2,44 pp frente a Whisper en single.
- **Ensemble y modo `consensus` cuestan mas**: las cifras de ensemble implican ejecutar el modelo mas de una vez y/o un modelo de lenguaje adicional; no se documenta el coste computacional incrementado.
- **Sesgos**: el entrenamiento se hizo principalmente con audio de YouTube transcrito por un modelo de terceros (`gemini-transcribe-1`), con el 98,81 % de etiquetas no humanas; pueden heredarse sesgos de ese etiquetador y del canal de YouTube (acentos, formatos, calidad de grabacion).
- **Riesgo de alucinacion**: el autor no publica tasas de alucinacion ni estudios de sesgo; al ser un modelo de ASR, es plausible que inserte o invente texto en segmentos de silencio o ruido, pero no hay datos verificables.
- **Idioma**: solo indonesio (`id`). No se documenta soporte multilingue ni de cambio de idioma.
- **Contexto**: no se documenta la longitud maxima de audio procesable; no asumir ventanas arbitrarias sin probar con el script `transcribe.py`.
- **Licencia**: Apache 2.0 permite uso comercial y modificaciones, pero exige conservar atribuciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano`. Verificar la compatibilidad de los datos de entrenamiento (YouTube) para el caso de uso previsto: la licencia del modelo no exime de los derechos de los audios originales.
- **Madurez**: 0 descargas y 0 likes en Hugging Face en la fecha de creacion (26-12-2026); no existe una validacion externa independiente de los resultados publicados. No se documentan pruebas de produccion ni integraciones oficiales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Dafisns/cohere-transcribe-2-nano-id-8020
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset principal: https://huggingface.co/datasets/Dafisns/indonesian-youtube-stt-gemini
- Repositorio asociado (incluye `transcribe.py`, `requirements.txt` y los archivos `benchmark-8020-*.paired.json`): https://huggingface.co/Dafisns/cohere-transcribe-2-nano-id-8020/tree/main
- Paper, blog y demo: no disponibles en la informacion proporcionada.
