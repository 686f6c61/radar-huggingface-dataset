# alphaedge-ai/whisper-large-v3-turbo-tur-16384

## Resumen

whisper-large-v3-turbo-tur-16384 es una version recortada (trimmed) del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, publicada por alphaedge-ai. El recorte se ha realizado mediante reduccion del vocabulario del tokenizador para adaptarlo al idioma turco: se pasa de 51.865 tokens a 16.384 tokens (una reduccion del 68,41%), lo que reduce el numero de parametros del modelo de 808.878.080 a 763.461.120 (un 5,61% menos) y disminuye la huella de memoria.

El modelo mantiene la arquitectura y el pipeline de Whisper (automatic-speech-recognition) y esta pensado para transcripcion de audio en turco con un coste de memoria menor que el modelo original. La reduccion del vocabulario se ha minado con 200.000 textos del dataset lbourdois/fineweb-2-trimming. Es relevante porque permite desplegar un modelo de la familia Whisper large-v3-turbo en entornos con recursos limitados cuando solo se necesita transcripcion en turco.

La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors con la libreria transformers. El repositorio ocupa 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 763.461.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base tiene relacion de cuantizacion declarada en metadatos) |
| Idiomas soportados | turco (tr) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-large-v3-turbo, un transformer encoder-decoder disenado para reconocimiento automatico del habla, con entrada de audio muestreada a 16 kHz y ventanas de 30 segundos. No se ha reentrenado el modelo: la adaptacion consiste en el recorte del vocabulario del tokenizador (trimming) para eliminar los tokens poco frecuentes en turco, reduciendo el tamano de la matriz de embeddings y de la capa de salida.

El proceso de seleccion de tokens se realizo con 200.000 textos del dataset lbourdois/fineweb-2-trimming. Segun la model card, el modelo recortado deberia comportarse de forma similar al original en turco, pero puede degradarse en otros idiomas porque se han eliminado tokens que no son frecuentes en el idioma seleccionado. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF/DPO ni innovaciones tecnicas propias mas alla del trimming.

## Capacidades

- Transcripcion de audio a texto (automatic-speech-recognition) en turco.
- Entrada de audio a 16 kHz con ventanas de 30 segundos, segun el pipeline estandar de Whisper.
- Soporte de la tarea de transcripcion mediante generate_kwargs con language="turkish" y task="transcribe".
- Compatible con la libreria transformers y con endpoints_compatible segun los tags del Hub.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada al turco por el recorte de vocabulario.

## Casos de uso

- Transcripcion de reuniones y llamadas en turco: el modelo convierte audio de 16 kHz en texto mediante el pipeline de transformers, con menor consumo de memoria que el Whisper original.
- Subtitulado de contenido audiovisual en turco: se puede integrar en un pipeline que segmenta el audio en ventanas de 30 segundos y genera transcripciones para subtitulos.
- Atencion al cliente con voz en turco: transcripcion de grabaciones o llamadas para alimentar sistemas de analisis de conversaciones.
- Archivado y busqueda de audio: conversion de grabaciones historicas en turco a texto indexable.
- Despliegue en entornos con recursos limitados: al reducir el vocabulario y el numero de parametros, es adecuado para servidores con GPU de menor capacidad cuando solo se necesita turco.
- Prototipado de asistentes de voz en turco: integracion en aplicaciones que requieren reconocimiento de voz en ese idioma con un modelo de la familia Whisper large-v3-turbo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,5 GB en safetensors y el modelo tiene 763.461.120 parametros, por lo que en precision completa el peso ronda los 3 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: no disponible; por tamano de pesos es plausible en GPUs con al menos 4-6 GB de VRAM, pero no se confirma en la model card.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), compatible con endpoints_compatible segun los tags; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-large-v3-turbo-tur-16384 | 763.461.120 | 16.384 tokens | turco | apache-2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 808.878.080 | 51.865 tokens | multilingue | apache-2.0 | Hugging Face |
| whisper-large-v3-turbo (otras versiones trimmed) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se proporcionan datos de otras alternativas recortadas.

## Limitaciones y advertencias

- El recorte de vocabulario puede degradar el rendimiento en idiomas distintos del turco, ya que se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinacion propio de los modelos Whisper en segmentos de audio ambiguos o con ruido.
- Limitacion de contexto: ventana de audio de 30 segundos por segmento, segun el diseno de Whisper.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia.
- El modelo no ha sido reentrenado; su comportamiento depende del modelo base y del proceso de trimming.
- No se dispone de datos de benchmarks que confirmen el rendimiento real en turco.
- Uso en produccion: conviene validar la calidad de transcripcion en el dominio concreto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-tur-16384
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
