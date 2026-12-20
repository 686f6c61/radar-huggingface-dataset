# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Honkware. El modelo base es un modelo de 30.000 millones de parametros de nombre, con 12.019.063.168 parametros reales en los pesos segun los metadatos del Hub, orientado a tareas de codigo agentico, uso de herramientas y entrada imagen-texto. Esta version concreta aplica una receta de cuantizacion de 6,0 bits por peso en modo SC (half-integer rates, codebook mul1) que reduce el repositorio a 24,1 GB y requiere aproximadamente 18,6 GiB de VRAM en inferencia.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamano en GPU de consumo de gama alta o en GPUs de servidor de un solo nodo, con una perdida de calidad medida muy baja: el PPL pasa de 6,05 (referencia sin cuantizar) a 6,06 (+0,29 %) y el KL medio es 0,0017 sobre wiki2 con 10x2048 tokens. La cuantizacion incluye atencion fusionada Q/K/V/G, un suelo de atencion completa NoPE de al menos 4 bits y cuantizacion separada de cabezas y vision a 6 bits.

Al tratarse de un artefacto derivado y no de un modelo original, la ficha describe principalmente el proceso de cuantizacion, los requisitos de despliegue y las limitaciones de usar EXL3, ya que la model card del autor no documenta arquitectura interna, datos de entrenamiento ni benchmarks de capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal tipo transformer; detalles internos no documentados en la model card) |
| Parametros totales | 12.019.063.168 (metadatos del Hub); el nombre comercial indica 30B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 6,0 bits por peso (SC, codebook mul1, k_step=0.5); cabezas 6 bits, vision 6 bits; calibracion con 250 filas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion del modelo base meta-models/Muse-Glimmer-1.5-30B mediante ExLlamaV3 en su version 1.7.5. La receta aplicada incluye un codebook mul1 con tasas semi-enteras, fusion de atencion Q/K/V/G, un suelo de al menos 4 bits para la atencion completa NoPE y cuantizacion a 6 bits para las cabezas de salida y el codificador de vision. La calibracion se realizo con 250 filas y los out-scales se calcularon en modo automatico. El resultado es un checkpoint de 24,1 GB con 6,0 bits por peso efectivos.

No hay informacion disponible sobre la arquitectura interna del modelo base (si es transformer denso, MoE o hibrido), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de entrenamiento. La unica innovacion tecnica descrita es la propia cuantizacion EXL3 y el soporte de decodificacion especulativa mediante un drafter DFlash-2 emparejado, que acelera la generacion manteniendo la tasa de aceptacion cercana a BF16.

## Capacidades

- Generacion de texto conversacional en pipeline image-text-to-text, segun los tags del repositorio.
- Procesamiento multimodal de entrada imagen y texto, con el codificador de vision cuantizado a 6 bits.
- Codigo agentico (tag agentic-coding) y uso de herramientas (tag tool-use), orientado a flujos de agentes.
- Soporte de function calling y tool calling implicito en los tags del modelo.
- Razonamiento multi-paso y ejecucion de tareas agenticas, segun la etiqueta agentic-coding.
- Decodificacion especulativa mediante drafters DFlash-2 de la coleccion del autor (1,4 GB a 3,0 GB segun receta).
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion agentico en local: el modelo puede integrarse en un bucle de agente que invoque herramientas (lectura de ficheros, ejecucion de comandos, edicion de codigo) gracias a su soporte de tool calling y a su orientacion agentic-coding, ejecutandose en una unica GPU de 24 GB con TabbyAPI como servidor compatible con OpenAI.
- Atencion al cliente multimodal: el pipeline image-text-to-text permite recibir capturas de pantalla o fotos del usuario junto con texto y mantener conversaciones multi-turno; la cuantizacion a 6 bpw conserva el PPL practicamente sin cambios respecto al modelo sin cuantizar.
- Analisis de documentacion tecnica con imagenes: el modelo puede procesar diagramas, capturas de interfaces o esquemas junto con preguntas en texto, util para soporte de producto o revision de documentacion.
- Automatizacion de tareas de desarrollo en pipelines de CI/CD: mediante el servidor OpenAI-compatible de TabbyAPI, el modelo puede actuar como generador de parches o revisor de codigo en un flujo automatizado, con la ventaja de ejecutarse en infraestructura propia sin salida de datos.
- Prototipado de agentes de investigacion: el modelo puede encadenar razonamiento multi-paso y llamadas a herramientas para tareas de busqueda y sintesis, aprovechando la decodificacion especulativa con un drafter de 2,4 GB para reducir latencia.
- Despliegue en estaciones de trabajo con GPU de 24 GB: con 18,6 GiB de VRAM estimados, el modelo cabe en una RTX 4090 o RTX 3090 junto con el drafter recomendado de 6,0 bpw (2,4 GB), lo que permite uso interactivo local sin servidor externo.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL y PPL para siete tasas de bits (2,0 a 6,0 bpw), lo que lo convierte en un punto de referencia para estudios de compromiso calidad-VRAM en modelos multimodales.

## Benchmarks y rendimiento

La model card no publica benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.). Solo se documentan metricas de fidelidad de la cuantizacion frente al modelo sin cuantizar, evaluadas sobre wiki2 con 10x2048 tokens:

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2,0 (SC) | 11,4 GB | 6,8 GiB | 0,0953 | 0,2662 | 1,0564 | 7,42 | +22,79 % |
| 2,5 (SC) | 13,1 GB | 8,3 GiB | 0,0369 | 0,1163 | 0,4392 | 6,58 | +8,76 % |
| 3,0 (SC) | 14,6 GB | 9,8 GiB | 0,0194 | 0,0703 | 0,2826 | 6,23 | +3,05 % |
| 3,5 (SC) | 16,2 GB | 11,3 GiB | 0,0098 | 0,0381 | 0,1558 | 6,14 | +1,61 % |
| 4,0 (SC) | 17,8 GB | 12,7 GiB | 0,0054 | 0,0288 | 0,1141 | 6,07 | +0,33 % |
| 5,0 (SC) | 20,9 GB | 15,6 GiB | 0,0019 | 0,0223 | 0,0676 | 6,01 | -0,60 % |
| **6,0 (SC)** | **24,1 GB** | **18,6 GiB** | **0,0005** | **0,0017** | **0,0063** | **6,06** | **+0,29 %** |

Referencia sin cuantizar: PPL 6,05. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,6 GiB segun la model card para la cuantizacion de 6,0 bpw; el repositorio ocupa 24,1 GB en disco.
- GPU recomendadas: cualquier GPU con 24 GB o mas de VRAM para el modelo solo (RTX 3090, RTX 4090, A5000, L4 de 24 GB, A100 40/80 GB, H100). Con drafter DFlash-2 de 6,0 bpw (2,4 GB) se recomienda margen adicional, por lo que 24 GB es el minimo practico y 32 GB o mas da holgura.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 de 24 GB, y en GPUs de 16 GB solo con cuantizaciones menores de la misma coleccion (4,0 bpw: 12,7 GiB; 3,5 bpw: 11,3 GiB) y drafters compactos de 1,4 a 1,7 GB.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API Python directa de ExLlamaV3 (version 1.7.5 o superior). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La model card solo indica que la decodificacion especulativa con el drafter de 6,0 bpw iguala la aceptacion de BF16 con menos de la mitad de VRAM.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas para comparar con modelos de la misma categoria. La comparativa se limita a las variantes de cuantizacion de la misma coleccion del autor:

| Variante | BPW | Tamano | VRAM | Delta PPL | Licencia |
|---|---:|---:|---:|---:|---|
| Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw | 6,0 | 24,1 GB | 18,6 GiB | +0,29 % | apache-2.0 |
| Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw | 4,0 | 17,8 GB | 12,7 GiB | +0,33 % | apache-2.0 |
| Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw | 3,0 | 14,6 GB | 9,8 GiB | +3,05 % | apache-2.0 |
| Modelo base sin cuantizar (meta-models/Muse-Glimmer-1.5-30B) | BF16 | no disponible | no disponible | referencia (PPL 6,05) | apache-2.0 |

No hay informacion sobre modelos alternativos de otros autores con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion, hereda los sesgos del modelo base, que no se documentan.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para el modelo base ni para la cuantizacion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la model card.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial con atribucion y sin garantia; debe verificarse la licencia del modelo base antes de produccion, ya que la model card solo declara apache-2.0 para el artefacto cuantizado.
- Dependencia de ExLlamaV3: el checkpoint solo es utilizable con exllamav3 1.7.5 o superior (TabbyAPI, text-generation-webui o API Python); no es compatible con llama.cpp, Ollama, vLLM ni otras runtimes sin reconversion.
- Perdida de calidad: aunque el delta de PPL es de +0,29 %, la evaluacion se limita a wiki2 con 10x2048 tokens; no hay medicion de impacto en tareas agenticas, codigo o vision.
- Repositorio con muy poca traccion: 3 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia de uso en produccion.
- La cuantizacion de las capas de vision a 6 bits puede afectar a tareas de percepcion fina; no se publican metricas especificas de vision.
- El nombre del modelo indica 30B pero los metadatos del Hub registran 12.019.063.168 parametros; conviene verificar el tamano real del modelo base antes de planificar el despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion de cuantizaciones EXL3 estandar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafter recomendado (6,0 bpw): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter compacto (3,0 bpw): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter compacto (4,0 bpw): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter near-lossless (8,0 bpw): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter de referencia BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
