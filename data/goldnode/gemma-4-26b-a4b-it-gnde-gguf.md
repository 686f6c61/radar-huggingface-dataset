# goldnode/gemma-4-26B-A4B-it-gnde-GGUF

## Resumen

`goldnode/gemma-4-26B-A4B-it-gnde-GGUF` es un repositorio de cuantizaciones GGUF del modelo `google/gemma-4-26B-A4B-it`, un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Google. El autor del repositorio, goldnode, publica versiones cuantizadas con un metodo propio denominado "gnde", en el que la eleccion de formatos de cuantizacion se realiza mediante medicion especifica para cada tamano de modelo en lugar de aplicar reglas fijas estandar.

El modelo base tiene 25.233.142.046 parametros totales (aproximadamente 26B) con una arquitectura MoE, lo que implica que cada token activa solo una fraccion de los parametros (la denominacion "A4B" sugiere del orden de 4B parametros activos, aunque el dato exacto no figura en la informacion disponible). Esta caracteristica permite ejecutar el modelo en GPUs de consumo con parte de los expertos en memoria del sistema, manteniendo velocidades de generacion utilizables.

La relevancia de este repositorio reside en su enfoque de cuantizacion orientado a GPUs de 12, 16 y 24 GB: los archivos publicados son mas pequenos que las cuantizaciones estandar equivalentes y, segun las mediciones del autor, conservan una mayor fidelidad respecto al modelo original en precision completa (mayor porcentaje de coincidencia en el siguiente token y menor divergencia KL).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; detalles internos no disponibles |
| Parametros totales | 25.233.142.046 (aproximadamente 26B) |
| Parametros activos | No disponible (la nomenclatura "A4B" sugiere del orden de 4B, sin confirmacion en la informacion) |
| Longitud de contexto | No disponible (las mediciones del autor se realizan con contexto de 8k) |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_M (variantes gnde) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (terminos de Gemma 4) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos (MoE) de aproximadamente 26B parametros totales. En una arquitectura MoE, cada token activa unicamente un subconjunto de los expertos, de modo que el coste computacional por token es inferior al que corresponderia a un modelo denso del mismo tamano. El autor del repositorio aprovecha esta propiedad para permitir que archivos GGUF mas grandes que la VRAM disponible se ejecuten con parte de los expertos en memoria del sistema, manteniendo un rendimiento aceptable.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones tecnicas internas del modelo. La innovacion destacable del repositorio es el metodo de cuantizacion "gnde": los formatos de cada archivo se eligen mediante medicion especifica para el modelo y el tamano objetivo, y se comparan contra el modelo en precision completa usando 120 conversaciones propias y ventanas de 512 tokens, con metricas de divergencia KL media y porcentaje de coincidencia en el siguiente token.

## Capacidades

- Generacion de texto conversacional (el modelo base es la variante "it", ajustada para instrucciones).
- Razonamiento y generacion de codigo: capacidades esperables en un modelo de su categoria, aunque no se detallan en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion.

## Casos de uso

- Ejecucion local en GPU de 16 GB: el archivo `IQ4_XS` (13,4 GB) cabe completo en una GPU de 16 GB con contexto de 8k y deja aproximadamente 1 GB para el escritorio. Segun el autor, en una RTX 5060 Ti de 16 GB genera 117 tokens por segundo y lee prompts a 3.990 tokens por segundo, frente a 94 y 2.000 del Q4_K_M estandar con parte del modelo en memoria del sistema. Es adecuado para asistentes conversacionales locales con baja latencia.
- Ejecucion en GPU de 12 GB: el archivo `IQ3_XXS` (10,7 GB) esta pensado para GPUs de 12 GB con contexto de 8k. Util para prototipado y desarrollo en equipos de gama media.
- Ejecucion en GPU de 24 GB: el archivo `Q4_K_M` (16,6 GB) ofrece la mayor fidelidad de la serie (89,0% de coincidencia en el siguiente token respecto al original) y cabe completo en GPUs de 24 GB.
- Despliegue con llama.cpp: el repositorio incluye instrucciones para `llama-server` con la opcion `--moe-cache-fit`, que activa una cache de expertos similar a la de tensrun y permite ejecutar archivos mayores que la VRAM disponible. Adecuado para servicios de inferencia autoalojados.
- Uso con Ollama y LM Studio: cualquier programa compatible con GGUF puede cargar los archivos; por ejemplo, `ollama run hf.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF:IQ4_XS`. Util para equipos de desarrollo que ya usan estas herramientas.
- Ejecucion con tensrun: la herramienta del mismo autor mantiene automaticamente en la GPU los expertos en uso, sin configuracion manual, y requiere GPU NVIDIA. Segun sus mediciones, con 8 GB de VRAM y el archivo `IQ3_XXS` se obtienen 106-116 tokens por segundo generando y 860 leyendo un prompt largo, con 16 GB de memoria de sistema.
- Evaluacion de cuantizaciones: los datos de divergencia KL y coincidencia del siguiente token permiten comparar el impacto de cada cuantizacion frente al modelo en precision completa, util para decidir que archivo desplegar segun la VRAM disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica metricas de fidelidad de la cuantizacion respecto al modelo original:

| Archivo | Tamano | Divergencia KL media | Coincidencia siguiente token | Cuantizacion estandar equivalente | Tamano estandar | KL estandar | Coincidencia estandar |
|---|---|---|---|---|---|---|---|
| gnde IQ3_XXS | 10,70 GB | 0,858 | 78,8% | IQ3_XXS | 11,33 GB | 1,326 | 73,3% |
| gnde IQ4_XS | 13,37 GB | 0,408 | 86,3% | IQ4_XS | 13,92 GB | 0,626 | 83,3% |
| gnde Q4_K_M | 16,61 GB | 0,295 | 89,0% | Q4_K_M | 16,80 GB | 0,464 | 85,3% |

Mediciones realizadas contra el modelo en precision completa sobre 120 conversaciones propias, con ventanas de 512 tokens. Los archivos estandar se generaron a partir de los mismos pesos y la misma matriz.

Rendimiento medido por el autor (RTX 5060 Ti 16 GB, Core i7-10700K, contexto 8k, 1 GB de VRAM reservado para el escritorio):

| GPU | Archivo | Generacion (tokens/s) | Lectura de prompt largo (tokens/s) |
|---|---|---|---|
| 8 GB | IQ3_XXS (con tensrun) | 106-116 | 860 |
| 12 GB | IQ4_XS (con tensrun) | 97-104 | 1.160 |
| 16 GB | Q4_K_M (con tensrun) | 95-102 | 1.590 |
| 16 GB | IQ4_XS (en llama.cpp, cabe completo) | 117 | 3.990 |

## Requisitos de hardware

- VRAM estimada para inferencia a contexto de 8k: 10,7 GB (`IQ3_XXS`), 13,2-13,4 GB (`IQ4_XS`) y aproximadamente 16,2 GB (`Q4_K_M`), segun mediciones en llama.cpp y tensrun.
- GPU recomendadas por tamano: 12 GB para `IQ3_XXS`, 16 GB para `IQ4_XS`, 24 GB para `Q4_K_M`.
- Cabe en GPU de consumo: si, en tarjetas de 12, 16 y 24 GB; el autor cita explicitamente la RTX 5060 Ti de 16 GB. Con tensrun puede ejecutarse en GPUs de 8 GB con el archivo `IQ3_XXS` y 16 GB de memoria de sistema.
- Opciones de despliegue: llama.cpp (incluido `llama-server` con `--moe-cache-fit`), Ollama, LM Studio, tensrun (requiere GPU NVIDIA) y cualquier programa compatible con GGUF.
- Latencia y throughput: 117 tokens/s generando y 3.990 tokens/s leyendo prompts con `IQ4_XS` en RTX 5060 Ti 16 GB; 95-102 tokens/s generando con `Q4_K_M` y tensrun en la misma GPU. La primera respuesta es algo mas lenta que las siguientes. En GPUs reales de 8 o 12 GB el rendimiento puede ser inferior al medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goldnode/gemma-4-26B-A4B-it-gnde-GGUF (este) | 25,2B totales (MoE) | No disponible | GGUF (IQ3_XXS, IQ4_XS, Q4_K_M) | Apache 2.0 | Hugging Face, 2.376 descargas |
| google/gemma-4-26B-A4B-it | 25,2B totales (MoE) | No disponible | Pesos originales (no detallado) | Apache 2.0 | Hugging Face (modelo base) |
| goldnode/gemma-4-12B-it-gnde-GGUF | 12B (aproximado) | No disponible | GGUF | Apache 2.0 | Hugging Face; el autor lo recomienda para GPUs de 8-12 GB |
| goldnode/gemma-4-E4B-it-gnde-GGUF | No disponible | No disponible | GGUF | Apache 2.0 | Hugging Face; recomendado para GPUs de 4-8 GB |

El autor indica que, para una GPU de 12 GB, el 26B-A4B con `IQ3_XXS` es mas capaz que el 12B con `Q4_K_M`, y que en 16 GB la opcion recomendada es el 26B-A4B con `IQ4_XS`. No se dispone de comparativas con modelos de otros fabricantes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion.
- Riesgo de alucinacion: no se detalla; es un riesgo general de los modelos de lenguaje y debe evaluarse en el caso de uso concreto.
- Limitaciones de contexto o idioma: no se especifica la longitud maxima de contexto ni los idiomas soportados. Las mediciones del autor se realizan con contexto de 8k.
- Restricciones de licencia: el modelo se distribuye bajo Apache 2.0, pero el enlace de licencia apunta a los terminos de Gemma 4 de Google; conviene revisar dichos terminos antes de un uso comercial.
- Los archivos cuantizados introducen perdida de fidelidad respecto al modelo en precision completa: incluso el `Q4_K_M` gnde coincide en el 89,0% de los siguientes tokens, lo que implica un 11% de divergencia.
- El rendimiento en GPUs reales de 8 o 12 GB puede ser inferior al medido por el autor, que uso una RTX 5060 Ti de 16 GB con parte de la memoria ocupada.
- tensrun requiere GPU NVIDIA; en otros programas debe elegirse un archivo que quepa en la VRAM disponible.
- El repositorio tiene 0 likes y 2.376 descargas; es una publicacion reciente (creada en diciembre de 2026) de un autor independiente, sin validacion externa conocida.
- Los programas seleccionan `Q4_K_M` por defecto si no se especifica etiqueta; en GPUs de 16 y 12 GB debe indicarse explicitamente `:IQ4_XS` o `:IQ3_XXS`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Terminos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta tensrun: https://github.com/goldnode/tensrun
- Repositorio relacionado (Gemma 4 12B gnde): https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
- Repositorio relacionado (Gemma 4 E4B gnde): https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
- Repositorio relacionado (Gemma 4 E2B gnde): https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
