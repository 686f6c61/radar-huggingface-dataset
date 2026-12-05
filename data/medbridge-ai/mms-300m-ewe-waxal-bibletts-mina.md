# medbridge-ai/mms-300m-ewe-waxal-bibletts-mina

## Resumen

El modelo `medbridge-ai/mms-300m-ewe-waxal-bibletts-mina` es un sistema de reconocimiento automatico del habla (ASR) desarrollado por medbridge-ai, un ajuste fino del modelo base MMS-300M de Meta sobre datos de la lengua ewe (tambien conocida como ewe, hablada en Ghana y Togo). El modelo resuelve la transcripcion de audio a texto en una lengua de bajos recursos, un caso de uso donde los sistemas ASR comerciales suelen fallar por falta de datos de entrenamiento.

Se trata de un modelo basado en la arquitectura wav2vec2 con aproximadamente 315 millones de parametros, disenado especificamente para la transcripcion de voz en ewe. El ajuste fino combina tres fuentes de datos: el corpus Nuƒo WAXAL, BibleTTS y Common Voice Mina Ewe, lo que le permite cubrir vocabulario religioso, comun y de dominio general.

El modelo es relevante porque aborda la brecha de cobertura linguistica en tecnologia del habla: el ewe cuenta con pocos recursos digitales y practicamente ningun sistema ASR de calidad disponible publicamente. Alcanza un WER del 43,33% en bruto (38,53% sin puntuacion) sobre un conjunto de test fijo de 1443 enunciados, con particion entre hablantes vistos y no vistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (MMS-300M) |
| Parametros totales | 315.542.245 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ewe (ee) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura wav2vec2 de MMS-300M (Massively Multilingual Speech), un modelo preentrenado por Meta con representaciones auto-supervisadas de audio. El ajuste fino se realizo sobre tres corpus: Nuƒo WAXAL, BibleTTS y Common Voice Mina Ewe. La combinacion de datos religiosos (BibleTTS), corpus comunitario (Common Voice) y el conjunto WAXAL proporciona diversidad de dominio y de hablantes.

La evaluacion se realizo sobre un conjunto de test fijo de 1443 enunciados del corpus WAXAL (`test_full`), particionado en hablantes vistos (`test_seen`, 37 hablantes) y hablantes estrictamente disjuntos (`test_unseen`, 18 hablantes). El resultado reportado es un WER del 43,33% en bruto y del 38,53% sin puntuacion. No se dispone de informacion sobre el numero de tokens de audio de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en ASR).

## Capacidades

- Reconocimiento automatico del habla (audio a texto) en lengua ewe.
- Transcripcion de audio de dominio religioso (BibleTTS) y de dominio general (Common Voice, WAXAL).
- Manejo de hablantes no vistos en entrenamiento (evaluacion speaker-disjoint).
- Salida de texto sin puntuacion (el modelo reporta metricas con y sin puntuacion).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio generativo ni modo thinking.
- Capacidad multilingue limitada exclusivamente al ewe.

## Casos de uso

- Transcripcion de sermones y textos religiosos en ewe: el modelo se entreno con BibleTTS, por lo que es adecuado para transcribir grabaciones de lecturas biblicas y predicaciones con vocabulario especializado.
- Digitalizacion de archivos orales comunitarios: permite convertir grabaciones de historia oral, entrevistas y tradicion oral en ewe a texto buscable, facilitando su preservacion y consulta.
- Subtitulado automatico de contenido audiovisual en ewe: util para medios de comunicacion locales que necesiten generar subtitulos en esta lengua para videos y programas.
- Investigacion linguistica: los linguistas pueden transcribir corpus orales extensos en ewe para analisis fonetico, morfologico y lexico sin transcripcion manual.
- Atencion ciudadana en zonas ewehablantes: integracion en sistemas de transcripcion de llamadas o mensajes de voz para servicios publicos en Ghana y Togo.
- Creacion de datasets etiquetados: el modelo puede pre-anotar audio en ewe para acelerar la construccion de corpus ASR de mayor calidad mediante revision humana.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en comunidades ewehablantes.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WER bruto (test_full, 1443 enunciados) | 43,33% |
| WER sin puntuacion | 38,53% |
| Particion test_seen (37 hablantes) | no disponible |
| Particion test_unseen (18 hablantes) | no disponible |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB (tamano del repo en safetensors).
- VRAM estimada en fp16: aproximadamente 0,7 GB.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; para alto throughput se recomienda A100 o H100 con procesamiento por lotes.
- Opciones de despliegue: transformers (Pipeline de ASR), vLLM no aplica (no es un modelo generativo de texto), llama.cpp no aplica; se puede usar con la libreria transformers de Hugging Face y con servidores de inferencia compatibles con wav2vec2.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (ewe) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medbridge-ai/mms-300m-ewe-waxal-bibletts-mina | 315M | no disponible | 43,33% (bruto) | no disponible | Hugging Face |
| facebook/mms-300m (base) | 315M | no disponible | no disponible | CC-BY-NC 4.0 | Hugging Face |
| whisper-large-v3 | 1550M | 30 s audio | no disponible para ewe | MIT | Hugging Face |

La comparativa con alternativas especificas para ewe no esta disponible en la informacion proporcionada. El modelo base MMS-300M de Meta es el referente directo, pero no se han publicado sus resultados en ewe en esta ficha.

## Limitaciones y advertencias

- El WER del 43,33% es elevado para estandares de produccion; se recomienda revision humana en aplicaciones criticas.
- El modelo solo soporta ewe; no es multilingue ni transferible a otras lenguas sin reentrenamiento.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial; es imprescindible contactar con el autor antes de desplegarlo en produccion.
- El rendimiento en hablantes no vistos (`test_unseen`) no se detalla por separado en la informacion disponible, lo que limita la evaluacion de su robustez real.
- Riesgo de alucinacion en ASR: el modelo puede generar transcripciones plausibles pero incorrectas en audio con ruido, acentos no representados o vocabulario fuera del dominio de entrenamiento.
- El sesgo hacia dominios religiosos (BibleTTS) puede degradar el rendimiento en conversacion espontanea o vocabulario tecnico.
- No se dispone de informacion sobre sesgos demograficos por genero, edad o region.
- El modelo no genera puntuacion de forma fiable (de ahi la metrica separada sin puntuacion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medbridge-ai/mms-300m-ewe-waxal-bibletts-mina
- Dataset de evaluacion: https://huggingface.co/datasets/medbridge-ai/Nufo
- Modelo base MMS-300M (Meta): https://huggingface.co/facebook/mms-300m
- Paper de MMS (Massively Multilingual Speech): https://arxiv.org/abs/2305.13516
