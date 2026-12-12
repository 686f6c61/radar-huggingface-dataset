# aangelakis/whisper-large-v3-turbo-el

## Resumen

Whisper Large v3 Turbo Greek es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, especializado en transcripcion de audio en griego moderno. Lo desarrolla Alexandros Angelakis y se distribuye bajo licencia MIT en Hugging Face. El modelo parte de la arquitectura encoder-decoder transformer de Whisper y conserva los aproximadamente 809 millones de parametros del modelo base, por lo que mantiene un equilibrio entre calidad de transcripcion y coste computacional reducido frente a la variante large-v3 completa.

El ajuste se ha realizado sobre el dataset STOMA, un corpus en griego del propio autor, con un esquema de evaluacion disjunto por hablante y por frase, lo que reduce el riesgo de fuga de datos entre entrenamiento y validacion. El resultado declarado es una tasa de error de palabra (WER) de 7,32 sobre el conjunto de evaluacion, con una perdida de validacion de 0,0583 tras 3000 pasos de entrenamiento.

Es relevante porque el griego es un idioma con relativamente pocos recursos en el ecosistema ASR open source, y este modelo ofrece una alternativa afinada y ligera (la variante Turbo de Whisper) frente al modelo multilingue original, con licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento, heredada de Whisper) |
| Tipos de cuantizacion | no disponible en la model card (compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | griego (el) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3-turbo: un encoder que procesa espectrogramas mel de audio y un decoder autorregresivo que genera tokens de transcripcion, con atencion estandar (no lineal) y sin mecanismos MoE. La variante Turbo reduce el numero de capas del decoder respecto a large-v3, lo que explica su menor coste de inferencia manteniendo el encoder de large-v3.

El ajuste fino se realizo con los siguientes hiperparametros declarados: learning rate 1e-5, batch total de 16 (batch 4 con 4 pasos de acumulacion de gradiente), optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 500 pasos de warmup y 3000 pasos totales, semilla 42. Se entrenó con Transformers 5.27.0, PyTorch 2.15.0+cu132, Datasets 5.2.0 y Tokenizers 0.23.3. No se documenta en la model card el numero de tokens de audio, la composicion detallada del dataset STOMA ni si hubo etapas de RLHF o DPO (en ASR no es habitual). La evaluacion se hizo sobre un split disjunto por hablante y por frase.

## Capacidades

- Reconocimiento automatico del habla (ASR) en griego moderno, con salida de texto transcrito.
- Transcripcion de audio de hasta 30 segundos por segmento, con capacidad de procesar audio mas largo mediante segmentacion.
- Generacion de marcas de tiempo (timestamps) a nivel de segmento, heredadas de Whisper.
- Deteccion de idioma y transcripcion multilingue limitada, aunque el ajuste esta orientado a griego.
- Soporte de tareas de traduccion de audio a texto heredado del modelo base (no verificado en el ajuste).
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No dispone de vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones y entrevistas en griego: el modelo convierte audio de hasta 30 segundos por segmento en texto, adecuado para actas y notas automaticas en entornos empresariales griegos.
- Subtitulado automatico de video en griego: genera transcripciones con timestamps que se pueden alinear con pistas de subtitulos para plataformas de contenido.
- Atencion al cliente basada en voz: integrado en un pipeline ASR + LLM, permite transcribir llamadas en griego para analisis de calidad y enrutamiento.
- Investigacion linguistica y corpus orales: util para transcribir grabaciones de campo en griego con un modelo ligero y de licencia permisiva.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en contenido en griego.
- Archivado y busqueda de contenido audiovisual: indexacion de grabaciones historicas o de medios en griego para busqueda por texto.
- Prototipado rapido en entornos con GPU consumer: al ser la variante Turbo (809 M de parametros), permite iterar en local sin infraestructura de gran escala.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| STOMA | train (disjunto por hablante y frase) | WER | 7,3234 |
| STOMA | train (disjunto por hablante y frase) | Loss | 0,0583 |

Evolucion del WER durante el entrenamiento (seleccion de puntos):

| Paso | Epoca | Validation loss | WER |
|---|---|---|---|
| 250 | 0,43 | 0,0735 | 8,7777 |
| 1000 | 1,72 | 0,0578 | 6,6655 |
| 1750 | 3,01 | 0,0571 | 7,0810 |
| 3000 | 5,15 | 0,0583 | 7,3234 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ASR en griego (por ejemplo, whisper-large-v3 multilingue o modelos comerciales).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6-2 GB para los pesos (809 M de parametros), mas overhead de activaciones y buffers de audio; en la practica unos 3-4 GB.
- En cuantizacion int8 el modelo puede ocupar alrededor de 0,8-1 GB de pesos, reduciendo el requisito total a unos 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 4 GB o mas (RTX 3050 en adelante).
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), vLLM no aplica de forma nativa a ASR, llama.cpp no soporta Whisper de forma directa, faster-whisper y whisper.cpp requieren conversion de pesos; TGI no esta orientado a ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada; la variante Turbo de Whisper esta disenada para reducir latencia frente a large-v3, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | WER en griego |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-el (este) | 809 M | 30 s por segmento | Griego | MIT | 7,32 (STOMA) |
| openai/whisper-large-v3-turbo | 809 M | 30 s por segmento | Multilingue | MIT | no disponible |
| openai/whisper-large-v3 | 1550 M | 30 s por segmento | Multilingue | MIT | no disponible |
| openai/whisper-large-v2 | 1550 M | 30 s por segmento | Multilingue | MIT | no disponible |

No se dispone de datos publicados de WER en griego para los modelos base en la informacion proporcionada, por lo que la comparacion cuantitativa directa no es posible.

## Limitaciones y advertencias

- El modelo esta especializado en griego; su rendimiento en otros idiomas puede degradarse respecto al modelo base multilingue.
- El WER de 7,32 se ha medido sobre el dataset STOMA del propio autor y no ha sido verificado de forma independiente; puede no generalizar a otros dominios (acentos, ruido, jerga tecnica).
- La model card indica explicitamente "More information needed" en las secciones de descripcion, usos previstos, limitaciones y datos de entrenamiento, por lo que falta documentacion sobre composicion del corpus y sesgos.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto plausible que no corresponde al audio, especialmente en silencios o audio de baja calidad.
- Ventana de audio de 30 segundos por segmento; audios mas largos requieren segmentacion externa.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se documentan sesgos demograficos ni de acento; se recomienda evaluar en el dominio objetivo antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aangelakis/whisper-large-v3-turbo-el
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset STOMA: https://huggingface.co/datasets/aangelakis/STOMA
- Repositorio Whisper de OpenAI: https://github.com/openai/whisper
- Paper de Whisper (Radford et al.): https://arxiv.org/abs/2212.04356
