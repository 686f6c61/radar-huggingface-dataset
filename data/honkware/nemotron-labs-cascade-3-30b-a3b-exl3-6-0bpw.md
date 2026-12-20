# Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-6.0bpw

## Resumen

Esta ficha describe `Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-6.0bpw`, una cuantizacion en formato EXL3 a 6,0 bits por peso (bpw) del modelo base `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`. El trabajo de cuantizacion lo firma Honkware y esta pensado para su uso con ExLlamaV3, la libreria de inferencia de alto rendimiento para GPUs NVIDIA. El repositorio ocupa 25,0 GB en disco y requiere aproximadamente 23,2 GiB de VRAM para cargar los pesos, segun la model card.

El modelo base es un Nemotron de NVIDIA con arquitectura `nemotron_h`, etiquetado para tareas de razonamiento, programacion agentica y uso de herramientas. Los metadatos del Hub indican 12.476.932.160 parametros en los pesos, aunque la nomenclatura "30B-A3B" del nombre sugiere un modelo de mezcla de expertos (MoE) con unos 30.000 millones de parametros totales y unos 3.000 millones activos por token; la discrepancia entre ambas cifras no queda aclarada en la informacion disponible.

La relevancia de esta ficha es practica: permite ejecutar localmente un modelo de la familia Nemotron en una unica GPU de gama alta o en varias consumer, con una perdida de calidad medida muy baja respecto al modelo sin cuantizar (perplejidad 8,33 frente a 8,36 de referencia, un -0,40 % en la metrica delta PPL). Es una opcion util para desarrolladores que quieren inferencia local con licencia permisiva y soporte de herramientas, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (familia Nemotron de NVIDIA; detalles internos no disponibles) |
| Parametros totales | 12.476.932.160 segun metadatos del Hub (el nombre indica ~30B totales; discrepancia no aclarada) |
| Parametros activos | ~3B indicado por el sufijo A3B del nombre (no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (6,0 bpw, codebook `mul1`, head bits 6, out-scales `auto`); la coleccion del autor incluye versiones de 2,0, 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (hereda los terminos del modelo base) |
| Formato de pesos | safetensors en formato EXL3, libreria `exllamav3` |
| Tamano del repositorio | 25,0 GB |
| VRAM estimada | 23,2 GiB |
| Calibracion | 250 filas x 2048 columnas |
| Version de ExLlamaV3 usada | 1.7.4 |
| Herramienta de cuantizacion | BlockQuant (Honkware) |

## Arquitectura y entrenamiento

El modelo base pertenece a la arquitectura `nemotron_h` de NVIDIA. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de atencion, tipo de atencion (completa, lineal o hibrida), ni sobre si emplea mezcla de expertos de forma efectiva pese al sufijo "A3B" del nombre. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar.

La innovacion tecnica destacable de esta ficha concreta es la cuantizacion EXL3 a 6,0 bpw realizada con BlockQuant. La model card reporta las metricas de fidelidad frente al modelo sin cuantizar evaluadas sobre `wiki2, 10x2048`: KL mediana 0,0056, KL media 0,0138, KL p95 0,0456 y perplejidad 8,33 frente a 8,36 de referencia. Esto supone una degradacion practicamente nula en perplejidad (-0,40 %), lo que convierte a esta version de 6,0 bpw en la mas fiel de la coleccion publicada por el autor. Para comparar, la version de 2,0 bpw sube la perplejidad un +21,2 % y la de 4,0 bpw un +1,21 %.

## Capacidades

- Generacion de texto conversacional y de proposito general, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento explicito, indicado por la etiqueta `reasoning` del repositorio. La model card no detalla si emplea etiquetas think ni como se activan.
- Programacion agentica (`agentic-coding`): el modelo esta etiquetado para tareas de codigo en entornos con agentes.
- Uso de herramientas (`tool-use`): soporte de llamadas a funciones y herramientas, segun las etiquetas del repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento explicito, decodificacion especulativa u otras optimizaciones: no disponibles.

## Casos de uso

- Asistente de programacion local en IDE: el modelo esta etiquetado para `agentic-coding` y `tool-use`, por lo que puede integrarse en flujos donde el asistente invoque herramientas (ejecucion de tests, lectura de ficheros, busqueda en repositorio) y razone en varios pasos. Al ejecutarse en ExLlamaV3 con 23,2 GiB de VRAM, es viable en una estacion de trabajo con una RTX 4090 de 24 GB o una A6000.
- Servidor HTTP compatible con OpenAI mediante TabbyAPI: la model card indica explicitamente que TabbyAPI es el loader recomendado para exponer el modelo como servidor compatible con clientes OpenAI, lo que permite sustituir llamadas a API externas en pipelines existentes sin reescribir el codigo cliente.
- Chat local con interfaz web mediante text-generation-webui: el autor documenta el uso del loader ExLlamaV3 en text-generation-webui, adecuado para prototipado, evaluacion cualitativa y uso personal con privacidad de datos.
- Agentes autonomos multi-paso: la combinacion de etiquetas `reasoning`, `agentic-coding` y `tool-use` lo hace candidato para bucles de agente que planifican, llaman a herramientas y verifican resultados, siempre que el contexto disponible sea suficiente (longitud de contexto no disponible en la ficha).
- Generacion de codigo en pipelines de CI/CD: al soportar tool calling y ejecutarse localmente, puede usarse para revisiones de codigo, generacion de tests o resumen de cambios en entornos donde no se permite enviar codigo a servicios externos.
- Evaluacion de cuantizaciones y benchmarking de inferencia: la coleccion del autor incluye versiones de 2,0 a 6,0 bpw con metricas KL y PPL publicadas, lo que facilita comparar el compromiso calidad/VRAM en un mismo modelo y elegir el punto adecuado para cada hardware.
- Razonamiento en tareas de analisis tecnico: la etiqueta `reasoning` sugiere uso en tareas que requieren cadena de pensamiento, como diagnostico de errores o analisis de documentacion tecnica, aunque no hay benchmarks publicados que cuantifiquen esta capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica metrica de rendimiento publicada es la fidelidad de la cuantizacion frente al modelo sin cuantizar, evaluada sobre `wiki2, 10x2048`:

| Version | BPW | Tamano | VRAM | KL mediana | KL media | KL p95 | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2.0 bpw | 2,0 | 9,0 GB | 8,3 GiB | 0,2007 | 0,3645 | 1,2751 | 10,13 | +21,2 % |
| 2.5 bpw | 2,5 | 10,9 GB | 10,2 GiB | 0,1040 | 0,1908 | 0,6545 | 8,88 | +6,20 % |
| 3.0 bpw | 3,0 | 13,0 GB | 12,1 GiB | 0,0647 | 0,1251 | 0,4308 | 8,59 | +2,78 % |
| 3.5 bpw | 3,5 | 15,0 GB | 13,9 GiB | 0,0404 | 0,0822 | 0,2849 | 8,56 | +2,44 % |
| 4.0 bpw | 4,0 | 17,0 GB | 15,8 GiB | 0,0243 | 0,0514 | 0,1761 | 8,46 | +1,21 % |
| 5.0 bpw | 5,0 | 21,0 GB | 19,5 GiB | 0,0146 | 0,0316 | 0,1089 | 8,42 | +0,72 % |
| 6.0 bpw (esta ficha) | 6,0 | 25,0 GB | 23,2 GiB | 0,0056 | 0,0138 | 0,0456 | 8,33 | -0,40 % |

Referencia sin cuantizar: PPL 8,36.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,2 GiB segun la model card, solo para los pesos. Hay que anadir el espacio de la cache KV, que depende de la longitud de contexto (no disponible) y del batch.
- GPU recomendadas: una RTX 4090 de 24 GB queda muy justa (23,2 GiB de pesos mas cache KV), por lo que en la practica se recomienda una GPU con 32 GB o mas (A6000, A100 40/80 GB, H100) o repartir el modelo entre varias GPU.
- Cabe en consumer GPU: si, en RTX 4090 de 24 GB solo con contexto muy corto y batch 1; para contexto largo se necesita una consumer de 32 GB (por ejemplo RTX 5090) o varias GPU. Las versiones de 4,0 bpw (15,8 GiB) y 3,5 bpw (13,9 GiB) de la coleccion encajan mejor en consumer de 16-24 GB.
- Opciones de despliegue: ExLlamaV3 (API Python directa), TabbyAPI (servidor HTTP compatible con OpenAI) y text-generation-webui (loader ExLlamaV3). No hay soporte documentado en la ficha para vLLM, llama.cpp, Ollama ni TGI, ya que el formato EXL3 es especifico de ExLlamaV3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Descarga: `hf download Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-6.0bpw --local-dir ./Nemotron-Labs-Cascade-3-30B-A3B-exl3-6.0bpw`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento fiable. La comparativa mas directa disponible es entre las distintas cuantizaciones del mismo modelo publicadas por el autor:

| Version | BPW | Tamano | VRAM | PPL | Delta PPL | Licencia |
|---|---:|---:|---:|---:|---:|---|
| 2.0 bpw | 2,0 | 9,0 GB | 8,3 GiB | 10,13 | +21,2 % | openmdw-1.1 |
| 3.0 bpw | 3,0 | 13,0 GB | 12,1 GiB | 8,59 | +2,78 % | openmdw-1.1 |
| 4.0 bpw | 4,0 | 17,0 GB | 15,8 GiB | 8,46 | +1,21 % | openmdw-1.1 |
| 5.0 bpw | 5,0 | 21,0 GB | 19,5 GiB | 8,42 | +0,72 % | openmdw-1.1 |
| 6.0 bpw (esta ficha) | 6,0 | 25,0 GB | 23,2 GiB | 8,33 | -0,40 % | openmdw-1.1 |

Para comparar con modelos de otros autores de tamano y categoria similares, no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; hay que consultar la documentacion de seguridad del modelo base en NVIDIA.
- Riesgo de alucinacion: no cuantificado en la ficha; como todo modelo generativo de texto, existe riesgo, y no hay benchmarks publicados que lo midan.
- Longitud de contexto e idiomas soportados: no disponibles. Esto limita la planificacion de casos de uso con documentos largos o idiomas distintos del ingles.
- Restricciones de licencia: la licencia es openmdw-1.1, heredada del modelo base. La cuantizacion no anade restricciones adicionales segun el autor, pero los terminos de uso, cita y seguridad son los del repositorio de NVIDIA y deben revisarse antes de uso comercial.
- Dependencia de ExLlamaV3: el formato EXL3 solo es utilizable con ExLlamaV3, TabbyAPI o text-generation-webui con loader ExLlamaV3. No es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que restringe las opciones de despliegue en produccion.
- Consumo de VRAM: 23,2 GiB solo para pesos deja poco margen en GPU de 24 GB; con contexto largo o batch mayor de 1 no cabe en consumer de 24 GB.
- Incertidumbre sobre el tamano real: los metadatos del Hub indican 12,48 mil millones de parametros, mientras que el nombre del modelo sugiere ~30B totales y ~3B activos. Esta discrepancia debe verificarse antes de dimensionar hardware.
- Repositorio con muy poca traccion (29 descargas, 0 likes en el momento de la consulta): no hay evidencia comunitaria de calidad en produccion ni reportes independientes de fallos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-6.0bpw
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion de cuantizaciones EXL3 del autor: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-6b26d2fbb00bd45ef861e713
- Coleccion SC EXL3: https://huggingface.co/collections/Honkware/nemotron-labs-cascade-3-30b-a3b-exl3-sc-6b26d2fb240dc30859631da2
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- BlockQuant: https://github.com/Honkware/blockquant
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Versiones hermanas: 2.0 bpw (https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-2.0bpw), 2.5 bpw (https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-2.5bpw), 3.0 bpw (https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-3.0bpw), 3.5 bpw (https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-3.5bpw), 4.0 bpw (https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-4.0bpw), 5.0 bpw (https://huggingface.co/Honkware/Nemotron-Labs-Cascade-3-30B-A3B-exl3-5.0bpw)
