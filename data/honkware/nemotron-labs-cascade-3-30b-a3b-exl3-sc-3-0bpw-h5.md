# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-3.0bpw-H5

## Resumen

Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-3.0bpw-H5 es una cuantizacion en formato EXL3 (ExLlamaV3) a 3,0 bits por peso del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Honkware. El modelo base es un hibrido de arquitectura Mamba-2 y atencion con mezcla de expertos (MoE), orientado a razonamiento, programacion agentica y uso de herramientas.

La cuantizacion emplea la receta SC (self-sampled calibration) de BlockQuant, con asignacion variable de bits por tipo de modulo: los expertos enrutados del MoE reciben unos 2,87 bpw de media, mientras que atencion, Mamba-2 y expertos compartidos se mantienen entre 5,5 y 6,17 bpw. El resultado ocupa 13,0 GB en disco y requiere unos 12,1 GiB de VRAM, con una perdida de perplejidad del +3,08 % respecto al modelo sin cuantizar (PPL 8,62 frente a 8,36 en wiki2, 10x2048).

Su relevancia radica en que permite ejecutar un modelo MoE de 30B con solo 6.477.122.624 parametros de pesos almacenados en GPUs de consumo de gama alta, manteniendo las capacidades de razonamiento y tool calling del modelo original. La licencia es openmdw-1.1, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion con mezcla de expertos (MoE), segun metadatos del modelo base (tipo nemotron_h) |
| Parametros totales | 30B en el modelo base (por el nombre del repo); 6.477.122.624 parametros en los pesos cuantizados del repo |
| Parametros activos | No disponible (modelo MoE, pero el numero de parametros activos no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bpw (SC, codebook mul1, head bits 5); la coleccion del autor incluye 2,0, 2,5, 3,5, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (https://openmdw.ai/license/1-1/), heredada del modelo base |
| Formato de pesos | safetensors con formato EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base combina capas Mamba-2 (state space model) con capas de atencion y una mezcla de expertos con expertos enrutados y expertos compartidos. La asignacion de bits de la cuantizacion refleja esta estructura: 24 tensores de atencion (q/k/v/o_proj) a 6,17 bpw de media, 46 tensores Mamba-2 (in/out_proj) a 5,72 bpw, 46 tensores de expertos compartidos (up/down_proj) a 5,50 bpw y 5.888 tensores de expertos enrutados (up/down_proj) a 2,87 bpw. Esta distribucion concentra la compresion en los expertos enrutados, que se activan de forma dispersa, y preserva mayor precision en las capas densas.

La cuantizacion se realizo con BlockQuant y ExLlamaV3 1.7.4, usando calibracion self-sampled de 250 filas por 2048 columnas, codebook mul1, head bits 5 y out-scales automaticos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO, ya que la model card de esta cuantizacion no los detalla.

## Capacidades

- Generacion de texto y razonamiento, segun las etiquetas del repo (reasoning).
- Programacion agentica (agentic-coding) y uso de herramientas (tool-use, function calling).
- Conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Soporte de modo de razonamiento con etiquetas think, segun la etiqueta reasoning del repo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en un servidor compatible con OpenAI mediante TabbyAPI para autocompletar y generar codigo en un flujo de trabajo de desarrollo, aprovechando las etiquetas agentic-coding y tool-use del modelo base.
- Agentes autonomos con uso de herramientas: con soporte de function calling, el modelo puede encadenar llamadas a APIs y ejecutar tareas multi-paso en pipelines de automatizacion, siempre que el contexto lo permita (longitud no disponible).
- Razonamiento con modo think en local: para tareas de analisis o resolucion de problemas donde se necesita una traza de razonamiento, el modelo puede desplegarse en una GPU de consumo con 12,1 GiB de VRAM.
- Chat local en interfaz web: mediante text-generation-webui con el loader ExLlamaV3, el modelo sirve como asistente conversacional en estacion de trabajo sin conexion.
- Evaluacion de cuantizaciones en investigacion: el repo incluye metricas KL y PPL frente al modelo sin cuantizar, lo que permite estudiar el impacto de la compresion a 3 bpw en un MoE hibrido.
- Prototipado de pipelines de inferencia: la API Python de ExLlamaV3 permite embeber el modelo en scripts propios para pruebas de latencia y calidad antes de pasar a un despliegue mayor.
- Servidor HTTP compatible con OpenAI: TabbyAPI expone el modelo como endpoint drop-in para clientes OpenAI, util en entornos de desarrollo internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de calidad de cuantizacion frente al modelo sin cuantizar (wiki2, 10x2048, PPL de referencia 8,36):

| Metrica | Valor (3,0 bpw SC) |
|---|---|
| med KL | 0,0423 |
| mean KL | 0,0917 |
| p95 KL | 0,3292 |
| PPL | 8,62 |
| Delta PPL | +3,08 % |

## Requisitos de hardware

- VRAM estimada: 12,1 GiB para el modelo a 3,0 bpw (13,0 GB en disco), segun la model card.
- GPU recomendadas: no especificadas en la informacion; por tamano, cabe en GPUs de consumo con 16 GB o mas (por ejemplo, RTX 4080/4090) y en GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, con al menos 12,1 GiB de VRAM disponibles para los pesos; el margen para contexto y KV cache depende de la longitud de contexto, que no se detalla.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API Python de ExLlamaV3. No es compatible con llama.cpp, Ollama ni TGI, ya que el formato es EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-3.0bpw-H5 | 30B base (6,48B en pesos cuantizados) | No disponible | PPL 8,62 (+3,08 % vs base) | openmdw-1.1 | Hugging Face, formato EXL3 |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base sin cuantizar) | 30B | No disponible | PPL 8,36 | openmdw-1.1 | Hugging Face |
| Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-4.0bpw-H6 | 30B base | No disponible | PPL 8,42 (+0,76 % vs base) | openmdw-1.1 | Hugging Face, formato EXL3 |
| Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-2.0bpw-H4 | 30B base | No disponible | PPL 9,66 (+15,6 % vs base) | openmdw-1.1 | Hugging Face, formato EXL3 |

No se dispone de datos de benchmarks de tareas (razonamiento, codigo, matematicas) para comparar con modelos de otras familias.

## Limitaciones y advertencias

- La cuantizacion a 3,0 bpw introduce una perdida de perplejidad del +3,08 % frente al modelo sin cuantizar; para tareas sensibles a la precision puede ser preferible la version de 4,0 bpw o superior.
- El formato EXL3 solo es compatible con ExLlamaV3 y sus frontends (TabbyAPI, text-generation-webui); no funciona con llama.cpp, Ollama ni TGI.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en esta model card; se remite a la documentacion del repositorio nvidia/Nemotron-Labs-Cascade-3-30B-A3B.
- La longitud de contexto no esta documentada en la informacion proporcionada, lo que impide planificar despliegues con ventanas largas.
- La licencia openmdw-1.1 es una licencia "other" con terminos propios; debe revisarse el enlace de la licencia y la documentacion del modelo base antes de uso comercial.
- El repo tiene solo 35 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.
- La cuantizacion usa calibracion self-sampled de 250x2048; el comportamiento en dominios alejados de la calibracion no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-SC-3.0bpw-H5
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- Coleccion de cuantizaciones EXL3 estandar: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
