# akcanca/hulhulu-1.1

## Resumen

hulhulu-1.1 es un modelo de reconocimiento automático del habla (ASR) en turco, desarrollado por Mustafa Akcanca, que toma como base el checkpoint openai/whisper-large-v3 y lo ajusta de forma completa para dominar tanto el habla espontánea de directos de videojuegos como el habla leída, parlamentaria, audiolibros y pódcasts en turco. Su versión predecesora, hulhulu-1, se entrenó exclusivamente con audio de retransmisiones en directo, caracterizadas por habla rápida, coloquial, con jerga, sonido de juego y música bajo la voz; la versión 1.1 amplía el corpus para cubrir también el registro formal y cuidado del turco.

El modelo mantiene el rendimiento de hulhulu-1 en clips de directo (21,5 % de WER frente a 21,6 %) y reduce de forma notable los errores en habla leída y emisiones: FLEURS-TR clean baja de 5,79 % a 5,15 %, CommonVoice-17-TR de 9,56 % a 7,24 % y MediaSpeech-TR de 10,59 % a 8,65 %. Se distribuye en dos repositorios equivalentes: pesos para transformers en precisión media (3,1 GB) y pesos en formato CTranslate2 para faster-whisper, acompañados de un script de transcripción que implementa dos reglas propias (ventanas sin detector de voz y regla de silencio). La licencia CC BY-SA 4.0 permite uso comercial con atribución y obligación de compartir igual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) | 
| Parámetros totales | 1.543.490.560 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventanas de audio de hasta 30 s) |
| Tipos de cuantización | Pesos en float16 (transformers) y CTranslate2 (faster-whisper); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Turco (tr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | Safetensors (transformers) y CTranslate2 (faster-whisper) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3`, con toda la arquitectura transformer encoder-decoder destacada y todos los pesos reentrenados, con tasas de aprendizaje entre 1e-5 y 2e-5. Se ejecutaron dos líneas de entrenamiento sobre los mismos datos: una que continúa los pesos de hulhulu-1 y otra que reinicia desde el modelo base; los pesos publicados son el promedio de ambas líneas y de dos ejecuciones breves de corrección.

El corpus de entrenamiento supone aproximadamente 2.400 horas de audio, segmentado en ventanas de como máximo 30 s: 597 horas de retransmisiones en directo de 65 streamers turcos (el audio de hulhulu-1, no publicado), 490 horas de discursos parlamentarios (WorldSpeech, parte de entrenamiento, con 15 sesiones reservadas), 214 horas de habla leída (ISSAI Turkish Speech Corpus, parte de entrenamiento), 634 horas de audiolibros (subconjunto de KIRAAT) y 418 horas de pódcasts. No se detalla en la información disponible si el ajuste incluyó RLHF o DPO.

La innovación operativa está en el script `transcribe.py` incluido en el repositorio CTranslate2: genera ventanas de hasta 30 s sin detector de voz ni tokens de marca de tiempo, cortando cada ventana en el momento más silencioso de sus últimos 6 s y decodificando por lotes; además aplica una regla de silencio que consulta la probabilidad de terminación inmediata del modelo (si es ≥ 0,5 la ventana queda vacía), evitando que el decodificador escriba texto sobre silencios o música.

## Capacidades

- Reconocimiento automático del habla en turco sobre audio de hasta 30 s por ventana, con manejo de audio largo mediante segmentación.
- Transcripción de habla coloquial y espontánea con jerga, palabras malsonantes, música y sonido de juego de fondo, y voces solapadas (caso de directos).
- Transcripción de habla formal y leída: discursos parlamentarios, audiolibros, pódcasts y habla de dominio médico.
- Robustez frente a ruido y compresión: evaluado con conjuntos FLEURS-TR con ruido añadido y con códec.
- Salida con segmentos y tiempos por palabra mediante la opción `--json` de `transcribe.py`.
- Entrada de audio o vídeo: acepta cualquier formato legible por ffmpeg (clips `.mp4`, `.wav`, etc.) y carpetas completas.
- Supresión de texto sobre silencio o música mediante la regla de silencio del script.
- No se documentan capacidades de tool calling, agentes, visión ni otros idiomas distintos del turco.

## Casos de uso

- Moderación y análisis de directos en Twitch u otras plataformas: el modelo está entrenado específicamente con audio de streamers turcos, de modo que transcribe habla rápida, coloquial y con voces solapadas que los ASR genéricos fallan al procesar.
- Subtitulado automático de vídeo en turco: `transcribe.py` acepta directamente `.mp4` y emite segmentos con tiempos por palabra (`--json`), lo que permite generar ficheros de subtítulos sin detector de voz adicional.
- Actas de sesiones parlamentarias: con 490 horas de discursos parlamentarios en entrenamiento, transcribe registro formal y discurso institucional con un WER de 8,65 % en MediaSpeech-TR.
- Generación de audiolibros y accesibilidad: las 634 horas de audiolibros de KIRAAT cubren lectura pausada y dicción clara; útil para transcribir contenido editorial y alimentar índices de búsqueda.
- Indexación y búsqueda de pódcasts: 418 horas de pódcasts en entrenamiento hacen al modelo adecuado para pipelines que convierten episodios largos en texto indexable.
- Documentación clínica hablada: el conjunto Medical-TR, no presente en el entrenamiento, obtiene un 2,98 % de WER, lo que respalda su uso en dictado médico en turco.
- Transcripción en tiempo real de partidas o retransmisiones con música de fondo: la regla de silencio evita alucinaciones de créditos o muletillas durante pausas y música, problema habitual en llamadas simples a faster-whisper.

## Benchmarks y rendimiento

Clips de directo mecanografiados a mano (65 segmentos de 30 s, 32 minutos, 1.549 palabras, 12 streamers turcos; WER con normalizador neutral para el turco hablado):

| Sistema | WER | WER estricto |
|---|---:|---:|
| hulhulu-1.1, `transcribe.py` | 21,5 % | 24,6 % |
| hulhulu-1, `transcribe.py` | 21,6 % | 24,8 % |

La diferencia no es significativa (0,13 puntos; intervalo del 95 % de 1,33 a favor del nuevo modelo a 1,16 en contra, bootstrap sobre clips). Con una llamada simple a faster-whisper, hulhulu-1.1 obtiene 22,1 % (diferencia no significativa de 0,58 puntos frente al script).

Conjuntos públicos del Turkish ASR Benchmark (WER, menor es mejor; medición con faster-whisper, beam 5, sin detector de voz, normalizador y puntuación del propio benchmark):

| Conjunto | hulhulu-1.1 | hulhulu-1 |
|---|---:|---:|
| FLEURS-TR clean | 5,15 | 5,79 |
| FLEURS-TR +noise | 6,26 | 8,69 |
| FLEURS-TR +codec | 5,45 | 6,68 |
| FLEURS-TR +noise+codec | 8,83 | 12,56 |
| CommonVoice-17-TR | 7,24 | 9,56 |
| MediaSpeech-TR | 8,65 | 10,59 |
| Medical-TR | 2,98 | 3,75 |

Advertencia de interpretación: los datos de entrenamiento de hulhulu-1.1 incluyen las partes de entrenamiento de FLEURS y Common Voice 17, por lo que esos conjuntos son in-domain; MediaSpeech y el conjunto médico no están presentes en el entrenamiento en ninguna forma.

## Requisitos de hardware

- VRAM estimada: alrededor de 3 GB en float16 para los 1.543 millones de parámetros; el repositorio ocupa 3,1 GB en disco.
- GPU recomendadas: el autor midió los resultados en una RTX 3090; cualquier GPU con ≥ 4 GB de VRAM en float16 debería ser suficiente (RTX 3060, RTX 4060 en adelante).
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM en float16; con cuantizaciones de CTranslate2 (no documentadas) el requisito podría reducirse.
- Opciones de despliegue: faster-whisper 1.2.1 con los pesos `akcanca/hulhulu-1.1-ct2` (recomendado, con `transcribe.py`), o la pipeline de transformers con `akcanca/hulhulu-1.1` y `chunk_length_s=30`. No se documentan otras opciones como vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hulhulu-1.1 | 1.543 M | Ventanas de 30 s | Ver tabla de benchmarks (FLEURS-TR clean 5,15; CommonVoice-17-TR 7,24; MediaSpeech-TR 8,65; Medical-TR 2,98) | CC BY-SA 4.0 | Hugging Face (transformers y CTranslate2) |
| hulhulu-1 | No disponible (misma base) | Ventanas de 30 s | FLEURS-TR clean 5,79; CommonVoice-17-TR 9,56; MediaSpeech-TR 10,59; Medical-TR 3,75 | No disponible en la información | Hugging Face |
| openai/whisper-large-v3 | 1.543 M | Ventanas de 30 s | No disponible en la información | No disponible en la información | Hugging Face (modelo base) |

No se han publicado en la información disponible resultados de benchmarks de whisper-large-v3 ni de otros ASR turcos para comparar directamente.

## Limitaciones y advertencias

- Idiomas: solo turco según los metadatos; no se garantiza su funcionamiento en otros idiomas.
- Alucinación sobre silencio y música: una llamada simple a faster-whisper puede escribir un crédito de subtítulo o una muletilla sobre silencio o música; se recomienda usar `transcribe.py` con su regla de silencio.
- WER elevado en audio difícil: en clips de directo con música, sonido de juego y voces solapadas el WER es del 21,5 %, inherente a la dificultad del audio.
- Sesgo de dominio: los datos de entrenamiento provienen de 65 streamers turcos, discursos parlamentarios, habla leída, audiolibros y pódcasts; el rendimiento en otros dominios (por ejemplo, habla telefónica) no está medido.
- Los benchmarks de FLEURS y Common Voice 17 están sesgados a favor del modelo porque sus partes de entrenamiento están en el corpus.
- Licencia CC BY-SA 4.0: el uso comercial requiere atribución a Mustafa Akcanca y que las obras derivadas se compartan bajo la misma licencia; el autor pide citar el modelo.
- No se documentan cuantizaciones adicionales ni requisitos de latencia; el script `transcribe.py` y los resultados se validaron con faster-whisper 1.2.1.
- La pipeline de transformers corta el audio largo en posiciones fijas, por lo que el texto difiere algo de la salida de `transcribe.py`, especialmente cerca de música.

## Enlaces

- Hugging Face (transformers): https://huggingface.co/akcanca/hulhulu-1.1
- Hugging Face (faster-whisper, CTranslate2): https://huggingface.co/akcanca/hulhulu-1.1-ct2
- Modelo predecesor: https://huggingface.co/akcanca/hulhulu-1
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Turkish ASR Benchmark: https://huggingface.co/spaces/RsGoksel/turkish-asr-benchmark-stt
