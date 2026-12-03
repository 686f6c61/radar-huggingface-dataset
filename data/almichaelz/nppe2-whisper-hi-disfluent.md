# almichaelz/nppe2-whisper-hi-disfluent

## Resumen

El modelo `almichaelz/nppe2-whisper-hi-disfluent` es un ajuste fino (fine-tuning) de la familia Whisper de OpenAI, publicado por el usuario almichaelz en Hugging Face. Por el identificador y el sufijo "hi-disfluent", todo apunta a un modelo especializado en reconocimiento automatico del habla (ASR) para hindi con presencia de disfluencias (repeticiones, titubeos, falsos comienzos), un fenomeno habitual en habla espontanea y que los modelos ASR genericos suelen transcribir de forma deficiente. El numero de parametros (241.734.912) coincide con el de la variante Whisper Small, aunque la model card no lo confirma explicitamente.

La relevancia de este modelo es acotada pero concreta: cubre un nicho (ASR en hindi sobre habla no planificada) que los Whisper originales abordan con menor precision. La licencia Apache 2.0 facilita su uso comercial, aunque la documentacion publicada es practicamente inexistente: la model card solo contiene la linea de licencia, sin describir datos de entrenamiento, metricas ni procedimiento de ajuste.

Es importante senalar que esta ficha se elabora a partir de una informacion muy escasa. Muchos campos se marcan como "no disponible" porque no aparecen en la model card ni en los metadatos de Hugging Face. No se deben inferir valores que no esten respaldados por esos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR); variante exacta no confirmada en la model card |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper Small trabaja con ventanas de audio de 30 s; no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite conversion a otros formatos, no documentada) |
| Idiomas soportados | no disponible (el identificador sugiere hindi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper, un transformer encoder-decoder disenado para transcripcion de audio a texto. El recuento de parametros (241,7 M) coincide con Whisper Small, lo que sugiere que se partio de ese checkpoint y se ajusto. No obstante, la model card no especifica la arquitectura exacta, el checkpoint base, el numero de tokens de audio utilizados, la composicion del dataset ni si se aplico algun tipo de regularizacion o aumento de datos.

Tampoco hay informacion sobre el procedimiento de entrenamiento: no se documentan hiperparametros, duracion, hardware, ni si se uso RLHF, DPO o alguna tecnica de alineacion (poco habitual en ASR). El sufijo "hi-disfluent" es la unica pista sobre el dominio de especializacion: probablemente hindi con disfluencias, pero no se aporta evidencia empirica.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto, presumiblemente en hindi segun el identificador.
- Manejo de habla disfluente: el sufijo "disfluent" sugiere entrenamiento especifico para repeticiones, titubeos y falsos comienzos, aunque no se documenta el alcance.
- Generacion de texto derivada de la transcripcion (salida secuencial del decoder).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el identificador apunta a hindi, pero no se confirma).
- Capacidades especiales (thinking mode, vision, audio de entrada): audio como entrada; no se documentan otras.

## Casos de uso

- Transcripcion de entrevistas y encuestas en hindi: el modelo puede procesar audio espontaneo con titubeos, un escenario donde los ASR genericos suelen fallar al reproducir repeticiones o cortes.
- Subtitulado de contenido audiovisual informal: util para videos de YouTube o podcasts en hindi donde el habla no es leida ni planificada.
- Analisis de llamadas de atencion al cliente: transcripcion de conversaciones telefonicas con disfluencias para posterior analisis de sentimiento o extraccion de entidades.
- Investigacion linguistica sobre habla espontanea: generacion de transcripciones que preservan fenomenos de disfluencia para estudios de corpus orales.
- Accesibilidad: conversion de audio a texto para personas con dificultades auditivas en contenido en hindi.
- Preprocesamiento para pipelines de NLP: transcripcion de audio a texto como paso previo a resumen, traduccion o clasificacion.
- Prototipado rapido en entornos con recursos limitados: al tener ~242 M de parametros, puede ejecutarse en hardware modesto (ver seccion de hardware).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate), CER ni comparaciones con otros modelos. No se deben inventar cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~242 M de parametros, en FP16 requiere aproximadamente 0,5 GB de pesos; en FP32, ~1 GB. El repo ocupa 1,0 GB, lo que sugiere pesos en FP32 o safetensors sin cuantizar.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; tambien funciona en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: al ser un modelo Whisper, es compatible con `transformers` (pipeline de ASR), `faster-whisper` (si se convierte a CTranslate2), `whisper.cpp` (previa conversion a GGML) y `vLLM` no aplica para ASR. La conversion a otros formatos no esta documentada por el autor.
- Latencia y throughput estimados: no disponibles. Dependen del hardware, la duracion del audio y el backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| almichaelz/nppe2-whisper-hi-disfluent | 241,7 M | no disponible | no disponible (probable hindi) | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M | ventanas de 30 s | multilingue (99 idiomas) | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | ventanas de 30 s | multilingue | Apache 2.0 | Hugging Face |
| ai4bharat/indicwhisper (si disponible) | variable | ventanas de 30 s | hindi y otras lenguas indias | variable | Hugging Face |

La comparativa se basa en caracteristicas generales de la familia Whisper; no hay datos de rendimiento especificos de este ajuste que permitan una comparacion cuantitativa. El modelo de ai4bharat se menciona como referencia de la misma categoria (ASR para lenguas indias), pero no se dispone de sus especificaciones exactas en la informacion proporcionada.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: la model card solo contiene la licencia; no hay informacion sobre datos, entrenamiento ni evaluacion.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto no presente en el audio, especialmente en silencios o ruido.
- Sesgos conocidos: no documentados; al ser un ajuste sobre Whisper, hereda los sesgos del modelo base (variacion dialectal, genero, acento).
- Limitaciones de contexto o idioma: no se confirma el idioma ni la ventana de contexto; el identificador sugiere hindi, pero no hay validacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Caveat para produccion: al no haber benchmarks ni validacion externa, no se recomienda su uso en produccion sin una evaluacion propia sobre el dominio objetivo (WER/CER en un conjunto de validacion representativo).
- Fecha de creacion futura (2026-11-29) en los metadatos: puede indicar un error de fecha o un modelo programado; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/almichaelz/nppe2-whisper-hi-disfluent
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
- ai4bharat (referencia ASR lenguas indias): https://huggingface.co/ai4bharat
