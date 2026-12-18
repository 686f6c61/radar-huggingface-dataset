# Celmar97/auralis-asr-v1

## Resumen

Auralis ASR v1 es un ajuste fino (fine-tuning) del modelo Cohere Transcribe 2.0 de CohereLabs, especializado en reconocimiento automático de voz (ASR) en inglés para grabaciones de habla leída a distancia en entornos reverberantes. Lo desarrolla el usuario Celmar97 y se publica como checkpoint de investigación privado en Hugging Face, sin resultados oficiales en el benchmark FFASR.

El modelo parte de los pesos de Cohere Transcribe 2.0 (licencia Apache 2.0) y aplica LoRA con rango 8 y alpha 16 sobre las proyecciones query y value, con los pesos fusionados para inferencia. El entrenamiento combina datos de L2-ARCTIC, LibriSpeech, ruido de AID y escenas sintéticas generadas con Auralis, con una mezcla de 37 % habla seca, 55 % habla reverberante y 8 % escenas solo de ruido.

Con 2.147 millones de parámetros, el modelo es relevante para quienes necesitan ASR robusto en condiciones acústicas adversas, aunque su licencia "other" y las advertencias del autor sobre redistribución y uso no comercial limitan su aplicación en producción sin revisión legal previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Cohere Transcribe 2.0, tipo cohere_asr_v2) |
| Parametros totales | 2.147.268.983 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | other (requiere revision de licencia para redistribucion) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Cohere Transcribe 2.0 (cohere_asr_v2 en Transformers) y se ajusta mediante LoRA de rango 8 y alpha 16 sobre las proyecciones query y value, con los pesos LoRA fusionados en el checkpoint final. El entrenamiento usa teacher forcing, optimizador AdamW, clipping en 1 y un warm-up de cinco pasos, con 400 actualizaciones de 8 ejemplos y 500 salas de entrenamiento.

Los datos de entrenamiento incluyen L2-ARCTIC v5.0 (24 hablantes), un 20 % de LibriSpeech train-clean-100 (shard 0000), ruido de AID y escenas sintéticas de Auralis (16 kHz, salas amuebladas, un receptor y un hablante direccional). La mezcla es 37 % habla seca, 55 % habla reverberante y 8 % escenas solo de ruido con objetivos vacíos. El renderer aplica 60 dB SPL de nivel activo, suelo de ruido rosa de 35–40 dB SPL, filtro paso alto de cuarto orden a 70 Hz y SNR objetivo muestreado entre −5 y 30 dB con peso extra en SNR bajo. La campaña principal añade una penalización KL del modelo Cohere original sobre habla seca para reducir el drift.

## Capacidades

- Reconocimiento automático de voz en inglés con transcripción literal (verbatim prompt).
- Robusto ante reverberación, ruido de fondo y grabaciones a distancia.
- Detección de actividad de voz (P.56) y selección de ruido en CPU durante el renderizado.
- Inferencia con Transformers 5.27.0 y audio mono a 16 kHz.
- Compatible con endpoints (tag endpoints_compatible).
- No se documentan capacidades de traducción, diarización, timestamps ni tool calling.

## Casos de uso

- Transcripción de reuniones en salas reverberantes: el modelo está entrenado específicamente con habla reverberante (55 % de la mezcla), por lo que es adecuado para capturar audio de micrófonos lejanos en oficinas o aulas.
- Subtitulado de grabaciones de campo con ruido: la inclusión de ruido AID y SNR bajo (−5 a 30 dB) permite transcribir audio capturado con micrófonos de calidad variable.
- Investigación en ASR robusto: sirve como punto de partida para experimentos de fine-tuning con LoRA en condiciones acústicas controladas, dado que el autor documenta el método y los datos.
- Evaluación comparativa frente a Cohere Transcribe 2.0: permite medir la ganancia en WER en condiciones de ruido (23,8 % frente a 30,16 % en condición low) y las regresiones en habla limpia.
- Procesamiento de corpus de habla leída con acentos variados: L2-ARCTIC aporta 24 hablantes no nativos, útil para transcripción de material académico o lingüístico.
- Filtrado de audio no verbal: aunque con caveats, el modelo puede usarse para detectar segmentos sin habla, si bien el autor advierte de 7 salidas no vacías en 287 controles sin voz.

## Benchmarks y rendimiento

Resultados del conjunto de desarrollo sintético de Auralis (WER en %, con sustituciones, deleciones e inserciones):

| Modelo | Condicion | Clips | WER (%) | Sub | Del | Ins | Empty tras normalizacion | Raw nonempty |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| CohereLabs/cohere-transcribe-2.0 | low | 690 | 30,16 | 1733 | 1860 | 330 | 95 | 595 |
| CohereLabs/cohere-transcribe-2.0 | clean | 690 | 0,95 | 103 | 8 | 13 | 0 | 690 |
| CohereLabs/cohere-transcribe-2.0 | high | 592 | 3,66 | 238 | 146 | 23 | 9 | 583 |
| CohereLabs/cohere-transcribe-2.0 | mid | 682 | 10,09 | 709 | 524 | 64 | 28 | 654 |
| CohereLabs/cohere-transcribe-2.0 | noise | 256 | n/a | 0 | 0 | 0 | 256 | 0 |
| CohereLabs/cohere-transcribe-2.0 | libri | 256 | 1,52 | 59 | 12 | 6 | 0 | 256 |
| CohereLabs/cohere-transcribe-2.0 | hush | 31 | n/a | 0 | 0 | 0 | 31 | 0 |
| campaign/models/lora | low | 690 | 23,80 | 2484 | 287 | 325 | 0 | 690 |
| campaign/models/lora | clean | 690 | 1,06 | 117 | 7 | 14 | 0 | 690 |
| campaign/models/lora | high | 592 | 2,78 | 260 | 19 | 30 | 0 | 592 |
| campaign/models/lora | mid | 682 | 7,99 | 840 | 106 | 81 | 0 | 682 |
| campaign/models/lora | noise | 256 | n/a | 0 | 0 | 54 | 252 | 4 |
| campaign/models/lora | libri | 256 | 1,90 | 60 | 31 | 5 | 0 | 256 |
| campaign/models/lora | hush | 31 | n/a | 0 | 0 | 1012 | 28 | 3 |

No hay resultados publicados en FFASR ni en leaderboards oficiales. La evaluacion se realizo con VCTK, AID retenido, salas Auralis, un subconjunto de LibriSpeech test-clean y Hush-Bench, con batch size 1.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 2.147 millones de parametros en safetensors y repo de 4,3 GB, la inferencia en fp16 requeriria aproximadamente 4,3 GB de VRAM, aunque el dato no esta confirmado por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no confirmado, pero el tamano del repo (4,3 GB) sugiere que podria caber en GPUs con 8 GB o mas en fp16.
- Opciones de despliegue: Transformers 5.27.0 (requerido explicitamente), con audio mono a 16 kHz. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Celmar97/auralis-asr-v1 | 2.147 M | no disponible | other | Hugging Face (checkpoint privado de investigacion) |
| CohereLabs/cohere-transcribe-2.0 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper (OpenAI) | no disponible | no disponible | MIT | Hugging Face / OpenAI |

No se dispone de datos de benchmarks comparativos con Whisper u otros modelos ASR en la informacion proporcionada. La unica comparativa directa disponible es frente a Cohere Transcribe 2.0, con mejoras en condiciones low (23,8 % frente a 30,16 %), high (2,78 % frente a 3,66 %) y mid (7,99 % frente a 10,09 %), y ligeras regresiones en clean (1,06 % frente a 0,95 %) y libri (1,9 % frente a 1,52 %).

## Limitaciones y advertencias

- Licencia "other": cualquier redistribucion requiere revision legal separada; el autor indica que el uso debe tratarse como no comercial hasta aclarar la licencia de AID (Zenodo lista CC BY 4.0 pero el archivo LICENSE dice CC BY-NC-SA 4.0).
- Regresiones en habla limpia: el WER empeora en clean (1,06 % frente a 0,95 %) y libri (1,9 % frente a 1,52 %) respecto al modelo base.
- Falsos positivos en silencio: 7 salidas no vacias en 287 controles sin voz; el autor recomienda no confiar en deteccion de silencio sin probar el entorno objetivo.
- Evaluacion limitada: los resultados proceden de un conjunto de desarrollo sintetico, sin audio privado de FFASR ni envio a leaderboard; la distribucion de acentos de VCTK y la acustica sintetica limitan la generalizacion.
- Solo ingles: el modelo no soporta otros idiomas.
- Riesgo de alucinacion en ruido: en condicion hush se registran 1012 inserciones en 31 clips, lo que indica generacion de texto espurio en audio no verbal.
- Contexto y cuantizacion no documentados: no hay informacion sobre longitud de contexto ni formatos de cuantizacion disponibles.
- Checkpoint experimental: el autor lo describe como "experimental merged LoRA checkpoint" con 400 actualizaciones, lo que sugiere un entrenamiento corto y posible inestabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Celmar97/auralis-asr-v1
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- L2-ARCTIC v5.0: https://psi.engr.tamu.edu/l2-arctic-corpus/
- Mirror L2-ARCTIC: https://huggingface.co/datasets/chikingsley/l2-arctic-release-v5.0
- LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- AID: https://zenodo.org/records/6974033
- Auralis: https://github.com/frenchmarcel/auralis
