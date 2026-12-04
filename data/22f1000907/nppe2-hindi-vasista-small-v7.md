# 22f1000907/nppe2-hindi-vasista-small-v7

## Resumen

El modelo `22f1000907/nppe2-hindi-vasista-small-v7` es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla (ASR) `vasista22/whisper-hindi-small`, desarrollado originalmente por el Speech Lab del IIT Madras. Este ajuste concreto lo publica el usuario `22f1000907` y esta orientado a la restauracion de disfluencias en hindi, es decir, a transcribir audio en hindi eliminando o normalizando muletillas, repeticiones y falsos arranques propios del habla espontanea. El modelo se entreno sobre datos de entrenamiento de una competicion, segun indica la propia model card.

Tecnicamente se apoya en la arquitectura Whisper de OpenAI en su variante `small`, un transformer encoder-decoder orientado a tareas de voz, con 241.734.912 parametros totales confirmados en los safetensors del repositorio. El repositorio ocupa aproximadamente 0,5 GB y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial con atribucion. El idioma declarado es unicamente hindi (`hi`).

Su relevancia es acotada pero concreta: se trata de un modelo de nicho para pipelines de transcripcion de habla espontanea en hindi donde la limpieza de disfluencias mejora la legibilidad de la salida. No es un modelo generalista ni multilingue, y su escasa traccion (23 descargas, 0 likes en el momento de la consulta) sugiere que debe evaluarse con cautela antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (transformer encoder-decoder para ASR) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper small procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | hindi (`hi`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper en su variante `small`, un transformer encoder-decoder disenado para transcripcion de audio. Whisper procesa la entrada como espectrogramas Mel logaritmicos en ventanas de 30 segundos y genera texto de forma autorregresiva. El modelo base `vasista22/whisper-hindi-small` fue desarrollado por el Speech Lab del IIT Madras como un ajuste de Whisper para hindi, y este repositorio parte de la revision `fb4a24afc20c42906deed31c3689e4be31da41fe` de dicho modelo.

El ajuste adicional se realizo sobre datos de entrenamiento de una competicion, segun la model card, con el objetivo declarado de restaurar disfluencias en hindi. No se especifican en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras optimizaciones posteriores. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio fine-tuning supervisado sobre el modelo base.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hindi: transcripcion de audio a texto.
- Restauracion de disfluencias: normalizacion de muletillas, repeticiones y falsos arranques en la transcripcion de habla espontanea.
- Procesamiento de audio en ventanas de 30 segundos, segun el diseno estandar de Whisper small.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue: no, el modelo esta restringido a hindi.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de entrevistas en hindi: el modelo convierte audio de entrevistas con habla espontanea en texto legible al eliminar muletillas y repeticiones, lo que reduce el trabajo de post-edicion manual.
- Generacion de subtitulos para contenido audiovisual en hindi: adecuado para videos donde los hablantes usan lenguaje coloquial con disfluencias, ya que la salida resulta mas limpia que la de un ASR convencional.
- Actas de reuniones y llamadas en hindi: transcripcion de reuniones internas donde los participantes hablan de forma natural, mejorando la calidad del texto resultante para su posterior resumen.
- Analisis de encuestas y entrevistas cualitativas: conversion de grabaciones de campo en hindi a texto estructurado, facilitando el analisis posterior de contenido.
- Accesibilidad y documentacion: generacion de transcripciones para personas con discapacidad auditiva en contenido en hindi, con una salida mas legible gracias a la restauracion de disfluencias.
- Pipelines de datos para entrenamiento de otros modelos: produccion de transcripciones limpias de audio en hindi que sirvan como corpus para tareas posteriores de NLP, como traduccion o analisis de sentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de aproximadamente 242 millones de parametros, la inferencia en precision FP16 requiere del orden de 0,5 GB de VRAM; en FP32, alrededor de 1 GB. Estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluidas RTX 3060, RTX 4060, RTX 4090; tambien funciona en GPU de datacenter como A100 o H100, aunque resultan sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (biblioteca de Hugging Face) es la via natural dado el formato safetensors; tambien es posible la conversion a otros formatos para llama.cpp u Ollama, aunque no se documenta en la informacion disponible. vLLM y TGI soportan arquitecturas Whisper, pero no se confirma compatibilidad concreta con este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 22f1000907/nppe2-hindi-vasista-small-v7 | 241,7 M | ventanas de 30 s (Whisper small) | hindi | Apache-2.0 | Hugging Face |
| vasista22/whisper-hindi-small (modelo base) | ~241,7 M | ventanas de 30 s | hindi | Apache-2.0 | Hugging Face |
| openai/whisper-small | ~241,7 M | ventanas de 30 s | multilingue | Apache-2.0 | Hugging Face |

El modelo base y este ajuste comparten arquitectura y numero de parametros; la diferencia radica en el fine-tuning adicional para restauracion de disfluencias. Frente a `openai/whisper-small`, este checkpoint esta especializado en hindi y en habla espontanea, pero pierde la cobertura multilingue del original. No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta hindi; no es util para otros idiomas sin un ajuste adicional.
- No se han publicado benchmarks ni metricas de calidad (WER, CER) en la informacion disponible, por lo que su rendimiento real es desconocido.
- Al ser un ajuste fino sobre datos de una competicion, el dominio de entrenamiento puede ser limitado y no representar el habla general en hindi.
- Riesgo de alucinacion en la transcripcion: como todo modelo generativo de ASR, puede producir texto plausible pero incorrecto, especialmente con audio ruidoso o acentos no representados en el entrenamiento.
- La escasa traccion del repositorio (23 descargas, 0 likes) y la ausencia de documentacion detallada aconsejan validar el modelo con datos propios antes de usarlo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion al modelo base y a los autores originales (Speech Lab, IIT Madras).
- No se documentan sesgos especificos, pero al entrenarse con datos de una competicion podria heredar sesgos de ese corpus en cuanto a genero, region o registro del habla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/22f1000907/nppe2-hindi-vasista-small-v7
- Modelo base: https://huggingface.co/vasista22/whisper-hindi-small
- Repositorio de Whisper de OpenAI (arquitectura de referencia): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
