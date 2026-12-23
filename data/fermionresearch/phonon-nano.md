# FermionResearch/Phonon-Nano

## Resumen

Phonon Nano es un modelo de reconocimiento automatico de habla (ASR) en ingles desarrollado por Fermion Research, presentado como su primer preentrenamiento propio, entrenado desde cero. Con un tamano de solo 8,4 MB de pesos, se posiciona como el modelo mas pequeno publicado en la comparativa del Open ASR Leaderboard, ofreciendo transcripcion con mayusculas y puntuacion en un paquete pensado para ejecucion en el dispositivo (on-device).

Su propuesta de valor es clara: alcanzar un WER medio del 14,59 % en los siete conjuntos publicos de prueba en ingles del Open ASR Leaderboard, superando a alternativas mucho mas grandes como Whisper-tiny.en (75 MB, 15,85 %) y Moonshine-tiny (54 MB, 15,87 %), e incluso a modelos de 145 MB como Whisper-base en el conjunto AMI. Esto lo hace especialmente relevante para despliegues en navegadores via WebAssembly, Macs con Apple silicon mediante Metal, y dispositivos con recursos muy limitados.

El modelo se distribuye junto con un tokenizador SentencePiece, con checksums SHA-256 para verificacion, y acompanado de herramientas oficiales (paquete `fermion-research`, demo en navegador y Phonon SDK para otras plataformas). Se publica bajo la Fermion Community License 1.1, que permite uso gratuito en investigacion, uso personal y organizaciones pequenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (pesos de 8,4 MB) |
| Parametros activos | no disponible (solo aplica a MoE) |
| Longitud de contexto | no disponible (acepta audio de cualquier duracion) |
| Tipos de cuantizacion | low-bit (detalles concretos no disponibles) |
| Idiomas soportados | ingles (en) |
| Licencia | Fermion Community License 1.1 |
| Formato de pesos | formato propio `.fmn` (phonon_nano.fmn, 8.390.703 bytes) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura concreta de la red ni el tamano en parametros; se indica unicamente que es una red propia de Fermion Research entrenada desde cero (primer preentrenamiento del equipo), con etiquetas que sugieren cuantizacion low-bit orientada a ejecucion en el dispositivo. El tokenizador es SentencePiece (270 KB).

No se ha publicado informacion sobre el dataset de entrenamiento (numero de horas de audio, composicion), ni sobre el uso de tecnicas como RLHF o DPO (que no aplican directamente a un modelo de ASR discriminativo-transductor). La carta si documenta optimizaciones de decodificacion: soporte de beam search con beam size 5 (configuracion por defecto) y decodificacion greedy (modo rapido).

## Capacidades

- Transcripcion de habla a texto en ingles con salida con mayusculas y puntuacion.
- Beam search (beam size 5) por defecto y decodificacion greedy opcional para mayor velocidad.
- Marcas de tiempo a nivel de palabra y segmentos del tamano de una frase (a partir de `fermion-research` 0.2.18), en JSON o via Python.
- Entrada de audio en wav, mp3, m4a, flac o cualquier formato que decodifique macOS, de cualquier duracion.
- Ejecucion en el dispositivo: WebAssembly de un solo hilo en navegador, GPU de Apple silicon via Metal, y otras plataformas mediante el Phonon SDK (Linux, Windows, GPUs Nvidia, iOS, Android y objetivos embebidos).
- Robustez al ruido: 22,48 % de WER a 0 dB SNR en LibriSpeech test-other con ruido MUSAN, por debajo de Whisper-tiny.en (33,45 %).
- Sin alucinaciones en silencio digital: 0 % de transcripciones no vacias sobre 100 clips de silencio digital (frente al 100 % de Whisper-tiny.en y Whisper-base).

## Casos de uso

- Transcripcion de reuniones en Mac: mediante `fermion transcribe phonon-nano meeting.m4a`, el modelo procesa archivos m4a de cualquier duracion en la GPU via Metal, con velocidad de tiempo real informada por el propio paquete y sin enviar audio a la nube.
- Dictado y transcripcion en el navegador: la demo oficial ejecuta los pesos como WebAssembly de un solo hilo, lo que permite integrar transcripcion privada en aplicaciones web sin backend ni coste de inferencia remota.
- Subtitulado con marcas de tiempo: el modo `--json` devuelve inicio y fin de cada palabra y segmentos por frase o pausa, util para generar subtitulos sincronizados o editar transcripciones en editores de video.
- Dispositivos embebidos y moviles: con solo 8,4 MB de pesos y soporte del Phonon SDK para iOS, Android y objetivos embebidos, es adecuado para comandos de voz y transcripcion local en hardware con memoria muy restringida.
- Entornos ruidosos: su WER de 22,48 % a 0 dB SNR lo hace viable para transcripcion en escenarios con ruido intenso (audio de campo, llamadas degradadas), donde los modelos Whisper pequenos degradan mas.
- Aplicaciones sensibles a alucinaciones: al devolver transcripcion vacia sobre silencio digital (0 % de alucinaciones frente al 100 % de Whisper-tiny.en), es apropiado para sistemas de diarizacion, VAD posterior o registro de silencios donde texto inventado es inaceptable.

## Benchmarks y rendimiento

WER (%) en los conjuntos en ingles del Open ASR Leaderboard (normalizador y codigo de puntuacion del leaderboard). La media cubre los siete conjuntos publicos; LibriSpeech se lista como referencia.

| Model | Size | Leaderboard average | AMI | Earnings22 | GigaSpeech | SPGISpeech | URGENT 2024 | Monsoon | VoxPopuli | LibriSpeech clean | LibriSpeech other |
|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| **Phonon Nano** | **8.4 MB** | 14.59 | 16.97 | 19.73 | 13.54 | 6.15 | 25.32 | 14.93 | 5.48 | 4.03 | 10.68 |
| Phonon Nano, greedy | 8.4 MB | 15.98 | 18.94 | 21.24 | 14.63 | 6.58 | 27.75 | 16.81 | 5.92 | 4.37 | 11.66 |
| Cactus Whistle | 16.9 MB | 16.01 | 22.87 | 22.06 | 13.66 | 7.65 | 27.54 | 12.83 | 5.43 | 4.31 | 10.49 |
| Moonshine-tiny | 54 MB | 15.87 | 19.37 | 21.34 | 12.67 | 6.91 | 30.72 | 13.43 | 6.67 | 4.11 | 11.21 |
| Whisper-tiny.en | 75 MB | 15.85 | 20.70 | 20.57 | 12.00 | 5.41 | 33.95 | 12.25 | 6.06 | 5.00 | 13.87 |
| Whisper-base | 145 MB | 13.26 | 19.00 | 16.21 | 11.39 | 4.81 | 27.38 | 8.90 | 5.11 | 4.45 | 11.30 |
| Whisper-base.en | 145 MB | 12.55 | 17.34 | 16.28 | **10.58** | **3.87** | 26.69 | **8.59** | 4.52 | 3.68 | 9.62 |
| Moonshine-base | 123 MB | **11.96** | **14.48** | **15.63** | 10.63 | 5.00 | **24.91** | **8.59** | **4.46** | **2.91** | **7.69** |

Robustez al ruido y alucinaciones (WER en 500 enunciados de LibriSpeech test-other con ruido MUSAN; porcentaje de transcripciones no vacias sobre 100 clips de silencio digital):

| Model | Size | 10 dB SNR | 5 dB SNR | 0 dB SNR | Non-empty on silence |
|---|--:|--:|--:|--:|--:|
| **Phonon Nano** | **8.4 MB** | 12.93 | 16.14 | **22.48** | **0 %** |
| Cactus Whistle | 16.9 MB | 13.30 | 17.43 | 25.07 | **0 %** |
| Whisper-tiny.en | 75 MB | 17.96 | 23.13 | 33.45 | 100 % |
| Moonshine-base | 123 MB | **11.07** | **15.00** | 23.66 | **0 %** |
| Whisper-base | 145 MB | 15.71 | 19.56 | 29.37 | 100 % |
| Whisper-base.en | 145 MB | 13.01 | 16.18 | 23.73 | 100 % |

La model card tambien menciona una evaluacion sobre 1.200 clips de sonidos ambientales de ESC-50, aunque el contenido de la carta se corta antes de los resultados, por lo que estos no estan disponibles.

## Requisitos de hardware

- Con solo 8,4 MB de pesos, los requisitos de memoria son minimos; la model card no publica cifras de VRAM ni de RAM concretas.
- Mac con Apple silicon: ejecucion en GPU mediante Metal, via el paquete `fermion-research` (`pip install fermion-research`).
- Navegador: WebAssembly de un solo hilo (CPU), sin necesidad de GPU, segun la demo del anuncio de lanzamiento.
- Otras plataformas (Linux, Windows, GPUs Nvidia, iOS, Android, embebidos) a traves del Phonon SDK, cuyos requisitos concretos no estan detallados en la carta.
- La API Python devuelve el tiempo de decodificacion y la duracion del audio, e incluye un ejemplo de calculo de multiplicador de tiempo real, pero no se publican cifras concretas de latencia o throughput en la informacion disponible.
- No aplica el ecosistema habitual de vLLM, llama.cpp, TGI u Ollama: el modelo usa formato propio `.fmn` y herramienta propia; no se ha documentado compatibilidad con estas plataformas.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | WER medio (7 sets leaderboard) | 0 dB SNR | Alucinaciones en silencio | Idiomas | Licencia |
|---|--:|--:|--:|--:|--:|---|
| Phonon Nano | 8,4 MB | 14,59 % (beam 5) | 22,48 % | 0 % | ingles | Fermion Community License 1.1 |
| Cactus Whistle | 16,9 MB | 16,01 % | 25,07 % | 0 % | no disponible | no disponible |
| Moonshine-tiny | 54 MB | 15,87 % | no disponible | no disponible | no disponible | no disponible |
| Whisper-tiny.en | 75 MB (fp16) | 15,85 % | 33,45 % | 100 % | ingles | MIT (segun conocimiento general; no consta en la carta) |

Phonon Nano ofrece el mejor WER medio entre los modelos de menos de 100 MB de la tabla, con la mitad del tamano de Cactus Whistle y una sexta parte de Whisper-tiny.en, aunque los modelos de 123-145 MB (Moonshine-base, Whisper-base.en) siguen siendo notablemente mas precisos en media.

## Limitaciones y advertencias

- Solo soporta ingles; no es util para contenido en castellano ni otros idiomas.
- Los detalles de arquitectura, numero de parametros, dataset de entrenamiento y cuantizacion no estan publicados en la model card, lo que dificulta una evaluacion tecnica independiente completa.
- La licencia Fermion Community License 1.1 restringe el uso comercial: es gratuito para investigacion, uso personal y organizaciones con menos de 1 millon de dolares de ingresos anuales y menos de 1 millon de dolares de financiacion; organizaciones mayores necesitan una licencia comercial.
- El formato de pesos `.fmn` y el tokenizador propio implican dependencia del ecosistema de Fermion Research (paquete Python, SDK); no hay compatibilidad documentada con Whisper.cpp, Transformers u otras herramientas estandar.
- Su WER medio (14,59 %) sigue siendo inferior al de modelos de 123-145 MB como Moonshine-base o Whisper-base.en, por lo que no sustituye a modelos mas grandes cuando la precision maxima es prioritaria.
- Es un modelo muy reciente (diciembre de 2026) con pocas descargas (117 en el momento de la ficha), de modo que la comunidad, las herramientas de terceros y la validacion independiente son todavia limitadas.
- En GigaSpeech, SPGISpeech, Monsoon y VoxPopuli, modelos mas grandes como Whisper-base.en lo superan con claridad; conviene validar en el dominio de audio concreto de cada aplicacion.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/FermionResearch/Phonon-Nano
- Anuncio de lanzamiento con demo en navegador: https://www.fermionresearch.com/research/phonon-nano/
- Licencia (Fermion Community License 1.1): https://huggingface.co/FermionResearch/Phonon-Nano/blob/main/LICENSE.md
