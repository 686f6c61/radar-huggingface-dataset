# jssaluja/fb-mms-1b-sggs-ccer-train-212022-epochs-15-test-2246-heads-base-first

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) de `facebook/mms-1b-all`, el modelo masivo de reconocimiento automatico del habla multilingue de Meta, especializado en la transcripcion de discurso de Gurbani en punyabi (`pan`). El autor, `jssaluja`, ha entrenado el modelo durante 15 epocas sobre un conjunto de datos no documentado en la model card, y publica resultados de evaluacion sobre un conjunto de prueba de 2.246 ejemplos con metricas de WER, CER, CCER y NCER.

El modelo es relevante para la comunidad de procesamiento de habla en lenguas de bajos recursos, concretamente para la transcripcion de textos religiosos sij en punyabi, un dominio con vocabulario especializado y caracteristicas acusticas particulares (recitacion cantada). Al estar construido sobre `mms-1b-all`, hereda la arquitectura wav2vec2 con adaptadores de idioma de Meta, aunque el ajuste se ha realizado sobre una unica lengua.

El repositorio ocupa 3,9 GB y se distribuye en formato safetensors con libreria transformers. La licencia es CC-BY-NC-4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (derivada de facebook/mms-1b-all) |
| Parametros totales | no disponible (recuento sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, ventana de entrada no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | punyabi (`pan`) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mms-1b-all`, un modelo wav2vec2 de aproximadamente mil millones de parametros disenado por Meta para reconocimiento del habla en mas de mil idiomas mediante adaptadores especificos por lengua. Sobre esa base, el autor ha realizado un ajuste fino supervisado para transcripcion de Gurbani en punyabi.

El entrenamiento se extendio durante 15 epocas, con una perdida de validacion (`eval/loss`) que desciende de forma monotona desde 1,1050 en la epoca 1 hasta 0,6735 en la epoca 15. La model card no documenta el numero de tokens de audio, la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de regularizacion, aumento de datos o decodificacion con modelo de lenguaje. Tampoco se registra la perdida de entrenamiento en los logs de TensorBoard subidos. El nombre del repositorio sugiere que se han entrenado 2.246 cabeceras (`heads`), aunque no se detalla su funcion exacta.

## Capacidades

- Reconocimiento automatico del habla (ASR) en punyabi, orientado a recitacion de Gurbani.
- Transcripcion de audio a texto con salida a nivel de caracter y palabra.
- Evaluacion mediante metricas WER, CER, CCER y NCER.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento ni capacidades multimodales adicionales (vision, audio generativo).
- Capacidad multilingue limitada al idioma de ajuste (`pan`), aunque la arquitectura base es multilingue.

## Casos de uso

- Transcripcion de recitaciones de Gurbani en grabaciones religiosas: el modelo convierte audio de recitacion en texto punyabi, aprovechando el ajuste especifico al dominio para reducir errores en vocabulario religioso.
- Generacion de subtitulos para videos de kirtan o discursos sij: permite obtener transcripciones alineadas temporalmente si se combina con un segmentador de audio.
- Archivado y busqueda de grabaciones historicas: transcripcion masiva de archivos de audio para indexar contenido y habilitar busqueda textual sobre el corpus.
- Aplicaciones educativas de aprendizaje de Gurbani: transcripcion de lecturas de estudiantes para comparar con el texto de referencia.
- Investigacion linguistica y de ASR en lenguas de bajos recursos: el modelo sirve como linea base para experimentos sobre adaptacion de dominio en punyabi.
- Asistencia a la accesibilidad: conversion de discurso religioso a texto para personas con discapacidad auditiva en contextos comunitarios.

## Benchmarks y rendimiento

Resultados de evaluacion sobre el conjunto de prueba de 2.246 ejemplos (porcentajes, menor es mejor):

| Epoca | Validation loss | WER | CER | CCER | NCER |
|--:|--:|--:|--:|--:|--:|
| 1 | 1,1050 | 51,57% | 16,50% | 18,71% | 11,97% |
| 5 | 0,8454 | 43,40% | 13,11% | 14,81% | 8,14% |
| 10 | 0,7411 | 40,73% | 12,07% | 13,76% | 7,34% |
| 15 | 0,6735 | 36,64% | 10,63% | 12,14% | 6,21% |

El mejor resultado publicado corresponde a la epoca 15, con WER del 36,64% y CER del 10,63%. No se han publicado comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros no esta confirmado y el repo ocupa 3,9 GB. Como referencia orientativa, un modelo wav2vec2 de ~1B parametros en precision fp16 requiere del orden de 2-3 GB de VRAM solo para pesos, mas memoria para activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamano de pesos, es plausible en GPUs con 8 GB o mas, pero no hay dato oficial.
- Opciones de despliegue: transformers (libreria declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jssaluja/fb-mms-1b-sggs-ccer-train-212022-epochs-15-test-2246-heads-base-first | no disponible (base ~1B) | no disponible | WER 36,64% (ep. 15) | cc-by-nc-4.0 | Hugging Face |
| facebook/mms-1b-all | ~1B | no disponible | no disponible en esta ficha | cc-by-nc-4.0 (segun model card base) | Hugging Face |
| Otros ajustes de MMS para punyabi | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohibido el uso comercial sin autorizacion expresa.
- WER del 36,64% en el mejor punto: tasa de error alta para produccion en dominios generales; el modelo esta especializado en Gurbani y puede degradarse fuera de ese dominio.
- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos, cobertura dialectal o riesgo de sobreajuste.
- No se registra la perdida de entrenamiento, lo que limita el diagnostico de convergencia.
- El recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- Modelo de un unico autor y con 223 descargas y 1 like: no hay evidencia de validacion externa ni mantenimiento continuado.
- Riesgo de alucinacion en transcripcion: como todo ASR, puede generar texto plausible pero incorrecto en pasajes de baja calidad acustica.
- No se documentan mecanismos de puntuacion, normalizacion de texto ni modelo de lenguaje para decodificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jssaluja/fb-mms-1b-sggs-ccer-train-212022-epochs-15-test-2246-heads-base-first
- Modelo base: https://huggingface.co/facebook/mms-1b-all
