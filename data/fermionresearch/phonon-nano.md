# FermionResearch/Phonon-Nano

## Resumen

Phonon Nano es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por Fermion Research, con un tamaño de solo 8,4 MB. Es el primer preentrenamiento propio de la compañía, entrenado desde cero con una red propia. Genera texto con mayúsculas y puntuación, y está diseñado específicamente para inferencia en dispositivo (on-device), con soporte para Apple Silicon (Metal), WebAssembly en navegador y SDK para Linux, Windows, iOS, Android y sistemas embebidos.

El modelo destaca por su relación tamaño-rendimiento: con 8,4 MB obtiene un WER medio de 14,59 % en los siete conjuntos públicos en inglés del Open ASR Leaderboard (beam search, beam size 5), frente a Whisper-tiny.en (75 MB) con 15,85 % o Moonshine-tiny (54 MB) con 15,87 %. Es relevante ahora porque demuestra que modelos de ASR por debajo de 10 MB pueden competir con alternativas 6-18 veces más grandes, lo que habilita transcripción local en dispositivos con recursos muy limitados y sin conexión.

La arquitectura concreta no se detalla en la model card más allá de indicar que es una red propia entrenada desde cero; el contexto máximo, el número de parámetros y los datos de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal propia de Fermion Research, entrenada desde cero (detalle no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (acepta audio de cualquier duración según la model card) |
| Tipos de cuantizacion | no disponible (pesos en formato propietario .fmn de 8,4 MB; la card menciona "low-bit") |
| Idiomas soportados | inglés (en) |
| Licencia | Fermion Community License 1.1 (gratuita para investigación, uso personal y organizaciones con menos de 1 M USD de ingresos anuales y menos de 1 M USD de financiación) |
| Formato de pesos | .fmn (formato propietario Fermion), tokenizer en SentencePiece (.model) |

## Arquitectura y entrenamiento

La model card indica que Phonon Nano es el primer preentrenamiento de Fermion Research y que se trata de "nuestra propia red, entrenada desde cero". No se especifica si es un transformer estándar, un modelo híbrido o una arquitectura específica para ASR, ni el número de parámetros, capas o dimensiones. Tampoco se detallan el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO.

Los datos disponibles se centran en el comportamiento y la evaluación: el modelo decodifica con beam search (beam size 5) por defecto y también admite greedy decoding mediante la opción `fast=True`. El tokenizador es SentencePiece de 270 755 bytes. La inferencia se ejecuta en Apple Silicon vía Metal con el paquete `fermion-research`, en navegador como WebAssembly monohilo y en otras plataformas mediante el Phonon SDK. También ofrece marcas de tiempo por palabra y segmentos por frase en la versión 0.2.18 o posterior del paquete.

## Capacidades

- Transcripción de voz a texto en inglés con mayúsculas y puntuación automáticas.
- Decodificación con beam search (tamaño 5) o greedy decoding (modo rápido).
- Marcas de tiempo por palabra y por segmento de frase o pausa (API `transcribe_detailed`, `--json` en CLI).
- Entrada de audio en wav, mp3, m4a, flac o cualquier formato decodificable por macOS, de duración arbitraria.
- Ejecución en dispositivo: navegador (WebAssembly monohilo), Apple Silicon (GPU Metal), Linux, Windows, iOS, Android y sistemas embebidos (Phonon SDK).
- Robustez frente a silencio digital: 0 % de transcripciones no vacías en 100 clips de silencio.
- No se indica soporte de tool calling, agentes, multi-step reasoning, visión ni modo de razonamiento extendido; no disponible.
- Solo inglés; no se declara soporte multilingüe.

## Casos de uso

- Transcripción local de reuniones en Mac: el paquete `fermion-research` transcribe archivos m4a/mp3/flac de cualquier duración vía Metal, con marcas de tiempo por palabra para generar actas y búsqueda por intervalos.
- Dictado y notas de voz en dispositivos móviles o embebidos: con 8,4 MB de pesos, el modelo cabe en memoria de microcontroladores o teléfonos sin GPU dedicada, procesando audio en local sin enviar datos a la nube.
- Transcripción en el navegador: la demo en WebAssembly monohilo permite transcribir audio en la propia página sin servidor, adecuado para aplicaciones web que exigen privacidad estricta.
- Subtitulado y sincronización: la salida con tiempos de inicio y fin por palabra y segmentos facilita la generación de subtítulos alineados para vídeo y podcast.
- Procesamiento de audio ambiental y ruidoso: su WER de 22,48 % a 0 dB SNR (frente a 33,45 % de Whisper-tiny.en) lo hace apto para grabaciones de campo, entrevistas en exteriores y entornos con ruido de fondo.
- Control por voz en aplicaciones domésticas o industriales con hardware limitado: el modelo no alucina sobre silencio (0 % en clips de silencio), lo que reduce falsos disparos cuando no hay habla.
- Pipelines de transcripción masiva de bajo coste: al requerir tan poca memoria, se pueden ejecutar múltiples instancias en paralelo en una sola máquina para procesar archivos de audio de forma offline.

## Benchmarks y rendimiento

WER (%) en los siete conjuntos públicos en inglés del Open ASR Leaderboard (AMI, Earnings22, GigaSpeech, SPGISpeech, URGENT 2024, Voice Arena Monsoon, VoxPopuli) con el normalizador y código del leaderboard. LibriSpeech se incluye como referencia y no entra en la media. Decodificación: Phonon Nano con beam size 5 (o greedy donde se indica); Whisper y Moonshine con greedy (su configuración por defecto); Cactus Whistle con beam size 5.

| Modelo | Tamano | Media | AMI | Earnings22 | GigaSpeech | SPGISpeech | URGENT 2024 | Monsoon | VoxPopuli | LibriSpeech clean | LibriSpeech other |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Phonon Nano | 8,4 MB | 14,59 | 16,97 | 19,73 | 13,54 | 6,15 | 25,32 | 14,93 | 5,48 | 4,03 | 10,68 |
| Phonon Nano (greedy) | 8,4 MB | 15,98 | 18,94 | 21,24 | 14,63 | 6,58 | 27,75 | 16,81 | 5,92 | 4,37 | 11,66 |
| Cactus Whistle | 16,9 MB | 16,01 | 22,87 | 22,06 | 13,66 | 7,65 | 27,54 | 12,83 | 5,43 | 4,31 | 10,49 |
| Moonshine-tiny | 54 MB | 15,87 | 19,37 | 21,34 | 12,67 | 6,91 | 30,72 | 13,43 | 6,67 | 4,11 | 11,21 |
| Whisper-tiny.en | 75 MB | 15,85 | 20,70 | 20,57 | 12,00 | 5,41 | 33,95 | 12,25 | 6,06 | 5,00 | 13,87 |
| Whisper-tiny | 75 MB | 18,44 | 24,23 | 25,64 | 14,27 | 7,20 | 36,68 | 13,27 | 7,81 | 6,81 | 16,16 |
| Moonshine-base | 123 MB | 11,96 | 14,48 | 15,63 | 10,63 | 5,00 | 24,91 | 8,59 | 4,46 | 2,91 | 7,69 |
| Whisper-base | 145 MB | 13,26 | 19,00 | 16,21 | 11,39 | 4,81 | 27,38 | 8,90 | 5,11 | 4,45 | 11,30 |
| Whisper-base.en | 145 MB | 12,55 | 17,34 | 16,28 | 10,58 | 3,87 | 26,69 | 8,59 | 4,52 | 3,68 | 9,62 |

Robustez frente a ruido (500 enunciados de LibriSpeech test-other mezclados con ruido MUSAN) y tasa de transcripciones no vacías en 100 clips de silencio digital:

| Modelo | Tamano | 10 dB SNR | 5 dB SNR | 0 dB SNR | No vacio en silencio |
|---|---:|---:|---:|---:|---:|
| Phonon Nano | 8,4 MB | 12,93 | 16,14 | 22,48 | 0 % |
| Cactus Whistle | 16,9 MB | 13,30 | 17,43 | 25,07 | 0 % |
| Whisper-tiny.en | 75 MB | 17,96 | 23,13 | 33,45 | 100 % |
| Moonshine-base | 123 MB | 11,07 | 15,00 | 23,66 | 0 % |
| Whisper-base | 145 MB | 15,71 | 19,56 | 29,37 | 100 % |
| Whisper-base.en | 145 MB | 13,01 | 16,18 | 23,73 | 100 % |

La model card menciona además una evaluación sobre 1 200 clips de sonidos ambientales de ESC-50, pero el texto proporcionado se corta y no incluye los resultados.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 8 390 703 bytes (unos 8,4 MB), por lo que la inferencia cabe en el orden de decenas de MB de memoria, incluso en microcontroladores o móviles.
- Apple Silicon: ejecución en GPU mediante Metal con el paquete `fermion-research`; soporte verificado para macOS.
- Navegador: inferencia en WebAssembly monohilo (sin hilos ni WebGPU), por lo que funciona en equipos convencionales sin GPU.
- Otras plataformas: Linux, Windows, Nvidia, iOS, Android y embebidos mediante el Phonon SDK; no se detallan modelos de GPU concretos.
- Cabe en cualquier GPU de consumo actual y en dispositivos sin GPU dedicada; la model card no publica cifras de latencia ni throughput, solo que la API devuelve el tiempo de decodificación para calcular el factor de tiempo real.
- Opciones de despliegue documentadas: CLI `fermion transcribe`, API de Python `fermion.load_speech` y Phonon SDK; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Tamano | Media WER (7 sets) | No vacio en silencio | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Phonon Nano | 8,4 MB | 14,59 | 0 % | Fermion Community License 1.1 (gratis para investigación, uso personal y organizaciones < 1 M USD de ingresos y financiación) | Pesos .fmn en Hugging Face, CLI, Python y WebAssembly |
| Cactus Whistle | 16,9 MB | 16,01 | 0 % | no disponible | no disponible en la información proporcionada |
| Moonshine-tiny | 54 MB | 15,87 | no disponible | no disponible | no disponible en la información proporcionada |
| Whisper-tiny.en | 75 MB | 15,85 | 100 % | no disponible | no disponible en la información proporcionada |
| Moonshine-base | 123 MB | 11,96 | 0 % | no disponible | no disponible en la información proporcionada |
| Whisper-base.en | 145 MB | 12,55 | 100 % | no disponible | no disponible en la información proporcionada |

Phonon Nano es el modelo más pequeño de la comparativa y supera en media a Whisper-tiny.en, Moonshine-tiny y Cactus Whistle, aunque por detrás de Whisper-base.en y Moonshine-base, que son 15-18 veces más grandes. Frente a los Whisper destaca también en la ausencia de alucinaciones sobre silencio (0 % frente a 100 %) y en WER a 0 dB SNR (22,48 % frente a 23,73 % de Whisper-base.en y 33,45 % de Whisper-tiny.en).

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Licencia restrictiva: la Fermion Community License 1.1 limita el uso comercial gratuito a organizaciones con menos de 1 M USD de ingresos anuales y menos de 1 M USD de financiación; por encima de esos umbrales hay que revisar LICENSE.md.
- En ruido extremo (0 dB SNR) el WER sube al 22,48 %, y en conjuntos difíciles como URGENT 2024 alcanza 25,32 %.
- URGENT 2024 es su punto débil frente a Moonshine-base (24,91 %) o Whisper-base.en (26,69 %) está cerca, pero en Earnings22 (19,73 %) y Monsoon (14,93 %) queda por detrás de modelos más grandes.
- Formato de pesos propietario (.fmn): el uso fuera del ecosistema Fermion (por ejemplo, llama.cpp o ONNX) depende del Phonon SDK, no hay conversores estándar documentados.
- La descripción de la arquitectura y de los datos de entrenamiento es mínima; para evaluación en producción de seguridad o sesgo no hay datos publicados.
- El proceso de WebAssembly es monohilo, por lo que el throughput en navegador será inferior al de GPU nativa; no hay cifras publicadas.
- Riesgo de alucinación: los datos de silencio digital son buenos (0 %), pero la evaluación sobre ESC-50 está incompleta en la información disponible.
- Repositorio de 0,0 GB reportado por Hugging Face, aunque los archivos suman aproximadamente 8,7 MB; verificar la descarga y los checksums SHA-256 publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Phonon-Nano
- Blog de lanzamiento con demo en navegador: https://www.fermionresearch.com/research/phonon-nano/
- Licencia (LICENSE.md en el repositorio): https://huggingface.co/FermionResearch/Phonon-Nano/blob/main/LICENSE.md
- Paquete Python/CLI: `pip install -U fermion-research` (sin enlace directo en la información proporcionada)
