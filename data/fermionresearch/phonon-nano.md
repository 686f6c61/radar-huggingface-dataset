# FermionResearch/Phonon-Nano

## Resumen

Phonon Nano es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por Fermion Research, entrenado desde cero y distribuido con un tamaño de pesos de tan solo 8,4 MB. Genera texto con mayúsculas y puntuación, y está diseñado específicamente para inferencia en dispositivo (on-device), con soporte destacado para Apple Silicon mediante Metal y para navegador mediante WebAssembly.

Su relevancia radica en la relación entre tamaño y precisión: con 8,4 MB obtiene un WER medio del 14,59 % en los siete conjuntos públicos en inglés del Open ASR Leaderboard, superando a modelos entre 6 y 17 veces más grandes como Whisper-tiny.en (75 MB, 15,85 %) o Moonshine-tiny (54 MB, 15,87 %). Además, no alucina en silencio digital (0 % de transcripciones no vacías sobre 100 clips de silencio), a diferencia de los modelos Whisper, que devuelven texto en el 100 % de esos casos.

El modelo se publica bajo la Fermion Community License 1.0, gratuita para investigación, uso personal y organizaciones con menos de 1 millón de dólares en ingresos anuales y en financiación. Es el primer preentrenamiento propio de Fermion Research.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (red propia entrenada desde cero; no se detalla si es transformer, híbrida u otra) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | low-bit (etiqueta del modelo); no se detallan esquemas concretos |
| Idiomas soportados | inglés (en) |
| Licencia | Fermion Community License 1.0 (license: other) |
| Formato de pesos | `.fmn` (formato propietario de Fermion; 8.390.703 bytes) + tokenizer SentencePiece (`tokenizer.model`, 270.755 bytes) |

## Arquitectura y entrenamiento

La model card indica que Phonon Nano es el primer preentrenamiento de Fermion Research: una red propia entrenada desde cero. No se especifica la arquitectura interna (transformer, híbrida, SSM u otra), ni el número de parámetros, ni el volumen o composición del dataset de entrenamiento, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detalla la longitud de contexto de audio soportada.

Los únicos datos técnicos explícitos son el tamaño de los pesos (8,4 MB), el uso de un tokenizer SentencePiece y la etiqueta `low-bit`, que sugiere pesos de baja precisión. La decodificación admite búsqueda por haz (beam size 5, por defecto) y decodificación greedy (`fast=True`), con una diferencia de aproximadamente 1,4 puntos de WER entre ambas (14,59 % frente a 15,98 % de media). El paquete `fermion-research` verifica los pesos contra sumas SHA-256 fijadas y acepta audio en wav, mp3, m4a, flac o cualquier formato que macOS decodifique, de cualquier duración.

## Capacidades

- Reconocimiento automático del habla en inglés con salida en texto con mayúsculas y puntuación.
- Decodificación con búsqueda por haz (beam size 5) y decodificación greedy.
- Marcas de tiempo a nivel de palabra y de segmento (frase o pausa) mediante `transcribe_detailed(..., timestamps=True)` o `--json` en CLI (requiere `fermion-research` 0.2.18 o superior).
- Procesamiento de audio de cualquier duración y en múltiples formatos (wav, mp3, m4a, flac y otros decodificables por macOS).
- Ejecución en dispositivo: WebAssembly en navegador (monohilo) y GPU mediante Metal en Apple Silicon.
- Robustez frente a ruido: WER de 22,48 % a 0 dB SNR en LibriSpeech test-other con ruido MUSAN.
- Sin alucinación en silencio digital: 0 % de transcripciones no vacías sobre 100 clips de silencio.
- No se mencionan soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones en local en un Mac con Apple Silicon: el paquete `fermion-research` ejecuta el modelo en GPU vía Metal y transcribe ficheros m4a de cualquier duración; el tamaño de 8,4 MB permite incluirlo en la propia aplicación sin descargas pesadas.
- Dictado y notas de voz en el navegador: el demo del post de lanzamiento ejecuta los pesos en WebAssembly monohilo, procesando el audio en el dispositivo sin enviar datos a un servidor, lo que resulta adecuado para aplicaciones de privacidad.
- Subtitulado con marcas de tiempo: la salida JSON con inicio y fin de cada palabra y de segmentos de tamaño frase permite generar subtítulos sincronizados sin un modelo de alineación adicional.
- Transcripción en dispositivos con recursos limitados (iOS, Android, embebidos): la etiqueta `on-device` y el tamaño de 8,4 MB lo hacen viable en el SDK de Phonon para plataformas donde modelos de 75-145 MB como Whisper-tiny o Whisper-base resultan demasiado pesados.
- Procesamiento por lotes de audio en servidores modestos: al ser tan pequeño, se pueden ejecutar muchas instancias en paralelo en una sola GPU o incluso en CPU, con un WER medio de 14,59 % que supera a Whisper-tiny.en.
- Filtrado y transcripción de llamadas o audio de atención al cliente en inglés: su comportamiento sin alucinación en silencio (0 % de transcripciones no vacías) evita insertar texto inventado en tramos sin habla, un problema habitual en pipelines de transcripción con Whisper.
- Transcripción robusta en entornos ruidosos: con 22,48 % de WER a 0 dB SNR supera a Whisper-tiny.en (33,45 %) y Whisper-base (29,37 %), lo que lo hace apto para grabaciones de campo o audio ambiental.

## Benchmarks y rendimiento

WER (%) en los conjuntos de test en inglés del Open ASR Leaderboard (versión limpia actual), con el normalizador y el código de puntuación del leaderboard. La media se calcula sobre los siete conjuntos públicos: AMI, Earnings22, GigaSpeech, SPGISpeech, URGENT 2024, Voice Arena Monsoon y VoxPopuli. LibriSpeech se incluye como referencia y no entra en la media.

| Modelo | Tamaño | Media | AMI | Earnings22 | GigaSpeech | SPGISpeech | URGENT 2024 | Monsoon | VoxPopuli | LibriSpeech clean | LibriSpeech other |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Phonon Nano | 8,4 MB | 14,59 | 16,97 | 19,73 | 13,54 | 6,15 | 25,32 | 14,93 | 5,48 | 4,03 | 10,68 |
| Phonon Nano, greedy | 8,4 MB | 15,98 | 18,94 | 21,24 | 14,63 | 6,58 | 27,75 | 16,81 | 5,92 | 4,37 | 11,66 |
| Cactus Whistle | 16,9 MB | 16,01 | 22,87 | 22,06 | 13,66 | 7,65 | 27,54 | 12,83 | 5,43 | 4,31 | 10,49 |
| Moonshine-tiny | 54 MB | 15,87 | 19,37 | 21,34 | 12,67 | 6,91 | 30,72 | 13,43 | 6,67 | 4,11 | 11,21 |
| Whisper-tiny.en | 75 MB | 15,85 | 20,70 | 20,57 | 12,00 | 5,41 | 33,95 | 12,25 | 6,06 | 5,00 | 13,87 |
| Whisper-tiny | 75 MB | 18,44 | 24,23 | 25,64 | 14,27 | 7,20 | 36,68 | 13,27 | 7,81 | 6,81 | 16,16 |
| Moonshine-base | 123 MB | 11,96 | 14,48 | 15,63 | 10,63 | 5,00 | 24,91 | 8,59 | 4,46 | 2,91 | 7,69 |
| Whisper-base | 145 MB | 13,26 | 19,00 | 16,21 | 11,39 | 4,81 | 27,38 | 8,90 | 5,11 | 4,45 | 11,30 |
| Whisper-base.en | 145 MB | 12,55 | 17,34 | 16,28 | 10,58 | 3,87 | 26,69 | 8,59 | 4,52 | 3,68 | 9,62 |

Decodificación: Phonon Nano con búsqueda por haz (beam size 5) salvo la fila marcada como greedy; Whisper y Moonshine con decodificación greedy, su valor por defecto; Cactus Whistle con beam size 5. Los tamaños de Whisper y Moonshine son pesos en fp16. Las puntuaciones de Cactus Whistle en AMI, SPGISpeech y LibriSpeech son las publicadas por Cactus; el resto las midió Fermion.

Robustez frente a ruido (WER % en 500 enunciados de LibriSpeech test-other mezclados con ruido MUSAN a 10, 5 y 0 dB SNR) y porcentaje de transcripciones no vacías sobre 100 clips de silencio digital:

| Modelo | Tamaño | 10 dB SNR | 5 dB SNR | 0 dB SNR | No vacío en silencio |
|---|--:|--:|--:|--:|--:|
| Phonon Nano | 8,4 MB | 12,93 | 16,14 | 22,48 | 0 % |
| Cactus Whistle | 16,9 MB | 13,30 | 17,43 | 25,07 | 0 % |
| Whisper-tiny.en | 75 MB | 17,96 | 23,13 | 33,45 | 100 % |
| Moonshine-base | 123 MB | 11,07 | 15,00 | 23,66 | 0 % |
| Whisper-base | 145 MB | 15,71 | 19,56 | 29,37 | 100 % |
| Whisper-base.en | 145 MB | 13,01 | 16,18 | 23,73 | 100 % |

La model card también menciona una evaluación sobre 1.200 clips de sonidos ambientales de ESC-50, pero el texto disponible está cortado y no incluye los resultados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 8,4 MB de pesos en baja precisión, la huella de memoria es mínima y cabe en cualquier GPU consumer.
- GPU recomendadas: Apple Silicon (ejecución en GPU mediante Metal con el paquete `fermion-research`); Linux, Windows, GPU Nvidia, iOS, Android y embebidos mediante el Phonon SDK.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño de 8,4 MB.
- Opciones de despliegue: paquete `fermion-research` (CLI `fermion transcribe` y API Python `fermion.load_speech`), WebAssembly en navegador y Phonon SDK para el resto de plataformas. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la API devuelve el tiempo de decodificación y la duración del audio para calcular el factor de tiempo real (el ejemplo de la model card imprime `x real time`), pero no se publican cifras concretas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Tamaño | Media WER (7 conjuntos) | 0 dB SNR | No vacío en silencio | Licencia | Disponibilidad |
|---|--:|--:|--:|--:|---|---|
| Phonon Nano | 8,4 MB | 14,59 | 22,48 | 0 % | Fermion Community License 1.0 | Hugging Face, paquete `fermion-research`, navegador, Phonon SDK |
| Cactus Whistle | 16,9 MB | 16,01 | 25,07 | 0 % | no disponible | no disponible |
| Moonshine-tiny | 54 MB | 15,87 | no disponible | no disponible | no disponible | no disponible |
| Whisper-tiny.en | 75 MB | 15,85 | 33,45 | 100 % | no disponible | no disponible |
| Moonshine-base | 123 MB | 11,96 | 23,66 | 0 % | no disponible | no disponible |
| Whisper-base.en | 145 MB | 12,55 | 23,73 | 100 % | no disponible | no disponible |

Phonon Nano es el más pequeño de la comparativa y supera en media a Cactus Whistle, Moonshine-tiny y Whisper-tiny.en, aunque queda por detrás de Moonshine-base y Whisper-base.en, ambos entre 14 y 17 veces más grandes. En 0 dB SNR supera a todos los modelos comparados salvo Moonshine-base (23,66 % frente a 22,48 %). En silencio digital, Phonon Nano, Cactus Whistle y Moonshine-base devuelven 0 % de transcripciones no vacías, mientras que los tres modelos Whisper devuelven 100 %.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- La arquitectura, el número de parámetros, la longitud de contexto y el dataset de entrenamiento no están documentados, lo que dificulta evaluar su comportamiento fuera de los benchmarks publicados.
- La licencia Fermion Community License 1.0 restringe el uso comercial gratuito a organizaciones con menos de 1 millón de dólares en ingresos anuales y en financiación; por encima de esos umbrales se requiere licencia comercial. Es necesario revisar `LICENSE.md` para los términos exactos.
- El formato de pesos `.fmn` es propietario: la inferencia depende del paquete `fermion-research` o del Phonon SDK, no de herramientas estándar como llama.cpp o vLLM.
- El WER medio (14,59 %) queda por detrás de modelos más grandes como Moonshine-base (11,96 %) y Whisper-base.en (12,55 %); en URGENT 2024 (25,32 %) y Earnings22 (19,73 %) el margen frente a Whisper-base.en es desfavorable.
- La decodificación greedy empeora el WER medio en 1,39 puntos (15,98 % frente a 14,59 %), por lo que en producción conviene usar búsqueda por haz si el presupuesto de cómputo lo permite.
- No se han publicado datos sobre sesgos, comportamiento en acentos no nativos ni rendimiento en dominios distintos de los siete conjuntos del leaderboard.
- La model card no detalla la longitud máxima de audio por pasada ni el consumo de memoria en tiempo de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/FermionResearch/Phonon-Nano
- Post de lanzamiento con demo en navegador: https://www.fermionresearch.com/research/phonon-nano/
- Gráfica de tamaño frente a WER: https://huggingface.co/FermionResearch/Phonon-Nano/resolve/main/phonon-nano-size-vs-wer.png
- Licencia (LICENSE.md): https://huggingface.co/FermionResearch/Phonon-Nano/blob/main/LICENSE.md
