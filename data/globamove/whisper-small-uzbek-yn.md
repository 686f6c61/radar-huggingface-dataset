# GlobaMove/whisper-small-uzbek-yn

## Resumen

Whisper Small · Uzbek v1 es un checkpoint de reconocimiento automatico del habla (ASR) especializado en uzbek, publicado por GlobaMove y derivado del modelo original de Yorkinjon, que a su vez parte de `openai/whisper-small`. El modelo transcribe audio en uzbek a texto y conserva los pesos y ficheros de procesador del checkpoint original sin modificaciones. La arquitectura es la de Whisper Small, un transformer encoder-decoder con unos 242 millones de parametros, y se distribuye bajo licencia Apache 2.0.

El ajuste fino se realizo sobre el split de uzbek de Common Voice 11.0, un dataset de habla de Mozilla, y la model card reporta una tasa de error de palabras (WER) del 37,17 % en el split de test de ese mismo dataset. Es relevante ahora porque el uzbek cuenta con relativamente pocos modelos ASR abiertos y este checkpoint ofrece una alternativa ligera (1 GB de repositorio) y facil de desplegar via la libreria `transformers`.

No obstante, el rendimiento reportado es moderado y no se han publicado datos de benchmarks mas alla de la WER de validacion; conviene evaluarlo en el dominio concreto de uso antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, convertible a otras) |
| Idiomas soportados | uzbek (uz) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.0 GB |
| Modelo base | openai/whisper-small |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper Small de OpenAI: un transformer encoder-decoder disenado para ASR, con unos 242 millones de parametros. El checkpoint es un ajuste fino del modelo base `openai/whisper-small` sobre el split en uzbek de Common Voice 11.0.

Los hiperparametros de entrenamiento reportados en la model card original son: `learning_rate` 1e-5, `train_batch_size` 16, `eval_batch_size` 8, semilla 42, optimizador AdamW (`betas=(0.9, 0.999)`, `epsilon=1e-8`), scheduler lineal con 500 pasos de warmup, 4000 pasos de entrenamiento y precision mixta nativa (AMP). La evolucion de validacion muestra una WER que baja de 46,93 % en el paso 1000 a 37,17 % en el paso 4000, con perdida de validacion final de 0,3884. No se menciona el numero total de tokens de entrenamiento ni el uso de RLHF/DPO.

## Capacidades

- Transcripcion de voz a texto en uzbek.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- Conserva los ficheros de procesador del checkpoint original, por lo que el preprocesado de audio sigue el estandar de Whisper.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de ASR.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones en uzbek: el modelo convierte grabaciones de audio a texto para generar actas y busquedas posteriores, aprovechando que el checkpoint esta optimizado para el idioma.
- Subtitulado de contenido audiovisual: generacion de subtitulos en uzbek para videos, con revision humana de nombres, fechas y numeros segun advierte la propia model card.
- Atencion al cliente por voz: transcripcion de llamadas en uzbek para alimentar sistemas de analisis de calidad o busqueda en registros de soporte.
- Archivado y busqueda de audio historico: conversion de archivos de audio en uzbek a texto indexable para bibliotecas o archivos.
- Prototipado de asistentes de voz: integracion en pipelines de ASR para aplicaciones de dictado o comandos por voz en uzbek.
- Evaluacion comparativa de ASR: uso como referencia ligera (1 GB) para comparar con otros modelos en tareas de reconocimiento de habla en uzbek.
- Investigacion en lenguas de bajos recursos: base para experimentos de fine-tuning adicional o adaptacion de dominio sobre uzbek.

## Benchmarks y rendimiento

Datos de validacion durante el entrenamiento (reportados en la model card original):

| Epoch | Step | Validation loss | WER (%) |
|---|---|---|---|
| 0.2696 | 1000 | 0.5465 | 46.9267 |
| 0.5392 | 2000 | 0.4543 | 42.0069 |
| 0.8088 | 3000 | 0.4046 | 38.2586 |
| 1.0785 | 4000 | 0.3884 | 37.1724 |

La model card reporta una WER del 37,1724 % en el split de test de uzbek de Common Voice 11.0. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, y no se ofrecen comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 242 millones de parametros en precision completa (fp32) los pesos ocupan aproximadamente 1 GB, y en fp16/bf16 alrededor de 0,5 GB, mas el overhead de activaciones y audio.
- GPU recomendadas: no se especifican en la informacion; por tamano, cualquier GPU con al menos 2-4 GB de VRAM deberia poder ejecutarlo en fp16.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4090 o superiores, aunque no hay datos oficiales de rendimiento.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), y por ser un checkpoint Whisper estandar, es convertible a otros formatos (por ejemplo, GGUF/llama.cpp u ONNX) aunque no se documenta en la informacion proporcionada. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de comparacion en la informacion proporcionada. Como referencia estructural, el modelo comparte arquitectura y tamano con `openai/whisper-small` (242 millones de parametros, multilingue, Apache 2.0), del que deriva, pero no se han publicado metricas comparativas en la model card.

| Modelo | Parametros | Contexto | WER (uz) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GlobaMove/whisper-small-uzbek-yn | 241.734.912 | no disponible | 37,17 % (Common Voice 11.0 test) | Apache 2.0 | Hugging Face |
| openai/whisper-small | ~242 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos ASR en uzbek | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- WER del 37,17 % en el test de Common Voice 11.0: es un rendimiento moderado que puede traducirse en transcripciones con errores frecuentes, especialmente en dominios distintos al de entrenamiento.
- La model card advierte explicitamente de revisar nombres, fechas y numeros contra la grabacion antes de confiar en una transcripcion.
- Solo se documenta soporte para uzbek; no se garantiza el comportamiento en otros idiomas.
- Riesgo de alucinacion en pasajes de audio ambiguo o con ruido, comun en modelos Whisper.
- No se documentan sesgos especificos, pero al entrenarse sobre Common Voice 11.0 puede heredar los sesgos de ese dataset (variedad de acentos, calidad de grabacion, distribucion demografica).
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion correspondientes.
- El checkpoint se limita a preservar los pesos originales de Yorkinjon; no se documenta una evaluacion independiente por parte de GlobaMove.
- No se especifica la longitud de contexto de audio soportada en la informacion proporcionada; Whisper Small tiene una ventana estandar de 30 segundos por segmento, pero este dato no aparece en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlobaMove/whisper-small-uzbek-yn
- Checkpoint original de Yorkinjon: https://huggingface.co/Yorkinjon/whisper-small-uzbek-yn/tree/90f8bd3d8a3fc17e7f9c724e8111bb2a95cdd0b0
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/mozilla-foundation/common_voice_11_0
- Perfil del autor: https://huggingface.co/GlobaMove
