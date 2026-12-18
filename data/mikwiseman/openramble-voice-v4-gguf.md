# mikwiseman/openramble-voice-v4-gguf

## Resumen

OpenRamble Voice v4 es un modelo de reconocimiento automático del habla (ASR) multilingüe de 0,6B parámetros (~627 millones), destilado y reentrenado desde cero a partir de `moondream/parakeet-ultra` (y, en última instancia, de `nvidia/parakeet-tdt-0.6b-v3`). Lo desarrolla el autor independiente mikwiseman dentro del proyecto OpenRamble, y está orientado a transcribir dictado "a ráfagas" (rambling) en entornos ruidosos con múltiples voces y pausas largas, en 25 idiomas europeos.

Su relevancia radica en dos aspectos: primero, incorpora una cabeza de detección de actividad vocal (VAD) y detección automática de idioma, lo que permite filtrar silencios, ruido de fondo y voces ajenas sin un pipeline externo; segundo, se distribuye en GGUF cuantizado (Q4_K_M de 486 MB y Q8_0 de 740 MB) listo para ejecutarse en CPU y GPU de consumo a través de transcribe.cpp, Handy y la propia app OpenRamble (Mac, iPhone, Windows, Linux, Android).

El modelo se entrenó exclusivamente con corpus permisivos auditados en licencia (sin fuentes no comerciales, share-alike, EuroSpeech-GR ni Sber), y se publica bajo CC BY 4.0. La model card incluye un benchmark propio sellado de 12.491 clips ("Crowded-Rooms") con intervalos de confianza bootstrap del 95% frente a nueve rivales abiertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer) |
| Parámetros totales | 627.265.543 (~0,6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (486 MB), Q8_0 (740 MB) |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (layout de metadatos de 73 claves compatible con transcribe.cpp y Handy) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Parakeet TDT (Token-and-Duration Transducer), un transductor que predice conjuntamente tokens y su duración, lo que permite saltos temporales variables y reduce el número de pasos de decodificación frente a CTC o attention encoder-decoder clásicos. Sobre esa base, OpenRamble Voice v4 añade dos componentes propios: detección automática de idioma y una cabeza de actividad vocal integrada ("voice activity head") que decide qué segmentos contienen habla del usuario frente a silencio, ruido o voces de fondo.

El entrenamiento se realizó desde cero sobre `moondream/parakeet-ultra` (CC BY 4.0), usando únicamente corpus permisivos y auditados en licencia, excluyendo explícitamente fuentes no comerciales, share-alike, EuroSpeech-GR y Sber. La model card menciona además un "Voice Profile" opcional (perfil de voz del propietario) que se evalúa en los benchmarks como modo de filtrado de locutores ajenos; los detalles de su implementación no se especifican en la información disponible. No se indican el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Transcripción automática del habla (ASR) en 25 idiomas europeos, con detección automática de idioma.
- Detección de actividad vocal integrada: descarta silencios, ruido y música sin post-procesado externo.
- Filtrado de locutores ajenos mediante el modo "Voice Profile" (opcional), pensado para entornos con varias voces.
- Manejo de dictado con pausas largas (2 a 5 segundos) típico de grabaciones "a ráfagas".
- Cambio de idioma dentro de una misma grabación (bilingüe EN-RU y trilingüe EN-RU-EL evaluados).
- Respuestas cortas y en voz baja (suite `CR-Short-Quiet`, 1.000 clips, 99,3–99,8% retenidos).
- Ejecución en CPU (se reportan 59,1 minutos de audio mixto RU+EN transcritos en 114,9 s con 8 hilos x86_64) y en GPU.
- No dispone de generación de texto, razonamiento, código, visión ni tool calling: es un modelo exclusivamente ASR.

## Casos de uso

- Dictado por voz en escritorio y móvil: la app OpenRamble (Mac, iPhone, Windows, Linux, Android) usa el Q4_K_M como modelo por defecto; el filtro VAD y el modo Voice Profile permiten dictar en oficinas o cafeterías sin que el ruido o las conversaciones ajenas contaminen la transcripción.
- Notas de reunión en entornos ruidosos: con 25 idiomas y detección automática de idioma, el modelo transcribe reuniones multilingües con pausas largas (WER del 12,56–12,77% en la suite `CR-Ramble-Pause-EN` con Voice Profile).
- Subtitulado y transcripción offline en dispositivos de consumo: el archivo Q4_K_M de 486 MB cabe en cualquier portátil o móvil y se ejecuta con transcribe.cpp sin dependencias de nube, útil para privacidad y cumplimiento GDPR.
- Integración en pipelines de accesibilidad: Handy (v0.10.0+) escanea `~/.cache/huggingface/hub` y permite dictado continuo en sistemas operativos de escritorio con el Q8_0 para máxima precisión.
- Transcripción de audio con cambio de idioma: útil en grabaciones donde el hablante alterna entre dos o tres idiomas (WER del 3,58% en EN-RU y 5,75% en EN-RU-EL con el modo Lock off).
- Procesado por lotes en servidores sin GPU: el rendimiento en CPU (114,9 s para 59,1 minutos de audio en 8 hilos) lo hace viable para transcripción masiva de archivos en máquinas modestas.
- Filtrado previo de audio para otros sistemas ASR: la cabeza VAD integrada puede usarse para descartar segmentos sin habla antes de enviar audio a modelos más grandes.

## Benchmarks y rendimiento

Resultados del benchmark sellado Crowded-Rooms (12.491 clips, 500 clips por fila salvo indicación, intervalos bootstrap del 95% con 9 rivales declarados). Se muestran solo las filas publicadas en la model card:

| Suite | Voice v4 Q4_K_M (Lock off) | Voice v4 Q4_K_M + Voice Profile | Voice v4 Q8_0 + Voice Profile | Parakeet Ultra | Whisper large-v3 | Whisper turbo | TheStage | Qwen3-ASR 1.7B | Cohere 2.0 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| CR-Pause-EN (wpm) | 3,48 | **0,19** | **0,25** | 89,83 | 104,09 | 186,16 | 179,63 | 101,93 | 164,11 |
| CR-Pause-RU (wpm) | 3,96 | **0,27** | **0,18** | 88,12 | 36,20 | 103,33 | 96,74 | 102,93 | 129,02 |
| CR-Ramble-Pause-EN (WER %) | 19,93 | **12,77** | **12,56** | 23,75 | 22,05 | 17,71 | 24,16 | 20,84 | 17,84 |
| CR-Ramble-Pause-RU (WER %) | 32,77 | **26,05** | **24,82** | 38,23 | 34,59 | 37,54 | 30,67 | 38,98 | 114,33 |
| CR-Sounds-Open (palabras/100 clips) | 10,20 | **0,00** | **0,40** | 97,20 | 807,80 | 399,20 | 382,20 | 173,20 | 91,80 |
| CR-Bystander EN / RU (wpm) | **141,87 / 80,92** | **23,55 / 20,41** | **23,71 / 20,60** | 153,66 / 86,33 | 153,56 / 86,48 | 154,41 / 97,63 | 153,95 / 87,09 | 153,44 / 86,62 | 154,11 / 97,25 |
| CR-Short-Quiet (retenidos %) | 99,80% | 99,30% | 99,40% | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% | 100,0% |
| H-Switch-EN-RU (WER %, Lock off) | 3,58 | N/A | N/A | 15,64 | 53,03 | 52,28 | 61,37 | 22,87 | 36,13 |
| H-Switch-EN-RU-EL (WER %, Lock off) | 5,75 | N/A | N/A | 33,25 | 72,99 | 68,59 | 61,59 | 48,48 | 48,78 |
| H-Greek-Quiet (WER %) | 9,88 | 10,66 | 9,64 | 18,02 | 14,03 | 19,12 | 8,31 | 33,86 | 5,96 |
| H-Quiet EN / RU (WER %) | 2,71 / 4,85 | 2,73 / 6,94 | 2,75 / 6,89 | 2,75 / 5,34 | 2,94 / 5,01 | 3,28 / 5,41 | 2,90 / 3,23 | 2,47 / 8,15 | 2,00 / 120,26 |

Notas de la model card: en `H-Switch` los clips concatenan cláusulas de distintos locutores, por lo que Voice Profile no se evalúa en esas suites (Q8_0 Lock off alcanza 3,55% en EN-RU y 5,61% en EN-RU-EL). En las suites heredadas `judge.py` (Lock off, Q4_K_M frente a Voice v3) se reportan 0,00 wpm en silencio con pausa EN y 0,74 wpm en RU, 0 wpm en las cinco lenguas de pausas multilingües (de/el/es/fr/he), 14,42/29,32 wpm en `N5` (locutor lejano), 41/30/0 en `amiblind` (Q8_0: 42/35/0), 0/22 regresiones en los 22 idiomas europeos de holdout (media 11,35%) y 98,99% de palabras retenidas en una toma mixta RU+EN de 59,1 minutos procesada en 114,9 s con 8 hilos x86_64.

## Requisitos de hardware

- VRAM/RAM para inferencia: 486 MB (Q4_K_M) y 740 MB (Q8_0) de pesos; el consumo total depende del runtime, pero cabe holgadamente en cualquier equipo.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por tamaño, cualquier GPU de consumo (RTX 3060 o superior) o incluso iGPU es suficiente. El modelo está diseñado para ejecutarse también en CPU.
- Cabe en GPU de consumo: sí, en todas las gamas actuales, y también en móviles (la app OpenRamble lo ejecuta en iPhone y Android).
- Opciones de despliegue: transcribe.cpp (`transcribe-cli -m openramble-voice-v4-Q4_K_M.gguf speech.wav`), Handy v0.10.0+, app OpenRamble. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 59,1 minutos de audio mixto RU+EN transcritos en 114,9 s con 8 hilos CPU x86_64 (factor de tiempo real aproximado de 0,032, es decir, ~31x más rápido que tiempo real). No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OpenRamble Voice v4 | 0,6B | No disponible | CC BY 4.0 | GGUF (Q4_K_M, Q8_0) | VAD y detección de idioma integradas; 25 idiomas europeos |
| Parakeet Ultra (`moondream/parakeet-ultra`) | No disponible | No disponible | CC BY 4.0 | Modelo base del que deriva | Rival declarado en el benchmark; peor en pausas y ruido |
| Whisper large-v3 | No disponible | No disponible | No disponible en la información | No disponible | Rival declarado; WER 22,05% en CR-Ramble-Pause-EN frente a 12,56–12,77% de Voice v4 |
| Whisper turbo | No disponible | No disponible | No disponible en la información | No disponible | Rival declarado; 17,71% WER en CR-Ramble-Pause-EN |
| Qwen3-ASR 1.7B | 1,7B | No disponible | No disponible en la información | No disponible | Rival declarado; ~3x más parámetros y peor en pausas y ruido |
| Cohere 2.0 | No disponible | No disponible | No disponible en la información | No disponible | Rival declarado; falla gravemente en ruso (114,33% WER en CR-Ramble-Pause-RU) |

Los datos de parámetros, contexto y licencia de los rivales no aparecen en la información proporcionada; solo se dispone de sus resultados en el benchmark de la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el entrenamiento con corpus auditados en licencia no garantiza ausencia de sesgos de acento, género o dialecto.
- Riesgo de alucinación: el modelo puede emitir palabras en segmentos sin habla (10,20 palabras/100 clips en `CR-Sounds-Open` con Q4_K_M y Lock off; 0,00 con Voice Profile), y en `CR-Bystander` sin Voice Profile transcribe locutores ajenos a 141,87/80,92 wpm. Es imprescindible activar Voice Profile o el modo Lock en entornos con varias voces.
- Limitaciones de idioma: cubre 25 idiomas europeos; no se reportan capacidades fuera de ese conjunto. El rendimiento en griego silencioso (9,88–10,66% WER) es peor que en inglés o ruso.
- Restricciones de licencia: CC BY 4.0 exige atribución; es compatible con uso comercial siempre que se cite al autor y la licencia. No se indican restricciones adicionales.
- Caveats para producción: el benchmark es propio del autor y no ha sido replicado por terceros; los resultados de `H-Switch` con Voice Profile no están disponibles porque los clips mezclan locutores; el Q4_K_M pierde algo de precisión frente al Q8_0 (p. ej., 19,93% vs. 3,55% en WER de cambio de idioma EN-RU con Lock off); no se especifica la longitud máxima de audio por inferencia ni el contexto del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mikwiseman/openramble-voice-v4-gguf
- Repositorio OpenRamble (código, motor y benchmark Crowded-Rooms): https://github.com/mikwiseman/openramble
- App OpenRamble: https://waiwai.is/ramble
- Handy: https://github.com/cjpais/Handy
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Modelo upstream original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
