# goldnode/Nemotron-Labs-Cascade-3-30B-A3B-gnde-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de NVIDIA con arquitectura de mezcla de expertos (MoE), orientado a generacion de codigo y a agentes que utilizan herramientas (tool use). El repositorio descrito aqui es una cuantizacion GGUF comunitaria publicada por el usuario goldnode bajo el nombre gnde, derivada del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B. Su relevancia practica es que reduce un modelo de 31.580 millones de parametros totales a ficheros de 13,8 GB y 18,0 GB que caben completos en tarjetas de 16 GB y 24 GB respectivamente.

La publicacion incluye dos cuantizaciones medidas contra el original: Q3_K_M (13,8 GB, 84,6% de coincidencia en el siguiente token y divergencia KL media de 0,196 frente al fichero Q8_0 de referencia) e IQ4_XS (18,0 GB, 91,2% de coincidencia y KL 0,066). La cuantizacion Q3_K_M supera en fidelidad al fichero estandar de referencia de 19,8 GB (74,7%) mientras ocupa un 30% menos de espacio, lo que permite ejecutar el modelo completo en GPU de gama de consumo sin descargar matrices a memoria del sistema.

Los metadatos del Hub indican 31.577.940.288 parametros (unos 31,6 mil millones), un tamano de repositorio de 32,0 GB, licencia openmdw-1.1 y pipeline de text-generation. La model card no especifica longitud de contexto, idiomas ni parametros activos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tipo transformer segun la model card; detalles de capas y atencion no disponibles |
| Parametros totales | 31.577.940.288 (aproximadamente 31,6 mil millones) |
| Parametros activos | No disponible (la denominacion A3B sugiere del orden de 3 mil millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | No disponible en metadatos; las mediciones de rendimiento se realizaron con contexto de 8k tokens |
| Tipos de cuantizacion | Q3_K_M (con algunas matrices en formato Q2_0) e IQ4_XS; el autor indica que los formatos habituales de 2 y 3 bits no encajan con las formas del modelo |
| Idiomas soportados | No disponible en metadatos; el conjunto de evaluacion del cuantizador incluye preguntas de conocimiento general en ingles y en espanol |
| Licencia | openmdw-1.1 (tag de licencia en el Hub: other) |
| Formato de pesos | GGUF (libreria gguf); ficheros Q3_K_M de 13,8 GB e IQ4_XS de 18,0 GB, mas ficheros de receta e imatrix |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de NVIDIA encuadrado en la familia Nemotron-Labs Cascade, con etiquetas en el Hub que lo clasifican para agentic-coding y tool-use. Con 31.577.940.288 parametros totales y la denominacion 30B-A3B, el patron de arquitectura es el de un MoE de gran tamano total y subconjunto reducido de parametros activados por token; la model card del cuantizador confirma que cada token usa solo una parte pequena del modelo, lo que permite ejecutar en tarjeta ficheros de mayor tamano que la memoria disponible manteniendo parte de los expertos en memoria del sistema.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el post-entrenamiento (RLHF o DPO). El autor de la cuantizacion si documenta que el modelo emplea un modo de razonamiento previo a la respuesta (etiquetas think en la model card original) y recomienda mantenerlo activado para tareas con herramientas, ya que con el razonamiento desactivado incluso el modelo original tiende a inventar resultados en lugar de invocar la herramienta. Las cuantizaciones se generan con la herramienta tenspile a partir de recetas y una matriz de importancia (imatrix) especifica del modelo, ajustando el formato de cada matriz por medicion en lugar de aplicar reglas fijas.

## Capacidades

- Generacion de texto conversacional (tag conversational en el Hub), con historial multi-turno.
- Generacion de codigo: en la evaluacion del cuantizador escribe funciones de Python que se ejecutan correctamente (38 de 40 en Q8_0 e IQ4_XS, 36 de 40 en Q3_K_M con razonamiento activado).
- Uso de herramientas y function calling: el autor advierte que se debe mantener el modo de pensamiento activado para tareas con herramientas.
- Razonamiento previo a la respuesta (modo think), recomendado para escenarios de agentes.
- Carga y ajuste preferente de expertos en GPU para ejecucion parcial sobre tarjetas pequenas mediante la herramienta tensrun del autor, y cache equivalente en llama.cpp con la opcion `--moe-cache-fit`.
- Razonamiento aritmetico basico y conocimientos generales evaluados en ingles y espanol sobre un conjunto de 400 preguntas con respuesta verificable.
- Compatibilidad con endpoints y con la infraestructura de llama.cpp, LM Studio y Ollama.

## Casos de uso

- Asistente de codigo en estacion de trabajo local: con el fichero Q3_K_M (13,8 GB) el modelo cabe completo en una GPU de 16 GB y permite generar funciones y completar patrones de codigo sin enviar codigo a la nube; las pruebas del cuantizador muestran 36 de 40 funciones Python correctas en tareas cortas.
- Agentes con uso de herramientas en entornos de desarrollo: el modelo admite function calling y dispone de modo de razonamiento previo; el autor recomienda dejar el pensamiento activado porque con el desactivado la tasa de invocacion correcta de herramientas cae y el modelo tiende a simular resultados.
- Ejecucion en GPU de consumo con expertos parcialmente en memoria del sistema: mediante tensrun (o llama.cpp con `--moe-cache-fit`) un fichero Q3_K_M puede correr en tarjetas de 6, 8 y 12 GB con velocidades medidas de escritura de 53 a 124 tokens por segundo y lectura de prompts largos de 2.060 a 3.100 tokens por segundo, util para prototipado y pruebas en equipos modestos.
- Servidor local de generacion de texto para multiples clientes: con llama-server o Ollama se expone una API compatible con endpoints en una maquina con RTX 5060 Ti de 16 GB, alcanzando 168 tokens por segundo en escritura con Q3_K_M a 8k de contexto.
- Evaluacion comparativa de cuantizaciones y calibracion de imatrix: el repositorio incluye recetas y la imatrix gnde para reproducir las cuantizaciones o generar mezclas propias con tenspile, lo que sirve para proyectos que necesitan medir el compromiso preciso entre tamano, fidelidad (KL 0,196 / 0,066) y rendimiento.
- Integracion en aplicaciones con requisito de equipamiento modesto para razonamiento asistido: la combinacion de razonamiento previo, generacion de codigo y respuestas en ingles y espanol evaluadas en el conjunto de 400 preguntas permite su uso en tareas cortas de soporte tecnico o generacion de scripts, con la calibracion de que las pruebas son de tareas cortas.
- Experimentacion en investigacion con modelos MoE cuantizados: el formato Q3_K_M que emplea matrices Q2_0 y el ajuste de cache de expertos en llama.cpp b13842 permiten estudiar tecnicas de descarga parcial de MoE a memoria del sistema sobre hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el modelo base (MMLU, HumanEval, GSM8K u otros no aparecen en la ficha). Las mediciones disponibles son del cuantizador sobre sus propios ficheros frente al Q8_0 de 33,6 GB.

Fidelidad de las cuantizaciones frente al fichero de referencia Q8_0 (120 conversaciones, ventanas de 512 tokens):

| Fichero | Tamano | Divergencia KL media | Coincidencia en siguiente token |
|---|---|---|---|
| gnde Q3_K_M | 13,8 GB | 0,196 | 84,6% |
| gnde IQ4_XS | 18,0 GB | 0,066 | 91,2% |
| Q2_K estandar | 17,9 GB | 0,200 | 84,1% |
| IQ4_XS estandar | 18,0 GB | 0,128 | 87,7% |
| Q3_K_M estandar | 19,8 GB | 0,546 | 74,7% |

Evaluacion de tareas cortas (400 preguntas verificables con razonamiento desactivado y 40 funciones de Python con razonamiento activado):

| Fichero | Aciertos en preguntas | Funciones correctas |
|---|---|---|
| Q8_0 (33,6 GB) | 75,8% | 38 de 40 |
| gnde IQ4_XS | 75,2% | 38 de 40 |
| gnde Q3_K_M | 74,0% | 36 de 40 |

El autor advierte de que diferencias menores de unos 4 puntos pueden deberse al azar y que en aritmetica sola Q3_K_M queda por detras (86% frente a 95%). Las mediciones se hicieron en llama.cpp en una RTX 5060 Ti de 16 GB sobre Linux con un Core i7-10700K.

Rendimiento por GPU con tensrun 0.7.5, contexto de 8k y 1 GB reservado para escritorio:

| GPU | Fichero | Escritura (tokens/s) | Lectura de prompt largo (tokens/s) |
|---|---|---|---|
| 6 GB | Q3_K_M | 53 a 64 | 2.060 |
| 8 GB | Q3_K_M | 67 a 88 | 2.350 |
| 12 GB | Q3_K_M | 98 a 124 | 3.100 |
| 12 GB | IQ4_XS | 64 a 85 | 2.680 |
| 16 GB | Q3_K_M completo | 165 | 4.640 |
| 16 GB | IQ4_XS | 102 a 117 | 3.280 |

Con llama.cpp b13842 y `--moe-cache-fit`, IQ4_XS en la tarjeta de 16 GB escribio a 102-127 tokens/s y leyo a 2.530 tokens/s. El fichero IQ4_XS con ese tamano no fue medido completo en tarjeta de 24 GB porque el autor no disponia de una.

## Requisitos de hardware

- VRAM para inferencia: 13,2 GB usados con Q3_K_M en contexto de 8k (13,7 GB con tensrun) y aproximadamente 17,1 GB con IQ4_XS; el autor indica unidades de tarjeta en GiB.
- GPU recomendadas: RTX 5060 Ti de 16 GB (mediciones reales), tarjetas de 24 GB para IQ4_XS completo; el autor no dispone de datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: Q3_K_M (13,8 GB) cabe completo en una tarjeta de 16 GB; IQ4_XS (18,0 GB) cabe en una de 24 GB. Con tensrun o la cache de expertos de llama.cpp, Q3_K_M funciona en tarjetas de 6, 8 y 12 GB, e IQ4_XS en tarjetas de 12 GB.
- Memoria del sistema adicional: 16 GB para Q3_K_M y 32 GB para IQ4_XS en los modos de carga parcial.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama, tensrun (Python, `pip install tensrun`) y cualquier programa reciente compatible con GGUF; el fichero Q3_K_M usa matrices Q2_0 y requiere actualizar el programa si informa de tipo desconocido.
- Latencia y rendimiento: 168 tokens/s de escritura con Q3_K_M completo en RTX 5060 Ti 16 GB; la primera respuesta es algo mas lenta que las siguientes. No se dispone de datos de latencia en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,6 mil millones totales; activos no disponibles | No disponible | Pesos originales; Q8_0 de 33,6 GB | openmdw-1.1 | Hugging Face, nvidia/Nemotron-Labs-Cascade-3-30B-A3B |
| Este repositorio (gnde) | 31,6 mil millones totales; activos no disponibles | No disponible (mediciones a 8k) | Q3_K_M 13,8 GB e IQ4_XS 18,0 GB | openmdw-1.1 | Hugging Face, goldnode/... |
| Q3_K_M estandar del mismo modelo | 31,6 mil millones totales | No disponible | 19,8 GB, 74,7% de coincidencia, KL 0,546 | openmdw-1.1 | Descargable mediante llama.cpp u otras herramientas GGUF |
| Q2_K estandar del mismo modelo | 31,6 mil millones totales | No disponible | 17,9 GB, 84,1% de coincidencia, KL 0,200 | openmdw-1.1 | Descargable mediante herramientas GGUF |

No se dispone de informacion sobre modelos de otros fabricantes comparables en la informacion proporcionada. La comparativa se limita a las variantes del mismo modelo base, donde la cuantizacion propia del autor iguala o supera la fidelidad de los formatos estandar ocupan-do menos espacio (Q3_K_M de 13,8 GB frente a Q2_K estandar de 17,9 GB con fidelidad equivalente: 84,6% y 0,196 frente a 84,1% y 0,200).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Alucinacion: riesgo reconocido por el autor de la cuantizacion; con el modo de pensamiento desactivado, incluso el modelo original suele inventar resultados en lugar de llamar a la herramienta, por lo que en produccion conviene mantenerlo activado.
- Contexto e idioma: el cuantizador no documenta la longitud de contexto del modelo ni la lista de idiomas; las mediciones se hicieron a 8k y solo con conjuntos de evaluacion en ingles y espanol.
- Licencia: openmdw-1.1 con condiciones que deben revisarse antes de uso comercial; el enlace oficial es https://openmdw.ai/license/1-1/.
- La denominacion 30B-A3B sugiere unos 3 mil millones de parametros activos, pero el dato exacto no aparece en la informacion disponible y no debe darse por confirmado.
- Las evaluaciones de calidad del cuantizador son de tareas cortas (400 preguntas y 40 funciones) y, segun el propio autor, no dicen nada sobre trabajos largos en proyectos reales; diferencias inferiores a unos 4 puntos pueden ser ruido estadistico.
- Rendimiento inferior en aritmetica con la cuantizacion Q3_K_M (86% frente a 95% del Q8_0), lo que la hace menos adecuada para calculo numerico exigente.
- Q3_K_M contiene matrices en formato Q2_0, por lo que puede no cargar en versiones antiguas de los programas GGUF; los ficheros IQ4_XS sobre tarjetas de 12-16 GB requieren la cache de expertos activada.
- La evaluacion se ha realizado en Linux sobre una RTX 5060 Ti; el autor indica que tarjetas reales de 6, 8 o 12 GB pueden ser mas lentas que las cifras medidas con la tarjeta de 16 GB parcialmente ocupada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goldnode/Nemotron-Labs-Cascade-3-30B-A3B-gnde-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Herramienta de ejecucion tensrun: https://github.com/goldnode/tensrun
- Herramienta de cuantizacion tenspile: https://github.com/goldnode/tenspile
- Recetas de cuantizacion: https://huggingface.co/goldnode/Nemotron-Labs-Cascade-3-30B-A3B-gnde-GGUF/tree/main/recipes
- Matriz de importancia: https://huggingface.co/goldnode/Nemotron-Labs-Cascade-3-30B-A3B-gnde-GGUF/blob/main/Nemotron-Labs-Cascade-3-30B-A3B-gnde.imatrix.gguf
- Publicaciones de tenspile: https://github.com/goldnode/tenspile/releases
