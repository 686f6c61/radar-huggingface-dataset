# LukeJacob2023/buzzasr-lithuanian-ct2

## Resumen

BuzzASR Lithuanian — CTranslate2 (float16) es una conversion al formato CTranslate2 del modelo de reconocimiento automatico del habla BuzzASR/lithuanian, un fine-tuning monolingue de openai/whisper-large-v3 especializado en lituano. Lo publica el usuario LukeJacob2023 y forma parte del ecosistema BuzzASR, una familia de mas de 100 modelos ASR monolingues descrita en el paper arXiv:2609.09554 (Findings of EMNLP 2026) de Shivam Singh, Aditya Yadavalli, Catherine Arnett y Alex Warstadt.

El modelo no introduce cambios en los pesos respecto al original: unicamente se ha convertido el formato mediante `ct2-transformers-converter` y se ha aplicado cuantizacion float16. El objetivo es permitir la inferencia eficiente con faster-whisper, la implementacion de CTranslate2 del decodificador de Whisper, que reduce el consumo de memoria y mejora el throughput frente a la implementacion original en PyTorch.

Es relevante para desarrolladores que necesiten transcripcion de audio en lituano con un modelo derivado de Whisper large-v3 pero desplegable en infraestructura mas modesta. El repositorio ocupa 3,1 GB y la licencia es MIT, lo que facilita su uso comercial. El modelo acumula 18 descargas y ningun like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), convertido a CTranslate2 |
| Parametros totales | no disponible (heredados de whisper-large-v3; el autor no los indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | float16 (unica variante publicada en este repo) |
| Idiomas soportados | lituano (lt) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (modelo convertido para faster-whisper) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3: un transformer encoder-decoder con atencion multitarea que procesa ventanas de audio de 30 segundos y genera transcripciones autoregresivamente, incluyendo marcas de tiempo. El modelo original BuzzASR/lithuanian es un fine-tuning monolingue de openai/whisper-large-v3 sobre datos de habla lituana; el autor de esta conversion no detalla el volumen de horas de audio ni la composicion del dataset de fine-tuning.

La unica transformacion aplicada en este repositorio es la conversion de formato a CTranslate2 con cuantizacion float16, sin cambios en los pesos ni reentrenamiento posterior. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion practica es el propio ecosistema BuzzASR (mas de 100 modelos monolingues) y la compatibilidad con faster-whisper, que acelera la inferencia sobre CPU y GPU.

## Capacidades

- Transcripcion de voz a texto en lituano con marcas de tiempo por segmento.
- Deteccion de actividad de voz y segmentacion implicitas en el pipeline de faster-whisper.
- Manejo de audio de hasta 30 segundos por ventana, con concatenacion de segmentos para audios mas largos.
- Inferencia en GPU con `compute_type="float16"` y en CPU con tipos de computo reducidos (segun soporte de CTranslate2).
- No soporta vision, audio generation, tool calling ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- Capacidad multilingue limitada al lituano; no se garantiza un comportamiento correcto en otros idiomas.

## Casos de uso

- Transcripcion de reuniones y entrevistas en lituano: el modelo procesa audio por ventanas de 30 s y devuelve segmentos con marcas de tiempo, adecuado para generar actas o subtitulos.
- Subtitulado automatico de video: la salida con timestamps permite alinear subtitulos en flujos de postproduccion o plataformas de video.
- Atencion al cliente con analitica de voz: transcripcion de llamadas grabadas en lituano para su posterior analisis de sentimiento o busqueda de texto completo.
- Archivado y busqueda de contenido audiovisual: conversion de archivos de audio historicos a texto indexable, con despliegue en CPU mediante CTranslate2 si no hay GPU disponible.
- Investigacion linguistica: generacion de transcripciones para corpus de habla lituana, aprovechando la naturaleza monolingue del modelo para reducir confusiones entre idiomas.
- Integracion en aplicaciones de accesibilidad: dictado y transcripcion en tiempo casi real en herramientas para personas con discapacidad auditiva, usando faster-whisper para reducir latencia.
- Pipelines de datos para entrenamiento de otros modelos: transcripcion masiva de audio lituano como paso previo a la anotacion o al filtrado de datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, comparaciones con whisper-large-v3 ni evaluaciones sobre conjuntos de test en lituano.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al derivar de whisper-large-v3 en float16, se espera un consumo en el orden de varios GB, pero el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor; por el tamano del repo (3,1 GB) y el formato float16, es plausible su ejecucion en GPU consumer con memoria suficiente, aunque no se confirma.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: faster-whisper con CTranslate2 (unica via documentada en la model card); no se mencionan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BuzzASR Lithuanian — CTranslate2 (este modelo) | no disponible (base whisper-large-v3) | ventana de 30 s | lt | MIT | CTranslate2 |
| BuzzASR/lithuanian (original) | no disponible (base whisper-large-v3) | ventana de 30 s | lt | MIT | safetensors (formato original) |
| openai/whisper-large-v3 | no disponible en la informacion | ventana de 30 s | multilingue | MIT | safetensors / otros |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento para establecer diferencias cuantitativas entre ellos.

## Limitaciones y advertencias

- Modelo monolingue: solo lituano; su uso con otros idiomas puede producir transcripciones incorrectas.
- Riesgo de alucinacion: como todo modelo derivado de Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio de baja calidad.
- Sesgos: no se documentan sesgos especificos, pero al entrenarse sobre datos de habla lituana puede tener un rendimiento desigual segun acento, dialecto o dominio.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de copyright y verificar las condiciones del modelo base BuzzASR/lithuanian.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad (WER) en esta ficha, por lo que conviene evaluar el modelo sobre el dominio objetivo antes de produccion.
- Conversion sin cambios en pesos: cualquier limitacion del modelo original se hereda intacta.
- Repositorio con muy poca traccion (18 descargas, 0 likes): menor probabilidad de soporte comunitario o mantenimiento.
- No se documentan requisitos de hardware ni latencia, lo que dificulta la planificacion de capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/LukeJacob2023/buzzasr-lithuanian-ct2
- Modelo base: https://huggingface.co/BuzzASR/lithuanian
- Modelo original de Whisper: https://huggingface.co/openai/whisper-large-v3
- Paper BuzzASR: https://arxiv.org/abs/2609.09554
