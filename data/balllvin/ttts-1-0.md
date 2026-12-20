# balllvin/TTTS-1.0

## Resumen

TTTS-1.0 (Text to Text Speech) es un adaptador LoRA publicado por el usuario balllvin sobre el modelo base balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4, orientado a reescribir texto en inglés para que sea facil de seguir de oido cuando lo lee un modelo de voz como Kokoro. No es un modelo de texto a voz: produce texto intermedio (un guion hablado) que despues se sintetiza con un TTS externo. El repositorio pesa 0,1 GB y se distribuye en formato PEFT/LoRA, con variantes GGUF.

El problema que aborda es concreto: leer en voz alta tablas, mensajes largos o actualizaciones de chat produce resultados poco comprensibles si se leen literalmente. TTTS-1.0 reescribe esos contenidos para priorizar relaciones, cifras clave y orden de escucha, eliminando Markdown y enlaces. Su relevancia actual es de nicho pero clara: accesibilidad y consumo de informacion en movilidad, con un enfoque de bajo coste computacional al ser un adaptador sobre un modelo de 1,7B de parametros.

El autor publica ademas un benchmark propio (TTTS-Bench) con resultados por sistema, aunque los datos de arquitectura, contexto y entrenamiento del adaptador no estan detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base transformer de la familia LFM3; detalles de la arquitectura del base no disponibles |
| Parametros totales | No disponible (modelo base de referencia: LFM3 de 1,7B segun su nombre; el adaptador no declara recuento verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variante compact); el modelo base se referencia en NVFP4; no se detallan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (licencia de Liquid AI, enlazada en la model card) |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

TTTS-1.0 es un adaptador LoRA (libreria PEFT) montado sobre el modelo base balllvin/LFM3-1.7B-Abliterated-Arete-NVFP4, que a su vez deriva de la familia LFM3 de Liquid AI en una version cuantizada en NVFP4. El adaptador se distribuye en safetensors y existe una variante GGUF etiquetada como "compact". No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de entrenamiento ni si se empleo RLHF o DPO.

El autor si documenta un dataset propio, balllvin/TTTS-Bench, y describe un componente adicional denominado "desktop reader": codigo que acompana al adaptador compacto para verificar hechos, comparar filas de tablas y leer preguntas de forma literal. Este componente calcula ratios sobre datos tabulares, envia la comparacion al modelo y valida la frase devuelta contra la tabla original. El autor indica que la version raw del adaptador describia cada fila por separado y que el parser del lector se reviso tras observar fallos al tratar registros de graficos como listas.

## Capacidades

- Generacion de texto en ingles orientada a reescritura para escucha (text-to-text speech).
- Simplificacion de tablas: conversion de filas y columnas en frases con relaciones y cifras clave.
- Eliminacion de Markdown, enlaces y formato no verbal para lectura en voz alta.
- Preservacion de preguntas como preguntas en el guion resultante.
- Resumen y compactacion de mensajes largos en pasajes hablados.
- Descripcion de datos de graficos a partir de texto o JSON de graficos soportado (direccion, picos, cambios de rango).
- Integracion prevista con TTS externo (Kokoro, voz af_heart en los ejemplos).
- No dispone de tool calling, function calling, vision, audio nativo ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Lectura de actualizaciones de chat y correo en trayectos: el adaptador reescribe el mensaje en un guion claro de seguir de oido, manteniendo las preguntas como preguntas y eliminando Markdown y enlaces, que despues se sintetiza con Kokoro u otro TTS.
- Informes y paneles de datos: se envian los valores de una tabla o el JSON de un grafico y el modelo produce una frase que describe la direccion, un pico o un cambio de posicion, util para escuchar resultados de negocio sin mirar la pantalla.
- Accesibilidad para personas con discapacidad visual: integrado en un lector de pantalla, convierte contenido estructurado (tablas, listas, dashboards) en texto hablado coherente en lugar de leer celdas en secuencia.
- Mensajes largos en movilidad: el modelo divide la entrada en pasajes hablados y el audio se adjunta al mensaje original para que el oyente pueda comprobar despues un nombre o una cifra.
- Analisis rapido de resultados A/B: con el componente desktop reader, el sistema calcula ratios entre filas (por ejemplo, clics y pedidos de dos anuncios) y el adaptador redacta la comparacion, que luego se valida contra la tabla.
- Prototipado de asistentes de voz de bajo coste: al ser un adaptador LoRA sobre un base de 1,7B, puede desplegarse en entornos con recursos limitados para generar guiones hablados antes de pasar por un TTS, sin necesidad de un LLM grande.

## Benchmarks y rendimiento

El autor publica resultados en su propio benchmark (TTTS-Bench) con tres columnas: General, Listening y Unfamiliar. Un "pass" exige frases esperadas y valores numericos, formato plano y redaccion concisa; el autor advierte que las comprobaciones pueden penalizar parafraseos correctos y pasar por alto errores, y que ninguna persona evaluo los clips.

| Sistema | General | Listening | Unfamiliar |
|---|---:|---:|---:|
| Arete Q4 | 13/32 | 7/24 | 13/24 |
| BS 0.5 Tiny | 12/32 | 4/24 | — |
| Qwen4 35B | 25/32 | 12/24 | — |
| Muse Ember 1.1 | 27/32 | 9/24 | — |
| Beta | 23/32 | 22/24 | 18/24 |
| TTTS-1.0 | 27/32 | 22/24 | 17/24 |
| TTTS-1.0 compact | 23/32 | 23/24 | 18/24 |
| TTTS-1.0 reader | 30/32 | 14/24 | 21/24 |
| TTTS-1.0 desktop | 30/32 | 23/24 | 22/24 |

El autor recomienda el "desktop reader" para un boton Listen, ya que combina el adaptador compacto con codigo de verificacion de hechos, comparacion de filas y lectura literal de preguntas. Los resultados de desktop incluyen correcciones del parser y son resultados de desarrollo. En la comparacion con la version beta, el adaptador raw gano cuatro casos generales, empató en listening y perdio en unfamiliar (17/24 frente a 18/24). No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio del adaptador ocupa 0,1 GB y el modelo base de referencia es de 1,7B de parametros, por lo que la inferencia depende del base y de su cuantizacion (NVFP4 en el base referenciado, GGUF en la variante compact).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del base (1,7B) es previsible que quepa en GPU de consumo, pero no hay datos del autor que lo confirmen.
- Opciones de despliegue: PEFT (libreria declarada) y GGUF (variante compact), lo que permite inferencia con llama.cpp o similares; no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card incluye comparaciones dentro de TTTS-Bench con sistemas de distinto tamano, sin detallar parametros ni contexto de cada uno.

| Sistema | General | Listening | Unfamiliar | Parametros | Licencia |
|---|---:|---:|---:|---|---|
| TTTS-1.0 desktop | 30/32 | 23/24 | 22/24 | adaptador sobre base 1,7B | lfm1.0 |
| TTTS-1.0 | 27/32 | 22/24 | 17/24 | adaptador sobre base 1,7B | lfm1.0 |
| Qwen4 35B | 25/32 | 12/24 | — | 35B (segun nombre) | no disponible |
| Muse Ember 1.1 | 27/32 | 9/24 | — | no disponible | no disponible |
| Arete Q4 | 13/32 | 7/24 | 13/24 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los sistemas comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- No puede ver capturas de pantalla, comprobar informacion en vivo ni determinar si un resultado A/B es estadisticamente significativo.
- El adaptador raw describia cada fila de una tabla por separado; se requiere el componente desktop reader para comparaciones entre filas y verificacion de hechos.
- Las comprobaciones del benchmark pueden penalizar parafraseos correctos y no detectar todos los errores; no hubo evaluacion humana de los clips.
- Los resultados de "desktop" son resultados de desarrollo con correcciones del parser aplicadas.
- La licencia lfm1.0 (Liquid AI) impone condiciones que deben revisarse antes de uso comercial; la model card la marca como "other".
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- El modelo base lleva el sufijo "Abliterated", lo que implica modificaciones sobre el modelo original cuyas implicaciones no se detallan.
- Riesgo de alucinacion en la descripcion de datos: el propio autor indica que el modelo no puede establecer significancia estadistica y que el lector valida las frases contra la tabla, lo que sugiere que sin esa validacion pueden aparecer errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/balllvin/TTTS-1.0
- Dataset de benchmark: https://huggingface.co/datasets/balllvin/TTTS-Bench
- Visor del benchmark (listening): https://huggingface.co/datasets/balllvin/TTTS-Bench/viewer/listening/test
- Demo en video: https://huggingface.co/balllvin/TTTS-1.0/resolve/main/media/TTTS-1.0.mp4
- Subtitulos de la demo: https://huggingface.co/balllvin/TTTS-1.0/resolve/main/media/TTTS-1.0.srt
- Transcripcion de la demo: https://huggingface.co/balllvin/TTTS-1.0/blob/main/media/TTTS-1.0.json
- Mensaje de ejemplo: https://huggingface.co/balllvin/TTTS-1.0/resolve/main/media/message.md
- Rama beta: https://huggingface.co/balllvin/TTTS-1.0/tree/beta
- Licencia LFM: https://www.liquid.ai/lfm-license
