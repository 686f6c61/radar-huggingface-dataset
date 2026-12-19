# goldnode/gemma-4-E4B-it-gnde-GGUF

## Resumen

`goldnode/gemma-4-E4B-it-gnde-GGUF` es un repositorio de cuantizaciones GGUF del modelo `google/gemma-4-E4B-it`, publicado por el usuario goldnode. No se trata de un modelo nuevo ni de un fine-tune: son pesos cuantizados del modelo instructivo de la familia Gemma 4 de Google, con un metodo de cuantizacion propio denominado "gnde" que busca reducir el tamano de fichero manteniendo una mayor fidelidad al modelo original que las cuantizaciones estandar con el mismo nombre.

El modelo base tiene 7.518.069.290 parametros segun los metadatos del Hub y el repositorio ocupa 8,7 GB. Se distribuyen dos ficheros: `IQ3_XXS` (3,33 GB) y `Q4_K_M` (5,31 GB), pensados para tarjetas graficas de 4 GB y de 6-8 GB respectivamente. La relevancia practica esta en el metodo: segun las mediciones del autor, el `Q4_K_M` gnde alcanza un 97,4% de coincidencia en el siguiente token con el modelo original frente al 92,7% del `Q4_K_M` estandar, con una divergencia KL media de 0,0066 frente a 0,052.

La licencia declarada es Apache 2.0, con enlace a los terminos de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; no se detalla en la informacion proporcionada) |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor mide y recomienda configuraciones con contexto de 8k) |
| Tipos de cuantizacion | IQ3_XXS, Q4_K_M (cuantizaciones gnde) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (terminos de licencia de Gemma 4) |
| Formato de pesos | GGUF |
| Tamano del repo | 8,7 GB |
| Modelo base | google/gemma-4-E4B-it |
| Libreria | gguf |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base `google/gemma-4-E4B-it` ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico documentado es que se trata de un modelo de generacion de texto de la familia Gemma 4 en su variante instructiva ("it") y de tamano E4B, con 7.518.069.290 parametros.

El trabajo tecnico especifico de este repositorio es la cuantizacion. El autor indica que los formatos de cada fichero se eligen por medicion para ese modelo y ese tamano, en lugar de aplicar las reglas fijas estandar. La matriz de importancia (`gemma-4-E4B-it-gnde.imatrix.gguf`) se construyo a partir de los primeros 600 KB de WikiText-103 (Merity et al., CC BY-SA 4.0). Las mediciones de fidelidad se realizaron contra el modelo en precision completa sobre 120 conversaciones propias del modelo, con ventanas de 512 tokens, comparando con ficheros estandar generados desde los mismos pesos y con la misma matriz.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como `conversational` y como variante instructiva del base.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`.
- Ejecucion en programas que leen GGUF: llama.cpp, LM Studio, Ollama y tensrun.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en equipos con GPU de 4 GB: con el fichero `IQ3_XXS` (3,33 GB, unos 2,7 GB de memoria de GPU en uso con contexto de 8k) el modelo cabe integramente en tarjetas de 4 GB, dejando aproximadamente 1 GB para el escritorio.
- Despliegue en GPU de 6 u 8 GB: el fichero `Q4_K_M` (5,31 GB, unos 4,0 GB de memoria en uso con contexto de 8k) es la opcion recomendada por el autor para estas tarjetas y ofrece un 97,4% de coincidencia de siguiente token con el modelo original.
- Sustitucion de cuantizaciones estandar en pipelines existentes: al ser GGUF compatible con llama.cpp y Ollama, puede reemplazar a un `Q4_K_M` o `IQ3_XXS` convencional del mismo modelo sin cambiar el codigo de integracion, con menor divergencia respecto al original.
- Prototipado local de aplicaciones de generacion de texto: el autor reporta 92 tokens por segundo en llama.cpp con el fichero `Q4_K_M` en una RTX 5060 Ti y 122 tokens por segundo con el `IQ3_XXS`, lo que permite iteracion interactiva en local.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas de divergencia KL media y coincidencia de siguiente token frente a ficheros estandar, util para comparar metodos de cuantizacion en un caso real.
- Uso en entornos con restricciones de memoria: la reduccion de tamano (3,33 GB frente a 4,01 GB del `IQ3_XXS` estandar) permite ejecutar el modelo en hardware donde la cuantizacion estandar no cabria.
- Ejecucion en CPU: el autor incluye en su tabla de recomendaciones el modelo hermano E2B para ejecucion solo en procesador (unos 14 tokens por segundo en un procesador de 8 nucleos); para E4B no se proporciona dato de rendimiento en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican metricas de fidelidad de la cuantizacion frente al modelo original:

| Fichero | Tamano | Divergencia KL media | Mismo siguiente token | Fichero estandar | Tamano | Divergencia KL media | Mismo siguiente token |
|---|---|---|---|---|---|---|---|
| gnde IQ3_XXS | 3,33 GB | 0,082 | 90,5% | IQ3_XXS | 4,01 GB | 0,310 | 81,3% |
| gnde Q4_K_M | 5,31 GB | 0,0066 | 97,4% | Q4_K_M | 5,33 GB | 0,052 | 92,7% |

Medido contra el modelo en precision completa sobre 120 conversaciones propias, con ventanas de 512 tokens.

Rendimiento de generacion reportado por el autor en una RTX 5060 Ti:

| Fichero | llama.cpp | tensrun |
|---|---|---|
| Q4_K_M (5,31 GB) | 92 tokens/s | 89 tokens/s |
| IQ3_XXS (3,33 GB) | 122 tokens/s | 124 tokens/s |

## Requisitos de hardware

- VRAM estimada para inferencia con contexto de 8k: 2,7 GB con `IQ3_XXS` (3,0 GB medido en tensrun) y 4,0 GB con `Q4_K_M` (4,3 GB en tensrun).
- GPU recomendadas por el autor: 4 GB para `IQ3_XXS`; 6 GB y 8 GB para `Q4_K_M`. Cada fichero deja aproximadamente 1 GB libre para el escritorio con contexto de 8k.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB en adelante; el autor cita como referencia una RTX 5060 Ti.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y tensrun. Ejemplos de comandos documentados: `ollama run hf.co/goldnode/gemma-4-E4B-it-gnde-GGUF:Q4_K_M`, `llama-server -hf goldnode/gemma-4-E4B-it-gnde-GGUF:Q4_K_M` y `tensrun chat -m goldnode/gemma-4-E4B-it-gnde-GGUF:Q4_K_M --download`.
- Nota de seleccion: los programas eligen el fichero `Q4_K_M` cuando no se especifica etiqueta, por lo que en una tarjeta de 4 GB hay que solicitar explicitamente `:IQ3_XXS`.
- Latencia y throughput: 92 tokens/s (llama.cpp) y 89 tokens/s (tensrun) para `Q4_K_M`; 122 y 124 tokens/s para `IQ3_XXS`, medidos en una RTX 5060 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad al original (mismo siguiente token) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-4-E4B-it gnde Q4_K_M (este) | 7.518.069.290 | no disponible | 97,4% | Apache 2.0 | GGUF, 5,31 GB |
| gemma-4-E4B-it Q4_K_M estandar | 7.518.069.290 | no disponible | 92,7% | Apache 2.0 | GGUF, 5,33 GB |
| gemma-4-E4B-it gnde IQ3_XXS (este) | 7.518.069.290 | no disponible | 90,5% | Apache 2.0 | GGUF, 3,33 GB |
| gemma-4-E4B-it IQ3_XXS estandar | 7.518.069.290 | no disponible | 81,3% | Apache 2.0 | GGUF, 4,01 GB |
| gemma-4-E2B-it gnde | no disponible | no disponible | no disponible | Apache 2.0 | GGUF (repositorio hermano de goldnode) |
| gemma-4-12B-it gnde | no disponible | no disponible | no disponible | Apache 2.0 | GGUF (repositorio hermano de goldnode) |
| gemma-4-26B-A4B-it gnde | no disponible | no disponible | no disponible | Apache 2.0 | GGUF (repositorio hermano de goldnode) |

El autor indica que las cuantizaciones estandar (Q8_0, Q6_K, Q4_K_M y similares) de la mayoria de modelos ya estan disponibles de otros publicadores y no se repiten en sus repositorios; solo publica los tamanos que se benefician del metodo gnde.

## Limitaciones y advertencias

- No es un fine-tune: el comportamiento del modelo, incluidos los guardrails de seguridad de sus creadores, es el del original. Para un comportamiento distinto hay que buscar fine-tunes de otros autores.
- Las metricas de fidelidad (divergencia KL y coincidencia de siguiente token) se midieron sobre 120 conversaciones propias del modelo y ventanas de 512 tokens; no sustituyen a una evaluacion de tareas completa.
- No hay datos publicados de benchmarks de tareas ni de idiomas soportados en la informacion disponible.
- La cuantizacion IQ3_XXS reduce la fidelidad de forma apreciable (90,5% de coincidencia de siguiente token, divergencia KL media 0,082) frente a Q4_K_M (97,4%, 0,0066); en tareas sensibles a la precision conviene usar el fichero mayor.
- Los programas seleccionan `Q4_K_M` por defecto si no se indica etiqueta, lo que puede exceder la memoria de una tarjeta de 4 GB.
- La matriz de importancia se construyo con los primeros 600 KB de WikiText-103 (CC BY-SA 4.0); conviene revisar las obligaciones de atribucion de esa licencia si se redistribuye el fichero de matriz.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni de validacion independiente del metodo gnde.
- La licencia declarada es Apache 2.0 con enlace a los terminos de Gemma 4 de Google; conviene verificar esos terminos antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/gemma-4-E4B-it-gnde-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Terminos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Herramienta tensrun: https://github.com/goldnode/tensrun
- Repositorio hermano E2B: https://huggingface.co/goldnode/gemma-4-E2B-it-gnde-GGUF
- Repositorio hermano 12B: https://huggingface.co/goldnode/gemma-4-12B-it-gnde-GGUF
- Repositorio hermano 26B-A4B: https://huggingface.co/goldnode/gemma-4-26B-A4B-it-gnde-GGUF
