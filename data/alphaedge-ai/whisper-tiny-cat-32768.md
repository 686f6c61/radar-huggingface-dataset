# alphaedge-ai/whisper-tiny-cat-32768

## Resumen

whisper-tiny-cat-32768 es una version recortada (trimmed) del modelo de reconocimiento automatico del habla openai/whisper-tiny, publicada por alphaedge-ai. El ajuste consiste en reducir el vocabulario del tokenizador de Whisper de 51.865 a 32.768 tokens, seleccionando los tokens mas frecuentes en un corpus de texto en catalan. El resultado es un modelo un 19,42 % mas pequeno en numero de parametros (de 37.760.640 a 30.427.392) y con un vocabulario un 36,82 % menor, manteniendo la arquitectura encoder-decoder transformer original de Whisper.

El objetivo es ofrecer transcripcion de audio en catalan con una huella de memoria notablemente inferior a la del modelo original, lo que facilita su despliegue en entornos con recursos limitados (CPU, GPUs de gama baja, dispositivos edge). Al eliminar los tokens poco probables en catalan, la matriz de embedding del decoder y la capa de proyeccion final se reducen, lo que disminuye tanto el tamano del checkpoint (repo de 0,1 GB) como la memoria necesaria en inferencia.

Es relevante para desarrolladores que necesitan ASR en catalan con latencia baja y coste minimo, y como ejemplo practico de la tecnica de trimming aplicada a modelos de voz. La contrapartida es que el modelo pierde capacidad multilingue: solo esta pensado para catalan y puede degradarse en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer, seq2seq speech-to-text) |
| Parametros totales | 30.427.392 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizacion posible via herramientas estandar de transformers/GGUF) |
| Idiomas soportados | catalan (ca) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura original de Whisper: un encoder transformer que procesa espectrogramas mel de audio de 30 segundos y un decoder autorregresivo que genera tokens de transcripcion. Whisper fue entrenado por OpenAI con supervision debil a gran escala (paper arXiv:2212.04356) sobre cientos de miles de horas de audio con transcripciones. Este checkpoint no ha sido reentrenado desde cero: parte de openai/whisper-tiny y aplica unicamente una reduccion del vocabulario.

El proceso de trimming consistio en minar 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas frecuentes en catalan, conservando 32.768 de los 51.865 originales. Los embeddings de los tokens eliminados se descartan, reduciendo el numero de parametros en un 19,42 %. No se menciona en la model card ningun paso adicional de fine-tuning, RLHF ni DPO tras el recorte; el autor indica que el modelo deberia comportarse de forma similar al original en catalan, aunque advierte que puede rendir peor en otros idiomas.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en catalan.
- Transcripcion de audio muestreado a 16 kHz, con ventanas de hasta 30 segundos por pasada.
- Tarea de transcripcion configurable mediante `generate_kwargs` (`language="catalan"`, `task="transcribe"`).
- Integracion con el pipeline `automatic-speech-recognition` de transformers.
- Compatible con endpoints (tag `endpoints_compatible`) para despliegue gestionado.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion propia de Whisper.
- Capacidad multilingue limitada: el vocabulario recortado elimina tokens de otros idiomas, por lo que no se recomienda su uso fuera del catalan.

## Casos de uso

- Transcripcion de reuniones y actas en catalan: el modelo convierte grabaciones de voz en texto para generar resumenes o actas, con un coste de computo muy bajo gracias a sus 30,4 M de parametros.
- Subtitulado automatico de video en catalan: se puede integrar en pipelines de postproduccion para generar subtitulos en formato SRT a partir de la pista de audio, procesando el audio en ventanas de 30 segundos.
- Asistentes de voz para aplicaciones catalanoparlantes: sirve como capa ASR en un sistema de comandos por voz, donde la baja latencia del modelo tiny es critica para la respuesta en tiempo real.
- Accesibilidad y dictado: transcripcion de notas de voz o dictado en movil o navegador, ejecutable en CPU o en GPUs de gama baja por su reducida huella de memoria.
- Indexacion y busqueda de archivos de audio: conversion masiva de archivos de audio en catalan a texto para alimentar motores de busqueda o sistemas de gestion documental.
- Prototipado e investigacion en ASR de bajo recursos: base ligera para experimentar con tecnicas de trimming, cuantizacion o destilacion en catalan sin requerir hardware de gama alta.
- Despliegue en edge o entornos con restricciones: al ocupar 0,1 GB el repositorio, puede embeberse en dispositivos con poca memoria o en contenedores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (30,4 M de parametros, aproximadamente 122 MB de pesos); en fp16 alrededor de 61 MB. La memoria adicional depende del buffer de audio y del framework.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta pensado para CPU y GPUs de gama baja. Funciona en RTX 4090, A100 o H100 sin aprovechar su capacidad, y es adecuado para GPUs integradas o T4.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU, y en Raspberry Pi para inferencia en CPU con latencia aceptable.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints compatibles del Hub, y potencialmente llama.cpp/whisper.cpp si se convierte a GGUF (no confirmado en la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en GPU y moderada en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-tiny-cat-32768 | 30,4 M | ventanas de 30 s | catalan | Apache 2.0 | Version recortada de whisper-tiny |
| openai/whisper-tiny | 37,8 M | ventanas de 30 s | multilingue (99 idiomas) | Apache 2.0 | Modelo base original, mas pesado y multilingue |
| openai/whisper-base | 74,4 M | ventanas de 30 s | multilingue | Apache 2.0 | Mayor precision a costa de mas parametros |
| openai/whisper-small | 244 M | ventanas de 30 s | multilingue | Apache 2.0 | Precision superior, requiere mas recursos |

## Limitaciones y advertencias

- Solo soporta catalan de forma fiable; el recorte de vocabulario elimina tokens de otros idiomas y puede producir transcripciones incorrectas fuera del catalan.
- Al derivar de whisper-tiny, la precision es limitada en comparacion con modelos de mayor tamano; puede fallar en audio con ruido, acentos marcados o vocabulario tecnico.
- Riesgo de alucinacion: Whisper puede generar texto plausible que no corresponde al audio, especialmente en silencios o segmentos ruidosos.
- No se han publicado benchmarks especificos para esta version recortada, por lo que el rendimiento real en catalan no esta cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar el cumplimiento de las condiciones del modelo base y de los datasets utilizados.
- El modelo tiene 30 descargas y 0 likes en el momento de la consulta; es un checkpoint poco validado por la comunidad.
- No se especifican pasos de evaluacion ni de fine-tuning posteriores al recorte, lo que anade incertidumbre sobre su calidad en produccion.
- Para audio de mas de 30 segundos es necesario segmentar y gestionar el contexto entre ventanas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-tiny-cat-32768
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
