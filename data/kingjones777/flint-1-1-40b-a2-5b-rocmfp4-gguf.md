# kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF

## Resumen

Flint 1.1 40B-A2.5B-ROCmFP4-GGUF es una cuantizacion en formato GGUF del modelo base RecursiveSI/flint-v1.1, publicada por el usuario kingjones777. Se trata de un modelo de tipo mezcla de expertos (MoE) orientado a generacion de codigo, agentes y llamadas a herramientas, con 39,8B parametros totales y aproximadamente 2,5B parametros activos por token. La cuantizacion es de tipo ROCmFP4, disenada especificamente para el acelerador integrado de AMD Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con memoria unificada.

El modelo resuelve el problema de ejecutar un MoE de casi 40B parametros en un unico SoC de consumo con memoria compartida, empleando una receta propietaria denominada COHERENT-PAS y un archivo auxiliar de decodificacion especulativa (Flint DFlash2). El autor publica dos variantes con pesos de 23,0 GB (ROCmFP5-FAST) y 23,4 GB (ROCmFP4-COHERENT), con una coincidencia del 94,2 % y el 94,7 % respectivamente en la siguiente palabra frente al modelo en precision completa.

Su relevancia radica en que el ecosistema open source para aceleradores AMD integrados es mucho mas reducido que el de CUDA, y esta ficha documenta mediciones de rendimiento reproducibles sobre un Ryzen AI Max+ 395 con 128 GB de memoria unificada, con velocidades de procesamiento de prompt superiores a 3,8K tok/s y generacion de hasta 131 tok/s con la version 0.27.3 de Super Roc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, orientada a agentes de codigo |
| Parametros totales | 39,8B (recuento no verificado por la plataforma) |
| Parametros activos | Aproximadamente 2,5B |
| Longitud de contexto | 131072 tokens (segun el comando de servidor de la model card) |
| Tipos de cuantizacion | ROCmFP4 (4,71 bits por peso de media) y ROCmFP5 (4,63 bits por peso de media); almacenamiento por peso de 4,25 o 4,5 bits en ROCmFP4 y 5,25 bits en ROCmFP5 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, con archivo auxiliar `.recipe.json` por variante |

## Arquitectura y entrenamiento

El modelo base RecursiveSI/flint-v1.1 es un MoE de 39,8B parametros totales con unos 2,5B activos, con la misma arquitectura y base preentrenada que Flint 1.0, pero con un post-entrenamiento renovado. La model card indica que la file de este repositorio es una cuantizacion de ese modelo, no un reentrenamiento. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable de esta publicacion es la cadena de cuantizacion y ejecucion: la receta COHERENT-PAS, el uso de ROCmFP4/ROCmFP5 con pesos de precision mixta (algunas partes a mayor precision) y el emparejamiento con un drafter publico de decodificacion especulativa (incoai/Flint-DFlash2-GGUF, cuantizado Q8_0). La coincidencia de la siguiente palabra con el modelo original se documenta en el 94,2 % para la variante FAST y el 94,7 % para la variante COHERENT.

## Capacidades

- Generacion de texto conversacional en un bucle de chat (`conversational`, `text-generation`).
- Razonamiento de tipo "siempre piensa": la model card indica que el modelo siempre activa su modo de razonamiento, con etiquetas think en el flujo de generacion.
- Codigo fuente y tareas de programacion, con rendimiento medido sobre prompts de codigo de 4K y 32K tokens.
- Llamadas a herramientas y funciones (`tool-calling` en las etiquetas).
- Uso en agentes y flujos de razonamiento multi-paso (`agent`).
- Ejecucion en el SoC AMD Ryzen AI Max+ 395 con memoria unificada (hasta 128 GiB), mediante el motor Super Roc.
- Compatibilidad con el endpoint HTTP del servidor Super Roc y con Lemonade como entorno de pruebas.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de programacion en local sobre un portatil o mini-PC con Ryzen AI Max+ 395: el modelo corre entero en la memoria unificada del chip y genera codigo a mas de 100 tok/s, sin depender de GPU discreta ni de servicios en la nube.
- Agente autonomo con llamadas a herramientas: las etiquetas `tool-calling` y `agent` lo sitúan para ciclos de varios pasos en los que el modelo decide que funcion invocar, lee el resultado y continua, con la ventana de 131072 tokens cubriendo repositorios o historiales largos.
- Revision y refactorizacion de ficheros grandes: con 131072 tokens de contexto se puede cargar un archivo extenso o varios modulos completos en una sola pasada, aprovechando el procesamiento de prompt superior a 3K tok/s en contextos de 32K.
- Servidor privado de inferencia para un equipo pequeno: Super Roc expone una API compatible con `endpoints_compatible` en `127.0.0.1:8080`, de modo que se puede atender trafico interno sin salida a internet.
- Integracion en pipelines de CI/CD para tareas de analisis estatico asistido, generacion de pruebas o resumen de diffs, siempre en un nodo con hardware AMD Strix Halo y sin coste por token de API.
- Prototipado de agentes sobre un drafter especulativo: combinar el modelo con el drafter Q8_0 de Flint DFlash2 reduce la latencia de generacion, adecuado para iterar rapidamente sobre prompts en desarrollo.
- Evaluacion comparativa de cuantizaciones para otros equipos: la model card publica tablas con las mediciones de cada variante, util como referencia reproducible para calibrar ROCmFP4 frente a ROCmFP5.

## Benchmarks y rendimiento

Las unicas mediciones de rendimiento disponibles son de velocidad de inferencia, obtenidas por el autor sobre un Ryzen AI Max+ 395 (gfx1151, 128 GB), con Super Roc 0.27.3, temperatura 0, una peticion cada vez, cache de prompt vacia y 128 tokens generados.

| Variante | Tamano | Bits por peso | Procesamiento de prompt (max.) | Generacion (max.) | Coincidencia con el original (siguiente palabra) |
|---|---:|---:|---:|---:|---:|
| ROCmFP5-FAST-w3 | 23,0 GB | 4,63 | 3842 tok/s | 131,0 tok/s | 94,2 % |
| ROCmFP4-COHERENT-w3 | 23,4 GB | 4,71 | 3705 tok/s | 131,3 tok/s | 94,7 % |

Detalle de la ejecucion completa sobre cuatro textos (Super Roc 0.27.3, entrada/salida en tok/s):

| Prompt | Prosa 4K | Codigo 4K | Prosa 32K | Codigo 32K |
|---|---:|---:|---:|---:|
| FAST | 3839 / 117,3 | 3842 / 125,1 | 3134 / 98,9 | 2894 / 97,0 |
| COHERENT | 3675 / 104,5 | 3705 / 119,5 | 3050 / 93,7 | 2843 / 131,3 |

Mediciones anteriores del autor (Super Roc 0.27.1, misma maquina): procesamiento de prompt de 3366 tok/s y generacion de 102,2 tok/s como medias de los cuatro textos. Con Super Roc 0.26.6: 3318 tok/s de proceso de prompt en un prompt de 2020 tokens y 106,1 tok/s de generacion en Lemonade. Con Super Roc 0.22.5: 2567 tok/s de prompt y 70,6 tok/s de generacion.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: los ficheros ocupan 23,0 GB (FAST) y 23,4 GB (COHERENT), por lo que se necesita al menos esa capacidad mas el drafter Q8_0 y la cache KV. El autor lo probo con 128 GiB de memoria unificada.
- Hardware objetivo: Ryzen AI Max+ 395 ("Strix Halo", gfx1151) con ROCm 7.2.4 para compilar Super Roc y ROCm 7.13.0 en ejecucion. Sin un backend ROCm equivalente no es una ruta soportada.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; la model card no documenta ejecucion en esas plataformas.
- Opciones de despliegue: Super Roc (`superroc serve`), con fichero `.recipe.json` por variante y drafter Flint DFlash2 Q8_0; en Lemonade se reportaron mediciones de 3375 tok/s de prompt y 111,4 tok/s de generacion.
- Latencia y rendimiento: entre 700 y 1313 tokens por segundo de generacion segun contexto y variante, y entre 2843 y 3842 tok/s de procesamiento de prompt, con perfil de energia "performance" y unos 140 W para todo el chip bajo carga.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Flint 1.1 40B-A2.5B ROCmFP4 (este) | MoE para codigo y agentes | 39,8B totales / ~2,5B activos | 131072 | GGUF ROCmFP4 / ROCmFP5 | Apache 2.0 | Hugging Face, motor Super Roc |
| RecursiveSI/flint-v1.1 | MoE (modelo base, precision completa) | 39,8B totales / ~2,5B activos | no disponible | safetensors | no disponible | Hugging Face |
| kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF | MoE (version 1.0 cuantizada) | 39,8B totales / ~2,5B activos | no disponible | GGUF ROCmFP4 | Apache 2.0 | Hugging Face |
| incoai/Flint-DFlash2-GGUF | Drafter de decodificacion especulativa | no disponible | no disponible | GGUF Q8_0 | no disponible | Hugging Face |

No se han encontrado en la informacion disponible comparativas de calidad con modelos de la misma categoria y tamano (por ejemplo, otros MoE de unos 40B con pocos parametros activos).

## Limitaciones y advertencias

- La ficha describe una cuantizacion; los resultados de calidad se limitan a la coincidencia de la siguiente palabra con el modelo en precision completa (94,2 % a 94,7 %), sin evaluaciones de tareas completas.
- El modelo "siempre piensa": la model card indica que el razonamiento se activa siempre, lo que anade tokens de salida y latencia que hay que presupuestar en produccion.
- El contexto de 131072 tokens requiere memoria adicional para la cache KV y reduce las velocidades medidas (de 3839 a 3134 tok/s de prompt entre 4K y 32K en la variante FAST).
- Dependencia estricta del motor Super Roc 0.27.3 o posterior y de ROCm; la model card no documento compatibilidad con llama.cpp, vLLM, TGI ni Ollama.
- El rendimiento depende del texto y del perfil de energia: con un limite de potencia inferior el chip es mas lento, y el codigo suele generar mas rapido que la prosa.
- Riesgo de alucinacion: no se documentan tasas ni evaluaciones; conviene anadir validacion en flujos de codigo que se compilan o ejecutan.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no hay datos sobre desempeno en castellano.
- Licencia Apache 2.0, que permite uso comercial, pero el autor no aporta garantias sobre el modelo base ni sobre la receta de cuantizacion.
- El tamano del repositorio (69,9 GB) y el recuento de parametros (40B-A2.5B en el identificador) no estan verificados por la plataforma y no deben usarse para inferir la memoria necesaria.
- El aviso del repositorio indica que el numero de descargas es de 2183 y no hay likes; la validacion comunitaria es muy reducida.

## Enlaces

- Repositorio GGUF: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Version Flint 1.0 del mismo autor: https://huggingface.co/kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF
- Drafter especulativo: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Motor Super Roc (release 0.27.3): https://github.com/kingjones30/superroc/releases/tag/v0.27.3
- Prompts de referencia Strix Benchmarks: https://github.com/JohannesBertens/strix-benchmarks
- Video de demostracion: https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF/resolve/main/media/flint-1.1-40b-a2.5b.mp4
