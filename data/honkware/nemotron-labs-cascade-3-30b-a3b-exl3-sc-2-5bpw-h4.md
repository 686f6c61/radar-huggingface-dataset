# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-2.5bpw-H4

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de tipo MoE (mixture of experts) con arquitectura hibrida que combina capas transformer con capas Mamba-2, desarrollado por NVIDIA bajo el paraguas Nemotron Labs. Este repositorio concreto es una cuantizacion EXL3 realizada por Honkware a 2.5 bits por peso (SC, self-sampled calibration), que reduce el modelo base a 10.9 GB en disco y aproximadamente 10.2 GiB de VRAM.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B parametros totales en GPUs de consumo, gracias a la compresion agresiva a 2.5 bpw con una perdida de perplejidad del +7.43% respecto al modelo sin cuantizar (PPL 8.98 frente a 8.36 en wiki2, 10x2048). El modelo esta orientado a razonamiento, codigo agentico y uso de herramientas.

El modelo base tiene 30B parametros totales con 3B activos por token (segun la nomenclatura A3B), lo que explica que los pesos cuantizados ocupen solo 5.458.800.704 parametros en el repositorio. La cuantizacion EXL3 requiere el runtime ExLlamaV3 para su carga e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida transformer + Mamba-2 con MoE (tipo `nemotron_h`) |
| Parametros totales | 30B (modelo base); 5.458.800.704 parametros en pesos cuantizados |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2.5 bpw (SC); existen variantes de 2.0 a 6.0 bpw en la coleccion del autor |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (hereda la del modelo base) |
| Formato de pesos | safetensors (EXL3, requiere ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida `nemotron_h` que combina capas de atencion transformer con capas Mamba-2 (state space model), organizadas en un esquema MoE con expertos compartidos y expertos enrutados. La asignacion de bits de la cuantizacion SC revela la estructura interna: 24 tensores de atencion (q/k/v/o_proj) a 5.67 bpw de media, 46 tensores Mamba-2 (in/out_proj) a 5.21 bpw, 46 tensores de expertos compartidos (up/down_proj) a 4.96 bpw y 5888 tensores de expertos enrutados (up/down_proj) a 2.37 bpw. Esto indica que la mayor parte de los parametros reside en los expertos enrutados del MoE, que son los que soportan la mayor compresion.

La cuantizacion se realizo con la herramienta BlockQuant de Honkware usando ExLlamaV3 1.7.4, codebook `mul1`, head bits 4, out-scales `auto` y calibracion SC con 250 filas y 2048 columnas (self-sampled trace). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento (etiquetas think segun los tags del repositorio).
- Codigo agentico y uso de herramientas (tool calling / function calling).
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo local en estacion de trabajo: con 10.2 GiB de VRAM el modelo cabe en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) y permite autocompletado, refactorizacion y generacion de tests sin depender de APIs externas.
- Agente de desarrollo con tool calling: el modelo soporta function calling y razonamiento multi-paso, por lo que puede integrarse en pipelines que invocan herramientas (ejecucion de comandos, consultas a APIs, edicion de ficheros) dentro de un bucle agentico.
- Razonamiento con modo think: para tareas de analisis, depuracion o planificacion donde se requiere una cadena de razonamiento explicita antes de la respuesta final.
- Servidor local compatible con OpenAI: mediante TabbyAPI se expone una API HTTP compatible con clientes OpenAI, util para prototipado de aplicaciones que luego migraran a un endpoint remoto.
- Chat local en interfaz web: con text-generation-webui y el loader ExLlamaV3 se puede desplegar una interfaz conversacional para uso personal o de equipo pequeno.
- Evaluacion de cuantizaciones: la coleccion de variantes de 2.0 a 6.0 bpw permite comparar el compromiso entre tamano y calidad (KL, PPL) para elegir el punto optimo segun la VRAM disponible.
- Procesamiento por lotes en GPU de consumo: el bajo consumo de VRAM (10.2 GiB) deja margen para el contexto KV y permite ejecutar el modelo junto con otros procesos en una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de calidad son las metricas de cuantizacion frente al modelo sin cuantizar (PPL 8.36 en wiki2, 10x2048):

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2.0 (SC) | 9.0 GB | 8.3 GiB | 0.1455 | 0.3067 | 1.1501 | 9.66 | +15.6% |
| 2.5 (SC) | 10.9 GB | 10.2 GiB | 0.0849 | 0.1775 | 0.6509 | 8.98 | +7.43% |
| 3.0 (SC) | 13.0 GB | 12.1 GiB | 0.0423 | 0.0917 | 0.3292 | 8.62 | +3.08% |
| 3.5 (SC) | 15.0 GB | 13.9 GiB | 0.0254 | 0.0560 | 0.1950 | 8.55 | +2.32% |
| 4.0 (SC) | 17.0 GB | 15.8 GiB | 0.0146 | 0.0333 | 0.1160 | 8.42 | +0.76% |
| 5.0 (SC) | 21.0 GB | 19.5 GiB | 0.0072 | 0.0168 | 0.0581 | 8.38 | +0.28% |
| 6.0 (SC) | 24.9 GB | 23.1 GiB | 0.0045 | 0.0119 | 0.0389 | 8.37 | +0.16% |

## Requisitos de hardware

- VRAM estimada para inferencia: 10.2 GiB para los pesos a 2.5 bpw, mas el espacio necesario para la cache KV segun la longitud de contexto.
- GPUs recomendadas: RTX 4090 (24 GB), RTX 4080/4070 Ti Super (16 GB) o superiores; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en GPUs con al menos 12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090).
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API Python directa de ExLlamaV3. No es compatible con llama.cpp, Ollama ni vLLM, ya que el formato EXL3 requiere ExLlamaV3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B (EXL3 2.5 bpw) | 30B totales / 3B activos | no disponible | PPL 8.98 (wiki2, 10x2048) | openmdw-1.1 | Hugging Face, requiere ExLlamaV3 |
| Nemotron-Labs-Cascade-3-30B-A3B (base sin cuantizar) | 30B totales / 3B activos | no disponible | PPL 8.36 (referencia) | openmdw-1.1 | Hugging Face |
| Nemotron-Labs-Cascade-3-30B-A3B (EXL3 4.0 bpw) | 30B totales / 3B activos | no disponible | PPL 8.42 (+0.76%) | openmdw-1.1 | Hugging Face, ~15.8 GiB VRAM |
| Otros modelos comparables de 30B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos de terceros comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 2.5 bpw introduce una degradacion medible: +7.43% de perplejidad y KL medio de 0.1775 respecto al modelo sin cuantizar. Para tareas sensibles a la precision puede ser preferible la variante de 3.0 o 4.0 bpw.
- El formato EXL3 solo es compatible con ExLlamaV3 (y cargadores que lo integren como TabbyAPI o text-generation-webui). No funciona con llama.cpp, Ollama, vLLM ni TGI.
- La licencia openmdw-1.1 hereda las condiciones del modelo base; es necesario revisar los terminos del repositorio de NVIDIA para uso comercial.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base en la documentacion proporcionada.
- El repositorio tiene 28 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria extensa de la calidad de esta cuantizacion concreta.
- Al ser una cuantizacion de terceros (Honkware), no esta respaldada oficialmente por NVIDIA; para produccion conviene validar el comportamiento en las tareas objetivo frente al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-2.5bpw-H4
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- Coleccion de cuantizaciones EXL3 estandar: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
