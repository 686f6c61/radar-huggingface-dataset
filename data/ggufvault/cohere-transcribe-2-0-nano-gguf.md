# ggufvault/cohere-transcribe-2.0-nano-GGUF

## Resumen
`ggufvault/cohere-transcribe-2.0-nano-GGUF` es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-2.0-nano, publicada por el usuario ggufvault. El modelo subyacente es un sistema de transcripcion de audio a texto de 456 M de parametros (83,9 M segun los metadatos de pesos completos del Hub) con arquitectura `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`), disenado para transcripcion multilingue y alineamiento forzado con marcas de tiempo a nivel de palabra.

La relevancia de esta publicacion radica en que traduce el modelo original de Cohere a cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite ejecutarlo en local con Ollama, llama.cpp, LM Studio, Jan o Open WebUI sin necesidad de GPU de gama alta: el archivo Q4_K_M ocupa unos 0,06 GB y el Q8_0 unos 0,09 GB. Es una opcion practica para pipelines de transcripcion en el borde, aunque conviene tener en cuenta que el pipeline declarado en el Hub es `text-generation` y no `automatic-speech-recognition`, y que la card del cuantizador no documenta la calidad del modelo original.

El repositorio tiene 674 descargas, 0 likes, licencia Apache 2.0 y un tamano total de 0,3 GB, con actualizacion el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `CohereAsrV2ForConditionalGeneration` (`cohere_asr_v2`), basada en transformer con decodificacion condicionada al audio |
| Parametros totales | 456 M (segun la model card); 83.901.440 segun los metadatos de pesos completos del Hub |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); versiones iQuant IQ4_NL, IQ4_XS, IQ3_M en el repositorio hermano i1-GGUF |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja (la plantilla Jinja embebida declara ademas ko, nl, pl, pt, vi y zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); plantilla de chat Jinja2 embebida con soporte `--jinja` |

## Arquitectura y entrenamiento
La arquitectura declarada es `CohereAsrV2ForConditionalGeneration`, un modelo de generacion condicional orientado a ASR que recibe audio y emite transcripciones token a token. La plantilla de conversacion embebida en los GGUF revela el esquema de prompting: usa los tokens especiales `<|startofcontext|>`, `<|startoftranscript|>`, `<|pnc|>`, un modo de transcripcion (`verbatim` o `clean`), un codigo de idioma (`<|es|>`, `<|en|>`, etc.) o `<|unklang|>` para deteccion automatica, y termina las respuestas con `<|endoftext|>` como token EOS. La plantilla admite los modos `verbatim` y `clean` y exige exactamente un bloque de texto de usuario por conversacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni sobre el uso de RLHF o DPO. Lo que si documenta la card es el proceso de cuantizacion: conversion estatica K-Quant mediante llama.cpp con un corpus de calibracion `bartowski_v6` (mezcla de `calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`), ejecutada con `--chunks 40` y `--chunk 512`, es decir, aproximadamente 20.480 tokens de calibracion. Cabe senalar que ese corpus es de texto y codigo, no de audio, por lo que la calibracion de las capas de audio puede no estar optimizada.

## Capacidades
- Transcripcion automatica del habla (ASR) en 8 idiomas declarados: arabe, aleman, griego, ingles, espanol, frances, italiano y japones.
- Deteccion automatica del idioma mediante el token `<|unklang|>`.
- Dos modos de transcripcion: `verbatim` (literal) y `clean` (limpieza de disfluencias).
- Marcas de tiempo a nivel de palabra (`word-timestamps`), segun las etiquetas del repositorio.
- Alineamiento forzado (`forced-alignment`) de texto sobre audio.
- Control de puntuacion mediante el token `<|pnc|>`.
- Compatibilidad con endpoints y con la plantilla Jinja `--jinja` de llama.cpp.
- No se declaran capacidades de vision, tool calling ni razonamiento multi-paso; el pipeline declarado es `text-generation`.

## Casos de uso
- Transcripcion local de reuniones: el modelo convierte audio a texto sin salida a la nube, ejecutandose incluso en CPU con Ollama o llama.cpp gracias a que el archivo Q4_K_M pesa unos 0,06 GB.
- Subtitulado y generacion de archivos de marcas de tiempo: el soporte de `word-timestamps` permite alinear cada palabra con su instante de audio, util para subtitulos SRT o VTT.
- Alineamiento forzado de guiones sobre locuciones: dados un texto y un audio, el modelo puede forzar la correspondencia para doblaje, audiolibros o control de calidad de locucion.
- Atencion al cliente en varios idiomas: con soporte para espanol, frances, aleman, italiano, arabe, griego y japones, puede transcribir llamadas o mensajes de voz en entornos multilingues.
- Procesado por lotes en contenedores sin GPU: la cuantizacion permite desplegar transcripcion dentro de contenedores con poca memoria (~0,7 GB de RAM/VRAM para Q8_0) en arquitecturas de microservicios.
- Limpieza de transcripciones en investigacion: el modo `clean` frente a `verbatim` permite obtener corpus limpios o fieles segun el objetivo de analisis linguistico.
- Integracion con Open WebUI o LM Studio para dictado local en el escritorio del desarrollador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta `hf-asr-leaderboard`, pero la model card no aporta metricas (WER, CER ni comparaciones numéricas) del modelo cuantizado ni del modelo base.

## Requisitos de hardware
- VRAM/RAM minima segun la card: ~0,7 GB para Q8_0; el archivo Q4_K_M requiere menos (~0,06 GB de fichero).
- Cabe en cualquier GPU de consumo, e incluso en CPU, dado el reducido tamano del modelo (456 M de parametros).
- GPU recomendadas: no disponible (el modelo no se ha disenado para GPU de datacenter concretas; cualquier RTX de generaciones recientes es sobrada).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y endpoints compatibles; la libreria declarada en el Hub es `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| ggufvault/cohere-transcribe-2.0-nano-GGUF | 456 M (card) / 83,9 M (metadatos) | No disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizacion del modelo Cohere; 8 idiomas |
| CohereLabs/cohere-transcribe-2.0-nano | 456 M | No disponible | Apache 2.0 | Pesos originales para transformers | Modelo base sin cuantizar |
| ggufvault/cohere-transcribe-2.0-nano-i1-GGUF | 456 M | No disponible | Apache 2.0 | GGUF iQuant (IQ4_NL, IQ4_XS, IQ3_M) | Mismo modelo con cuantizacion iMatrix |

No se dispone de comparaciones con modelos similares de otros autores (por ejemplo, Whisper small/medium u otras opciones de ASR de 400-500 M) en la informacion proporcionada.

## Limitaciones y advertencias
- El pipeline declarado en el Hub es `text-generation`, pese a que las etiquetas indican ASR; conviene verificar el soporte real de entrada de audio en el runtime elegido (llama.cpp y sus derivados pueden no exponer la capa de audio correctamente).
- La card del cuantizador no documenta metricas de calidad (WER/CER); la cuantizacion a Q4_K_M puede degradar la precision de transcripcion frente al modelo original.
- El corpus de calibracion es exclusivamente de texto y codigo (Bartowski v6), no de audio, lo que puede afectar a las capas acusticas.
- Existe discrepancia entre los parametros declarados en la card (456 M) y los metadatos de pesos del Hub (83.901.440); conviene contrastarlo con el modelo base.
- La plantilla Jinja declara 14 idiomas, pero la licencia y la lista oficial del repositorio solo cubren 8; el comportamiento con los idiomas no documentados no esta verificado.
- El repositorio no tiene likes y acumula pocas descargas (674); falta validacion comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base; revise la card de CohereLabs por si anade terminos adicionales.
- Riesgo de alucinacion en audio con ruido o idiomas no soportados: no hay datos sobre robustez en condiciones adversas.

## Enlaces
- Repositorio GGUF: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-GGUF
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Version iQuant: https://huggingface.co/ggufvault/cohere-transcribe-2.0-nano-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
