# FermionResearch/Phonon-2

## Resumen

Phonon-2 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por FermionResearch, obtenido mediante cuantización del modelo base `nvidia/parakeet-tdt-0.6b-v3` de NVIDIA. Su objetivo es ofrecer precisión cercana al modelo original —del que hereda el tokenizador y las convenciones de salida (puntuación, mayúsculas y numerales)— con una huella de descarga de 158 MB, unas 15 veces menor que la de los 2.508 MB del modelo base. Emplea la arquitectura Parakeet TDT (transducer con predictor de duración, `parakeet_tdt_five_value` como aparece en los tags) y se distribuye como pesos MLX para Apple Silicon.

Su relevancia actual radica en el equilibrio entre tamaño y calidad: en los siete conjuntos ingleses del Open ASR Leaderboard promedia un 5,21 % de WER, frente al 4,96 % del modelo base de 2,5 GB. En transcripción en tres tiempos reporta unas 174 veces el tiempo real en un MacBook Air con M5, 143 veces en ocho núcleos Zen 5 (16 vCPU) y 6.680 veces en una H100 con lotes de 128. Es, además, el modelo que integra la aplicación de dictado Detta para macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (transducer con predictor de duracion); tag `parakeet_tdt_five_value` |
| Parametros totales | 0,6 B en el modelo base `nvidia/parakeet-tdt-0.6b-v3` (no disponible el numero de parametros tras la cuantizacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; no se documenta ventana de audio maxima) |
| Tipos de cuantizacion | Cuantizacion MLX, con descarga de 158 MB frente a 2.508 MB del modelo base (no se detalla el esquema ni el numero de bits) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC-BY-4.0 (pesos); el codigo de la CLI y del repositorio es Apache 2.0 |
| Formato de pesos | MLX; existe cesion Core ML para Neural Engine y bibliotecas nativas para Android |

## Arquitectura y entrenamiento

Phonon-2 parte del modelo base NVIDIA Parakeet TDT 0.6B v3 y lo cuantiza para el runtime MLX de Apple. La arquitectura es un transducer TDT, que combina un codificador acustico con un predictor de red de prediccion y una red de duracion conjunta para emitir tokens en tiempo discreto, lo que reduce la longitud de las secuencias generadas frente a un decoder autorregresivo clasico. La cuantizacion es el cambio principal respecto al base: reduce la descarga de 2.508 MB a 158 MB, aproximadamente un 94 % menos, y el modelo resultante conserva el tokenizador y las convenciones de salida del original.

La model card no documenta datos de entrenamiento propios (el modelo es derivado por cuantizacion, no reentrenado), ni el numero de tokens, la composicion del dataset o el uso de RLHF/DPO. Tampoco se indica el detalle del procedimiento de cuantizacion. El archivo `NOTICE` del repositorio enumera los cambios realizados sobre el modelo de NVIDIA, y la evaluación se publica con conjuntos del Open ASR Leaderboard.

## Capacidades

- Transcripcion de voz a texto offline para ingles, con la puntuacion, las mayusculas y los numerales heredados del modelo base.
- Salida con marcas temporales por palabra mediante la opcion `--json` de la CLI, que anade inicio y fin a cada palabra.
- Ejecucion local en Apple Silicon (MLX) y, segun la model card, tambien con motor CPU (Linux x86-64 y Arm, Windows, Macs con Intel) y con GPU CUDA mediante imagenes Docker.
- Despliegue en Core ML explotando la Neural Engine mediante el repo `FermionResearch/Phonon-2-CoreML`.
- Bibliotecas nativas para Android (arm64-v8a, API 26+) con cabecera C y nota sobre la secuencia de llamada.
- Procesamiento por lotes de alto rendimiento en GPU (la model card cita lotes de 128 y 6.680x tiempo real en una H100).
- No se documentan capacidades de tool calling, function calling, razonamiento en varios pasos, vision, audio generativo ni modo de pensamiento.

## Casos de uso

- Dictado en escritorio: la propia aplicacion Detta de FermionResearch lo integra en macOS; el modelo ocupa 158 MB y puede ejecutarse en Apple Silicon via MLX, lo que encaja en un flujo de dictado permanente con consumo de memoria bajo.
- Transcripcion de reuniones en on-premise: el modelo transcribe en muy poco tiempo por minuto de audio (174x tiempo real en M5 y 143x en 8 nucleos Zen 5) y permite procesar grabaciones de conferencias o actas sin enviar audio a terceros.
- Transcribe por lotes de ficheros en servidor: los datos de 6.680x tiempo real en una H100 con lotes de 128 indican que una sola GPU puede procesar corpus de audio muy grandes (investigacion, medios, contacto con el cliente) en horas.
- Aplicaciones moviles sin nube: las bibliotecas para Android arm64-v8a permiten transcripcion offline en dispositivos con API 26+, util para notas de voz sin conexion y para casos con requisitos de privacidad.
- Control por voz y accesibilidad: la salida con puntuacion y marcas temporales por palabra facilita subtitulado y comandos hablando con latencia baja en portatil.
- Pipelines de transcripcion sobre CPU: las imagenes Docker `phonon-cpu` y el motor CPU permiten desplegar en servidores sin GPU o en Macs con Intel, con el mismo modelo de 158 MB.
- Alineacion y transcripcion de corpus para entrenamiento de modelos de habla: la salida JSON con tiempos permite anotar y sincronizar datos de audio de forma masiva.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los conjuntos del Open ASR Leaderboard (WER en porcentaje, menor es mejor):

| Modelo | Descarga | LS clean | LS other | AMI | Earnings-22 | GigaSpeech | SPGISpeech | VoxPopuli | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Phonon-2 | 158 MB | 1,72 | 3,92 | 9,37 | 6,96 | 8,35 | 3,70 | 2,46 | 5,21 |
| Parakeet TDT 0.6B v3 (base) | 2.508 MB | 1,52 | 3,13 | 9,42 | 5,85 | 7,99 | 3,63 | 3,19 | 4,96 |
| Parakeet Redux | 178 MB | 1,94 | 4,35 | 9,16 | 7,90 | 8,62 | 4,01 | 3,87 | 5,69 |
| Phonon-1 | 415 MB | 2,11 | 5,03 | 10,31 | 12,34 | 8,73 | 3,67 | 3,73 | 6,56 |
| Canary 180M Flash | 737 MB | 1,52 | 3,42 | 12,09 | 8,33 | 8,87 | 2,04 | 3,57 | 5,69 |
| Voxtral Mini 4B Realtime | aproximadamente 8.000 MB | 1,62 | 4,94 | 13,34 | 9,31 | 8,80 | 2,23 | 2,60 | 6,12 |
| Whisper large-v3-turbo | 1.618 MB | 2,13 | 3,71 | 13,88 | 8,09 | 8,47 | 2,79 | 7,02 | 6,58 |
| Nemotron 3.5 ASR Streaming 0.6B | 2.368 MB | 2,83 | 6,79 | 13,43 | 15,30 | 9,86 | 3,27 | 4,24 | 7,96 |

Las filas marcadas con daga en la model card proceden del Open ASR Leaderboard; las demas se reevaluaron con su codigo sobre los conjuntos de test completos. El tamano de Voxtral se estima a 16 bits segun su numero de parametros.

| Rendimiento en transcripcion | Valor |
|---|---|
| MacBook Air M5 | aproximadamente 174x tiempo real (1 hora de audio en unos 20 s) |
| 8 nucleos Zen 5 (16 vCPU) | 143x |
| Una H100, lotes de 128 | 6.680x |

No hay en la informacion proporcionada otros benchmarks de generacion de texto, codigo o matematicas, que no son aplicables a un modelo ASR.

## Requisitos de hardware

- Huella del modelo: 158 MB de descarga, lo que permite inferencia en un rango de memoria muy bajo; la model card no desglosa la VRAM pico.
- Apple Silicon: ejecucion nativa via MLX; funciona en ordenador portatil tensa (MacBook Air M5) a 174x tiempo real. Variante Core ML para Neural Engine disponible en repositorio aparte.
- CPU: ocho nucleos Zen 5 (16 vCPU) alcanzan 143x tiempo real; tambien hay motor CPU para Linux x86-64 y Arm, Windows y Macs con Intel.
- GPU: con una H100 y lotes de 128 se citan 6.680x tiempo real. La model card no detalla requisitos de VRAM para CUDA.
- Despliegue: paquete Python `fermion-research` (extra `[mlx]` para Apple Silicon, `[speech]` para el motor CPU), CLI `phonon transcribe` / `fermion transcribe`, imagenes Docker `phonon-cpu:2.0.7` y `phonon-cuda:1.0.6`, librerias Android arm64-v8a.
- No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no resultan de aplicacion a esta arquitectura ASR en formato MLX.

## Comparativa con modelos similares

| Modelo | Descarga | WER medio | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Phonon-2 | 158 MB | 5,21 | CC-BY-4.0 (pesos) | HF, CLI Python, Docker, Android, Core ML |
| Parakeet TDT 0.6B v3 | 2.508 MB | 4,96 | CC-BY-4.0 | NVIDIA (modelo base de Phonon-2) |
| Parakeet Redux | 178 MB | 5,69 | no disponible en la informacion proporcionada | no disponible |
| Whisper large-v3-turbo | 1.618 MB | 6,58 | no disponible en la informacion proporcionada | no disponible |
| Canary 180M Flash | 737 MB | 5,69 | no disponible en la informacion proporcionada | no disponible |

Frente a estos rivales, Phonon-2 es el que menor descarga exige (158 MB) y el unico cuyo runtime nativo documentado es MLX, con extensiones a Core ML, Android y Docker. El modelo base de NVIDIA es mas preciso de media (4,96 frente a 5,21), pero ocupa 15 veces mas. Phonon-2 mejora ademas a Parakeet Redux en casi todos los conjuntos salvo AMI, y supera a Whisper large-v3-turbo en WER medio pese a ocupar un 90 % menos.

## Limitaciones y advertencias

- Solo soporta ingles; no hay datos de otros idiomas.
- Al estar cuantizado, pierde precision en algunos conjuntos: peor WER que el base en LS clean, LS other, Earnings-22, GigaSpeech y SPGISpeech; solo mejora en VoxPopuli (2,46 frente a 3,19) y AMI (9,37 frente a 9,42).
- No se documenta la longitud maxima de audio por peticion ni si la salida se trunca o segmenta en audios largos.
- La licencia CC-BY-4.0 exige atribucion; el codigo de la CLI y del repositorio es Apache 2.0, pero los pesos conservan la licencia del modelo base.
- El `NOTICE` recoge los cambios sobre el modelo de NVIDIA; conviene leerlo antes de redistribuir.
- La salida depende de las convenciones del modelo original (puntuacion, mayusculas y numerales) y puede necesitar normalizacion posterior en algunos pipelines.
- El modelo esta ligado a runtimes concretos (MLX, Core ML, motor CPU propietario, bibliotecas Android); las variantes Core ML y Android tienen repositorios y notas de despliegue independientes.
- No hay informacion sobre sesgos acusticos, dialectales ni de acento; los conjuntos evaluados incluyen AMI y VoxPopuli, pero no se publica un analisis de error por dominio.
- No se documentan mecanismos de deteccion de alucinacion ni de palabras de baja confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Phonon-2
- Variante Core ML (Neural Engine): https://huggingface.co/FermionResearch/Phonon-2-CoreML
- Documentacion de la CLI y servidor: https://www.fermionresearch.com/docs/speech/
- Aplicacion Detta: https://www.fermionresearch.com/products/detta
- Paquete Python en PyPI: https://pypi.org/project/fermion-research/
- Librerias Android arm64-v8a: https://github.com/fermionresearch/phonon/releases/tag/android-arm64-v8a-0.2.11
- Imagen Docker CPU: `ghcr.io/fermionresearch/phonon-cpu:2.0.7`
- Imagen Docker CUDA: `ghcr.io/fermionresearch/phonon-cuda:1.0.6`
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
