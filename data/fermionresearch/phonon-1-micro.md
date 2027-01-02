# FermionResearch/Phonon-1-Micro

## Resumen

Phonon-1-Micro es un modelo de reconocimiento automatico del habla (ASR) para ingles desarrollado por FermionResearch, presentado como la variante mas pequena de la familia Phonon-1. Es una cuantizacion del modelo base Qwen/Qwen3-ASR-0.6B orientada a ejecucion en dispositivo (on-device), con un repositorio de 0,3 GB y un peso de descarga de 285 MB. El modelo se distribuye en formato nativo de MLX para Apple Silicon, aunque el autor indica que los mismos pesos pueden ejecutarse en GPU NVIDIA o CPU mediante el paquete `fermion-research`.

La propuesta de valor es clara: ofrecer una transcripcion en ingles de calidad competitiva con un modelo que cabe en un portatil. En los ocho benchmarks publicados por el autor, Phonon-1-Micro supera a Moonshine base (248 MB) en todos ellos, con un WER macro de 8,52 frente a 10,1, a cambio de solo 37 MB adicionales.

Su relevancia ahora radica en que la transcripcion local, sin dependencia de la nube, se ha vuelto viable en hardware de consumo: 285 MB de pesos permiten ejecutar ASR en streaming en un MacBook o en una GPU modesta, con soporte de streaming, un endpoint compatible con la API de OpenAI y licencia Apache 2.0 tanto para pesos como para la CLI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (cuantizacion del modelo base Qwen/Qwen3-ASR-0.6B; arquitectura del base no detallada en la informacion proporcionada) |
| Parametros totales | no disponible (modelo base de 0,6B; el modelo publicado es una cuantizacion, numero de parametros tras cuantizar no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo es una cuantizacion del base Qwen3-ASR-0.6B; no se especifica el esquema; se menciona como referencia Parakeet-0.6B en 4-bit, pero no el de este modelo) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria `mlx`, orientado a Apple Silicon); tamano del repo 0,3 GB; descarga de 285 MB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo en la informacion proporcionada. Los metadatos indican que Phonon-1-Micro es una cuantizacion del modelo base Qwen/Qwen3-ASR-0.6B (`base_model_relation: quantized`), de 0,6B de parametros y licencia Apache 2.0, y que el modelo se empaqueta para la libreria MLX de Apple. No se especifica si el base emplea un encoder de audio tipo transformer, un decoder autorregresivo o una arquitectura hibrida, ni el tipo de cuantizacion aplicada (bits, grupo, calibracion).

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de ajuste supervisado o preferencias (RLHF/DPO). La unica informacion de evaluacion disponible son las cifras de WER de la tabla de benchmarks del autor, medidas con decodificacion greedy, conjuntos de test completos y el normalizador de texto en ingles de Whisper. El soporte de streaming se menciona en los tags y en la descripcion, pero sin detalle tecnico sobre el mecanismo (chunking, lookahead, decodificacion incremental).

## Capacidades

- Reconocimiento automatico del habla en ingles (ASR/STT) sobre audio de entrada.
- Transcripcion en streaming, segun la descripcion del autor y los tags (`streaming`).
- Ejecucion on-device: los mismos pesos funcionan en Mac (Apple Silicon via MLX), GPU NVIDIA y CPU, segun el autor.
- Servicio de inferencia con endpoint compatible con la API de OpenAI (`/v1/audio/transcriptions`), lo que facilita la integracion con clientes existentes.
- Interfaz de linea de comandos (`fermion transcribe phonon-1-micro archivo.wav`).
- Punto de partida desde un modelo base de 0,6B cuantizado; no se documentan capacidades de traduccion, diarizacion, timestamps ni identificacion de hablante.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio como salida.

## Casos de uso

- Transcripcion local de reuniones en portatil: con 285 MB de pesos y soporte de streaming, el modelo puede transcribir audio capturado en tiempo real en un MacBook sin enviar datos a la nube, lo que simplifica el cumplimiento de privacidad en entornos corporativos.
- Subtitulado y actas de forma automatica: la CLI `fermion transcribe` permite generar transcripciones de grabaciones en lote desde scripts, procesando ficheros WAV completos sin infraestructura adicional.
- Integracion en pipelines existentes compatibles con OpenAI: el endpoint `/v1/audio/transcriptions` permite sustituir llamadas a Whisper API por un servidor local (`fermion serve phonon-1-micro`) sin reescribir el codigo cliente, util para reducir costes por minuto de audio.
- Aplicaciones de dictado y accesibilidad: al ejecutarse en dispositivo y en CPU o GPU de gama baja, es adecuado para integrarse en herramientas de escritorio de dictado o transcripcion de notas de voz, donde la latencia de red no es aceptable.
- Prototipado de asistentes de voz: el soporte de streaming y el empaquetado MLX permiten construir un front-end de reconocimiento de voz y combinarlo con un LLM local en el mismo equipo, sin depender de servicios externos.
- Analisis de llamadas y atencion al cliente: la licencia Apache 2.0 permite uso comercial sin restricciones de atribucion de tipo copyleft; con un WER de 11,19 en Earnings-22 y 14,09 en AMI (audio conversacional y de reuniones), el modelo sirve como linea base economica para transcripcion de conversaciones en ingles, aceptando un mayor indice de errores que modelos de mayor tamano.
- Evaluacion e investigacion en ASR: al publicarse con benchmarks frente a modelos establecidos (Whisper, wav2vec2, Parakeet, Moonshine), el modelo es util como punto de comparacion reproducible para experimentos de cuantizacion y despliegue en Apple Silicon.

## Benchmarks y rendimiento

Word error rate (WER), menor es mejor. Las cifras sin marca estan medidas por el autor sobre conjuntos de test completos, con normalizador de texto en ingles de Whisper y decodificacion greedy. Las marcadas con † son cifras publicadas en model card, paper o el Open ASR Leaderboard del tercero correspondiente. El guion indica que no hay medicion comparable.

| Benchmark | Phonon-1 Micro (285 MB) | Phonon-1 (415 MB) | Parakeet-0.6B 4-bit (637 MB) | Moonshine base (248 MB) | Whisper large-v3-turbo (1.619 MB) | Whisper small (967 MB) | wav2vec2-large (1.262 MB) | Qwen3-ASR-0.6B base (1.569 MB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LibriSpeech test-clean | 3,002 | 2,640 | 2,186 | 3,417 | 2,10† | 3,4† | 2,8† | 2,235 |
| LibriSpeech test-other | 6,511 | 5,699 | 3,937 | 8,262 | 4,07† | 7,6† | 6,3† | 4,618 |
| TED-LIUM | 3,878 | 3,421 | 2,829 | 5,272 | — | — | — | 2,889 |
| SPGISpeech | 4,858 | 4,163 | 4,104 | 5,731 | 2,79† | — | 13,31† | 3,074 |
| VoxPopuli | 9,177 | 8,394 | 6,345 | 10,470 | 11,22† | — | — | 7,151 |
| GigaSpeech | 11,882 | 11,396 | 9,614 | 12,114 | 8,52† | — | — | 9,321 |
| Earnings-22 | 14,771 | 12,571 | 11,190 | 17,872 | 11,07† | — | 36,28† | 11,188 |
| AMI | 14,094 | 13,084 | 12,723 | 17,790 | 15,16† | — | — | 12,560 |
| Macro (8 benchmarks) | 8,52 | 7,67 | 6,62 | 10,1 | — | — | — | 6,63 |

Lectura de la tabla: dentro de la familia Phonon, la variante Micro obtiene un WER macro de 8,52 frente a 7,67 de Phonon-1 completo, con 130 MB menos de pesos. Frente a Moonshine base, el modelo es mejor en los ocho benchmarks. Los modelos de mayor tamano (Qwen3-ASR-0.6B base con 1.569 MB, Parakeet-0.6B 4-bit con 637 MB) mantienen ventaja en todos los conjuntos, especialmente en audio espontaneo (Earnings-22, AMI, GigaSpeech).

## Requisitos de hardware

- Tamano de pesos: 285 MB de descarga; repositorio de 0,3 GB. Es el dato de memoria principal que condiciona el despliegue.
- VRAM estimada para inferencia: no disponible de forma explicita; con 285 MB de pesos y una ventana de audio tipica de ASR, la huella en memoria deberia quedar muy por debajo de 1 GB, pero no hay cifras publicadas.
- GPU recomendadas: Apple Silicon via MLX (Mac con GPU integrada), GPU NVIDIA mediante el extra `fermion-research[speech]`, y CPU en Linux (indice de PyTorch CPU) y Windows.
- GPU de consumo: por tamano de pesos, cabe ampliamente en GPU de consumo (RTX 4090, y en cualquier GPU con >= 2 GB disponibles). El autor afirma que corre en un portatil; no detalla modelos concretos.
- Opciones de despliegue: MLX (`mlx`, `fermion-research[mlx]`), utilidad `fermion transcribe`, y servidor con API compatible con OpenAI (`fermion serve phonon-1-micro`, endpoint `/v1/audio/transcriptions`). No se documentan planners de despliegue adicionales como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor menciona soporte de streaming, pero no publica cifras de RTF, latencia por segmento ni throughput (segundos de audio procesados por segundo de reloj).

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Licencia | WER macro (8 benchmarks) | Disponibilidad |
|---|---|---:|---:|---|
| Phonon-1 Micro | 285 MB | Apache 2.0 | 8,52 | Hugging Face, paquete `fermion-research` (MLX, Linux, Windows) |
| Moonshine base | 248 MB | no disponible en la informacion | 10,1 | no disponible en la informacion |
| Phonon-1 | 415 MB | no disponible en la informacion | 7,67 | misma familia |
| Parakeet-0.6B 4-bit | 637 MB | no disponible en la informacion | 6,62 | no disponible en la informacion |
| Qwen3-ASR-0.6B (base) | 1.569 MB | Apache 2.0 | 6,63 | Hugging Face (`Qwen/Qwen3-ASR-0.6B`) |
| Whisper large-v3-turbo | 1.619 MB | no disponible en la informacion | no disponible (sin medicion completa) | no disponible en la informacion |

Conclusion de la comparativa: Phonon-1-Micro se posiciona entre Moonshine base (menor tamano, peor WER) y modelos de 0,6B como Parakeet o Qwen3-ASR base (mejor WER, mas del doble de pesos). La licencia Apache 2.0 es un punto diferenciador frente a alternativas cuyo regimen de licencia no se especifica en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles: el modelo esta etiquetado con `language: en`; no hay soporte multilingue documentado.
- Degradacion de calidad en audio espontaneo y conversacional: los WER mas altos se dan en Earnings-22 (14,771) y AMI (14,094), frente a 3,002 en LibriSpeech test-clean. Para dominios conversacionales, modelos mas grandes o ajuste fino son recomendables.
- Riesgo de alucinacion y errores de transcripcion: como cualquier ASR, puede producir palabras plausibles pero incorrectas, especialmente con ruido, acentos no representados o nombres propios; no hay datos de evaluacion de robustez fuera de los conjuntos listados.
- Ausencia de datos de arquitectura y entrenamiento: no se documentan la arquitectura, el contexto maximo ni el esquema de cuantizacion, lo que dificulta estimar el comportamiento fuera de distribucion y el impacto de la cuantizacion en el WER.
- Benchmarks parcialmente autoinformados: las cifras de Phonon-1-Micro y Phonon-1 estan medidas por el autor, no verificadas de forma independiente; las de terceros marcadas con † provienen de publicaciones ajenas y pueden no ser directamente comparables (diferentes norm/tests).
- Requisitos de plataforma: la etiqueta `library_name: mlx` liga el formato publicado a Apple Silicon; en Linux y Windows se depende del paquete `fermion-research` y de sus extras, lo que anade una dependencia de terceros al pipeline.
- Terminos de licencia: Apache 2.0 para pesos y CLI, y tambien para el modelo base Qwen3-ASR-0.6B. Aun asi, conviene revisar los terminos del paquete `fermion-research` y de los modelos/comparativas de terceros que se usen en la cadena.
- Poca traccion: 70 descargas y 3 likes en el momento de la consulta; no hay evidencia publica de uso en produccion ni de mantenimiento a largo plazo.
- No hay datos sobre privacidad mas alla de la ejecucion local (el paquete Python podria o no realizar llamadas de red; no se detalla en la informacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Phonon-1-Micro
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Documentacion de comandos y servidor: https://www.fermionresearch.com/docs/speech/
- Paquete PyPI (CLI): https://pypi.org/project/fermion-research/
- Indice de PyTorch CPU: https://download.pytorch.org/whl/cpu
