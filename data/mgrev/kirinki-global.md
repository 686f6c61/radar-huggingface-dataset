# mgrev/Kirinki-Global

## Resumen

Kirinki-Global es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Feanor Labs (con el perfil de Hugging Face `mgrev`) a partir de un ajuste fino de `CohereLabs/cohere-transcribe-2.0-nano`. Transcribe 12 idiomas (ingles, espanol, frances, aleman, italiano, portugues, polaco, chino, japones, coreano, arabe y vietnamita) con deteccion automatica de idioma y eliminacion de muletillas y tartamudeos en una sola pasada. Su tesis principal es la eficiencia: el paquete Core ML ocupa 135 MB y funciona en iPhone, iPad, Android, Mac y Python (`transformers`).

El modelo esta pensado para dictado en dispositivo, con cifras de rendimiento declaradas por el autor de 104x tiempo real en iPhone 15 Pro, 128x en Mac con M3 Pro y 29x en Pixel 11, con un pico de 56 MB de RAM en un teclado de iOS y 33 MB de RAM sucia en Android. Su relevancia actual radica en competir en precision con modelos mucho mayores (Parakeet v3 de 2,51 GB o Whisper large-v3 de 3,09 GB) con una huella dos ordenes de magnitud menor y licencia Apache-2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base CohereLabs/cohere-transcribe-2.0-nano; etiqueta `cohere_asr_v2` en el Hub) |
| Parametros totales | 442.536.960 (~442,5 M segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona la etiqueta `quantization` y un paquete Core ML de 135 MB, sin detallar esquemas) |
| Idiomas soportados | 12: en, es, fr, de, it, pt, pl, zh, ja, ko, ar, vi (deteccion automatica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP16, 887 MB), Core ML (ZIP de 135 MB), paquete Android/portable (ZIP de 133 MB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: se trata de un ajuste fino (`base_model: CohereLabs/cohere-transcribe-2.0-nano`) etiquetado en el Hub como `cohere_asr_v2`, con 442,5 millones de parametros en formato safetensors FP16. El autor no publica el numero de tokens de audio utilizados ni la composicion exacta del corpus de entrenamiento.

Si se listan los conjuntos de datos de evaluacion y referencia empleados: `google/fleurs` (promedio de 12 idiomas), `hf-audio/open-asr-leaderboard`, `amaai-lab/DisfluencySpeech` (limpieza de disfluencias), `VoiceArena/Dictation_Dataset` y `VoiceArena/Entity_ASR_Dataset` (entidades en dictado). No se indica el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion tecnica destacada es la limpieza de muletillas en una sola pasada (se declara la eliminacion del 93 % de las muletillas sin un editor separado ni un LLM) y la exportacion a Core ML para Apple Neural Engine y a una biblioteca C++20 de 525 KB para Android.

## Capacidades

- Transcripcion de voz a texto en 12 idiomas con deteccion automatica de idioma.
- Eliminacion de muletillas ("um", "uh") y tartamudeos en una sola pasada (modo Clean).
- Formateo de numeros en tareas de dictado (mencionado en el benchmark VoiceArena Dictation con number formatter).
- Reconocimiento de entidades en dictado (evaluado en VoiceArena Entity ASR).
- Ejecucion en dispositivo en iOS, macOS (Apple Neural Engine), Android y Python via `transformers`.
- Integracion como extension de teclado en iOS y como IME en Android.
- SDK nativos: SwiftPM, Android (Kotlin + biblioteca C++20) y Python.
- No se declara soporte de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Dictado por voz en teclados moviles: integrado como extension de teclado en iOS (56 MB pico de RAM) o IME en Android (33 MB de RAM sucia), transcribe en tiempo real en telefonos de 4 GB como el iPhone 11 Pro.
- Aplicaciones de notas multilingues sin conexion: cobertura de 12 idiomas con deteccion automatica de idioma permite dictar en espanol, ingles o japones en la misma sesion sin cambiar de modelo.
- Limpieza de transcripciones de entrevistas y reuniones: el modo Clean elimina el 93 % de muletillas y tartamudeos, reduciendo el postprocesado manual sobre audio de `DisfluencySpeech` (9,10 % WER).
- Subtitulado y transcripcion en dispositivos con recursos limitados: el paquete de 133-135 MB y el rendimiento de 104x-128x tiempo real permiten procesar audio en lote localmente en portatiles Apple Silicon o moviles.
- Formularios y entradas con numeros o entidades: el formateo de numeros y la evaluacion en `VoiceArena Entity ASR` lo orientan a campos de direccion, importes o nombres dictados.
- Pipelines de Python con `transformers`: el checkpoint en safetensors FP16 se carga en servidores para transcripcion por lotes cuando no se requiere ejecucion en dispositivo.
- Accesibilidad: transcripcion en tiempo real para personas con dificultades motoras en iPhone, iPad y Mac gracias al soporte de Neural Engine.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| FLEURS, promedio de 12 idiomas (test) | WER | 5,39 |
| Open ASR English average with LibriSpeech (test) | WER | 4,96 |
| Open ASR Leaderboard v1.18 English average (test) | WER | 6,27 |
| DisfluencySpeech, modo Clean (test) | WER | 9,10 |
| VoiceArena Dictation, con formateador de numeros (test) | WER | 8,50 |
| VoiceArena Entity ASR (test) | WER | 14,56 |

Cifras comparativas que el autor cita en la model card (sin tabla propia): 4,96 % frente a 4,94 % de Parakeet v3 (2,51 GB) y 6,04 % de Whisper large-v3 (3,09 GB) en el promedio ingles con LibriSpeech; 6,27 % frente a 6,38 % de Parakeet v3 y 7,84 % de Whisper large-v3 en Open ASR v1.18. Se informa de 0 transcripciones vacias en 8.897 clips de FLEURS.

Rendimiento declarado en dispositivo: 104x tiempo real en iPhone 15 Pro (aplicacion), 128x en Mac con M3 Pro, 29x en Pixel 11; 17x en iPhone con A13 de 4 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors en FP16 pesa 887 MB; el paquete Core ML ocupa 135 MB y el paquete Android 133 MB.
- Memoria pico declarada: 56 MB en un teclado de iOS, 33 MB de RAM sucia en un teclado Android, 80 MB en la aplicacion Android, 77 MB en iPhone A13 de 4 GB.
- GPU recomendadas: Apple Neural Engine (iPhone 15 Pro, M3 Pro), Android en Pixel 11; para Python no se especifican GPU recomendadas.
- Compatibilidad con GPU de consumo: si, en Apple Silicon y moviles; no se publican requisitos para RTX 4090 ni equivalentes de escritorio.
- Opciones de despliegue: Core ML (iOS/macOS), paquete Android con biblioteca C++20, SDK SwiftPM y Python via `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 104x tiempo real en iPhone 15 Pro, 128x en M3 Pro, 29x en Pixel 11, 17x en iPhone A13 de 4 GB.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Precio/precision declarada | Licencia |
|---|---|---|---|---|
| Kirinki-Global | 135 MB Core ML / 133 MB Android / 887 MB FP16 | 12 | 5,39 % WER FLEURS 12 idiomas; 4,96 % Open ASR EN | Apache-2.0 |
| Whisper large-v3 | 3,09 GB | multilingue | 6,04 % Open ASR EN (con LibriSpeech); 7,84 % Open ASR v1.18 | no disponible en la informacion dada |
| Parakeet v3 | 2,51 GB | no disponible | 4,94 % Open ASR EN; 6,38 % Open ASR v1.18 | no disponible en la informacion dada |
| Qwen3-ASR-0.6B | ~1,9 GB (14x el tamano de Kirinki) | no disponible | no disponible | no disponible en la informacion dada |

La model card afirma que Kirinki-Global es 14x menor que Qwen3-ASR-0.6B, 18x menor que Parakeet v3 y 23x menor que Whisper large-v3.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y aparecen con `verified: false`; no hay verificacion independiente en la informacion disponible.
- El WER en entidades (14,56 % en VoiceArena Entity ASR) es notablemente peor que el promedio multilingue, lo que sugiere riesgo en nombres propios y datos alfanumericos.
- La model card indica "auto-detect" de idioma, pero no se publica la precision de la deteccion ni el comportamiento en cambios de idioma dentro de una misma locucion.
- No se dispone de arquitectura, datos de entrenamiento, longitud de contexto maxima ni esquemas de cuantizacion, lo que dificulta evaluar su comportamiento fuera de los conjuntos citados.
- Los modos de despliegue documentados son Core ML, Android y `transformers`; no hay soporte declarado para servidores de inferencia estandar como vLLM o TGI.
- La licencia Apache-2.0 permite uso comercial; se recomienda revisar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0-nano` antes de redistribuir.
- No se informa de sesgos por acento, dialecto ni calidad de audio (ruido, canales telefonicos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mgrev/Kirinki-Global
- Perfil del autor: https://huggingface.co/FeanorLabs
- Repositorio y SDK: https://github.com/Feanor-Labs/kirinki
- Producto Auri: https://auri.ai
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Open ASR Leaderboard: https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
- Dataset DisfluencySpeech: https://huggingface.co/datasets/amaai-lab/DisfluencySpeech
- Dataset VoiceArena Dictation: https://huggingface.co/datasets/VoiceArena/Dictation_Dataset
- Dataset VoiceArena Entity ASR: https://huggingface.co/datasets/VoiceArena/Entity_ASR_Dataset
