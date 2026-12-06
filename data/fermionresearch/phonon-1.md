# FermionResearch/Phonon-1

## Resumen

Phonon-1 es un modelo de reconocimiento automatico del habla (ASR) para ingles desarrollado por FermionResearch, derivado por cuantizacion del modelo base Qwen/Qwen3-ASR-0.6B (0,6 mil millones de parametros, licencia Apache-2.0). El resultado es un artefacto de 415 MB que se ejecuta tanto en un portatil con Apple Silicon (mediante la libreria MLX) como en GPU de datacenter o CPU convencional, lo que lo situa en la categoria de modelos ASR de bolsillo orientados a inferencia en dispositivo.

La propuesta de valor es la relacion entre tamano y latencia: el autor reporta una mediana de 23,9x tiempo real sobre nueve corpus en un MacBook Air con chip M5, es decir, aproximadamente dos minutos y medio por hora de audio, midiendo solo el tiempo de decodificacion con el modelo ya cargado. Frente a su modelo base sin cuantizar (1.569 MB), Phonon-1 reduce el peso a menos de un tercio manteniendo un WER macro de 7,67 frente a 6,63 del original.

Es relevante ahora porque cubre el hueco de transcripcion local sin dependencia de API: el mismo conjunto de pesos funciona en macOS, NVIDIA y CPU, con una CLI y un servidor compatible con el endpoint `/v1/audio/transcriptions` de la API de OpenAI. La contrapartida es clara: solo soporta ingles y su precision queda por detras de alternativas como Parakeet-0.6B en 4 bits o Whisper large-v3-turbo en la mayoria de los conjuntos evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivado por cuantizacion de Qwen3-ASR-0.6B (arquitectura del modelo base no detallada en la informacion disponible) |
| Parametros totales | 0,6 mil millones (heredados del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (evaluado sobre utterances de hasta 30 s) |
| Tipos de cuantizacion | Pesos cuantizados; variante adicional "Phonon-1 Micro" de 285 MB. Esquema exacto de bits no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (pesos y CLI) |
| Formato de pesos | MLX (libreria `mlx`); tamano de repo 0,4 GB |
| Tarea | automatic-speech-recognition |
| Metricas declaradas | WER |
| Tamano en disco | 415 MB (Phonon-1), 285 MB (Phonon-1 Micro) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que Phonon-1 es una cuantizacion de Qwen3-ASR-0.6B, marcada en la model card con `base_model_relation: quantized`. No se especifica si el modelo base emplea un encoder convolucional o de tipo transformer, ni la composicion exacta del decoder. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF, DPO o ajuste supervisado adicional por parte de FermionResearch.

La innovacion tecnica declarada es de despliegue, no de entrenamiento: los mismos pesos se ejecutan en Apple Silicon via MLX, en GPU NVIDIA y en CPU sin conversion adicional, con una CLI (`fermion transcribe`) y un servidor local (`fermion serve`) que expone una interfaz compatible con el endpoint de transcripciones de OpenAI. La model card advierte de que la primera ejecucion en un entorno nuevo compila el runtime una vez (unos 20 s) y que las mediciones de velocidad corresponden solo a decodificacion, con el modelo ya cargado y sobre utterances de hasta 30 segundos.

## Capacidades

- Transcripcion de voz a texto en ingles con salida de texto plano.
- Procesamiento por lotes de ficheros de audio mediante CLI (`fermion transcribe phonon-1 recording.wav`).
- Servicio HTTP local compatible con `POST /v1/audio/transcriptions` con parametros `file` y `model`, lo que permite sustituir clientes escritos para la API de OpenAI.
- Ejecucion en dispositivo (on-device) sin envio de audio a servicios externos.
- Inferencia en Apple Silicon (MLX), GPU NVIDIA y CPU con el mismo artefacto.
- Evaluacion declarada sobre dominios diversos: lectura de libros (LibriSpeech), charlas (TED-LIUM), reuniones (AMI), llamadas de resultados (Earnings-22), discurso parlamentario (VoxPopuli) y audio de YouTube (GigaSpeech).
- No se documentan tool calling, function calling, capacidades de agente, vision, audio de salida, modo thinking ni multilingueismo.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo se ha evaluado en AMI (WER 13,084), por lo que es utilizable para generar borradores de actas de reuniones en ingles, aceptando que en audio conversacional solapado el error es sensiblemente mayor que en lectura limpia.
- Subtitulado de contenido grabado: con 23,9x tiempo real de mediana, una hora de video se transcribe en unos 2,5 minutos en un MacBook Air M5, lo que permite procesar catalogos completos en local sin coste por minuto.
- Notas de voz y dictado en aplicaciones de escritorio: el peso de 415 MB y la ejecucion en CPU o Apple Silicon permiten empaquetar el modelo dentro de una app sin depender de conectividad.
- Cumplimiento y privacidad: al ejecutarse on-device, el audio no abandona la maquina, lo que encaja en entornos sanitarios, legales o financieros con requisitos de residencia de datos.
- Backend de transcripcion autoalojado: el servidor `fermion serve` expone una API compatible con OpenAI, de modo que se puede apuntar un cliente existente a `http://127.0.0.1:8000` sin reescribir integraciones.
- Preprocesado de corpus para entrenamiento: transcripcion masiva de audio en ingles en pipelines de datos, donde el WER de 2,640 en LibriSpeech test-clean es suficiente para generar pseudoetiquetas de calidad media.
- Prototipado rapido en portatiles de desarrollo: la instalacion via `pip install fermion-research` y la ausencia de requisitos de GPU dedicada reducen el coste de entrada para evaluar ASR en un proyecto.

## Benchmarks y rendimiento

Word error rate (menor es mejor). Celdas sin marca: medicion propia del autor sobre conjuntos de test completos, normalizador de texto ingles de Whisper y decodificacion greedy. † = cifra publicada. Guion = sin medicion comparable.

| Dataset | Phonon-1 (415 MB) | Phonon-1 Micro (285 MB) | Parakeet-0.6B 4-bit (637 MB) | Moonshine base (248 MB) | Whisper large-v3-turbo (1.619 MB) | Whisper small (967 MB) | wav2vec2-large (1.262 MB) | Qwen3-ASR-0.6B base (1.569 MB) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LibriSpeech test-clean | 2,640 | 3,002 | 2,186 | 3,417 | 2,10 | 3,4† | 2,8† | 2,235 |
| LibriSpeech test-other | 5,699 | 6,511 | 3,937 | 8,262 | 4,07 | 7,6† | 6,3† | 4,618 |
| TED-LIUM | 3,421 | 3,878 | 2,829 | 5,272 | — | — | — | 2,889 |
| SPGISpeech | 4,163 | 4,858 | 4,104 | 5,731 | 2,79† | — | 13,31† | 3,074 |
| VoxPopuli | 8,394 | 9,177 | 6,345 | 10,470 | 11,22† | — | — | 7,151 |
| GigaSpeech | 11,396 | 11,882 | 9,614 | 12,114 | 8,52† | — | — | 9,321 |
| Earnings-22 | 12,571 | 14,771 | 11,190 | 17,872 | 11,07† | — | 36,28† | 11,188 |
| AMI | 13,084 | 14,094 | 12,723 | 17,790 | 15,16† | — | — | 12,560 |
| Macro (ocho benchmarks) | 7,67 | 8,52 | 6,62 | 10,1 | — | — | — | 6,63 |

Rendimiento declarado: mediana de 23,9x tiempo real en nueve corpus sobre un MacBook Air con M5, midiendo solo decodificacion, con utterances de hasta 30 s y el modelo ya cargado. La primera ejecucion en un entorno nuevo implica una compilacion del runtime de unos 20 s.

## Requisitos de hardware

- VRAM estimada: el peso del artefacto es de 415 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o mas de memoria; no se publican cifras de VRAM pico durante la ejecucion.
- GPU recomendadas: no se especifican modelos concretos. El autor valida ejecucion en Apple Silicon (MLX), GPU NVIDIA y CPU generica.
- GPU de consumo: si, cabe en cualquier GPU de consumo moderna e incluso en iGPU y CPU, dado el tamano del artefacto.
- Despliegue: libreria MLX para Apple Silicon; CLI `fermion-research` (`fermion transcribe`, `fermion serve`) con servidor HTTP compatible con la API de transcripciones de OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 23,9x tiempo real de mediana en MacBook Air M5 (aproximadamente 2,5 minutos por hora de audio); sin datos para NVIDIA o CPU.
- Almacenamiento: 0,4 GB de repositorio; el modelo Micro ocupa 285 MB.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | WER macro (8 benchmarks) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Phonon-1 | 0,6 B / 415 MB | en | 7,67 | Apache 2.0 | Hugging Face, MLX |
| Phonon-1 Micro | no disponible / 285 MB | en | 8,52 | Apache 2.0 (presumible, misma familia) | Hugging Face |
| Parakeet-0.6B 4-bit | 0,6 B / 637 MB | no disponible | 6,62 | no disponible | no disponible |
| Qwen3-ASR-0.6B (base) | 0,6 B / 1.569 MB | no disponible | 6,63 | Apache 2.0 | Hugging Face |
| Whisper large-v3-turbo | no disponible / 1.619 MB | multilingue | sin macro comparable | no disponible | no disponible |
| Moonshine base | no disponible / 248 MB | en | 10,1 | no disponible | no disponible |

Lectura: Phonon-1 mejora a Moonshine base en todos los conjuntos reportados y a Whisper large-v3-turbo en VoxPopuli y AMI, pero pierde frente a Parakeet-0.6B 4-bit y frente a su propio modelo base en la mayoria de los corpus, con la excepcion de SPGISpeech (4,163 frente a 3,074 del base, tambien peor). El intercambio es tamano y portabilidad por entre 1 y 2 puntos de WER macro.

## Limitaciones y advertencias

- Solo ingles: no hay soporte multilingue declarado, a diferencia de Whisper.
- Degradacion de precision por cuantizacion: el WER macro sube de 6,63 (base) a 7,67, con perdidas especialmente marcadas en LibriSpeech test-other (4,618 a 5,699) y VoxPopuli (7,151 a 8,394).
- Rendimiento flojo en audio espontaneo y con ruido: AMI 13,084 y Earnings-22 12,571 indican que no es adecuado para reuniones con solapamiento de hablantes o llamadas de baja calidad sin revision humana.
- Riesgo de alucinacion: no se documentan mecanismos de deteccion de silencio, marcas de tiempo ni puntuacion; la model card no menciona filtros contra texto inventado en segmentos sin habla.
- Ventana de evaluacion limitada a utterances de hasta 30 s; el comportamiento con audio mas largo depende del troceado del pipeline de la CLI, no documentado.
- Sin datos sobre sesgos por acento, dialecto, edad o genero; el conjunto de evaluacion es mayoritariamente ingles estadounidense y europeo.
- La primera ejecucion compila el runtime (unos 20 s), lo que afecta a despliegues serverless con arranque en frio.
- No se documentan requisitos de atribucion mas alla de Apache 2.0; conviene conservar el aviso de licencia del modelo base Qwen3-ASR-0.6B.
- Modelo con adopcion baja (83 descargas, 9 likes en el momento de la consulta) y sin publicacion cientifica asociada: la validacion externa es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FermionResearch/Phonon-1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Documentacion de speech de FermionResearch: https://www.fermionresearch.com/docs/speech/
- Paquete CLI en PyPI: https://pypi.org/project/fermion-research/
