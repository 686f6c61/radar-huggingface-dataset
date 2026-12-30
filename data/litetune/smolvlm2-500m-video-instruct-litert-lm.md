# litetune/smolvlm2-500m-video-instruct-litert-lm

## Resumen

Este repositorio contiene una conversion cuantizada de HuggingFaceTB/SmolVLM2-500M-Video-Instruct para el runtime LiteRT-LM (version 0.21.0), preparada por litetune 0.13.1. SmolVLM2-500M-Video-Instruct es un modelo multimodal ligero de Hugging Face construido sobre la arquitectura Idefics3, con codificador de vision SigLIP y un backbone de lenguaje SmolLM2, que recibe imagenes, video y texto y responde en texto. La relevancia de esta ficha esta en el formato de despliegue: empaquetado en bundles `.litertlm` listos para inferencia en CPU en dispositivos (on-device), sin necesidad de GPUs ni de infraestructura servida.

El paquete se ofrece en dos variantes cuantizadas: `int8/` (523.563.360 bytes, receta `dynamic_wi8_afp32`) e `int4/` (337.195.360 bytes, receta `dynamic_wi4b32_afp32` con GPTQ). Ambas incluyen el codificador de vision y la plantilla de chat dentro del propio bundle. El modelo base tiene 500 millones de parametros y una ventana de contexto que la informacion disponible no detalla; la conversion se valido unicamente con imagenes sueltas, no con video.

En una prueba de respuesta a preguntas sobre 500 fotos de VizWiz, `int8/` obtuvo 14,4% de exactitud frente al 14,2% del original en float32 (diferencia no significativa) y `int4/` obtuvo 19,0%, una mejora clara de 4,8 puntos. Esos numeros miden la fidelidad de la conversion, no el rendimiento del modelo como benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Idefics3 con codificador de vision SigLIP y backbone de lenguaje SmolLM2 |
| Parametros totales | 500M (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (`dynamic_wi8_afp32`) e int4 con GPTQ (`dynamic_wi4b32_afp32`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM); no se ofrecen safetensors ni GGUF en este repositorio |
| Tamano del bundle | 523.563.360 bytes (int8) y 337.195.360 bytes (int4) |
| Revision del modelo base | `4cde9d20` |
| Runtime probado | LiteRT-LM 0.21.0, backend CPU |
| Tamano del repo | 0,9 GB |

## Arquitectura y entrenamiento

El modelo base SmolVLM2-500M-Video-Instruct sigue el diseno Idefics3: un codificador de vision SigLIP procesa las imagenes y un modelo de lenguaje SmolLM2 genera la respuesta textual, con la plantilla de chat incluida en el formato LiteRT-LM. El modelo se presenta como multimodal de imagen, video y texto, aunque la conversion de este repositorio solo se construyo y verifico para entradas de imagen.

No se dispone de datos sobre el corpus de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) mas alla de la informacion de la model card original. La innovacion tecnica de este repositorio no esta en el entrenamiento, sino en el empaquetado: cuantizacion de pesos y activaciones a int8 e int4 con GPTQ, integracion del codificador de vision y de la plantilla de chat en un unico archivo `.litertlm`, y validacion automatica con `litetune verify`, que comprueba que el archivo responde (sin respuestas vacias, repetidas ni de tokens especiales) y que el runtime y el original generan los mismos tokens de prompt alrededor de la imagen.

## Capacidades

- Generacion de texto condicionada por imagen: descripcion, respuesta a preguntas y lectura de contenido visual.
- Entrada de video: el modelo base la anuncia, pero la conversion de este repositorio no fue convertida ni comprobada para video.
- Conversacion multiturno mediante `engine.create_conversation()`, con la plantilla de chat incluida en el bundle.
- Inferencia en dispositivo (on-device) sobre CPU sin GPU dedicada.
- Respuestas cortas guiadas por instruccion (por ejemplo, "Answer in a few words").
- No se documenta soporte de tool calling, function calling, modo thinking ni agentes.
- No se documenta soporte de audio ni de generacion de imagen.

## Casos de uso

- Asistente de accesibilidad en movil: el bundle int4 de 337 MB se ejecuta en CPU de un dispositivo y puede responder preguntas sobre una foto tomada por el usuario; es el mismo escenario que evalua la prueba de VizWiz del autor.
- Etiquetado de imagenes en aplicaciones sin conectividad: clasificacion o descripcion breve de fotos localmente, sin enviar datos a un servidor, aprovechando que el bundle incluye el codificador de vision.
- Aplicaciones Android, iOS, web o Flutter: el propio autor documenta el uso de los archivos `.litertlm` en apps mediante LiteRT-LM, lo que permite integrar capacidades visuales sin servicio de backend.
- Asistencia en escaneo de documentos: extraccion de texto y datos breves de una fotografia en un portatil con CPU, dado el tamano reducido del int8 (524 MB).
- Soporte en campo o entornos aislados: consultas sobre imagenes de equipos o productos en dispositivos con recursos limitados, con latencia determinada por la CPU local.
- Prototipado rapido de pipelines imagen-texto: usar el bundle como referencia cuantizada para comparar con el original en Transformers antes de entrenar un ajuste propio con litetune.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica medicion es una prueba de fidelidad de la conversion sobre 500 fotos del conjunto de validacion de VizWiz, con pregunta y respuesta literal:

| Archivo | Receta | Exactitud | Cambio vs. original | Intervalo 95% (original − archivo) | Diferencia clara |
|---|---|---|---|---|---|
| Original (float32) | — | 14,2% | — | — | — |
| `int8/` | `dynamic_wi8_afp32` | 14,4% | +0,2 puntos | -0,0020 ±0,0218 | no |
| `int4/` | `dynamic_wi4b32_afp32`, GPTQ | 19,0% | +4,8 puntos | -0,0480 ±0,0272 | si |

La prueba mide si la conversion altera las respuestas, no el rendimiento del modelo como benchmark; el propio autor senala que el original no esta ajustado a esta tarea. El intervalo se calcula con McNemar a partir de las respuestas emparejadas; una diferencia es clara cuando el intervalo excluye el cero.

## Requisitos de hardware

- Inferencia solo en CPU: el runtime probado es LiteRT-LM 0.21.0 con `Backend.CPU()` y `vision_backend=litert_lm.Backend.CPU()`; sin `vision_backend` el motor rechaza los mensajes con imagen.
- VRAM no necesaria: los bundles estan disenados para ejecucion en CPU en dispositivo.
- Tamano en disco: 524 MB (`int8/`) y 337 MB (`int4/`).
- Hardware probado: CPU de un Apple M5 Pro Mac, con todos los bundles `int*`.
- GPUs recomendadas: no disponible; la informacion no detalla GPU, solo CPU.
- Opciones de despliegue: LiteRT-LM 0.21.0 como runtime principal; litetune para conversion y verificacion; el autor enlaza instrucciones para usar los archivos en apps Android, iOS, web y Flutter.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La informacion disponible no incluye comparativas con modelos de la misma categoria (mismo tamano o misma tarea) mas alla de los dos archivos cuantizados entre si.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad en la informacion |
|---|---|---|---|---|---|
| SmolVLM2-500M-Video-Instruct original (float32) | 500M | no disponible | 14,2% en la prueba VizWiz del autor | Apache 2.0 | Hugging Face, Transformers |
| Bundle `int8/` | 500M (cuantizado a int8) | no disponible | 14,4% en la misma prueba | Apache 2.0 | Este repositorio, 524 MB |
| Bundle `int4/` | 500M (cuantizado a int4, GPTQ) | no disponible | 19,0% en la misma prueba | Apache 2.0 | Este repositorio, 337 MB |

Otras alternativas de modelos pequenos imagen-texto: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion solo se construyo y comprobo con imagenes sueltas; el autor indica expresamente que la entrada de video no fue convertida ni verificada, pese al nombre del modelo base.
- La exactitud absoluta en la prueba VizWiz es baja (14,2% el original, 19,0% el int4): el modelo no esta ajustado a tareas de respuesta breve sobre fotos y no debe usarse como sistema de calidad alta sin evaluacion propia.
- Las mejoras del int4 (+4,8 puntos) se miden en una unica prueba de 500 imagenes; pueden no generalizar a otros dominios.
- El orden importa en las conversaciones: hay que colocar la imagen primero y despues la pregunta, tal como se hizo en la prueba de calidad.
- Riesgo de alucinacion: no se documenta en la informacion disponible, pero el modelo base es de 500M parametros y responde con texto generado, por lo que conviene supervisar sus salidas en produccion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; el modelo no tiene soporte multilingue declarado en esta ficha.
- Licencia Apache 2.0: permite uso comercial, pero los archivos son versiones modificadas (convertidas y cuantizadas) del modelo base y debe conservarse la licencia original.
- Requiere LiteRT-LM 0.21.0 y el backend de vision explicitamente activado; una configuracion incorrecta hace que el motor rechace los mensajes con imagen.
- El repositorio no incluye pesos en safetensors ni GGUF; su uso esta limitado a entornos compatibles con LiteRT-LM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litetune/smolvlm2-500m-video-instruct-litert-lm
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Ficha del modelo en litetune.dev: https://litetune.dev/models/smolvlm2-500m
- Mediciones de litetune: https://litetune.dev/measurements#three-picture-models-lfm25-vl-450m-smolvlm2-500m-and-internvl3-1b
- Mediciones de SmolVLM2-500M en imagenes de judias: https://litetune.dev/measurements#smolvlm2-500m-on-beans-pictures
- Repositorio litetune en GitHub: https://github.com/DenisovAV/litetune
- Uso de los archivos en apps: https://github.com/DenisovAV/litetune/blob/main/docs/apps.md
- Metodologia de verificacion: https://github.com/DenisovAV/litetune/blob/main/docs/verify.md
- Sitio de litetune: https://litetune.dev
