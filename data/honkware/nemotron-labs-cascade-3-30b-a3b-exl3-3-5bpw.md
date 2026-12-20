# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-3.5bpw

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-exl3-3.5bpw es una cuantizacion en formato EXL3 (ExLlamaV3) a 3,5 bits por peso del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, realizada por el usuario Honkware. El modelo base es un modelo de lenguaje de arquitectura híbrida Nemotron-H con un total de 30.000 millones de parametros nominales (el repo cuantizado ocupa 15,0 GB y los metadatos del Hub reportan 7.473.456.704 parametros de pesos completos), orientado a generacion de texto, razonamiento, codigo agentico y uso de herramientas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de la familia Nemotron en GPUs de consumo con un compromiso medido entre tamano y calidad: segun la model card, la cuantizacion a 3,5 bpw ocupa 13,9 GiB de VRAM y presenta un incremento de perplejidad del +2,44 % respecto al modelo sin cuantizar (PPL 8,56 frente a 8,36 de referencia, evaluado en wiki2 con 10x2048 tokens).

Se distribuye bajo licencia openmdw-1.1 heredada del modelo base, con pesos en safetensors y requisito de la libreria exllamav3 para su carga. No dispone de datos de idiomas declarados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (arquitectura hibrida, segun tag `nemotron_h` del Hub) |
| Parametros totales | 30B nominales (7.473.456.704 parametros de pesos completos reportados en metadatos del Hub) |
| Parametros activos | No disponible (la nomenclatura A3B sugiere aproximadamente 3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 3,5 bpw (codebook mul1, head bits 5, out-scales auto); la coleccion del autor ofrece tambien 2,0, 2,5, 3,0, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (heredada del modelo base; la cuantizacion no anade restricciones) |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Nemotron-Labs de NVIDIA y emplea la arquitectura Nemotron-H, una arquitectura hibrida identificada por el tag `nemotron_h`. La nomenclatura "Cascade-3-30B-A3B" indica un modelo de tipo mixture-of-experts con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque la model card de la cuantizacion no detalla la configuracion interna de expertos ni la proporcion de capas de atencion frente a capas de estado recurrente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas especificas del modelo base en la informacion proporcionada.

La cuantizacion se ha realizado con la herramienta BlockQuant y ExLlamaV3 1.7.4, usando 250 filas y 2048 columnas de calibracion. La evaluacion de calidad de la cuantizacion se hizo con KL-divergence y perplejidad sobre wiki2 (10 secuencias de 2048 tokens) frente al modelo sin cuantizar.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline `text-generation`).
- Razonamiento, segun los tags `reasoning` del Hub.
- Codigo agentico, segun el tag `agentic-coding`.
- Uso de herramientas y function calling, segun el tag `tool-use`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de pensamiento extendido: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en un IDE o CLI de desarrollo mediante TabbyAPI (servidor HTTP compatible con OpenAI) para autocompletado y generacion de codigo, aprovechando su tamano reducido a 13,9 GiB de VRAM, que permite ejecutarlo en una GPU de consumo de gama alta.
- Agentes de codigo multi-paso: los tags `agentic-coding` y `tool-use` indican soporte para flujos donde el modelo invoca herramientas y encadena pasos de razonamiento; se usaria con un orquestador que exponga herramientas via function calling.
- Automatizacion de tareas con llamadas a API: al cargarse mediante TabbyAPI, expone una API compatible con OpenAI, lo que permite sustituir llamadas a modelos en la nube por inferencia local en pipelines existentes sin reescribir el cliente.
- Chat local en escritorio: con text-generation-webui y el loader ExLlamaV3 se puede desplegar una interfaz de chat en una estacion de trabajo con GPU consumer, sin dependencia de servicios externos.
- Evaluacion y prototipado de investigacion: el formato EXL3 con distintos niveles de bpw (2,0 a 6,0) permite estudiar el compromiso entre calidad y memoria en un mismo modelo, usando las metricas KL y PPL publicadas como referencia.
- Integracion embebida en pipelines Python: la API directa de ExLlamaV3 permite cargar el modelo en procesos propios para tareas de generacion por lotes, clasificacion o resumen, con control total sobre el entorno de ejecucion.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse en local con pesos safetensors y sin llamadas externas, es adecuado para procesar datos sensibles que no pueden salir de la infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye metricas de calidad de la cuantizacion frente al modelo sin cuantizar:

| Metrica | Valor (3,5 bpw) | Referencia sin cuantizar |
|---|---|---|
| Perplejidad (wiki2, 10x2048) | 8,56 | 8,36 |
| Delta de perplejidad | +2,44 % | — |
| KL mediana | 0,0404 | — |
| KL media | 0,0822 | — |
| KL p95 | 0,2849 | — |
| Tamano del repo | 15,0 GB | — |
| VRAM estimada | 13,9 GiB | — |

## Requisitos de hardware

- VRAM estimada para inferencia: 13,9 GiB segun la model card (tamano del repo 15,0 GB). Para contexto largo habria que anadir la memoria de la cache KV, no cuantificada en la informacion disponible.
- GPU recomendadas: no se especifican modelos concretos en la model card. Por el requisito de 13,9 GiB, encaja en GPUs con 16 GB o mas de VRAM, como RTX 4080, RTX 4090, RTX 5080 o superiores; en GPUs de datacenter como A100 o H100 sobra memoria.
- Cabe en GPU consumer: si, en tarjetas con al menos 16 GB de VRAM (por ejemplo RTX 4080/4090). En GPUs de 12 GB no cabe a 3,5 bpw; la variante de 2,0 bpw (8,3 GiB) si cabria.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui con loader ExLlamaV3, y la API Python directa de ExLlamaV3. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-exl3-3.5bpw (este) | 30B nominales (7,47B en pesos) | No disponible | EXL3 3,5 bpw | openmdw-1.1 | Hugging Face, 22 descargas |
| Nemotron-Labs-Cascade-3-30B-A3B-exl3-2.0bpw | 30B nominales | No disponible | EXL3 2,0 bpw (9,0 GB) | openmdw-1.1 | Hugging Face, misma coleccion |
| Nemotron-Labs-Cascade-3-30B-A3B-exl3-6.0bpw | 30B nominales | No disponible | EXL3 6,0 bpw (25,0 GB) | openmdw-1.1 | Hugging Face, misma coleccion |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B nominales | No disponible | safetensors sin cuantizar | openmdw-1.1 | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, otros MoE de 30B) no esta disponible en la informacion proporcionada. Dentro de la misma coleccion, el equilibrio entre calidad y memoria se puede leer en la tabla de cuantizaciones: 2,0 bpw pierde un +21,2 % de perplejidad, 3,0 bpw un +2,78 % y 6,0 bpw mejora ligeramente (-0,40 %) a costa de 23,2 GiB de VRAM.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; se remite a la documentacion de seguridad del modelo base de NVIDIA.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como modelo de lenguaje generativo, es esperable, pero no hay datos especificos.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan declarados en el Hub ni en la model card.
- Restricciones de licencia: licencia openmdw-1.1; la cuantizacion hereda los terminos del modelo base y no anade restricciones. Debe consultarse el repositorio upstream para condiciones de uso comercial y atribucion.
- La cuantizacion a 3,5 bpw introduce una degradacion medible de calidad (+2,44 % de perplejidad y KL media de 0,0822); para tareas sensibles a la precision conviene evaluar variantes de mayor bpw.
- Requiere la libreria exllamav3 (version de referencia 1.7.4) y no es compatible con otros runtimes de inferencia como llama.cpp, Ollama o vLLM segun la informacion disponible.
- El repositorio tiene solo 22 descargas y 0 likes en el momento de la consulta; es una cuantizacion de terceros, no oficial de NVIDIA, por lo que conviene validar su comportamiento en el caso de uso concreto.
- La VRAM indicada (13,9 GiB) no incluye la cache KV para contextos largos; el consumo real sera mayor.
- El tag `custom_code` del Hub indica que la carga puede requerir codigo personalizado.

## Enlaces

- Repositorio de la cuantizacion en Hugging Face: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-3.5bpw
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion completa de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- Coleccion SC EXL3: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- Variante 2,0 bpw: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-2.0bpw
- Variante 2,5 bpw: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-2.5bpw
- Variante 3,0 bpw: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-3.0bpw
- Variante 4,0 bpw: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-4.0bpw
- Variante 5,0 bpw: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-5.0bpw
- Variante 6,0 bpw: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-6.0bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
