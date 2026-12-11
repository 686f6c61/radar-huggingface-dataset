# 17slever17/Drama-3-RU-EN-17B-104E-NVFP4

## Resumen

Drama-3-RU-EN-17B-104E-NVFP4 es una variante derivada, no oficial, de Fish Audio Drama 3, un modelo de sintesis de voz (text-to-speech) con clonacion de voz y generacion de habla emocional. La desarrolla el usuario 17slever17 y aplica una poda adaptativa de expertos sobre la arquitectura MoE original, reduciendo los 256 expertos enrutados por capa a un rango de 32 a 208 (104 de media), lo que rebaja el modelo de 35,90B a 16,76B parametros antes de la conversion a cabecera compacta. El objetivo es permitir inferencia local en una unica GPU de 16 GB.

El modelo esta especializado en ruso e ingles, incluyendo cambio de codigo (code-switching) entre ambos idiomas, y conserva las capacidades de clonacion de voz a partir de audio de referencia, control emocional mediante instrucciones inline y generacion de habla a 44,1 kHz con 10 codebooks de audio. Se distribuye en formato GGUF con cuantizacion mixta NVFP4 y un tamano de fichero de 10,71 GiB (11,50 GB), lo que lo hace desplegable en hardware de consumo.

La relevancia actual reside en que demuestra una via practica para comprimir un modelo TTS basado en MoE de gran tamano sin reentrenamiento, manteniendo la calidad perceptual en ruso, ingles y habla emocional. La seleccion de expertos se calibra de forma separada por idioma, cambio de codigo, habla emocional e instrucciones de audio inline, lo que diferencia esta poda de una eliminacion uniforme de expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con poda adaptativa de expertos (MAEP-HOPE), backbone de 40 capas, 10 codebooks de audio |
| Parametros totales | 16,76B (antes de conversion a cabecera compacta); 16,25B en el GGUF exportado |
| Parametros activos | 8 expertos enrutados por token (sobre 104 de media por capa) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 mixta (GGUF); el modelo base se distribuye en FP8 |
| Idiomas soportados | Ruso (ru), ingles (en), incluido cambio de codigo ru-en |
| Licencia | fish-audio-community-license (licencia de comunidad de Fish Audio) |
| Formato de pesos | GGUF (10,71 GiB / 11,50 GB) |

## Arquitectura y entrenamiento

El modelo base Drama 3 es un transformer MoE con 40 capas de backbone y 256 expertos enrutados por capa (10.240 en total), de los que 8 se activan por token. La salida de audio se genera mediante 10 codebooks a 44,1 kHz y un decodificador DAC FP16 separado. Esta variante aplica una estrategia de poda denominada MAEP-HOPE, que combina importancia REAP con calibracion por modalidad e idioma: los presupuestos de expertos por capa van de 32 a 208, con una media de 104, y la seleccion se ajusta de forma independiente para ruso, ingles, cambio de codigo, habla emocional e instrucciones de audio inline. El resultado son 4.160 expertos enrutados totales frente a los 10.240 originales.

La poda y la cuantizacion se realizaron sin fine-tuning posterior. El GGUF emplea una cabecera de salida compacta solo para habla, conservando las filas originales de EOS y 4.096 tokens de audio semantico. Los recuentos de parametros excluyen el codec de audio externo y las escalas de cuantizacion. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con salida a 44,1 kHz y 10 codebooks de audio.
- Clonacion de voz condicionada por audio de referencia y su transcripcion, con codigos VQ de referencia codificados en FP32.
- Generacion de habla emocional controlable mediante instrucciones inline entre corchetes (por ejemplo, tono susurrante, risa, sorpresa).
- Soporte de cambio de codigo ruso-ingles dentro de una misma emision.
- Instrucciones de audio inline para modular prosodia y emocion.
- Capacidades multilingues limitadas a ruso e ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada general ni modo de razonamiento explicito.

## Casos de uso

- Doblaje y localizacion ru-en: el modelo puede generar voces clonadas que alternan ruso e ingles en una misma frase, adecuado para contenido audiovisual bilingue o subtitulado con voz.
- Audiolibros y narracion emocional: las instrucciones inline permiten marcar emociones (susurro, risa, sorpresa) por segmento, lo que facilita narraciones expresivas con una sola pasada.
- Asistentes de voz locales: al caber en una GPU de 16 GB, permite desplegar un TTS de calidad en estaciones de trabajo sin conexion, con clonacion de la voz del usuario a partir de una muestra corta.
- Prototipado de personajes y videojuegos: la clonacion de referencia y el control emocional permiten generar dialogos de personajes con voces consistentes y variaciones emocionales por escena.
- Accesibilidad y lectura de textos: conversion de documentos largos a voz con la voz clonada del propio usuario, util para personas con dificultades de lectura.
- Evaluacion e investigacion en compresion de modelos TTS: sirve como caso de estudio de poda adaptativa de expertos sin reentrenamiento, comparando la salida FP8 original con la variante NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye comparaciones de audio cualitativas entre el modelo FP8 original y esta variante podada para ruso femenino emocional, ruso masculino neutro, ingles femenino emocional y cambio de codigo ru-en, pero no reporta metricas objetivas como MOS, WER ni similitud de hablante.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12-14 GB considerando el GGUF de 11,50 GB mas el decodificador DAC FP16 separado y overhead de runtime.
- Disenado explicitamente para una unica GPU de 16 GB.
- GPU recomendadas: RTX 4080, RTX 4090, RTX 5080/5090, A100, H100; cualquier GPU con al menos 16 GB de VRAM y soporte de NVFP4 o cuantizacion GGUF equivalente.
- Cabe en GPU de consumo de gama alta con 16 GB o mas; no se garantiza en GPUs de 12 GB o menos.
- Opciones de despliegue: runtimes compatibles con GGUF y NVFP4; no se especifican en la model card (no disponible la lista concreta de vLLM, llama.cpp u Ollama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Expertos enrutados | Idiomas | Formato | Licencia |
|---|---|---|---|---|---|
| Drama-3-RU-EN-17B-104E-NVFP4 | 16,76B (16,25B en GGUF) | 104 de media por capa (32-208) | ru, en | GGUF NVFP4 mixta | fish-audio-community-license |
| Fish Audio Drama 3 (original) | 35,90B | 256 por capa | no disponible en la informacion | FP8 | fish-audio-community-license |
| Otros modelos TTS open source de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion principal disponible es con el modelo base original: esta variante reduce los parametros a menos de la mitad y el numero de expertos enrutados de 10.240 a 4.160, a cambio de una posible perdida de calidad no cuantificada objetivamente.

## Limitaciones y advertencias

- Es una derivacion no oficial; no cuenta con el respaldo de Fish Audio y puede divergir del comportamiento del modelo base.
- La poda se realizo sin fine-tuning, por lo que puede degradar la calidad en dominios o idiomas no cubiertos por la calibracion (fuera de ruso, ingles y cambio de codigo).
- Solo soporta ruso e ingles; otros idiomas no estan garantizados.
- Riesgo de alucinacion acustica, artefactos y perdida de naturalidad en emociones o prosodias poco representadas en la calibracion.
- La licencia fish-audio-community-license impone restricciones de uso comercial; es necesario revisar el fichero LICENSE antes de cualquier despliegue productivo.
- Los audios de demostracion con referencia de Expresso estan bajo CC BY-NC 4.0 y son solo para evaluacion no comercial; los de Dialogs estan bajo Dialogs OpenRAIL con restricciones de uso.
- La clonacion de voz plantea riesgos de suplantacion y uso indebido; se requiere consentimiento explicito de la persona cuya voz se clona.
- No se dispone de datos sobre contexto maximo, latencia ni benchmarks objetivos, lo que limita la evaluacion previa a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/17slever17/Drama-3-RU-EN-17B-104E-NVFP4
- Modelo base Fish Audio Drama 3: https://huggingface.co/fishaudio/drama-3
- Dataset Dialogs (Langswap): https://huggingface.co/datasets/langswap/dialogs-ru-emotional-conversations
- Dataset Expresso (Meta AI Research): https://speechbot.github.io/expresso/
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Licencia Dialogs OpenRAIL (referencia en el repo): samples/LICENSE_Dialogs.md
