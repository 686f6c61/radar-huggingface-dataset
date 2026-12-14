# alphaedge-ai/whisper-large-v3-turbo-hin-32768

## Resumen

`alphaedge-ai/whisper-large-v3-turbo-hin-32768` es una version podada (trimmed) de `openai/whisper-large-v3-turbo` especializada en hindi, publicada por el usuario alphaedge-ai. La poda consiste en reducir el vocabulario del tokenizer de 51.865 a 32.768 tokens eliminando los tokens poco relevantes para el hindi, lo que reduce el numero de parametros del modelo en un 3,02% (de 808.878.080 a 784.432.640) y disminuye la huella de memoria.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper, orientada a reconocimiento automatico del habla (ASR), y se distribuye en formato safetensors bajo licencia Apache 2.0. Es relevante porque permite desplegar un Whisper grande con menor consumo de memoria en entornos de produccion centrados en hindi, manteniendo un rendimiento esperado similar al original para ese idioma.

La reduccion del vocabulario se calculo a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. El modelo esta pensado exclusivamente para hindi: los tokens eliminados afectan a otros idiomas, por lo que su uso fuera del hindi puede degradarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR) |
| Parametros totales | 784.432.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se detalla en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF/INT8) |
| Idiomas soportados | hindi (hi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un modelo encoder-decoder transformer de Whisper entrenado por OpenAI con supervision debil a gran escala (paper arXiv:2212.04356). La variante "turbo" reduce el numero de capas del decoder respecto a Whisper large-v3 para acelerar la inferencia manteniendo calidad cercana.

Sobre esa base, alphaedge-ai aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens del vocabulario mas usados en hindi y se recorta el vocabulario de 51.865 a 32.768 tokens (reduccion del 36,82%). Esto elimina las filas correspondientes de la matriz de embeddings y de la capa de salida, reduciendo los parametros totales un 3,02%. No se indica que se haya realizado un reentrenamiento adicional ni ajuste fino posterior; la poda es estructural sobre los pesos del modelo base.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en hindi.
- Traduccion de audio a texto mediante la tarea `translate` de Whisper (soportada por la arquitectura base, aunque la ficha solo ejemplifica `transcribe`).
- Procesamiento de audio a 16 kHz, con la ventana de 30 segundos caracteristica de Whisper.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio generativo, tool calling ni agentes; es un modelo puramente ASR.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en hindi: el modelo convierte grabaciones de audio a texto para su posterior analisis o archivado, con menor consumo de memoria que el Whisper large-v3-turbo completo.
- Subtitulado de contenido audiovisual en hindi: generacion de subtitulos a partir de pistas de audio, aprovechando la ventana de 30 s de Whisper para segmentar videos largos.
- Sistemas de voz a texto en produccion con recursos limitados: al reducir el vocabulario y el tamano del modelo, cabe en GPUs con menos VRAM que el original, facilitando despliegues en infraestructura modesta.
- Indexacion y busqueda de audio en hindi: transcripcion masiva de archivos de audio para construir indices de texto searchable.
- Asistentes de voz y dictado en hindi: integracion en aplicaciones de dictado o comandos por voz donde el idioma principal es hindi.
- Analisis de reuniones y entrevistas en hindi: transcripcion de grabaciones para extraccion de actas o resumenes posteriores con un LLM.
- Pipelines de moderacion o compliance: conversion de audio a texto para revision automatica de contenido en hindi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia rendir de forma similar al original" en hindi, sin cifras de WER ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 1,6 GB en safetensors, por lo que en fp32/fp16 el modelo ronda los 3 GB de pesos, mas overhead de activaciones.
- GPU recomendadas: no especificadas en la ficha; por tamano, cabria en GPUs consumer como RTX 3060/4060 con 8 GB o superiores, y en A100/H100 para despliegues de alto throughput.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 6-8 GB de VRAM o mas (no confirmado en la documentacion).
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`; compatible con endpoints de Hugging Face. No se mencionan vLLM, llama.cpp ni Ollama (Whisper no es un LLM de texto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-large-v3-turbo-hin-32768 | 784.432.640 | 32.768 | hindi | apache-2.0 | Version podada para hindi |
| openai/whisper-large-v3-turbo | 808.878.080 | 51.865 | multilingue | apache-2.0 | Modelo base original |
| openai/whisper-large-v3 | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Version large no turbo |

La comparativa se limita al modelo base y su variante large-v3; no se dispone de datos de otros modelos podados para hindi en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para hindi; su rendimiento en otros idiomas puede degradarse porque se eliminaron tokens del vocabulario.
- No hay benchmarks publicados que confirmen la equivalencia de rendimiento con el modelo original en hindi.
- Riesgo de alucinacion propio de Whisper en segmentos de audio con ruido o silencios prolongados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de OpenAI.
- El contexto de audio esta limitado a la ventana de 30 segundos de Whisper; audios mas largos requieren segmentacion.
- La cuantizacion disponible no esta documentada; el despliegue en entornos con VRAM muy reducida requerira convertir los pesos manualmente.
- El modelo tiene muy pocas descargas (33) y 0 likes, por lo que su validacion en produccion es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-hin-32768
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
