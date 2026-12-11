# laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128-v2

## Resumen

Nemotron-3.5-Transcribe-Expressive-DoRA-128-v2 es un adaptador PEFT de tipo DoRA (Weight-Decomposed Low-Rank Adaptation) de 58 MB publicado por LAION sobre el modelo de audio-LLM de NVIDIA `NVIDIA-Nemotron-3.5-Transcribe-30B-A4B`. Su proposito no es la transcripcion literal de voz, sino el etiquetado expresivo: convierte audio multihablante en un guion con marcas de hablante, timestamps a nivel de palabra, descripciones de estilo vocal y deteccion de sonidos no verbales (suspiros, risas, sollozos, gritos). El adaptador modifica unicamente 24 matrices de proyeccion de atencion, aproximadamente el 0,5% de los parametros del modelo base, lo que lo hace extremadamente ligero y facil de integrar.

El sistema se completa con una segunda pieza, la EARS-Medium Acoustic Burst Gate (`ears_burst_gate.py`, basada en `laion/humaneness-ears-base-medium`), que actua como verificador acustico para filtrar alucinaciones del LLM en la descripcion de vocalizaciones. La combinacion de ambos componentes resuelve un problema practico: los sistemas ASR convencionales descartan la prosodia, la emocion y la identidad del hablante, mientras que este pipeline los preserva y los estructura en un formato reutilizable para subtitulado, doblaje, analisis de llamadas o generacion de datos TTS.

Es relevante ahora porque ataca una tarea emergente, la anotacion expresiva a escala de produccion, con una receta de despliegue concreta: fusion del adaptador en el checkpoint FP8 oficial de NVIDIA y servicio con vLLM 0.33 y MTP2, alcanzando entre 40 y 50 veces tiempo real en una unica H100 de 64 GB. Cubre cinco idiomas (ingles, aleman, frances, espanol y neerlandes) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA (PEFT) sobre audio-LLM transformer con capas Mamba-SSU; el modelo base es un MoE de NVIDIA |
| Parametros totales | Adaptador de 58 MB; modelo base de 30B (A4B indica ~4B activos por token, segun nomenclatura del base) |
| Parametros activos | ~4B en el modelo base (MoE); el adaptador entrena 24 matrices de atencion (~0,5% del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (checkpoint oficial NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-FP8, 32 GiB VRAM); BF16 en el base |
| Idiomas soportados | en, de, fr, es, nl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT); repo de 0,1 GB |
| Libreria | peft |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B |
| Version | DoRA-128 v2, epoch 1 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un audio-LLM de NVIDIA que combina atencion transformer con capas Mamba-SSU (State Space Model), lo que explica las referencias a FlashInfer FP32 Mamba-SSU y ReplaySSM en la guia de despliegue. DoRA descompone los pesos en magnitud y direccion, y en este caso se restringe a 24 matrices de proyeccion de atencion, un 0,5% del total de parametros del modelo base. El entrenamiento se realizo durante una sola epoca (epoch 1) sobre datos expresivos que incluyen habla multihablante con solapamientos, vocalizaciones paralinguisticas y descripciones de estilo vocal.

La innovacion principal no esta en el entrenamiento del adaptador sino en el pipeline de dos etapas: el LLM autoregresivo genera descripciones ricas de vocal burst pero puede entrar en bucles de repeticion (el autor menciona hasta 15-20 repeticiones de una misma descripcion durante pausas), y la EARS-Medium Acoustic Burst Gate verifica acusticamente cada burst para eliminarlas. El formato de salida incluye cinco elementos estructurados: identificador de hablante con rango temporal, caption completo de perfil vocal (~31 palabras), caption por segmento con direccion de actuacion, timestamps a nivel de palabra y vocal bursts con descripcion. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico de habla (ASR) multihablante con diarizacion y manejo de solapamientos.
- Timestamps a nivel de palabra en segundos, utiles para karaoke, subtitulos y alineacion TTS.
- Descripcion de estilo vocal: tono, ritmo, volumen, timbre y estado emocional del hablante.
- Deteccion y descripcion de vocal bursts no verbales: suspiros, risas, sollozos, gritos, gemidos, jadeos, carraspeos.
- Verificacion acustica de bursts mediante EARS-Medium para reducir alucinaciones.
- Capacidades multilingues en ingles, aleman, frances, espanol y neerlandes.
- Generacion de captions por segmento con direccion de actuacion para doblaje o TTS expresivo.
- Integracion en pipelines de anotacion a gran escala mediante la guia de vLLM con FP8, MTP2 y continuous batching (concurrencia 64).

## Casos de uso

- Subtitulado expresivo para cine y series: el modelo genera subtitulos con timestamps por palabra y marcas de emocion, lo que permite subtitulos enriquecidos o pistas de accesibilidad que indiquen tono y sonidos no verbales.
- Doblaje y localizacion: las captions por segmento actuan como direccion de actuacion para actores de doblaje o para TTS expresivo, indicando si una frase se susurra, se grita o se dice con temblor.
- Generacion de datos de entrenamiento para TTS y modelos de voz: el pipeline produce pares audio-texto con marcas de estilo y bursts verificados, utiles para entrenar sintetizadores mas expresivos.
- Analisis de llamadas de atencion al cliente: la diarizacion y la deteccion de emociones permiten auditar llamadas y detectar frustracion, confusion o satisfaccion a partir de la prosodia y las vocalizaciones.
- Investigacion en paralinguistica: el etiquetado estructurado de bursts facilita estudios sobre emocion y habla no verbal a escala, con la ventaja de la verificacion acustica de EARS-Medium.
- Anotacion masiva de corpus de audio: gracias al despliegue FP8 en una H100 a 40-50x tiempo real, se pueden procesar miles de horas de audio en lotes con concurrencia 64.
- Accesibilidad y transcripcion enriquecida: transcripciones que incluyen risas, suspiros y estado emocional mejoran la comprension para personas con discapacidad auditiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, dado que la tarea es ASR expresivo. Los datos de rendimiento reportados son de throughput y paridad:

| Metrica | Valor |
|---|---|
| Throughput HF BF16 (referencia) | 1,35x tiempo real por H100 |
| Throughput vLLM FP8 sin MTP | 34,4x tiempo real por H100 |
| Throughput vLLM FP8 con MTP2 (burst) | 40,1x tiempo real por H100 |
| Throughput vLLM FP8 con MTP2 (steady-state) | ~45-50x tiempo real por H100 |
| Paridad ASR (word-Jaccard) vs BF16 | 0,9888 |
| Salidas validas/monotonicas | 100,0% |
| SNR de fusion FP8 | 31,54 dB |
| VRAM del checkpoint FP8 | 32 GiB |
| Hardware de referencia | 1x H100 64 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: 32 GiB con el checkpoint FP8 oficial de NVIDIA; el adaptador anade solo 58 MB.
- GPU recomendadas: H100 de 64 GB para el rendimiento reportado (40-50x tiempo real); el autor menciona que sin fusion FP8 se necesitan 2x H100 para el pipeline completo.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; con 32 GiB de VRAM en FP8, una RTX 4090 de 24 GB no seria suficiente para el base completo, aunque no se confirma.
- Opciones de despliegue: vLLM 0.33.0 con `VLLM_PLUGINS=nemo_speechlm`, FlashInfer FP32 Mamba-SSU, ReplaySSM, continuous batching (concurrencia 64) y MTP2; tambien Hugging Face con BF16 (referencia de 1,35x tiempo real).
- Fusion del adaptador: `merge_dora_into_fp8.py` fusiona las 24 matrices en el checkpoint FP8 oficial, evitando cargar el adaptador por separado.
- Latencia y throughput: 40,1x tiempo real en burst y ~45-50x en steady-state por H100; 34,4x sin MTP2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Expresividad | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nemotron-3.5-Transcribe-Expressive-DoRA-128-v2 | Adaptador 58 MB sobre base 30B | no disponible | Si (bursts, estilo, diarizacion) | en, de, fr, es, nl | Apache 2.0 | Hugging Face, vLLM |
| Whisper large-v3 | ~1,55B | ~30 s por ventana | No (solo texto) | Multilingue | MIT | Amplia, llama.cpp, faster-whisper |
| NVIDIA-Nemotron-3.5-Transcribe-30B-A4B (base) | 30B MoE (~4B activos) | no disponible | Parcial, sin adaptador expresivo | no disponible | Apache 2.0 | Hugging Face, vLLM |
| Parakeet / Canary (NVIDIA) | 0,6B-1B | variable | No | Multilingue | CC-BY-4.0 | Hugging Face, NeMo |

La comparativa con alternativas de ASR convencional muestra que este adaptador no compite en WER puro sino en riqueza de anotacion: Whisper y Parakeet transcriben palabras, mientras que este sistema anade diarizacion, timestamps por palabra, estilo vocal y bursts verificados acusticamente. Frente al base de NVIDIA, la diferencia es el adaptador expresivo y el gate EARS-Medium.

## Limitaciones y advertencias

- El adaptador es de una sola epoca y puede entrar en bucles de repeticion en las descripciones de bursts; el gate EARS-Medium mitiga el problema pero no lo elimina por completo.
- La calidad de la diarizacion y de los timestamps depende del modelo base; no se reportan metricas de DER (diarization error rate) en la informacion disponible.
- Solo cinco idiomas: fuera de en, de, fr, es y nl el comportamiento no esta garantizado.
- Riesgo de alucinacion en las descripciones de estilo vocal y de escena; el autor advierte que el modelo no debe inventar microfonos ni salas de estudio, pero puede hacerlo.
- El rendimiento reportado (40-50x tiempo real) exige una H100 de 64 GB, vLLM 0.33.0 y configuracion especifica (FlashInfer, ReplaySSM, MTP2); en otros entornos el throughput cae drasticamente (1,35x en BF16 con HF).
- La licencia Apache 2.0 cubre el adaptador, pero conviene verificar la licencia del modelo base de NVIDIA antes de uso comercial.
- El pipeline completo de 60 minutos depende de componentes externos (PyAnnote para fronteras, ensemble global de hablantes C4) que no forman parte del repo del adaptador.
- No se han publicado evaluaciones independientes de sesgo por idioma, acento o genero.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128-v2
- Demo interactiva: https://huggingface.co/spaces/laion/Nemotron-3.5-Transcribe-Expressive-Explorer
- App directa: https://laion-nemotron-3-5-transcribe-expressive-explorer.static.hf.space/
- Repositorio del pipeline: https://github.com/LAION-AI/universal-voice-annotation-pipeline
- Guia de throughput vLLM FP8: https://github.com/LAION-AI/universal-voice-annotation-pipeline/blob/main/docs/vllm-fp8-throughput-guide.md
- Script de fusion DoRA a FP8: https://github.com/LAION-AI/universal-voice-annotation-pipeline/blob/main/scripts/merge_dora_into_fp8.py
- Script de inferencia por lotes vLLM: https://github.com/LAION-AI/universal-voice-annotation-pipeline/blob/main/scripts/nemotron_vllm_fp8_batch.py
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Checkpoint FP8 oficial: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-FP8
- Gate acustico EARS-Medium: https://huggingface.co/laion/humaneness-ears-base-medium
