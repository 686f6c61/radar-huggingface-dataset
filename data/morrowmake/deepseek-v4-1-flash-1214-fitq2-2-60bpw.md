# Morrowmake/DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw

## Resumen

DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw es una cuantizacion del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek) publicada por el usuario Morrowmake mediante la herramienta FITQ 2.0. Se trata de un checkpoint de precision reducida que comprime los pesos a una media de 2,60 bits por peso (bpw), reduciendo el peso total en GPU a 175,67 GiB frente a los 366,1 GB del repositorio en disco. El modelo es multimodal (pipeline image-text-to-text) y esta orientado a generacion conversacional con soporte de vision.

La relevancia de esta version radica en que permite ejecutar en un unico nodo de GPU (compatibilidad nativa TP=1) un modelo que en su version BF16 original excede ampliamente la VRAM disponible en configuraciones de 8 GPU consumer o de gama alta. Incluye un drafter MTP/DSpark cuantizado a `fq4` (6,74 GiB) para decodificacion especulativa y tablas Engram en host RAM (138,76 GiB en formato `packedrow fq6`). La ficha tecnica del modelo base original no se proporciona mas alla de los datos de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base DeepSeek-V4.1-Flash-1214 (arquitectura no detallada en la informacion disponible); incluye decodificador MTP/DSpark de 3 capas y tablas Engram |
| Parametros totales | No disponible (alcance del recuento de parametros sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (evaluado hasta 16K tokens) |
| Tipos de cuantizacion | FITQ 2.0 con mezcla de codigos: `fq0p75` a `fq6`, `plain8`; media global 2,60 bpw; activaciones A8 (block-128, dinamica) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (49 shards) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un modelo multimodal de tipo image-text-to-text del que no se detallan en la informacion disponible datos concretos sobre su arquitectura interna (atencion, capas, dimensiones) ni sobre el corpus de entrenamiento, el numero de tokens o si se aplicaron RLHF, DPO u otras tecnicas de alineacion. Lo que si se documenta es que incorpora un módulo Engram con tablas de consulta externas y un decodificador especulativo integrado de 3 capas tipo MTP/DSpark.

La cuantizacion FITQ 2.0 realizada por Morrowmake asigna codigos de distinta precision segun la sensibilidad de cada tensor: los pesos mas criticos usan `fq4`–`plain8` (4–8 bpw) y los mayoritarios se reparten entre `fq2p5` (2,50 bpw, 36,1% del peso) y `fq3` (3,00 bpw, 34,8%). Las activaciones se cuantizan de forma dinamica a A8 por bloques de 128 elementos. El drafter MTP se cuantiza a `fq4` (6,74 GiB, ahorro de 19,74 GiB frente a BF16), manteniendo cabezas y tensores de control en precision exacta. Las tablas Engram se almacenan en host RAM comprimidas a 6 bits (`packedrow fq6`).

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento multimodal: entrada de imagenes y texto (pipeline image-text-to-text).
- Soporte de modos agenticos y estructurados (la evaluacion incluye dominios `agentic` y `structured`).
- Decodificacion especulativa integrada mediante un drafter MTP/DSpark de 3 capas para acelerar la generacion.
- Capacidad multilingue (la evaluacion cubre el dominio `multilingual`).
- Compatibilidad nativa con tensor parallelism TP=1 (inferencia en una sola particion).
- No se documenta explicitamente soporte de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal en produccion: el modelo acepta imagenes y texto en conversaciones multi-turno, permitiendo atender consultas donde el usuario adjunta capturas o documentos escaneados, con una huella de 175,67 GiB en GPU ejecutable en un unico nodo TP=1.
- Asistentes de codigo autoalojados: el dominio `code` muestra la mejor fidelidad tras la cuantizacion (KL directo 0,00426, top-1 98,69%), por lo que es un candidato adecuado para autocompletado y generacion asistida en entornos con datos sensibles que no pueden salir a APIs externas.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, se usa para extraer informacion de facturas, formularios o capturas, y el dominio `structured` conserva un top-1 del 98,70%.
- Despliegue de agentes de largo alcance: con evaluacion de contexto largo a 16K tokens y dominio `agentic` con top-1 del 96,89%, el modelo puede sostener hilos multi-paso en flujos de automatizacion donde se encadenan llamadas a herramientas del sistema (la capacidad de tool calling no esta confirmada en la informacion disponible).
- Investigacion sobre cuantizacion de modelos: el checkpoint sirve como referencia reproducible de FITQ 2.0, con verificacion de integridad mediante `fitq verify .` y metricas de fidelidad KL frente a BF16, adecuado para estudios comparativos de esquemas de precision mixta.
- Servicio de chat multilingue self-hosted: el dominio `multilingual` presenta KL 0,01728 y top-5 del 99,98%, un deterioro contenido que justifica usar esta version para atencion en varios idiomas desplegada en infraestructura propia.
- Aceleracion mediante decodificacion especulativa: el drafter MTP cuantizado (6,74 GiB) permite configurar decodificacion especulativa en entornos con GPU de gama alta sin duplicar los requisitos de VRAM.

## Benchmarks y rendimiento

Los datos disponibles son metricas de fidelidad de la cuantizacion frente a BF16 del modelo base (no benchmarks de tareas como MMLU o HumanEval).

| Metrica | Valor |
|---|---:|
| KL geometrica por dominio | 0,01146 (nucleo 7 dominios: 0,01048) |
| KL forward agrupada | 0,01679 |
| KL reverse agrupada | 0,01702 |
| Acuerdo top-1 | 96,26% |
| Acuerdo top-5 | 99,93% |
| Perplejidad BF16 -> FITQ 2.0 | 1,974 -> 1,979 (+0,25%) |
| Flips de alta confianza (p >= 0,90) | 14 / 58.771 (0,024%) |

| Dominio | Forward KL | Top-1 | Delta PPL |
|---|---:|---:|---:|
| `code` | 0,00426 | 98,69% | +0,18% |
| `structured` | 0,00510 | 98,70% | -0,24% |
| `stem` | 0,00647 | 97,92% | +0,08% |
| `agentic` | 0,01012 | 96,89% | +0,14% |
| `long_context` (16K) | 0,01300 | 96,37% | +0,56% |
| `multilingual` | 0,01728 | 96,21% | +0,81% |
| `chat` | 0,02133 | 94,20% | -0,04% |
| `raw_anchor` | 0,04367 | 92,90% | +0,02% |

La evaluacion se realizo con `fitq eval` sobre 84 documentos (72 de 4K y 12 de 16K; 90.115 tokens puntuados), batch_size=1 y activacion A8 block-128 sin solapamiento de calibracion.

## Requisitos de hardware

- VRAM estimada en inferencia: 175,67 GiB de pesos GPU en total (168,56 GiB del backbone de texto, 0,34 GiB de vision y 6,74 GiB del drafter MTP `fq4`), mas cache KV y overhead de runtime. El sistema necesita ademas 138,76 GiB de host RAM para las tablas Engram comprimidas.
- GPU recomendadas: configuraciones multi-GPU de gama profesional (por ejemplo paquetes de H100/A100 con 80 GB cada uno) capaces de sumar ~176 GiB de VRAM, lo que exige al menos tres GPUs de 80 GB o un nodo dedicado equivalente. No cabe en una GPU consumer individual (24 GB) ni en configuraciones consumer tipicas; compaquete de 4x24 GB (~96 GiB) tampoco alcanza y el soporte en inferencia dividida no esta documentado.
- Compatibilidad nativa TP=1 indicada en la model card: significa que el checkpoint esta diseñado para un solo nivel de tensor parallelism, limitando la flexibilidad de reparto.
- Opciones de despliegue: no se documentan en la informacion disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El formato `fitq` y la verificacion via `fitq verify .` sugieren dependencia de la herramienta FITQ del autor.
- Latencia y throughput: no documentados. La presencia del drafter MTP esta orientada a acelerar la generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw | No disponible | No disponible | MIT | FITQ / safetensors | Cuantizado a 2,60 bpw; 175,67 GiB GPU + 138,76 GiB host RAM |
| DeepSeek-V4.1-Flash-1214 (original) | No disponible | No disponible | MIT (tag heredado) | safetensors | BF16 de referencia; la cuantizacion ahorra ~187 GB de disco |

No se disponen de datos de modelos comparables en la misma categoria en la informacion proporcionada. Las alternativas de codigo abierto equiparables en tamano multimodal (p. ej. sistemas mixtos de vision-lenguaje de gran escala) no estan documentadas aqui; por tanto, la comparativa queda limitada al propio modelo base.

## Limitaciones y advertencias

- Sesgos: no documentados; al tratarse de un modelo de gran escala es esperable heredar sesgos del modelo base, que no se han evaluado.
- Riesgo de alucinacion: no se proporcionan evaluaciones de alucinacion. La cuantizacion introduce un 3,74% de desacuerdo top-1 frente a BF16, concentrado especialmente en `raw_anchor` (7,10% de desacuerdo top-1).
- Limitaciones de contexto: pese a evaluarse solo a 4K y 16K, la longitud maxima real no se indica; el dominio `long_context` muestra el mayor delta de perplejidad (+0,56%).
- Idioma: el dominio `multilingual` presenta el mayor delta de perplejidad entre los dominios comunes (+0,81%), lo que sugiere una fidelidad algo menor fuera del ingles.
- Licencia: MIT, permite uso comercial, pero el modelo base podria tener condiciones adicionales que no se detallan en la model card; conviene revisar la ficha del modelo original antes de un despliegue comercial.
- Requisitos de herramientas: la inferencia probablemente depende de la libreria FITQ del autor (repositorio GitHub) y no de runtimes estandar como vLLM o llama.cpp, un riesgo operativo a valorar en produccion.
- Tablas Engram comprimidas a 6 bits: la propia model card advierte que se han comprimido para encajar en limites de RAM; recomienda sustituirlas por las tablas sin comprimir del modelo base si el host tiene memoria suficiente.
- Envergadura del despliegue: 175,67 GiB de VRAM y 138,76 GiB de RAM dejan este checkpoint fuera del alcance de equipos individuales; verificar la compatibilidad real con TP=1 y con el stack de inferencia elegido antes de planificar el servicio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Morrowmake/DeepSeek-V4.1-Flash-1214-FITQ2-2.60bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio FITQ: https://github.com/Morrowmake/fitq
