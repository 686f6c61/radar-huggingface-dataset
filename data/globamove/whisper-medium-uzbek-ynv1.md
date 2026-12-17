# GlobaMove/whisper-medium-uzbek-ynv1

## Resumen

Whisper Medium · Uzbek v1 es un checkpoint de reconocimiento automatico del habla (ASR) especializado en uzbek, obtenido mediante fine-tuning de `openai/whisper-medium`. Lo publica la organizacion GlobaMove, que preserva los pesos y ficheros de procesador del checkpoint original de Yorkinjon (`Yorkinjon/whisper-medium-uzbek-ynv1`). El modelo transcribe audio en uzbek a texto y se distribuye con licencia Apache 2.0.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con 763.857.920 parametros (aproximadamente 764 millones) y un repositorio de 3,1 GB en formato safetensors. Se ha entrenado sobre el split en uzbek de Common Voice 17.0 de Mozilla Foundation, con un total de 4000 pasos de entrenamiento y una tasa de error de palabra (WER) reportada del 30,0042 % en el split de test de ese mismo corpus.

Su relevancia radica en que el uzbek es un idioma de bajos recursos con cobertura limitada en los modelos ASR multilingues genericos; un fine-tuning especifico sobre Whisper Medium ofrece una alternativa ligera (menos de 800 M de parametros) y desplegable en hardware consumer para transcripcion de audio en uzbek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 763.857.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el checkpoint se distribuye en safetensors; cuantizaciones GGUF/ONNX no publicadas por el autor) |
| Idiomas soportados | uzbek (uz) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-medium`: un encoder-decoder transformer disenado para ASR, con 764 M de parametros. El fine-tuning se realizo con los siguientes hiperparametros: learning rate de 1e-5, `train_batch_size` de 2, `eval_batch_size` de 2, `gradient_accumulation_steps` de 8 (batch total efectivo de 16), optimizador `adamw_torch` con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 500 pasos de warmup, 4000 pasos de entrenamiento, semilla 42 y precision mixta Native AMP. El framework utilizado fue Transformers 4.49.0, PyTorch 2.6.0+cu118, Datasets 3.3.2 y Tokenizers 0.21.0.

El dataset de entrenamiento es el split en uzbek de `mozilla-foundation/common_voice_17_0`. La evolucion del entrenamiento muestra una perdida de validacion que baja de 0,4440 (paso 1000) a 0,3029 (paso 4000), y un WER de validacion que desciende de 39,7007 % a 30,0042 %. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en uzbek (pipeline `automatic-speech-recognition`).
- Compatible con el pipeline `automatic-speech-recognition` de la libreria `transformers`.
- Endpoints compatibles segun los tags del Hub (`endpoints_compatible`).
- No se documentan capacidades de traduccion, identificacion de idioma, vision, audio a parte de ASR, tool calling ni razonamiento multi-paso.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en uzbek: el modelo convierte grabaciones de audio en texto para su posterior analisis, clasificacion o archivado, aprovechando que esta especializado en el idioma y parte de Whisper Medium.
- Subtitulado de contenido audiovisual en uzbek: generacion de transcripciones para videos, podcasts o material formativo, con revision humana de nombres propios, fechas y cifras segun advierte la propia model card.
- Actas y notas de reuniones en uzbek: conversion de grabaciones de reuniones a texto editable para equipos que trabajan en ese idioma.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido hablado en uzbek.
- Entrada de voz en aplicaciones: integracion del pipeline ASR en aplicaciones que necesiten dictado o comandos por voz en uzbek.
- Procesamiento de archivos de audio historicos o de archivo en uzbek: digitalizacion de grabaciones para busqueda y recuperacion de informacion textual.
- Preprocesado para pipelines NLP en uzbek: transcripcion previa a tareas de analisis de sentimiento, extraccion de entidades o resumen.

## Benchmarks y rendimiento

| Metrica | Valor | Split / dataset |
|---|---|---|
| WER | 30,0042 % | Test en uzbek de Common Voice 17.0 (segun la model card de origen) |
| WER (validacion, paso 4000) | 30,0042 % | Validacion durante entrenamiento |
| WER (validacion, paso 1000) | 39,7007 % | Validacion durante entrenamiento |
| Validation loss (paso 4000) | 0,3029 | Validacion durante entrenamiento |
| Validation loss (paso 1000) | 0,4440 | Validacion durante entrenamiento |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la informacion disponible. La model card advierte que las puntuaciones solo son comparables cuando coinciden los datos de test y el procedimiento de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 764 M de parametros en fp32 el peso ronda los 3 GB, y en fp16/bf16 aproximadamente 1,5 GB, mas el overhead de activaciones y audio.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo cabe en GPUs consumer con al menos 4-6 GB de VRAM en fp16.
- Cabe en GPU consumer: si, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers` (documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlobaMove/whisper-medium-uzbek-ynv1 | 763.857.920 | no disponible | WER 30,0042 % en test uzbek Common Voice 17.0 | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 764 M (aprox.) | no disponible | Multilingue generico; WER en uzbek no disponible en la informacion | MIT (segun el modelo base original) | Hugging Face |
| Yorkinjon/whisper-medium-uzbek-ynv1 | no disponible | no disponible | Origen del checkpoint; WER 30,0042 % reportado | no disponible | Hugging Face |

No se dispone de datos de otros modelos ASR especializados en uzbek en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- La model card advierte de revisar nombres, fechas y numeros contra la grabacion antes de confiar en una transcripcion; hay riesgo de errores en entidades y cifras.
- WER del 30 % en el test de Common Voice 17.0: implica aproximadamente uno de cada tres errores por palabra en ese conjunto, por lo que no es adecuado para transcripcion sin revision en contextos criticos.
- El modelo esta especializado unicamente en uzbek; no se documenta soporte fiable para otros idiomas.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a acentos, ruido o audio de dominio especifico.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original y del dataset Common Voice 17.0.
- El checkpoint preserva los pesos originales de Yorkinjon; no se documentan mejoras adicionales por parte de GlobaMove.
- No se publican cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que limita el despliegue en entornos sin `transformers`.
- No se documentan requisitos de hardware oficiales ni latencias medidas.

## Enlaces

- Hugging Face: https://huggingface.co/GlobaMove/whisper-medium-uzbek-ynv1
- Checkpoint original de Yorkinjon: https://huggingface.co/Yorkinjon/whisper-medium-uzbek-ynv1/tree/7ca21a5d31bd9d9f49566de6dee5c17c92f6eb02
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Organizacion: https://huggingface.co/GlobaMove
