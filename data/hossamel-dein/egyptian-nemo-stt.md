# HossamEL-Dein/Egyptian-NeMo-STT

## Resumen

Egyptian-NeMo-STT es un modelo de reconocimiento automatico del habla (ASR) especializado en arabe egipcio, incluyendo habla que mezcla arabe e ingles (code-switching). Lo desarrolla HossamEL-Dein como un fine-tune de nvidia/nemotron-3.5-asr-streaming-0.6b, un modelo de 0,6 mil millones de parametros de NVIDIA disenado para transcripcion en streaming. El ajuste se realizo sobre aproximadamente 108 horas de audio egipcio, code-switched e ingles, y el resultado es una mejora sustancial en un dominio que los modelos generalistas cubren mal: el arabe dialectal egipcio conversacional.

El problema que resuelve es concreto. Los modelos ASR multilingues de proposito general (Whisper, Qwen3-ASR) rinden de forma pobre sobre arabe egipcio coloquial, con tasas de error por palabra (WER) que superan el 55-60 % en corpus egipcios. Este modelo reduce el WER al 32,5 % en el mismo conjunto de prueba, y baja al 27,2 % en clases universitarias bilingues arabe-ingles. La relevancia actual esta en que el arabe egipcio es una de las variedades con menos recursos y mayor uso real en medios, redes sociales y atencion al cliente.

Arquitectura y tamano: se hereda del modelo base de NVIDIA (family Nemotron 3.5 ASR streaming, 0,6B), con capacidad de streaming mediante cache-aware attention. La longitud de contexto de audio no se documenta en tokens; el autor indica que audio de hasta 5 minutos cabe en una pasada en una GPU de 16 GB. Licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo ASR streaming (cache-aware), fine-tune de nvidia/nemotron-3.5-asr-streaming-0.6b |
| Parametros totales | 0,6 mil millones (heredados del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en tokens; audio de hasta 5 min por pasada en GPU de 16 GB |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (egipcio) e ingles; formal Arabic y arabe estandar heredados del base |
| Licencia | OpenMDW 1.1 (openmdw-1.1) |
| Formato de pesos | NeMo (.nemo); no se documentan safetensors ni GGUF |
| Tamano del repo | 7,7 GB |
| Libreria | nemo (NVIDIA NeMo) |
| Version de NeMo recomendada | 3.1.0, commit a039a6cfce (compilada desde fuente) |
| Entrada de audio | WAV mono 16 kHz |
| Parametro target_lang | auto, ar-AR, en-US |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo del ASR streaming de NVIDIA Nemotron 3.5 (0,6B), que emplea atencion cache-aware para procesar audio de forma incremental sin necesidad de buffering completo. El ajuste se realizo durante 21.000 actualizaciones con un schedule de learning rate coseno, sobre una unica GPU RTX 5060 Ti de 16 GB. No se documenta en la informacion disponible si hubo RLHF, DPO ni tecnicas de decodificacion especulativa.

Los datos de entrenamiento suman aproximadamente 108 horas y estan compuestos por: MAdel121/arabic-egy-cleaned (~64 h de habla egipcia), MINERVA-TEAM/minerva-ar-en-edu-codeswitch-dataset (~20 h de clases universitarias arabe-ingles), LibriSpeech ASR (10 h de ingles), MohamedRashad/arabic-english-code-switching (~8 h, parte ArzEn, entrevistas egipcio-ingles), google/fleurs ar_eg (~3 h de arabe formal leido por egipcios) y MightyStudent/Egyptian-ASR-MGB-3 (~2 h de television egipcia). La innovacion principal es el tratamiento del code-switching: el modelo aprende a escribir palabras inglesas dentro de habla arabe en caracteres latinos, algo que el modelo base hacia solo en el 2 % de los casos y que este modelo eleva al 70 % en clases universitarias.

## Capacidades

- Reconocimiento automatico del habla en arabe egipcio coloquial, con WER del 32,5 % en el corpus de prueba egipcio.
- Transcripcion de habla code-switched arabe-ingles, con salida de palabras inglesas en caracteres latinos (70 % en clases, 85 % en entrevistas).
- Modo streaming mediante atencion cache-aware, con `att_context_size=[56,3]`, la configuracion con la que se midieron todos los resultados.
- Seleccion de idioma mediante `target_lang`: `auto` (recomendado para habla mixta), `ar-AR` o `en-US`.
- Transcripcion de audio de hasta 5 minutos en una sola pasada en GPU de 16 GB.
- Rendimiento en CPU de escritorio (8 hilos) de aproximadamente 13 veces mas rapido que tiempo real.
- Ingles y arabe formal funcionales, aunque ligeramente por debajo del modelo base.
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes (es un modelo puramente ASR).

## Casos de uso

- Subtitulado de contenido egipcio en redes sociales y plataformas de video: el modelo transcribe habla coloquial egipcia con un WER del 32,5 %, muy por debajo de Whisper large-v3-turbo (59,7 %) y Qwen3-ASR-0,6B (63,8 %) en el mismo corpus, lo que lo hace viable para subtitulos automaticos de calidad aceptable.
- Transcripcion de clases y seminarios universitarios bilingues: con un WER del 27,2 % en el conjunto MINERVA y la capacidad de escribir terminos tecnicos ingleses en caracteres latinos (70 %), es adecuado para generar apuntes y actas de docencia en arabe-ingles.
- Atencion al cliente por voz en centros de contacto de Egipto: el modo streaming y la atencion cache-aware permiten transcripcion en tiempo real de conversaciones telefonicas coloquiales, donde los modelos generalistas fallan por el dialecto.
- Analisis de medios y television egipcia: con un WER del 38,9 % en MGB-3 held-out (frente a 42,5 % del base y 45,1 % de Whisper), sirve para indexar y buscar contenido audiovisual de television.
- Generacion de actas y resumenes de entrevistas egipcio-ingles: el 85 % de palabras inglesas en caracteres latinos en entrevistas facilita el post-procesado y la busqueda de texto sobre transcripciones mixtas.
- Procesamiento por lotes en CPU para archivado de audio: con 13 veces tiempo real en CPU de 8 hilos, permite transcribir grandes volumenes de audio egipcio sin GPU dedicada.
- Investigacion linguistica sobre arabe dialectal: el modelo puede usarse como herramienta de anotacion automatica de corpus egipcios, aunque con la advertencia de que la salida carece de puntuacion y usa un alfabeto arabe simplificado.

## Benchmarks y rendimiento

Datos declarados por el autor (WER %, menor es mejor; no verificados por terceros). Todos los modelos evaluados sobre los mismos clips y las mismas reglas.

| Conjunto de prueba | Base model | Whisper large-v3-turbo | Qwen3-ASR-0,6B | Egyptian-NeMo-STT |
|---|---|---|---|---|
| Habla egipcia (egy-cleaned test) | 55,1 | 59,7 | 63,8 | 32,5 |
| Clases arabe-ingles (MINERVA test) | 54,1 | 61,2 | 58,3 | 27,2 |
| Video de YouTube no visto, transcrito a mano | 29,8 | 32,2 | 39,2 | 25,5 |
| Television egipcia (MGB-3 held-out) | 42,5 | 45,1 | 56,5 | 38,9 |
| Arabe formal (FLEURS ar_eg) | 11,3 | 9,7 | 18,0 | 12,2 |
| Ingles (LibriSpeech test-clean) | 3,4 | 2,6 | 2,3 | 3,9 |

Mejoras relativas declaradas por el autor: 41 % menos errores que el modelo base en habla egipcia, 50 % menos en clases arabe-ingles, y 14 % menos en un video de YouTube no presente en ningun dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra exacta; el autor indica que audio de hasta 5 minutos cabe en una GPU de 16 GB en una sola pasada.
- GPU recomendadas: RTX 5060 Ti (16 GB) es la usada para el fine-tune; cualquier GPU con al menos 16 GB (RTX 4080/4090, A100, H100) es adecuada para inferencia.
- Cabe en GPU de consumo: si, en modelos con 16 GB o mas (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090, RTX 5060 Ti).
- Opciones de despliegue: NVIDIA NeMo (libreria nativa, version 3.1.0 compilada desde fuente en el commit a039a6cfce); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU de escritorio de 8 hilos, aproximadamente 13 veces mas rapido que tiempo real; el modo streaming usa `att_context_size=[56,3]`. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | WER egipcio (egy-cleaned) | WER clases (MINERVA) | WER ingles (LibriSpeech clean) | Licencia |
|---|---|---|---|---|---|---|
| Egyptian-NeMo-STT | 0,6B | ASR streaming, egipcio + code-switching | 32,5 | 27,2 | 3,9 | OpenMDW 1.1 |
| nvidia/nemotron-3.5-asr-streaming-0.6b (base) | 0,6B | ASR streaming multilingue | 55,1 | 54,1 | 3,4 | no disponible en la informacion |
| Whisper large-v3-turbo | no disponible en la informacion | ASR multilingue generalista | 59,7 | 61,2 | 2,6 | no disponible en la informacion |
| Qwen3-ASR-0,6B | 0,6B | ASR multilingue | 63,8 | 58,3 | 2,3 | no disponible en la informacion |

La comparativa muestra que el modelo sacrifica ligeramente rendimiento en ingles y arabe formal (LibriSpeech 3,4 → 3,9; FLEURS 11,3 → 12,2) a cambio de una mejora muy grande en arabe egipcio coloquial y code-switching. Para uso exclusivamente en ingles o arabe formal, el modelo base o Whisper large-v3-turbo son mejores opciones.

## Limitaciones y advertencias

- El arabe formal y el ingles empeoran ligeramente respecto al modelo base: FLEURS ar_eg pasa de 11,3 a 12,2 y LibriSpeech test-clean de 3,4 a 3,9 (test-other de 7,7 a 9,4). No usar este modelo si solo se necesita ingles o arabe formal.
- Las palabras inglesas dentro de habla egipcia cotidiana siguen apareciendo a menudo en caracteres arabes o se pierden: en el video de YouTube transcrito a mano solo 9 de 28 salieron en latin (70 % en clases, 85 % en entrevistas). En clases se pierde aproximadamente el 7 % de las palabras inglesas habladas.
- La salida carece de puntuacion, el ingles se escribe en minusculas y el arabe usa un alfabeto simplificado (ه por ي, ة por ا, ى para todas las formas de alef), lo que puede requerir normalizacion posterior.
- Entrenado y evaluado solo con arabe egipcio; otros dialectos arabes y los demas idiomas del modelo base no se probaron tras el fine-tune.
- Los benchmarks son declarados por el autor con `verified: false`; no hay verificacion independiente.
- Licencia OpenMDW 1.1: revisar sus terminos antes de uso comercial, ya que no es una licencia permisiva clasica tipo Apache 2.0.
- Requiere NeMo 3.1.0 compilado desde fuente (commit a039a6cfce); la version 3.0.0 de PyPI es mas antigua y puede no ser compatible.
- Riesgo de alucinacion y errores en audio con ruido, solapamiento de hablantes o acentos no egipcios no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HossamEL-Dein/Egyptian-NeMo-STT
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Blog de entrenamiento: https://hossamrizk.pages.dev/en/posts/egyptian-stt.html
- Repositorio NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset MAdel121/arabic-egy-cleaned: https://huggingface.co/datasets/MAdel121/arabic-egy-cleaned
- Dataset MINERVA-TEAM/minerva-ar-en-edu-codeswitch-dataset: https://huggingface.co/datasets/MINERVA-TEAM/minerva-ar-en-edu-codeswitch-dataset
- Dataset openslr/librispeech_asr: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset MohamedRashad/arabic-english-code-switching: https://huggingface.co/datasets/MohamedRashad/arabic-english-code-switching
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset MightyStudent/Egyptian-ASR-MGB-3: https://huggingface.co/datasets/MightyStudent/Egyptian-ASR-MGB-3
