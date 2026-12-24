# akcanca/hulhulu-1.1-ct2

## Resumen

hulhulu-1.1-ct2 es un modelo de reconocimiento automático de voz (ASR) en turco, desarrollado por Mustafa Akcanca, que constituye la versión 1.1 de hulhulu-1 y se distribuye en formato CTranslate2 (compatible con faster-whisper). Está afinado a partir de `openai/whisper-large-v3` y empaquetado para inferencia acelerada con CTranslate2, con un tamaño de repositorio de 3,1 GB en precisión media.

El problema que aborda es el reconocimiento de habla turca en condiciones acústicas adversas: retransmisiones en directo con jerga, muletillas y palabras malsonantes, música y sonido de videojuegos de fondo, y varias personas hablando a la vez. La versión 1.1 amplía los datos de entrenamiento con habla leída, discurso parlamentario, audiolibros y pódcast, de modo que también cubre turco formal y cuidado, manteniendo el rendimiento en directo (21,5 % de WER frente al 21,6 % de hulhulu-1 en clips de directo transcritos a mano).

La relevancia actual radica en su rendimiento en benchmarks públicos de turco: 5,15 % de WER en FLEURS-TR clean, 7,24 % en CommonVoice-17-TR, 8,65 % en MediaSpeech-TR y 2,98 % en un conjunto médico, con mejoras notables respecto a la versión anterior. La arquitectura base es la del transformer encoder-decoder de Whisper large-v3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), exportado a CTranslate2 |
| Parámetros totales | No disponible en la información proporcionada (modelo base: whisper-large-v3) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 s (límite nativo de Whisper) |
| Tipos de cuantización | float16 (precisión media); CTranslate2 permite otras quantizaciones, no especificadas en la model card |
| Idiomas soportados | Turco (tr); el turco es el idioma por defecto |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | CTranslate2 (modelo); pesos transformers en el repositorio `akcanca/hulhulu-1.1` |

## Arquitectura y entrenamiento

El modelo se basa en `openai/whisper-large-v3` con todos los pesos reentrenados y tasas de aprendizaje entre 1e-5 y 2e-5. Se entrenaron dos líneas en paralelo sobre los mismos datos: una continúa los pesos de hulhulu-1 y otra parte del modelo base. Los pesos publicados son el promedio de ambas líneas y de dos ejecuciones breves de corrección.

Los datos de entrenamiento suman aproximadamente 2.400 horas de audio, cortadas en ventanas de hasta 30 s: 597 horas de retransmisiones en directo de 65 streamers turcos (no publicadas), 490 horas de discurso parlamentario (WorldSpeech, turco, parte de entrenamiento, con 15 sesiones reservadas), 214 horas de habla leída (ISSAI Turkish Speech Corpus, parte de entrenamiento), 634 horas de audiolibros (subconjunto de KIRAAT) y 418 horas de pódcast. La model card disponible se interrumpe en ese punto, por lo que no se detalla el resto de la composición del corpus ni si hubo RLHF o DPO.

Como innovación práctica, el enrutamiento de inferencia recomendado (`transcribe.py`) construye ventanas deAudio de hasta 30 s terminadas en el momento más silencioso de los últimos 6 s, sin detector de voz ni tokens de timestamp, y aplica una regla de silencio: consulta al modelo la probabilidad de terminar en el primer paso y, con 0,5 o más, deja la ventana vacía. Esto evita que el decodificador de Whisper fuerce texto sobre silencio o música.

## Capacidades

- Reconocimiento automático de voz en turco, en ventanas de audio de hasta 30 s por decodificación.
- Transcripción de audio y vídeo en cualquier formato que lea ffmpeg, además de carpetas completas de archivos, mediante `transcribe.py`.
- Salida en texto plano o en JSON con segmentos y marcas de tiempo por palabra (`--json`).
- Manejo de habla rápida e informal con jerga y palabras malsonantes, así como de habla formal y leída.
- Robustez ante música y sonido de videojuegos de fondo y ante locutores solapados.
- Regla de silencio para no emitir créditos de subtítulos ni muletillas sobre silencio o música.
- Compatible con la API de `faster-whisper` (CTranslate2) y con el pipeline de `transformers` en el repositorio de pesos original.
- Detección de idioma no destacada: el turco es el idioma por defecto y todo el entrenamiento es en turco.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- **Transcripción de directos y clips de gaming**: `transcribe.py` procesa vídeos con música y sonido de juego bajo la voz y con varios hablantes simultáneos, escenario para el que fue entrenado (65 streamers en los datos) y que la regla de silencio limpia de alucinaciones en los silencios.
- **Subtitulado de contenido audiovisual**: la salida `--json` con segmentos y tiempos por palabra permite generar subtítulos sincronizados de vlogs, pódcast o audiolibros en turco, con WER de 5,15 % en condiciones limpias (FLEURS-TR clean).
- **Transcripción de audiolibros y pódcast**: 634 horas de audiolibros y 418 de pódcast están en el entrenamiento; usar un modelo CTranslate2 en GPU reduce el coste de procesar lotes grandes de episodios.
- **Digitalización de sesiones parlamentarias**: las 490 horas de WorldSpeech turco incluidas cubren el registro político y formal, con 15 sesiones parlamentarias reservadas como validación.
- **Dictado y accesibilidad**: el rendimiento en habla leída (FLEURS-TR clean 5,15 %; CommonVoice-17-TR 7,24 %) permite usarlo en herramientas de accesibilidad o transcripción de notas de voz de turco estándar.
- **Transcripción de audio médico**: el modelo logra 2,98 % de WER en un conjunto médico turco que no está en sus datos de entrenamiento, útil para prototipos de documentación clínica dictada.
- **Pipelines de datos para entrenamiento de ASR**: la corrección con ISSAI y FLEURS permite usarlo para etiquetar o filtrar corpus turcos antes de reentrenar otros modelos.

## Benchmarks y rendimiento

Clips de directo transcritos a mano (65 tramos de 30 s, 32 minutos, 1.549 palabras, de 12 streamers turcos; WER tras normalizador neutro de ortografía oral):

| Sistema | WER | WER estricto |
|---|---:|---:|
| hulhulu-1.1, `transcribe.py` | 21,5 % | 24,6 % |
| hulhulu-1, `transcribe.py` | 21,6 % | 24,8 % |

La diferencia no es significativa (0,13 puntos; intervalo del 95 %: de 1,33 a favor de 1.1 a 1,16 en contra). Un llamado directo a faster-whisper (sin `transcribe.py`) obtiene 22,1 % en los mismos clips, con diferencia no significativa (0,58 puntos).

Benchmark público de ASR turco (faster-whisper con beam 5, sin detector de voz, script propio del benchmark; RTX 3090; WER, menor es mejor):

| Conjunto | hulhulu-1.1 | hulhulu-1 |
|---|---:|---:|
| FLEURS-TR clean | 5,15 | 5,79 |
| FLEURS-TR +noise | 6,26 | 8,69 |
| FLEURS-TR +codec | 5,45 | 6,68 |
| FLEURS-TR +noise+codec | 8,83 | 12,56 |
| CommonVoice-17-TR | 7,24 | 9,56 |
| MediaSpeech-TR | 8,65 | 10,59 |
| Medical-TR | 2,98 | 3,75 |

Advertencia de la model card: los datos de entrenamiento de hulhulu-1.1 contienen las partes de entrenamiento de FLEURS y Common Voice 17, por lo que esos conjuntos son in-domain; MediaSpeech y el conjunto médico no están en los datos en ninguna forma.

## Requisitos de hardware

- Tamaño de los pesos: 3,1 GB en CTranslate2 (float16), según el repositorio.
- VRAM estimada: no publicada; por el tamaño de los pesos en float16 cabe holgadamente en 6-8 GB de VRAM.
- GPU recomendadas: los benchmarks se midieron en una RTX 3090; las GPUs de gama alta como A100 o H100 son viables por memoria y compatibilidad con CTranslate2, aunque no hay cifras oficiales.
- GPU de consumo: sí, cabe en GPUs de consumo con 6-8 GB o más (el modelo completo en float16 ocupa 3,1 GB); el rendimiento real no está documentado.
- Opciones de despliegue: faster-whisper == 1.2.1 sobre CTranslate2 (recomendado con `transcribe.py`), API estándar de faster-whisper y pipeline de transformers con el repositorio `akcanca/hulhulu-1.1`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hulhulu-1.1-ct2 | No disponible (base whisper-large-v3) | Ventanas de 30 s | Directo 21,5 % WER; FLEURS-TR clean 5,15 % | CC-BY-SA-4.0 | HF (CTranslate2 y transformers) |
| hulhulu-1 | No disponible (base whisper-large-v3) | Ventanas de 30 s | Directo 21,6 % WER; FLEURS-TR clean 5,79 % | No disponible en la model card leída | HF |
| openai/whisper-large-v3 | No disponible | Ventanas de 30 s | No hay datos comparados en la model card | No disponible en la model card leída | HF |
| Otros modelos de ASR turco | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación cuantitativa disponible es frente a hulhulu-1 en los conjuntos listados en la sección de benchmarks; no se publican cifras de whisper-large-v3 sin afinar en turco en la información proporcionada.

## Limitaciones y advertencias

- El WER en directo sigue siendo alto (21,5 %, y 24,6 % con mayúsculas y puntuación estrictas) por la dureza del audio: música, sonido de juego y hablantes solapados.
- Riesgo de alucinación en silencio o música con un llamado directo a faster-whisper: puede emitir créditos de subtítulos o muletillas; la regla de silencio de `transcribe.py` lo mitiga, pero no con un llamado estándar.
- Evaluación de FLEURS y Common Voice 17 contaminada por entrenamiento in-domain: sus WER no deben leerse como generalización genuina.
- El pipeline de transformers corta el audio en posiciones fijas, por lo que en grabaciones largas el texto difiere algo de la salida con CTranslate2, sobre todo cerca de música.
- Solo turco: no se documenta soporte multilingüe ni detección de idioma.
- Licencia CC-BY-SA-4.0: uso comercial permitido con atribución y compartición bajo la misma licencia de las obras derivadas; hay que citar al autor (Mustafa Akcanca).
- Los pesos del repositorio transformers viven en `akcanca/hulhulu-1.1`; no mezclar con el repositorio CTranslate2 al desplegar.
- La model card disponible se interrumpe en la composición del corpus de entrenamiento; faltan datos sobre el resto de datos, cuantizaciones soportadas e hiperparámetros de ajuste.

## Enlaces

- Repositorio Hugging Face (CTranslate2): https://huggingface.co/akcanca/hulhulu-1.1-ct2
- Repositorio Hugging Face (transformers): https://huggingface.co/akcanca/hulhulu-1.1
- Modelo anterior: https://huggingface.co/akcanca/hulhulu-1
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Benchmark de ASR turco: https://huggingface.co/spaces/RsGoksel/turkish-asr-benchmark-stt
