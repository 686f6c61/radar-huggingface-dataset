# abdouaziz/mnk-whisper-v2

## Resumen

mnk-whisper-v2 es un modelo de reconocimiento automatico del habla (ASR) obtenido mediante fine-tuning de openai/whisper-small, publicado por el usuario abdouaziz en Hugging Face. Se distribuye con la libreria transformers y pesos en formato safetensors, y esta pensado para transcripcion de audio a texto en un dominio concreto que el autor no detalla en la model card. El nombre "mnk" sugiere un uso orientado al idioma maninka (malinke), aunque la informacion disponible no lo confirma de forma explicita.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper en su variante small, con 241.734.912 parametros totales. El fine-tuning se realizo durante 2000 pasos con un learning rate muy bajo (5e-06), batch size de 32 y precision mixta nativa, partiendo de los pesos preentrenados de openai/whisper-small.

Su relevancia es limitada pero concreta: ofrece un WER de 0,0889 sobre el conjunto de evaluacion declarado por el autor, lo que representa una mejora sustancial respecto al punto de partida en ese dominio especifico. Al estar bajo licencia Apache 2.0 y ser compatible con endpoints de Hugging Face, es facil de desplegar, aunque la ausencia de documentacion sobre el dataset de entrenamiento y los idiomas soportados exige validacion propia antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper small procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder disenado para ASR que procesa audio en ventanas de 30 segundos y genera tokens de texto de forma autoregresiva. El fine-tuning se aplico sobre los pesos completos con el Trainer de Hugging Face, usando AdamW con betas (0,9; 0,999), epsilon 1e-08, scheduler lineal con 200 pasos de warmup y 2000 pasos totales de entrenamiento. El learning rate de 5e-06 es conservador, coherente con un ajuste fino que busca preservar las capacidades del modelo base.

No se especifica el dataset de entrenamiento (la model card indica "None dataset"), ni el numero de horas de audio, ni la composicion linguistica. Tampoco se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La unica metrica reportada es la perdida de validacion (0,1370) y el WER (0,0889) sobre un conjunto de evaluacion no descrito. Las versiones de framework empleadas fueron Transformers 4.46.3, PyTorch 2.4.0+cu121, Datasets 3.6.0 y Tokenizers 0.20.3.

## Capacidades

- Transcripcion de audio a texto (speech-to-text) sobre ventanas de audio de hasta 30 segundos por inferencia.
- Reconocimiento automatico del habla en el dominio de entrenamiento del autor, con WER declarado de 0,0889 en evaluacion.
- Compatibilidad con el pipeline `automatic-speech-recognition` de transformers.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documenta soporte de traduccion de voz, deteccion de idioma, marcas de tiempo a nivel de palabra ni diarizacion de hablantes.
- No se documenta tool calling, function calling, capacidades de agente ni razonamiento multi-paso (no aplica a un modelo ASR).
- Capacidades multilingues: no disponibles; el modelo base Whisper small es multilingue, pero el fine-tuning puede haber reducido ese soporte.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo convierte audio en texto en ventanas de 30 segundos, adecuado para actas y resumenes posteriores con un LLM.
- Subtitulado de contenido audiovisual: genera transcripciones que pueden alinearse con marcas de tiempo mediante herramientas externas (por ejemplo, WhisperX) para producir subtitulos.
- Dictado y accesibilidad: integracion en aplicaciones de escritura por voz o en herramientas de accesibilidad para personas con movilidad reducida.
- Analisis de llamadas de atencion al cliente: transcripcion de grabaciones para extraer metricas, palabras clave y sentimiento en un pipeline posterior.
- Archivado y busqueda de audio: conversion de grabaciones historicas a texto indexable en un motor de busqueda.
- Prototipado rapido en investigacion: al tener 241 M de parametros y licencia Apache 2.0, sirve como base para experimentos de fine-tuning adicionales o para comparar con otros checkpoints de Whisper small.
- Procesamiento por lotes en CPU o GPU modesta: su tamano reducido permite desplegarlo en entornos con recursos limitados para transcripcion offline.

## Benchmarks y rendimiento

El autor declara los siguientes resultados sobre el conjunto de evaluacion (metrica WER, menor es mejor). No se han publicado comparaciones con otros modelos en la informacion disponible.

| Metrica | Valor |
|---|---|
| WER (evaluacion final) | 0,0889 |
| Loss de validacion | 0,1370 |
| Mejor WER intermedio | 0,0883 (paso 1750) |

Evolucion del entrenamiento declarada por el autor:

| Paso | Epoch | Validation loss | WER |
|---|---|---|---|
| 250 | 1,18 | 0,2036 | 0,1749 |
| 500 | 2,37 | 0,1385 | 0,1146 |
| 750 | 3,55 | 0,1287 | 0,1010 |
| 1000 | 4,74 | 0,1312 | 0,1027 |
| 1250 | 5,92 | 0,1289 | 0,0889 |
| 1500 | 7,11 | 0,1301 | 0,0905 |
| 1750 | 8,29 | 0,1356 | 0,0883 |
| 2000 | 9,48 | 0,1370 | 0,0889 |

No se han publicado resultados de benchmarks estandar (LibriSpeech, Common Voice, FLEURS) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB para los pesos (241 M de parametros) mas overhead de activaciones y cache; en la practica, menos de 2 GB.
- VRAM estimada en fp32: aproximadamente 1 GB para los pesos, con picos de 2-3 GB segun batch y longitud de audio.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas. En GPU de gama alta el modelo queda limitado por el ancho de banda de memoria, no por computo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints de Hugging Face, y conversion a otros formatos mediante herramientas de la comunidad (por ejemplo, whisper.cpp u ONNX Runtime) aunque el repo solo publica safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, se espera procesamiento en tiempo real o mas rapido en GPU consumer, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mnk-whisper-v2 | 241,7 M | ventanas de 30 s | 0,0889 (evaluacion propia) | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241,7 M | ventanas de 30 s | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | ventanas de 30 s | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | ventanas de 30 s | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparacion directa de WER no es posible porque los benchmarks se calcularon sobre conjuntos de evaluacion distintos y no documentados. El modelo solo es comparable de forma fiable contra openai/whisper-small en el mismo conjunto de evaluacion del autor, dato que no se publica.

## Limitaciones y advertencias

- Dataset de entrenamiento no documentado: la model card indica "None dataset", por lo que se desconoce el dominio, la lengua y la procedencia de los datos; esto impide evaluar sesgos y generalizacion.
- Idiomas soportados no declarados: aunque Whisper small es multilingue, el fine-tuning puede haber degradado el rendimiento fuera del dominio de entrenamiento.
- Riesgo de alucinacion: los modelos Whisper pueden generar texto plausible en segmentos de silencio o ruido; no se ha evaluado este comportamiento en este checkpoint.
- WER de 0,0889 sobre un conjunto no descrito: no es extrapolable a otros dominios ni a audio con ruido, acentos o vocabulario tecnico.
- Sin marcas de tiempo ni diarizacion nativas: requiere herramientas externas para alinear transcripciones con el audio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de openai/whisper-small conviene revisar las condiciones del modelo base y de los datos de entrenamiento originales.
- Modelo con 64 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad; debe tratarse como un checkpoint experimental.
- Sin garantias de mantenimiento: el autor no documenta soporte, versionado ni actualizaciones previstas.
- No apto para produccion sin evaluacion propia: la ausencia de benchmarks estandar y de documentacion del dataset hace imprescindible validar el WER en el dominio objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abdouaziz/mnk-whisper-v2
- Modelo base: https://huggingface.co/openai/whisper-small
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Documentacion del pipeline ASR de transformers: https://huggingface.co/docs/transformers/tasks/asr
