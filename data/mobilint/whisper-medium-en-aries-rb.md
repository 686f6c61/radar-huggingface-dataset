# mobilint/whisper-medium.en-aries-rb

## Resumen

`mobilint/whisper-medium.en-aries-rb` es una version compilada y cuantizada de `openai/whisper-medium.en`, el modelo de reconocimiento automatico del habla (ASR) de OpenAI de tamano medio (769 millones de parametros en su version original). El autor, Mobilint, lo distribuye preparado para ejecutarse en su acelerador NPU `aries-rb`, incluyendo los artefactos de compilacion y el runtime necesario. La tarea principal es la transcripcion de audio en ingles a texto.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper, pero sustituye los pesos en punto flotante por grafos compilados (`encoder.mxq`, `decoder.mxq`) con cuantizacion simetrica de 8 bits en pesos y activaciones mixtas de 8 y 16 bits. El checkpoint base es `openai/whisper-medium.en@2e98eb6279edf5095af0c8dedb36bdec0acd172b`, con licencia Apache 2.0 heredada del original.

Es relevante para desarrolladores que despliegan ASR en hardware edge o aceleradores dedicados: ofrece una via de inferencia optimizada para NPU con una retencion de precision del 99,72 % frente al modelo en punto flotante en el benchmark FLEURS (WER de 0,0490 en NPU frente a 0,0488 en float).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper medium.en) compilado para NPU `aries-rb` |
| Parametros totales | 53.567.488 (metadatos del Hub; el modelo original Whisper medium.en tiene ~769 M, aqui los pesos se almacenan cuantizados/compilados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de secuencia maxima en decoder (`maxSequenceLength: 512`, `maxCacheLength: 512`) |
| Tipos de cuantizacion | 8 bits en pesos; activaciones 8 bits (query, key, value, head, router) y 16 bits (output, ffn.up, ffn.gate, ffn.down) |
| Idiomas soportados | Ingles (variante `.en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (model.safetensors), grafos compilados `.mxq` (encoder.mxq, decoder.mxq) y manifiesto `HF_RUNTIME_MANIFEST.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper medium.en de OpenAI, un transformer encoder-decoder disenado para transcripcion de audio. El encoder procesa espectrogramas mel y el decoder genera tokens de texto de forma autorregresiva. La version `.en` esta especializada en ingles, lo que suele mejorar la precision frente a la variante multilingue de mismo tamano.

Mobilint no reentrena el modelo: parte del checkpoint `openai/whisper-medium.en` y lo compila para su NPU `aries-rb` mediante su herramienta `transformers-mblt` (version evaluada 0.1.0). La cuantizacion es simetrica de 8 bits (`m3-hqsym-bcoff`) con un dataset de calibracion propio (`mobilint/whisper-medium.en_CalibrationDataset`). El runtime impone `batch size = 1`, modo `single core` y una longitud maxima de datos por core de 128. No se documentan datos de entrenamiento adicionales ni procesos de RLHF/DPO en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion audio a texto).
- Generacion de texto condicionada al audio mediante decoder autorregresivo.
- Ejecucion en acelerador NPU `aries-rb` de Mobilint con runtime especifico.
- Compatible con la API de `transformers` (`AutoModelForSpeechSeq2Seq`, `AutoProcessor`) usando `transformers-mblt` y `trust_remote_code=True`.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio multilingue en la informacion proporcionada.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y llamadas en ingles: el modelo convierte audio en texto con una ventana de 512 tokens en el decoder, adecuada para segmentos de audio de hasta 30 segundos por iteracion, el formato estandar de Whisper.
- Subtitulado automatico de video en ingles: puede integrarse en pipelines que segmentan audio y generan transcripciones sincronizadas, aprovechando la baja latencia de ejecucion en NPU.
- Atencion al cliente con registro de llamadas: transcripcion de conversaciones telefonicas para analitica y compliance, ejecutandose en hardware dedicado sin GPU.
- Dispositivos edge con NPU `aries-rb`: despliegue en equipos con acelerador Mobilint donde no hay GPU disponible, usando los grafos `.mxq` precompilados.
- Generacion de actas y notas a partir de grabaciones: combinado con un LLM posterior para resumir la transcripcion, el modelo actua como primer eslabon del pipeline.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en aplicaciones en tiempo real o diferido.
- Investigacion en ASR eficiente: punto de referencia para evaluar el impacto de la cuantizacion 8 bits en Whisper medium.en (retencion del 99,72 % en FLEURS).

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/en_us-all-647 | 647 | WER | 0,0490 | 0,0488 | 99,72 % |

La evaluacion compara el modelo compilado para NPU frente al modelo en punto flotante sobre el mismo conjunto y protocolo. La degradacion es minima (0,0002 puntos de WER). No se publican resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo ASR.

## Requisitos de hardware

- Hardware objetivo: NPU `aries-rb` de Mobilint (cores `0:0:0` para encoder y `0:1:0` para decoder).
- VRAM en GPU: no aplica; el modelo esta compilado para NPU. El tamano del repositorio es de 1,0 GB, con `encoder.mxq` de ~318,6 MB y `decoder.mxq` de ~473,4 MB.
- GPU recomendadas: no disponibles; el despliegue previsto es en NPU `aries-rb`.
- Compatibilidad con GPU consumer: no disponible; no se documenta ejecucion en CUDA.
- Opciones de despliegue: `transformers-mblt` con `AutoModelForSpeechSeq2Seq.from_pretrained(..., trust_remote_code=True)`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. El runtime fija `batch size = 1`, lo que limita el throughput a una peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/whisper-medium.en-aries-rb` | 53,6 M (metadatos, cuantizado) | 512 tokens | Ingles | Apache 2.0 | Hugging Face |
| `openai/whisper-medium.en` | ~769 M | 448 tokens de texto (Whisper) | Ingles | Apache 2.0 | Hugging Face |
| `openai/whisper-medium` | ~769 M | 448 tokens de texto | Multilingue | Apache 2.0 | Hugging Face |

La diferencia clave frente al modelo original es el formato: el de Mobilint esta compilado para NPU con cuantizacion 8 bits, mientras que el original se ejecuta en GPU/CPU en punto flotante. La precision en FLEURS es practicamente identica (WER 0,0490 frente a 0,0488). No se dispone de datos comparativos de latencia o throughput en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (variante `.en`); no transcribe otros idiomas.
- Requiere hardware especifico (NPU `aries-rb`) y el paquete `transformers-mblt`; no es portable a GPU o CPU sin volver al modelo original.
- Batch size fijo a 1 y secuencia maxima de 512 tokens en decoder, lo que limita el despliegue en escenarios de alto rendimiento.
- Al ser un modelo cuantizado, puede presentar pequenas degradaciones en condiciones acusticas adversas no cubiertas por el conjunto de evaluacion.
- Riesgo de alucinacion inherente a Whisper en audio con ruido, silencios o habla no inglesa.
- Licencia Apache 2.0 heredada del modelo original; permite uso comercial con atribucion, sin garantias adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.
- La fecha de creacion (2026-12-24) y los identificadores de run no permiten verificar la madurez del release.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/whisper-medium.en-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-medium.en
- Checkpoint base: https://huggingface.co/openai/whisper-medium.en/tree/2e98eb6279edf5095af0c8dedb36bdec0acd172b
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/whisper-medium.en_CalibrationDataset/tree/54a6e234a599902c2fd1722cc07d7bf9f5e82109
- Dataset de evaluacion: https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
- Licencia: https://huggingface.co/openai/whisper-medium.en
