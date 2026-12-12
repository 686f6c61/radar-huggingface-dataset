# FermionResearch/Phonon-Nano

## Resumen

Phonon Nano es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por FermionResearch, con un peso de tan solo 8,4 MB. Genera texto con mayusculas y puntuacion, y esta disenado especificamente para inferencia en dispositivo (on-device), con soporte prioritario para Apple Silicon mediante Metal, asi como WebAssembly en navegador y un SDK propio para Linux, Windows, GPU Nvidia, iOS, Android y sistemas embebidos. Su propuesta central es ofrecer una precision competitiva con modelos entre 6 y 18 veces mas grandes, a una fraccion del coste de almacenamiento y computo.

El modelo promedia un 14,59 % de WER en los siete conjuntos de test publicos en ingles del Open ASR Leaderboard (AMI, Earnings22, GigaSpeech, SPGISpeech, URGENT 2024, Voice Arena Monsoon y VoxPopuli) usando beam search con tamano de haz 5. Esta cifra supera a Whisper-tiny.en (75 MB, 15,85 %), Moonshine-tiny (54 MB, 15,87 %) y Cactus Whistle (16,9 MB, 16,01 %), a pesar de ser el modelo mas pequeno de la comparativa. Ademas, no alucina sobre silencio digital (0 % de transcripciones no vacias en 100 clips de silencio) y muestra una robustez notable frente a ruido.

La relevancia actual del modelo radica en su enfoque en el despliegue local: privacidad por diseno (el audio se procesa en el dispositivo), latencia minima y un consumo de recursos que permite ejecutarlo en navegador con WebAssembly monohilo. Los pesos se distribuyen en un formato propietario (`.fmn`) y la licencia es la Fermion Community License 1.0, gratuita para investigacion, uso personal y organizaciones con menos de 1 millon de dolares de ingresos anuales y financiacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR, probablemente encoder-decoder o CTC; no especificado en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (acepta audio de cualquier duracion segun la model card) |
| Tipos de cuantizacion | no disponible (pesos ya en formato ultrabajo de 8,4 MB; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | ingles (en) |
| Licencia | Fermion Community License 1.0 (gratuita para investigacion, uso personal y organizaciones con <1M USD de ingresos y <1M USD de financiacion) |
| Formato de pesos | `.fmn` (formato propietario de Fermion); tokenizer en SentencePiece (`.model`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo mas alla de identificarlo como un sistema ASR. No se especifica si se trata de un transformer encoder-decoder, un modelo CTC, un hibrido o una arquitectura optimizada para eficiencia energetica. Tampoco se indican el numero de parametros, la composicion del dataset de entrenamiento, el numero de horas de audio utilizadas ni si se emplearon tecnicas de RLHF, DPO o ajuste fino supervisado. La unica innovacion tecnica explicitamente mencionada es el formato de pesos ultraligero (8,4 MB) y el soporte de decodificacion con beam search (tamano de haz 5) o greedy decoding, con una diferencia de aproximadamente 1,4 puntos de WER entre ambos modos.

Los datos de evaluacion sugieren un entrenamiento orientado a robustez: el modelo mantiene un WER de 22,48 % a 0 dB SNR en ruido MUSAN, mejor que Whisper-base (29,37 %) y Whisper-base.en (23,73 %), y no produce transcripciones en silencio digital, lo que indica un manejo cuidadoso de segmentos sin habla. En 1.200 clips de sonidos ambientales de ESC-50, solo genero transcripciones no vacias en 23 casos (1,92 %). No se proporcionan detalles sobre el corpus de entrenamiento ni sobre el proceso de alineacion o puntuacion.

## Capacidades

- Transcripcion de voz a texto en ingles con mayusculas y puntuacion automatica.
- Decodificacion con beam search (haz 5) para maxima precision o greedy decoding para mayor velocidad.
- Generacion de marcas de tiempo a nivel de palabra y de segmento (frases o pausas) mediante `transcribe_detailed(..., timestamps=True)` o la opcion `--json` en CLI.
- Procesamiento de audio de cualquier duracion y en multiples formatos (wav, mp3, m4a, flac y otros que macOS decodifique).
- Ejecucion en navegador mediante WebAssembly monohilo, con procesamiento local del audio.
- Ejecucion en GPU de Apple Silicon a traves de Metal con el paquete `fermion-research`.
- Soporte para Linux, Windows, GPU Nvidia, iOS, Android y sistemas embebidos mediante el Phonon SDK.
- No se mencionan capacidades de traduccion, deteccion de idioma, diarizacion de hablantes, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa archivos de audio de cualquier duracion y genera marcas de tiempo por palabra y por frase, lo que permite crear actas con referencia temporal sin enviar el audio a la nube. Es adecuado por su bajo consumo y su capacidad de ejecutarse en un Mac con Apple Silicon.
- Subtitulado automatico en navegador: al ejecutarse como WebAssembly monohilo, puede integrarse en una pagina web para transcribir audio del usuario sin subir datos a un servidor, cumpliendo requisitos de privacidad y reduciendo costes de infraestructura.
- Asistentes de voz en dispositivos embebidos: con solo 8,4 MB de pesos, cabe en dispositivos con almacenamiento limitado (Raspberry Pi, moviles, sistemas empotrados) y permite reconocimiento de comandos o dictado offline mediante el Phonon SDK.
- Notas de voz en aplicaciones moviles: en iOS y Android, el SDK permite transcribir grabaciones directamente en el dispositivo, con latencia baja y sin conexion a internet, ideal para apps de productividad o accesibilidad.
- Analisis de llamadas y audio de atencion al cliente: la robustez frente a ruido (22,48 % WER a 0 dB SNR) y la ausencia de alucinaciones en silencio lo hacen apto para procesar grabaciones telefonicas o de centros de contacto, generando transcripciones fiables para analitica posterior.
- Investigacion en ASR de bajo coste: su tamano extremo y su licencia gratuita para investigacion permiten usarlo como linea base en experimentos de compresion, destilacion o evaluacion de robustez, asi como para comparar tecnicas de decodificacion en entornos con recursos limitados.
- Accesibilidad en tiempo real: integrado en aplicaciones de escritorio o web, puede proporcionar subtitulos en vivo para personas con discapacidad auditiva, ejecutandose localmente y evitando la dependencia de servicios cloud.

## Benchmarks y rendimiento

Resultados de WER (%) en los conjuntos de test en ingles del Open ASR Leaderboard (version limpiada actual), con normalizador y codigo de puntuacion del leaderboard. La media se calcula sobre los siete conjuntos publicos; LibriSpeech se incluye como referencia y no entra en la media.

| Modelo | Tamano | Media leaderboard | AMI | Earnings22 | GigaSpeech | SPGISpeech | URGENT 2024 | Monsoon | VoxPopuli | LibriSpeech clean | LibriSpeech other |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Phonon Nano** | **8,4 MB** | 14,59 | 16,97 | 19,73 | 13,54 | 6,15 | 25,32 | 14,93 | 5,48 | 4,03 | 10,68 |
| Phonon Nano, greedy | 8,4 MB | 15,98 | 18,94 | 21,24 | 14,63 | 6,58 | 27,75 | 16,81 | 5,92 | 4,37 | 11,66 |
| Cactus Whistle | 16,9 MB | 16,01 | 22,87 | 22,06 | 13,66 | 7,65 | 27,54 | 12,83 | 5,43 | 4,31 | 10,49 |
| Moonshine-tiny | 54 MB | 15,87 | 19,37 | 21,34 | 12,67 | 6,91 | 30,72 | 13,43 | 6,67 | 4,11 | 11,21 |
| Whisper-tiny.en | 75 MB | 15,85 | 20,70 | 20,57 | 12,00 | 5,41 | 33,95 | 12,25 | 6,06 | 5,00 | 13,87 |
| Whisper-tiny | 75 MB | 18,44 | 24,23 | 25,64 | 14,27 | 7,20 | 36,68 | 13,27 | 7,81 | 6,81 | 16,16 |
| Moonshine-base | 123 MB | **11,96** | **14,48** | **15,63** | 10,63 | 5,00 | **24,91** | **8,59** | **4,46** | **2,91** | **7,69** |
| Whisper-base | 145 MB | 13,26 | 19,00 | 16,21 | 11,39 | 4,81 | 27,38 | 8,90 | 5,11 | 4,45 | 11,30 |
| Whisper-base.en | 145 MB | 12,55 | 17,34 | 16,28 | **10,58** | **3,87** | 26,69 | **8,59** | 4,52 | 3,68 | 9,62 |

Robustez frente a ruido y alucinacion: WER (%) en 500 enunciados de LibriSpeech test-other mezclados con ruido MUSAN a 10, 5 y 0 dB SNR, y porcentaje de 100 clips de silencio digital para los que el modelo devolvio una transcripcion no vacia.

| Modelo | Tamano | 10 dB SNR | 5 dB SNR | 0 dB SNR | No vacio en silencio |
|---|---:|---:|---:|---:|---:|
| **Phonon Nano** | **8,4 MB** | 12,93 | 16,14 | **22,48** | **0 %** |
| Cactus Whistle | 16,9 MB | 13,30 | 17,43 | 25,07 | **0 %** |
| Whisper-tiny.en | 75 MB | 17,96 | 23,13 | 33,45 | 100 % |
| Moonshine-base | 123 MB | **11,07** | **15,00** | 23,66 | **0 %** |
| Whisper-base | 145 MB | 15,71 | 19,56 | 29,37 | 100 % |
| Whisper-base.en | 145 MB | 13,01 | 16,18 | 23,73 | 100 % |

En 1.200 clips de sonidos ambientales de ESC-50 sin habla, Phonon Nano devolvio transcripcion no vacia en 23 casos (1,92 %). No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8,4 MB de pesos, el modelo cabe holgadamente en cualquier GPU consumer, integrada o incluso en memoria de un telefono.
- GPU recomendadas: Apple Silicon (via Metal, soporte prioritario), GPU Nvidia (mediante Phonon SDK), y ejecucion en CPU via WebAssembly en navegador. No se especifican modelos concretos como A100, H100 o RTX 4090, aunque por tamano no requiere hardware de datacenter.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer e integrada; el limitante es mas el soporte de software (Metal, SDK) que la memoria.
- Opciones de despliegue: paquete `fermion-research` (CLI y Python) para Apple Silicon; WebAssembly en navegador; Phonon SDK para Linux, Windows, GPU Nvidia, iOS, Android y sistemas embebidos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.fmn` es propietario.
- Latencia y throughput estimados: no disponibles. La unica referencia es que la demo en navegador funciona como WebAssembly monohilo y que la API devuelve el tiempo de decodificacion junto con la duracion del audio para calcular el factor de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto / audio | Media WER (leaderboard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phonon Nano | 8,4 MB | Audio de cualquier duracion | 14,59 | Fermion Community License 1.0 (restricciones comerciales) | Hugging Face (formato `.fmn`), SDK propio |
| Whisper-tiny.en | 75 MB (fp16) | Ventana de 30 s | 15,85 | MIT | Abierto, ampliamente soportado (transformers, whisper.cpp, etc.) |
| Moonshine-tiny | 54 MB | Audio variable (disenado para frases cortas) | 15,87 | MIT | Abierto |
| Cactus Whistle | 16,9 MB | no disponible | 16,01 | no disponible | Hugging Face / Cactus |
| Whisper-base.en | 145 MB (fp16) | Ventana de 30 s | 12,55 | MIT | Abierto, ampliamente soportado |

Phonon Nano ofrece la mejor relacion tamano/precision de la comparativa: con 8,4 MB iguala o supera a modelos de 54-75 MB en la media del leaderboard y es especialmente competitivo en URGENT 2024 (25,32 frente a 33,95 de Whisper-tiny.en y 30,72 de Moonshine-tiny). Sin embargo, Whisper-base.en y Moonshine-base, con 123-145 MB, obtienen medias mejores (12,55 y 11,96 respectivamente). La principal desventaja de Phonon Nano es su licencia restrictiva para uso comercial a partir de ciertos umbrales de ingresos y financiacion, frente a las licencias MIT de Whisper y Moonshine, y su formato propietario que limita la integracion con herramientas estandar.

## Limitaciones y advertencias

- Solo soporta ingles; no se mencionan otros idiomas ni deteccion de idioma.
- La licencia Fermion Community License 1.0 no es de codigo abierto: el uso comercial queda restringido a organizaciones con menos de 1M USD de ingresos anuales y menos de 1M USD de financiacion. Es necesario revisar `LICENSE.md` para produccion.
- El formato de pesos `.fmn` es propietario y requiere el paquete `fermion-research` o el Phonon SDK; no es compatible directamente con transformers, llama.cpp, vLLM ni otras herramientas estandar de inferencia.
- La model card no detalla la arquitectura, el numero de parametros ni el dataset de entrenamiento, lo que dificulta la reproducibilidad y la evaluacion independiente.
- Riesgo de alucinacion: bajo en silencio digital (0 % de transcripciones no vacias) y bajo en sonidos ambientales (1,92 % en ESC-50), pero persiste en condiciones de ruido extremo (22,48 % WER a 0 dB SNR).
- No se documentan sesgos conocidos (acentos, genero, edad, dialectos) ni se proporcionan evaluaciones desagregadas por subgrupos.
- El rendimiento en audio con habla superpuesta, diarizacion o musica de fondo no esta evaluado en la informacion disponible.
- La precision depende del modo de decodificacion: greedy decoding empeora el WER medio en aproximadamente 1,4 puntos (15,98 frente a 14,59), lo que puede ser relevante en entornos con restricciones de latencia.
- No se especifican requisitos minimos de hardware para el SDK en plataformas distintas de Apple Silicon, ni latencias o throughput concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Phonon-Nano
- Post de lanzamiento con demo en navegador: https://www.fermionresearch.com/research/phonon-nano/
- Imagen de comparacion tamano vs WER: https://huggingface.co/FermionResearch/Phonon-Nano/resolve/main/phonon-nano-size-vs-wer.png
- Licencia (LICENSE.md en el repo): https://huggingface.co/FermionResearch/Phonon-Nano/blob/main/LICENSE.md
- Open ASR Leaderboard (referencia de evaluacion): no se proporciona enlace directo en la informacion disponible.
