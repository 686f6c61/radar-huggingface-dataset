# Anyways03/indic-transcribe-core-fp16

## Resumen

Indic-Transcribe Core (half precision) es una conversión a precisión float16 del modelo bodhan-ai/indic-transcribe-core, desarrollado por Bodhan AI y AI4Bharat a partir de nvidia/canary-1b-v2. Se trata de un modelo de reconocimiento automático del habla (ASR) especializado en lenguas índicas, con 1.222.553.584 parámetros y una arquitectura derivada de NVIDIA Canary. El único cambio respecto al original es la precisión de almacenamiento de los pesos (float32 a float16), lo que reduce a la mitad el tamaño de descarga sin alterar código, tokenizador ni configuración.

La relevancia de esta variante radica en su empaquetado práctico: el repositorio ocupa 2,4 GB y está pensado para integrarse en la aplicación de escritorio Indian Transcriber Pro. Cubre quince idiomas, entre ellos asamés, bengalí, guyaratí, hindi, canarés, malabar, maratí, nepalí, oriya, panyabí, sánscrito, tamil, telugu, urdu e inglés, lo que lo convierte en una pieza útil para transcripción multilingüe en el subcontinente indio.

El modelo se distribuye bajo la Indic Open Model License v1.0, mientras que el modelo base subyacente (nvidia/canary-1b-v2) está licenciado bajo CC-BY-4.0. Su pipeline declarado es automatic-speech-recognition, aunque las etiquetas del repositorio incluyen también feature-extraction y el tag indic_canary, lo que sugiere un uso orientado a la extracción de representaciones y transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de NVIDIA Canary (tag indic_canary); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.222.553.584 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos almacenados en float16; otras cuantizaciones no disponibles |
| Idiomas soportados | as, bn, en, gu, hi, kn, ml, mr, ne, or, pa, sa, ta, te, ur |
| Licencia | Indic Open Model License v1.0 (modelo base: CC-BY-4.0) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de que deriva de nvidia/canary-1b-v2 y que el repositorio incluye el tag indic_canary. Canary es una familia de modelos ASR de NVIDIA; en esta variante el autor solo ha modificado la precision de almacenamiento de los pesos de float32 a float16, manteniendo intactos el codigo, el tokenizador y los ficheros de configuracion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de la propia conversion a media precision. El autor indica que en grabaciones de prueba la salida fue identica a la del modelo original, lo que respalda la fidelidad de la conversion fp16.

## Capacidades

- Reconocimiento automatico del habla (ASR) en quince idiomas: asamés, bengalí, inglés, guyaratí, hindi, canarés, malabar, maratí, nepalí, oriya, panyabí, sánscrito, tamil, telugu y urdu.
- Extraccion de caracteristicas (feature-extraction) segun las etiquetas del repositorio.
- Transcripcion multilingue dentro de la familia de lenguas indicas.
- Integracion con la libreria transformers y el pipeline automatic-speech-recognition.
- Uso previsto en la aplicacion de escritorio Indian Transcriber Pro.
- Soporte de tool calling, agentes, vision o audio mas alla del ASR: no disponible en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y entrevistas en hindi o bengalí: el modelo puede convertir audio a texto en lenguas indicas, adecuado para equipos que operan en el subcontinente.
- Subtitulado de contenido audiovisual multilingue: permite generar subtitulos en tamil, telugu o maratí a partir de pistas de audio.
- Aplicaciones de escritorio de dictado: su tamano contenido (2,4 GB en fp16) facilita el empaquetado dentro de Indian Transcriber Pro y herramientas similares.
- Archivado y busqueda de grabaciones: la transcripcion permite indexar audio historico en sánscrito, nepalí u oriya para busqueda textual.
- Atencion al cliente en centros de contacto regionales: transcripcion de llamadas en guyaratí o panyabí para analitica y control de calidad.
- Investigacion linguistica: generacion de corpus transcritos en lenguas con pocos recursos digitales, aprovechando la cobertura de quince idiomas.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en comunidades indicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.222.553.584 parametros en float16, los pesos ocupan aproximadamente 2,4 GB; el consumo total depende del framework y del tamano de los audios de entrada.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cabe en GPUs de consumo con al menos 4-6 GB de VRAM.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060 o superiores, aunque no se confirma en la informacion proporcionada.
- Opciones de despliegue: transformers es la libreria declarada; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Anyways03/indic-transcribe-core-fp16 | 1.222.553.584 | No disponible | Indic Open Model License v1.0 | Hugging Face |
| bodhan-ai/indic-transcribe-core | No disponible en la informacion | No disponible | Indic Open Model License v1.0 | Hugging Face |
| nvidia/canary-1b-v2 | No disponible en la informacion | No disponible | CC-BY-4.0 | Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento para contrastar.

## Limitaciones y advertencias

- La informacion sobre sesgos conocidos no esta disponible en la documentacion proporcionada.
- Riesgo de alucinacion: no documentado; en ASR el riesgo se manifiesta como transcripciones erroneas o inventadas en audio ruidoso.
- Cobertura limitada a las quince lenguas listadas; otras lenguas no estan soportadas segun la informacion disponible.
- La licencia Indic Open Model License v1.0 es distinta de las licencias permisivas habituales; debe revisarse el texto completo antes de uso comercial.
- El modelo base nvidia/canary-1b-v2 esta bajo CC-BY-4.0, lo que puede imponer obligaciones de atribucion adicionales.
- Al ser una conversion fp16 no validada de forma exhaustiva mas alla de "grabaciones de prueba", conviene verificar la calidad en el dominio concreto de produccion.
- No se documentan limitaciones de longitud de contexto ni de duracion maxima de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Anyways03/indic-transcribe-core-fp16
- Modelo original: https://huggingface.co/bodhan-ai/indic-transcribe-core
- Modelo base de NVIDIA: https://huggingface.co/nvidia/canary-1b-v2
- Texto completo de la licencia: https://huggingface.co/Anyways03/indic-transcribe-core-fp16/blob/main/Bodhan_AI_Open_Model_License.md
- Resumen en lenguaje llano de la licencia: indic-open-license.md (en el repositorio)
