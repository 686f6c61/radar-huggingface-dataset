# alphaedge-ai/whisper-medium-pan-16384

## Resumen

`whisper-medium-pan-16384` es una version recortada (trimmed) de `openai/whisper-medium`, desarrollada por alphaedge-ai y optimizada para el idioma punyabi (codigo `pa`). El modelo aplica la tecnica de trimming de vocabulario propuesta por Hugging Face: reduce el vocabulario del tokenizador de 51.865 a 16.384 tokens eliminando aquellos poco frecuentes en punyabi, lo que se traduce en una reduccion del 68,41% en el tamano del vocabulario y de un 4,76% en el numero total de parametros (de 763.857.920 a 727.525.376).

El modelo conserva la arquitectura encoder-decoder de Whisper (transformer con atencion estandar) y esta pensado para transcripcion automatica del habla (ASR) en punyabi. Su principal ventaja es la reduccion de huella de memoria (el repo ocupa 1,5 GB) manteniendo un rendimiento similar al original en el idioma objetivo, aunque degrada el rendimiento en otros idiomas al haberse eliminado tokens no relevantes para punyabi.

Se distribuye bajo licencia Apache 2.0, en formato safetensors y compatible con la libreria transformers y con endpoints. Es relevante para despliegues de ASR en punyabi con recursos limitados o en entornos donde se quiere minimizar el tamano del modelo sin sacrificar calidad en ese idioma concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 727.525.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior mediante transformers/bitsandbytes) |
| Idiomas soportados | punyabi (`pa`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-medium`: un transformer encoder-decoder entrenado originalmente por OpenAI con supervision debil a gran escala (paper arXiv:2212.04356). El encoder procesa espectrogramas de audio de 30 segundos y el decoder genera la transcripcion token a token, con tokens especiales de idioma y tarea.

La innovacion de esta variante es el trimming de vocabulario: se minaron 26.653 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens del vocabulario original (51.865) realmente utiles en punyabi, y se recorto el vocabulario a 16.384 tokens. Esto reduce el embedding y la capa de salida del decoder, disminuyendo el numero de parametros en un 4,76% y la huella de memoria. No se especifica si hubo reentrenamiento adicional tras el recorte; la model card indica que el modelo recortado "deberia comportarse de forma similar al original" en el idioma objetivo.

## Capacidades

- Transcripcion automatica del habla (ASR) en punyabi, con deteccion de idioma y tarea configurable (`transcribe`).
- Generacion de texto a partir de audio mediante el decoder de Whisper.
- Soporte de pipeline `automatic-speech-recognition` de transformers.
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidad multilingue limitada: solo punyabi de forma fiable; el rendimiento en otros idiomas se degrada porque se eliminaron tokens no usados en punyabi.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de audio en punyabi para subtitulado de videos y podcasts: el modelo procesa ventanas de 30 segundos y genera texto en punyabi, adecuado para pipelines de subtitulado automatizado con menor huella de memoria que el modelo original.
- Atencion al cliente en punyabi: transcripcion de llamadas o mensajes de voz para su posterior analisis o enrutado, aprovechando que el modelo esta optimizado para ese idioma y reduce el coste de inferencia.
- Archivado y busqueda de contenido audiovisual en punyabi: conversion de grabaciones a texto indexable para busqueda y recuperacion documental.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones para estudios de punyabi con un modelo mas ligero que el original.
- Despliegue en entornos con recursos limitados: al ocupar 1,5 GB en el repo, cabe en GPUs de consumo y en servidores modestos, facilitando ASR en produccion sin infraestructura de gran escala.
- Integracion en aplicaciones de accesibilidad: transcripcion en tiempo casi real de audio en punyabi para personas con discapacidad auditiva, usando el pipeline de transformers con `generate_kwargs` para fijar idioma y tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 727,5 M de parametros en fp32 serian aproximadamente 2,9 GB solo de pesos, y en fp16/bf16 alrededor de 1,5 GB, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible; por tamano, cabe en GPUs de consumo como RTX 3060/4060/4090 y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en fp16, aunque el dato no esta confirmado en la informacion proporcionada.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints compatibles; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-pan-16384 | 727.525.376 | no disponible (ventanas de 30 s) | punyabi | apache-2.0 | Hugging Face |
| openai/whisper-medium | 763.857.920 | no disponible (ventanas de 30 s) | multilingue | apache-2.0 | Hugging Face |
| whisper-medium trimmed (otros idiomas) | variable | no disponible | idioma especifico | apache-2.0 | Hugging Face (familia de trimming) |

La comparativa se limita al modelo base y a la familia de modelos trimmed; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del punyabi puede degradarse notablemente porque se eliminaron tokens del vocabulario no usados en punyabi.
- Riesgo de alucinacion inherente a Whisper en audio con ruido, silencios o dominios no vistos.
- Sesgos conocidos: no se documentan sesgos especificos, pero hereda los del modelo base `openai/whisper-medium`.
- Limitaciones de contexto: Whisper procesa ventanas de 30 segundos; audios mas largos requieren segmentacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero se recomienda revisar los terminos del modelo base.
- Caveat para produccion: el modelo tiene solo 21 descargas y 0 likes en el momento de la ficha, y no se han publicado benchmarks; conviene validar su calidad en el dominio concreto antes de desplegarlo.
- No se documenta soporte de cuantizacion especifica ni de despliegue en motores distintos de transformers.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-pan-16384
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
