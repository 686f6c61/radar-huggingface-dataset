# Me-Daniel/Nemotron-3.5-Decision-8B-7GB-GGUF

## Resumen

Nemotron 3.5 Decision 8B es un modelo de NVIDIA disenado especificamente para tomar decisiones acotadas dentro de agentes: recibe evidencia y una pregunta y devuelve probabilidades sobre opciones (una eleccion entre alternativas, una probabilidad si/no o una valoracion), sin generar texto. Esta ficha cubre la cuantizacion comunitaria en GGUF publicada por Me-Daniel para llama.cpp, no una version oficial de NVIDIA. El modelo base en precision BF16 esta disponible en el repositorio de NVIDIA.

La cuantizacion emplea una tecnica propia denominada DMix: la entrada (estado y pregunta) se lee en ambas direcciones en una sola pasada y termina en un token de lectura; a lo largo de las 34 capas, las claves y valores de atencion se almacenan a 8 bits y el resto de cada capa entre 3 y 6 bits. Se ofrecen tres ficheros (4,2 GB, 5,0 GB y 7,0 GB) que, segun el autor, se mantienen mas cerca del modelo BF16 original que las cuantizaciones estandar del mismo tamano en seis benchmarks de decision retenidos.

Su relevancia practica radica en que permite ejecutar un modelo de decision de 8.489.553.920 parametros en GPUs de consumo (8, 10 y 12 GB de VRAM) con llama.cpp, con una huella reducida y sin generacion de texto, lo que simplifica el enrutado de peticiones, la validacion de acciones propuestas y el triaje en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 34 capas con lectura bidireccional de la entrada y token de lectura final (readout token) |
| Parametros totales | 8.489.553.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF DMix: Q3_K_M (4,2 GB), Q4_K_M (5,0 GB), Q6_K (7,0 GB); claves y valores de atencion a 8 bits, resto de capas entre 3 y 6 bits; uso de importance matrix (imatrix) |
| Idiomas soportados | no disponibles |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 28,2 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16 |
| Pipeline | text-classification |
| Libreria | llama.cpp |

## Arquitectura y entrenamiento

El modelo base es un transformer de 34 capas orientado a clasificacion y decision, no a generacion autoregresiva de texto. La innovacion principal descrita en la model card de esta cuantizacion es el esquema de lectura: la entrada (estado y pregunta) se procesa en ambas direcciones en una unica pasada y desemboca en un token de lectura (readout token) del que se extrae una distribucion de probabilidad sobre las opciones disponibles. La salida es, por tanto, una probabilidad por opcion en lugar de una secuencia de tokens.

La cuantizacion DMix aplica precision mixta por capa: las claves y valores de atencion se guardan a 8 bits y el resto de cada capa se cuantiza entre 3 y 6 bits, con una importance matrix para guiar la asignacion. Segun el autor, esto reduce la divergencia (KL) respecto al BF16 en comparacion con cuantizaciones estandar del mismo tamano. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Decision acotada: devuelve probabilidades sobre un conjunto de opciones (eleccion entre alternativas, probabilidad si/no o valoracion en escala), sin generar texto.
- Enrutado de peticiones: seleccion entre modelos, herramientas o intents (el benchmark CLINC150 evalua 151 intents).
- Validacion de acciones propuestas por agentes (benchmark When2Call de uso de herramientas).
- Clasificacion de texto e inferencia de lenguaje natural (ARC-Challenge, ANLI, SST-2).
- Valoracion de resenas en 5 niveles (Amazon reviews).
- Triage y comprobacion de condiciones si/no.
- Soporte de conversacion segun las etiquetas del Hub ("conversational"), aunque la salida es probabilistica.
- Capacidades multilingues: no disponibles.
- No dispone de generacion de texto, tool calling generativo, vision ni audio segun la informacion disponible.

## Casos de uso

- Enrutado de peticiones a modelos o herramientas: el modelo recibe el estado de la conversacion y una pregunta y devuelve la probabilidad de cada opcion (por ejemplo, 151 intents en CLINC150), lo que permite elegir el destino en una sola pasada sin generar texto.
- Validacion de acciones de agentes: antes de ejecutar una accion propuesta, se consulta al modelo con la evidencia y la accion candidata (tipo When2Call) para obtener una probabilidad si/no o una eleccion entre alternativas.
- Triage de soporte: clasificacion de tickets o mensajes en categorias o niveles de prioridad mediante probabilidades por opcion, aprovechando que el modelo no necesita decodificacion autoregresiva.
- Moderacion y comprobaciones si/no: evaluacion de si un contenido cumple una politica concreta (estilo SST-2) devolviendo una probabilidad calibrada.
- Valoracion automatica de resenas: asignacion de una puntuacion en 5 niveles (como en Amazon reviews) para sistemas de reputacion o analitica.
- Inferencia de lenguaje natural y deteccion de contradicciones: clasificacion de pares de frases (estilo ANLI) en pipelines de control de calidad de datos.
- Despliegue en entornos con recursos limitados: los ficheros de 4,2 GB y 5,0 GB permiten ejecutar el modelo en GPUs de 8 y 10 GB, o en Macs de 16 GB, con llama.cpp.

## Benchmarks y rendimiento

La model card proporciona comparativas de divergencia KL respecto al modelo BF16 sobre seis benchmarks de decision retenidos (80 lecturas por benchmark). La precision global del BF16 indicada es del 79,8%.

Fichero de 7,0 GB (DMix Q6_K) frente a Q6_K estandar (dbirks) y NVFP4 oficial (NVIDIA):

| Benchmark | Tipo de tarea | DMix 7,0 GB | Q6_K 7,0 GB | NVFP4 oficial 7,1 GB |
|---|---|---|---|---|
| ARC-Challenge | eleccion, 4 opciones | 0,00002 | 0,00003 | 0,0014 |
| ANLI | eleccion, 3 opciones | 0,0009 | 0,0019 | 0,0095 |
| CLINC150 | eleccion, 151 intents | 0,0009 | 0,0019 | 0,0166 |
| When2Call | eleccion, accion de herramienta | 0,0002 | 0,0007 | 0,0033 |
| Amazon reviews | valoracion, 5 niveles | 0,0005 | 0,0004 | 0,0040 |
| SST-2 | si/no | 0,0001 | 0,0002 | 0,0018 |
| Global | | 0,0004 | 0,0009 | 0,0061 |
| Misma respuesta que BF16 | | 479/480 | 479/480 | 471/480 |
| Precision (BF16: 79,8 %) | | 79,8 % | 80,0 % | 79,4 % |

Fichero de 5,0 GB (DMix Q4_K_M) frente a Q4_K_M estandar (dbirks) y NVFP4 oficial:

| Benchmark | Tipo de tarea | DMix 5,0 GB | Q4_K_M 5,2 GB | NVFP4 oficial 7,1 GB |
|---|---|---|---|---|
| ARC-Challenge | eleccion, 4 opciones | 0,0010 | 0,0013 | 0,0014 |
| ANLI | eleccion, 3 opciones | 0,0066 | 0,0182 | 0,0095 |
| CLINC150 | eleccion, 151 intents | 0,0188 | 0,0337 | 0,0166 |
| When2Call | eleccion, accion de herramienta | 0,0010 | 0,0026 | 0,0033 |
| Amazon reviews | valoracion, 5 niveles | 0,0027 | 0,0063 | 0,0040 |
| SST-2 | si/no | 0,0004 | 0,0003 | 0,0018 |
| Global | | 0,0051 | 0,0104 | 0,0061 |
| Misma respuesta que BF16 | | 472/480 | 474/480 | 471/480 |
| Precision (BF16: 79,8 %) | | 80,2 % | 80,4 % | 79,4 % |

Fichero de 4,2 GB (DMix Q3_K_M): la model card indica que su KL medio es aproximadamente una cuarta parte del de un Q3_K_M estandar, pero la tabla comparativa aparece truncada en la informacion disponible y no se pueden recoger los valores por benchmark.

Resumen de comparativas declaradas por el autor:
- 7,0 GB: KL medio 0,50 veces el del Q6_K estandar (intervalo 95 %: 0,35-0,75); 0,071 veces el del NVFP4 oficial (0,054-0,093) y 128 MB mas pequeno.
- 5,0 GB: KL medio 0,49 veces el del Q4_K_M estandar (0,26-0,79); 0,2 GB mas pequeno en disco y 0,13 GB menos en GPU; frente al NVFP4 oficial, 0,83 veces el KL medio y 2,1 GB mas pequeno.

## Requisitos de hardware

- VRAM estimada: el fichero de 4,2 GB esta pensado para GPUs de 8 GB; el de 5,0 GB para GPUs de 10 GB; el de 7,0 GB para GPUs de 12 GB o Macs de 16 GB.
- En GPU, el fichero de 7,0 GB ocupa aproximadamente 70 MB (1 %) mas que un Q6_K estandar debido a las claves y valores a 8 bits, ya que llama.cpp mantiene el embedding de tokens en memoria de CPU.
- Cabe en GPUs de consumo: si, en tarjetas de 8, 10 y 12 GB de VRAM segun el fichero elegido; el de 5,0 GB es una buena opcion en Macs de 16 GB.
- Opciones de despliegue: llama.cpp (los ficheros estan en formato GGUF y el 5,0 GB es el que carga un `-hf` sin argumentos adicionales). No hay informacion sobre soporte en vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL global a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este DMix Q6_K (7,0 GB) | 8,49 B | no disponible | 0,0004 | openmdw-1.1 | Hugging Face (comunidad) |
| Q6_K estandar (dbirks, 7,0 GB) | 8,49 B | no disponible | 0,0009 | openmdw-1.1 | Hugging Face (comunidad) |
| NVFP4 oficial NVIDIA (7,1 GB) | 8,49 B | no disponible | 0,0061 | openmdw-1.1 | Hugging Face (NVIDIA) |
| Este DMix Q4_K_M (5,0 GB) | 8,49 B | no disponible | 0,0051 | openmdw-1.1 | Hugging Face (comunidad) |
| Q4_K_M estandar (dbirks, 5,2 GB) | 8,49 B | no disponible | 0,0104 | openmdw-1.1 | Hugging Face (comunidad) |
| Q3_K_M estandar (prithivMLmods, 4,2 GB) | 8,49 B | no disponible | no disponible (tabla truncada) | openmdw-1.1 | Hugging Face (comunidad) |

La comparativa se limita a cuantizaciones del mismo modelo base, ya que no se dispone de datos sobre modelos de decision alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria de Me-Daniel, no una publicacion oficial de NVIDIA; la precision y el comportamiento pueden diferir del BF16 original.
- En preguntas con opciones muy proximas, el fichero de 4,2 GB puede cambiar la respuesta; el autor recomienda usar un fichero mayor en casos ajustados.
- El fichero de 5,0 GB cambia dos respuestas mas que el Q4_K_M estandar (8 frente a 6 de 480), principalmente en CLINC150 (151 intents).
- El modelo no genera texto: solo produce probabilidades; cualquier uso que requiera explicaciones o razonamiento textual necesita otro modelo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en la documentacion disponible.
- La licencia openmdw-1.1 (etiquetada como "other" en el Hub) debe revisarse antes de uso comercial; no se detallan restricciones en la informacion disponible.
- Longitud de contexto no disponible, lo que impide garantizar el comportamiento con entradas largas.
- El repositorio ocupa 28,2 GB aunque los ficheros individuales sean de 4,2 a 7,0 GB, por lo que conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Me-Daniel/Nemotron-3.5-Decision-8B-7GB-GGUF
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
