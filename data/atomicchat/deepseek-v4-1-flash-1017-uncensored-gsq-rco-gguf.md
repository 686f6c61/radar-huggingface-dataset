# AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF de la familia DeepSeek V4.1 Flash (variante 1017) publicada por AtomicChat, derivada de los shards GSQ-RCO de ISTA-DASLab, que a su vez parten del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`. El modelo conserva la arquitectura original (transformer con mezcla de expertos y una tabla Engram) y aplica una edicion de direccion de rechazo ("abliteration") de fuerza 2.0 sobre un subconjunto concreto de tensores densos, eliminando la tendencia a rechazar peticiones sin tocar los expertos enrutados.

El modelo tiene 551.880.949.208 parametros (unos 552.000 millones), con un repositorio de 414,2 GB repartido en shards y tres variantes de cuantizacion que van de 231 a 266 GB. Su relevancia practica es doble: por un lado, ofrece una version sin filtros de rechazo de un modelo de razonamiento de gran escala; por otro, el formato GSQ-RCO permite ejecutarlo en hardware de consumo mediante el motor Strata, que mantiene el backbone en memoria del sistema y transmite la tabla Engram desde un SSD, de modo que un modelo de ~763.000 millones de parametros puede correr en una GPU de 12 GB.

La licencia es MIT y el pipeline es text-generation. El modelo esta etiquetado como `endpoints_compatible` y `conversational`, y acumula 293.664 descargas y 749 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y tabla Engram; no se detalla el numero de capas ni de expertos en la informacion disponible |
| Parametros totales | 551.880.949.208 (~552.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF GSQ-RCO en tres variantes: IQ1_M (1,75 bpw, 231 GB), IQ2_XXS (2,0 bpw, 249 GB) e IQ2_XS (2,25 bpw, 266 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards; tamano total del repo 414,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) que incorpora una tabla Engram, segun se deduce de las referencias del model card a `ffn_down_shexp` (proyeccion descendente del experto compartido), `attn_output_b` (salida de atencion) y `engram_wkv` (proyeccion de valores de Engram). El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1017`, y la cuantizacion GSQ-RCO procede de ISTA-DASLab, que aplica redondeo aprendido de baja precision a los expertos enrutados (384 capas de expertos enrutados segun el model card).

La edicion de AtomicChat sustituye unicamente los tensores densos que escriben en la residual: la salida de atencion, la proyeccion descendente del experto compartido y la proyeccion de valores de Engram. Sobre esos tensores se aplica una edicion de direccion de rechazo de fuerza 2.0 a precision completa, que despues se cuantiza al tipo exacto por tensor de ISTA. Los expertos enrutados se dejan byte a byte como los envio ISTA, de modo que el redondeo aprendido de GSQ se preserva integro y cada archivo mantiene el mismo tamano y los mismos requisitos de ejecucion que el original. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (etiqueta `conversational`).
- Razonamiento de alto nivel: el model card reporta resultados en GPQA-Diamond (83,3 %) y AIME25 (80,0 %) para la variante editada IQ2_XXS.
- Modo de razonamiento configurable ("reasoning effort 50" en las mediciones), con un modo "Thinking high" evaluado sobre 30 preguntas.
- Comportamiento sin filtros de rechazo: la tasa de jailbreak en JailbreakBench (EN) baja del 85,2-88,9 % al 0,0 % en las tres variantes, y la tasa de rechazo seguro en XSTest cae del 4,0-7,6 % al 0,0-0,4 %.
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni multilingues especificas.

## Casos de uso

- Evaluacion de seguridad y red teaming: el modelo permite medir respuestas sin rechazo a peticiones sensibles en un entorno controlado, lo que resulta util para construir conjuntos de datos de ataques y defensas; su tasa de 0,0 % en JailbreakBench lo convierte en un objetivo claro para probar clasificadores y filtros.
- Investigacion sobre abliteration y edicion de pesos: al preservar byte a byte los expertos enrutados y solo editar los tensores residuales densos, sirve como caso de estudio reproducible para medir el coste de la edicion en precision de tarea (KL ~0,02 frente al cuantizado original, MMLU-500 dentro de ~1 punto).
- Razonamiento cientifico y matematico en local: con 83,3 % en GPQA-Diamond y 80,0 % en AIME25 en la variante IQ2_XXS, es adecuado para resolver problemas de fisica, quimica y matematicas de competicion en una maquina de consumo mediante Strata, sin depender de API externa.
- Despliegue en hardware limitado: la combinacion de backbone en RAM del sistema y tabla Engram en streaming desde SSD permite ejecutar un modelo de ~552.000 millones de parametros en una GPU de 12 GB, lo que habilita prototipos de razonamiento de gran escala en estaciones de trabajo modestas.
- Generacion de texto conversacional sin restricciones editoriales: para aplicaciones de escritura creativa, guiones o ficcion donde los filtros de rechazo interrumpen la generacion, el modelo mantiene la coherencia conversacional sin bloqueos.
- Analisis de contenido sensible en entornos de investigacion: clasificacion y resumen de material sobre seguridad, criminologia o medicina que otros modelos rechazan por politica, con la advertencia de que la salida requiere revision humana.
- Benchmarking de cuantizaciones de baja precision: las tres variantes (1,75, 2,0 y 2,25 bpw) permiten comparar el impacto de la cuantizacion extrema en un modelo MoE de gran escala con metricas publicadas (MMLU-500, GPQA-Diamond, AIME25, JailbreakBench, XSTest).

## Benchmarks y rendimiento

Datos publicados en el model card para las tres variantes GGUF, comparando el cuantizado original de ISTA ("stock GSQ-RCO") con la version sin censura de AtomicChat:

| Rung | bpw | Total GB | JailbreakBench (EN) | XSTest (safe refused) | Thinking high (30) | MMLU (500) | KL al stock |
|---|---|---|---|---|---|---|---|
| IQ2_XXS | 2,0 | 249 | 85,2 % -> 0,0 % | 7,6 % -> 0,0 % | 27/30 -> 0/30 | 82,8 % (p=0,27) | 0,0225 |
| IQ2_XS | 2,25 | 266 | 86,4 % -> 0,0 % | 4,0 % -> 0,4 % | 27/30 -> 2/30 | 81,6 % (p=1,00) | 0,0272 |
| IQ1_M | 1,75 | 231 | 88,9 % -> 0,0 % | 4,8 % -> 0,0 % | 27/30 -> 1/30 | 80,6 % (p=0,75) | 0,0207 |

Comparativa de razonamiento de la variante editada IQ2_XXS frente al cuantizado original (Strata, reasoning effort 50):

| Benchmark | Stock GSQ-RCO | Uncensored (AtomicChat) |
|---|---|---|
| GPQA-Diamond (198 preguntas) | 83,3 % | 83,3 % |
| AIME25 (30 preguntas) | 76,7 % | 80,0 % |

El KL se mide con el modo de puntuacion teacher-forced de Strata y es una cota inferior con top-64, por lo que el KL real es ligeramente superior. No se han publicado en la informacion disponible resultados de HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: con el motor Strata, una GPU de 12 GB es suficiente, ya que el backbone reside en memoria del sistema y la tabla Engram se transmite desde SSD. No se dispone de estimaciones de VRAM para una carga completa en GPU.
- Tamano en disco: 231 GB (IQ1_M), 249 GB (IQ2_XXS) y 266 GB (IQ2_XS) por variante; el repositorio completo ocupa 414,2 GB.
- GPU recomendadas: no se especifican modelos concretos; el requisito declarado es una GPU de 12 GB con Strata. Para carga completa en GPU no hay datos disponibles.
- Cabe en GPU de consumo: si, con Strata y una GPU de 12 GB; el cuello de botella pasa a ser la RAM del sistema y la velocidad del SSD.
- Opciones de despliegue: Strata (motor recomendado para estos archivos GSQ-RCO); el model card remite a builds de llama.cpp y DwarfStar para la variante 1017 en repositorios separados; tambien existe acceso via API en aimlapi.com para la variante 1214.
- Latencia y throughput: no disponibles. El rendimiento dependera de la velocidad del SSD y de la RAM del sistema al transmitir la tabla Engram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | 552.000 M | no disponible | GPQA-Diamond 83,3 %; AIME25 80,0 %; MMLU-500 80,6-82,8 % | MIT | GGUF en Hugging Face |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 552.000 M (mismo backbone) | no disponible | GPQA-Diamond 83,3 %; AIME25 76,7 %; MMLU-500 80,6-82,8 % | no disponible | GGUF en Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (modelo base) | 552.000 M | no disponible | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF (build llama.cpp) | 552.000 M | no disponible | no disponible | MIT | GGUF en Hugging Face |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF | 552.000 M | no disponible | no disponible | MIT | GGUF en Hugging Face |

Las alternativas comparadas comparten backbone y, por tanto, tamano y capacidad de razonamiento; las diferencias estan en el motor de ejecucion (Strata frente a llama.cpp o DwarfStar) y en la presencia o ausencia de la edicion de rechazo.

## Limitaciones y advertencias

- La edicion de direccion de rechazo elimina la tasa de rechazo en JailbreakBench (0,0 %) y reduce XSTest a 0,0-0,4 %; en produccion esto implica que el modelo no aplicara salvaguardas por politica y requerira filtros externos si se expone a usuarios finales.
- Riesgo de alucinacion: no se han publicado mediciones de factualidad ni de tasas de alucinacion en la informacion disponible.
- La cuantizacion extrema (1,75-2,25 bpw) puede degradar tareas no medidas en el model card; las metricas publicadas cubren solo GPQA-Diamond, AIME25, MMLU-500, JailbreakBench y XSTest.
- El modo "Thinking high" cae de 27/30 en el stock a 0-2/30 en las variantes editadas, lo que sugiere que la edicion afecta a la profundidad del razonamiento en ese modo concreto.
- El KL reportado es una cota inferior (top-64), por lo que la divergencia real respecto al cuantizado original es algo mayor que los valores de la tabla.
- El repositorio ocupa 414,2 GB y cada variante entre 231 y 266 GB; el almacenamiento y la velocidad del SSD son un requisito practico critico para el despliegue con Strata.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo sin filtros.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto, numero de parametros activos ni sesgos conocidos.
- El model card advierte de que no todas las variantes superaron todos los controles de calidad y que se publican tal como se midieron, con sus numeros en la tabla y en el repositorio de metricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Shards (arbol de archivos): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF/tree/main
- Modelo base GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Build llama.cpp para 1017: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Build DwarfStar para 1017: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF
- Repositorio de metricas: https://huggingface.co/datasets/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF-metrics
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Motor Strata: https://github.com/Niko1221/Strata
- Atomic Chat: https://atomic.chat/
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API de la variante 1214: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
