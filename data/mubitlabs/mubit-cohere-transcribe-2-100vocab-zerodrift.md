# MubitLabs/Mubit-Cohere-Transcribe-2-100Vocab-ZeroDrift

## Resumen

Mubit-Cohere-Transcribe-2-100Vocab-ZeroDrift es un checkpoint de reconocimiento automatico del habla (ASR) de 2.147 millones de parametros publicado por MubitLabs, construido como ajuste fino de CohereLabs/cohere-transcribe-2.0. Su objetivo es resolver un problema muy concreto: la transcripcion fiable de vocabulario de dominio fuera del vocabulario habitual (terminos clinicos, herramientas de infraestructura y SKUs de hardware) por parte de hablantes no vistos durante el entrenamiento, sin degradar el rendimiento general del modelo base.

La propuesta tecnica central es el llamado "zero drift": el ajuste eleva el recall exacto de 100 terminos en voces no vistas del 14,0% al 83,5% (+69,5 puntos porcentuales) y reduce el WER de dominio del 19,46% al 3,23%, manteniendo el WER en LibriSpeech test.clean casi intacto (de 1,88% a 2,02%, +0,135 pp). Ademas, preserva la alineacion forzada de marcas de tiempo por palabra a resolucion de 10 ms con paridad exacta respecto al modelo base.

El modelo se distribuye como checkpoint autonomo en BF16, sin adaptadores ni hooks en tiempo de ejecucion, con licencia Apache 2.0, soporte nativo en transformers (trust_remote_code=False) y arquitectura encoder-decoder para secuencia a secuencia de audio. Es relevante para equipos que necesitan transcripcion precisa de jerga especializada en produccion sin reentrenar ni degradar el ASR generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para speech-to-text (familia cohere_asr_v2, AutoModelForSpeechSeq2Seq) |
| Parametros totales | 2.147.268.983 (2,15B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, model.safetensors, 4,14 GB) |

## Arquitectura y entrenamiento

El modelo parte de CohereLabs/cohere-transcribe-2.0, un ASR de tipo encoder-decoder para secuencias audio-texto con 2,15B parametros. El ajuste fino de Mubit se ha disenado especificamente para incorporar 100 terminos de dominio (54 farmacos clinicos, 26 sistemas de infraestructura y bases de datos, 20 SKUs de semiconductores y redes) manteniendo el comportamiento del modelo base en dominios generales. La evaluacion se realizo con decodificacion greedy en una NVIDIA H100 80GB HBM3, recargando el checkpoint guardado desde disco y con trust_remote_code=False.

El aspecto mas destacable del entrenamiento es la estrategia "zero drift": frente a un ajuste fino ingenuo que dispara el WER de dominio al 114,54% y degrada LibriSpeech hasta el 101,75%, este checkpoint limita la deriva a +0,135 pp en LibriSpeech test.clean. El conjunto de evaluacion cubre 200 enunciados con 100 terminos reales pronunciados por dos voces no vistas (en-US-EmmaNeural y en-GB-RyanNeural) en plantillas de frase tambien no vistas, 100 clips reales de LibriSpeech test.clean de 20 hablantes no vistos, y verificacion de alineacion forzada a 10 ms sobre 50 clips de LibriSpeech mas 30 clips de vocabulario personalizado. No se detalla en la informacion disponible el volumen de datos de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Transcripcion automatica del habla en ingles con salida de texto.
- Reconocimiento exacto de vocabulario de dominio fuera del vocabulario general: farmacos, herramientas de infraestructura y SKUs de hardware.
- Generacion de marcas de tiempo a nivel de palabra con resolucion de 10 ms (word-timestamps).
- Alineacion forzada (forced alignment) con paridad exacta respecto al modelo base (0,000 ms de diferencia maxima).
- Generalizacion a hablantes no vistos y a plantillas de frase no vistas.
- Preservacion del rendimiento generalista en habla estandar (LibriSpeech test.clean).
- Checkpoint autonomo sin adaptadores ni hooks en tiempo de ejecucion.
- Integracion nativa con transformers mediante AutoModelForSpeechSeq2Seq y AutoProcessor, con trust_remote_code=False.
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Documentacion clinica dictada: transcripcion de notas de voz con nombres de farmacos como ustekinumab, secukinumab o teclistamab, donde el modelo base producia errores del tipo "us to KinuMap"; el ajuste recupera el termino exacto con marcas de tiempo para su verificacion.
- Soporte tecnico de infraestructura: conversion a texto de llamadas o tickets de voz que mencionan KubeVirt, Cilium, Qdrant o Milvus, con recall del 92,3% en la categoria de sistemas de infraestructura y desarrollador.
- Inventario y operaciones de hardware: transcripcion de referencias de semiconductores y redes (SKUs) en entornos de logistica o soporte, con un 90,0% de recall exacto en esa categoria.
- Subtitulado y busqueda con timestamps: generacion de subtitulos por palabra con resolucion de 10 ms, util para indexacion y busqueda precisa dentro de audio.
- Auditoria y verificacion de transcripciones: la paridad exacta de alineacion forzada permite sustituir el modelo base sin recalibrar pipelines de timestamps existentes.
- Pipelines de ASR en produccion con jerga propia: sustituto directo del modelo base en un servicio transformers ya existente, sin adaptadores ni cambios de infraestructura, para dominios con vocabulario especializado.
- Evaluacion de calidad de ASR: referencia para comparar estrategias de ajuste fino con control de deriva sobre benchmarks generalistas.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy en 1x NVIDIA H100 80GB HBM3, checkpoint recargado desde disco, trust_remote_code=False.

| Modelo | 100-Term Exact (voces no vistas) | Case-Exact (voces no vistas) | WER de dominio (200 clips) | LibriSpeech test.clean WER (100 clips) | Deriva de WER vs. base | Paridad de alineacion 10 ms |
|---|---:|---:|---:|---:|---:|---:|
| CohereLabs/cohere-transcribe-2.0 (base) | 14,0% (28/200) | 7,5% (15/200) | 19,46% | 1,88% | +0,000 pp | 100,0% (0,000 ms) |
| Baseline de ajuste fino ingenuo | 82,0% (164/200) | n/a | 114,54% | 101,75% | +99,865 pp | n/a |
| Mubit-Cohere-Transcribe-2-100Vocab-ZeroDrift | 83,5% (167/200) | 82,0% (164/200) | 3,23% | 2,02% | +0,135 pp | 100,0% (0,000 ms) |

Desglose de recall en voces no vistas:

| Categoria | Recall base | Recall Mubit |
|---|---:|---:|
| Voz no vista U1 (en-US-EmmaNeural, 100 clips) | 7,0% | 76,0% |
| Voz no vista U2 (en-GB-RyanNeural, 100 clips) | 21,0% | 91,0% |
| Terminos clinicos y farmaceuticos (108 clips) | 9,3% | 76,9% |
| Sistemas de infraestructura y desarrollador (52 clips) | 15,4% | 92,3% |
| SKUs de hardware y semiconductores (40 clips) | 25,0% | 90,0% |

Verificacion de alineacion de marcas de tiempo (align_word_timestamps, resolucion de 10 ms):

| Comprobacion | Base | Mubit |
|---|---:|---:|
| Clips LibriSpeech autoalineados no vacios (50 clips) | 100,0% | 100,0% |
| Clips LibriSpeech autoalineados con cero errores (50 clips) | 100,0% (1.029/1.029 palabras) | 100,0% (1.028/1.028 palabras) |
| Paridad exacta de alineacion forzada vs. base | 100,0% | 100,0% (0,000 ms de diferencia maxima) |
| Terminos de vocabulario personalizado con tiempos limpios (30 clips) | 6,7% (2/30) | 83,3% (25/30) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,3-5 GB solo para pesos; con activaciones y buffers de audio, un margen de 6-8 GB es prudente.
- GPU recomendadas: NVIDIA H100 80GB HBM3 (entorno de evaluacion oficial), A100 40/80 GB, L40S, A10G.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 8GB, RTX 4060 Ti 16GB, RTX 4070, RTX 4080, RTX 4090) en BF16 o FP16; la cuantizacion a 8 bits o 4 bits reduciria aun mas el requisito, aunque no se documentan tipos de cuantizacion para este checkpoint.
- Opciones de despliegue: transformers (AutoModelForSpeechSeq2Seq + AutoProcessor), con compatibilidad declarada con endpoints; no se documenta soporte especifico de vLLM, llama.cpp, Ollama o TGI para este checkpoint ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall de terminos de dominio | WER LibriSpeech test.clean | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Mubit-Cohere-Transcribe-2-100Vocab-ZeroDrift | 2,15B | No disponible | 83,5% (voces no vistas) | 2,02% | Apache 2.0 | Hugging Face |
| CohereLabs/cohere-transcribe-2.0 (base) | 2,15B | No disponible | 14,0% (voces no vistas) | 1,88% | No disponible en la informacion | Hugging Face |
| Baseline de ajuste fino ingenuo | 2,15B | No disponible | 82,0% | 101,75% | No disponible | No distribuido como checkpoint |

No se dispone de datos de otros modelos ASR comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- El ajuste esta orientado a 100 terminos concretos (54 farmacos, 26 sistemas de infraestructura, 20 SKUs); el recall fuera de ese conjunto no esta caracterizado.
- El recall exacto en voces no vistas es del 83,5%, no del 100%: aproximadamente uno de cada seis terminos de dominio puede fallar en produccion, por lo que se recomienda verificacion o postprocesado.
- El WER generalista se degrada ligeramente (+0,135 pp en LibriSpeech test.clean); en dominios muy distintos a los evaluados la deriva podria ser mayor y no esta medida.
- Riesgo de alucinacion en audio ruidoso o con acentos no representados: no se documentan evaluaciones en condiciones acusticas adversas.
- No se documentan sesgos demograficos ni linguisticos; las dos voces de evaluacion son sinteticas (en-US-EmmaNeural y en-GB-RyanNeural), lo que limita la evidencia sobre habla real diversa.
- Licencia Apache 2.0 permite uso comercial, pero se debe respetar la licencia del modelo base CohereLabs/cohere-transcribe-2.0, cuyos terminos no se detallan en la informacion disponible.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.
- No se documentan tipos de cuantizacion ni soporte en runtimes distintos de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/MubitLabs/Mubit-Cohere-Transcribe-2-100Vocab-ZeroDrift
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio de transformers (instalacion con soporte de audio): https://github.com/huggingface/transformers
