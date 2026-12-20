# Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal Muse-Glimmer-1.5-30B-Uncensored, publicada por Honkware. Se trata de un checkpoint de 14,6 GB con una tasa de 3,0 bits por peso (variante SC, con codebook `mul1` y tasas semi-enteras), pensado para ejecutar un modelo de 30.000 millones de parametros en GPUs de consumo con aproximadamente 9,8 GiB de VRAM dedicada al peso.

El modelo base es un modelo multimodal de tipo image-text-to-text orientado a tareas de codigo agentico y uso de herramientas (tool use), con capacidad conversacional. La cuantizacion aplica tecnicas especificas de ExLlamaV3: fusion de Q/K/V/G en la atencion, un suelo de atencion completa NoPE de al menos 4 bits, y decodificacion especulativa opcional mediante drafters DFlash-2 publicados en la misma coleccion.

Su relevancia practica radica en que permite desplegar localmente un modelo multimodal de 30B con calidad cercana al original (perdida de perplejidad del +3,90 % frente al BF16 de referencia) en tarjetas de 12 a 16 GB, usando TabbyAPI, text-generation-webui o la API de Python de ExLlamaV3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 7.265.773.952 (metadatos del Hub); el nombre del modelo indica 30B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (ExLlamaV3), 3,0 bpw variante SC; la coleccion incluye 2.0, 2.5, 3.5, 4.0, 5.0 y 6.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, capas, dimensiones, mecanismo multimodal concreto). Lo que si se documenta es la receta de cuantizacion aplicada por Honkware: formato EXL3 con 3,0 bits por peso, codebook `mul1` con tasas semi-enteras, fusion de proyecciones Q/K/V/G en la atencion y un suelo de al menos 4 bits en las capas de atencion completa NoPE. El repo ocupa 14,6 GB y requiere unos 9,8 GiB de VRAM para los pesos.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. El modelo base se identifica como OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, lo que sugiere un ajuste orientado a eliminar rechazos (uncensored), pero no hay informacion tecnica sobre ese proceso. La cuantizacion fue evaluada sobre `wiki2, 10x2048` frente a la referencia sin cuantizar (PPL 6,09), obteniendo una perplejidad de 6,33 (+3,90 %) y un KL medio de 0,0626.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline image-text-to-text).
- Procesamiento de imagenes y texto combinados (multimodal).
- Codigo agentico: el modelo esta etiquetado como `agentic-coding`.
- Uso de herramientas (tool use / function calling), segun las etiquetas del repo.
- Razonamiento multi-paso orientado a agentes, inferido de las etiquetas `agentic-coding` y `tool-use`.
- Modo sin censura (uncensored): el modelo base esta ajustado para reducir rechazos, aunque no se documentan detalles.
- Decodificacion especulativa compatible con drafters DFlash-2 de la coleccion (mejora de latencia).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion local: el modelo puede integrarse en un flujo de edicion de codigo con tool calling para leer ficheros, ejecutar comandos y aplicar parches, gracias a su orientacion agentic-coding y a su despliegue en 9,8 GiB de VRAM.
- Agente autonomo de escritorio o servidor: con soporte de tool use y razonamiento multi-paso, puede orquestar llamadas a APIs y herramientas externas en un bucle de agente, ejecutandose en una GPU de 12-16 GB mediante TabbyAPI.
- Analisis de imagenes con instrucciones en lenguaje natural: al ser un modelo image-text-to-text, permite describir capturas, diagramas o documentos escaneados y responder preguntas sobre ellos en una conversacion.
- Chat de atencion al cliente sin filtros restrictivos: el ajuste uncensored reduce rechazos en dominios sensibles (legal, medico, seguridad), util para entornos internos donde se requiere respuesta directa.
- Prototipado de pipelines multimodales en investigacion: la cuantizacion a 3,0 bpw permite iterar rapidamente sobre tareas de vision-lenguaje en hardware de consumo sin necesitar GPUs de datacenter.
- Servidor compatible con OpenAI para equipos pequenos: TabbyAPI expone una API HTTP compatible con clientes OpenAI, de modo que el modelo puede sustituir a un endpoint remoto en entornos con requisitos de privacidad.
- Evaluacion de tecnicas de cuantizacion: la coleccion de Honkware incluye siete niveles de bpw con metricas KL y PPL, lo que permite estudiar el compromiso calidad-memoria en modelos multimodales de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion documentada es la de cuantizacion frente a la referencia BF16 sobre `wiki2, 10x2048` (PPL de referencia 6,09):

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2.0 (SC) | 11,4 GB | 6,8 GiB | 0,1015 | 0,2701 | 1,0544 | 7,52 | +23,38 % |
| 2.5 (SC) | 13,1 GB | 8,3 GiB | 0,0395 | 0,1217 | 0,4812 | 6,63 | +8,72 % |
| 3.0 (SC) | 14,6 GB | 9,8 GiB | 0,0195 | 0,0626 | 0,2333 | 6,33 | +3,90 % |
| 3.5 (SC) | 16,2 GB | 11,4 GiB | 0,0101 | 0,0350 | 0,1347 | 6,20 | +1,79 % |
| 4.0 (SC) | 17,8 GB | 12,7 GiB | 0,0057 | 0,0249 | 0,1017 | 6,12 | +0,49 % |
| 5.0 (SC) | 20,9 GB | 15,7 GiB | 0,0018 | 0,0082 | 0,0316 | 6,12 | +0,34 % |
| 6.0 (SC) | 24,1 GB | 18,6 GiB | 0,0005 | 0,0149 | 0,0342 | 6,03 | -1,00 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,8 GiB solo para los pesos en esta cuantizacion de 3,0 bpw; hay que anadir el coste de la cache KV y el contexto, no cuantificado en la informacion disponible.
- GPU recomendadas: tarjetas de 12 a 16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090) para este nivel de bpw; con 24 GB o mas se puede subir a 4.0-6.0 bpw.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM; la coleccion incluye variantes de 2.0 y 2.5 bpw para GPUs de 8 GB.
- Opciones de despliegue: TabbyAPI (servidor compatible con OpenAI), text-generation-webui (loader ExLlamaV3) y la API de Python de ExLlamaV3 (>= 1.7.5). No hay soporte GGUF ni llama.cpp documentado.
- Decodificacion especulativa: compatible con drafters DFlash-2 de 1,4 a 3,0 GB (o el BF16 de 5,5 GB), lo que reduce la latencia a cambio de VRAM adicional.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento (benchmarks) del modelo base ni de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas de despliegue dentro de la propia coleccion.

| Variante | BPW | Tamano | VRAM | Delta PPL | Licencia |
|---|---:|---:|---:|---:|---|
| 2.0 (SC) | 2,0 | 11,4 GB | 6,8 GiB | +23,38 % | Apache 2.0 |
| 2.5 (SC) | 2,5 | 13,1 GB | 8,3 GiB | +8,72 % | Apache 2.0 |
| 3.0 (SC) | 3,0 | 14,6 GB | 9,8 GiB | +3,90 % | Apache 2.0 |
| 4.0 (SC) | 4,0 | 17,8 GB | 12,7 GiB | +0,49 % | Apache 2.0 |
| 6.0 (SC) | 6,0 | 24,1 GB | 18,6 GiB | -1,00 % | Apache 2.0 |

Comparativa con modelos de otros autores: no disponible.

## Limitaciones y advertencias

- El ajuste uncensored del modelo base puede producir respuestas sin filtros en dominios sensibles; en produccion conviene anadir una capa de moderacion propia.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de fiabilidad.
- La cuantizacion a 3,0 bpw introduce una perdida de perplejidad del +3,90 % frente al BF16; para tareas sensibles a la precision (codigo complejo, matematicas) puede ser preferible 4.0 bpw o superior.
- Existe una discrepancia entre el nombre del modelo (30B) y los parametros reportados en los metadatos del Hub (7.265.773.952); conviene verificar el tamano real antes de planificar recursos.
- El formato EXL3 solo es compatible con ExLlamaV3 y sus cargadores (TabbyAPI, text-generation-webui); no se puede usar con vLLM, llama.cpp, Ollama ni TGI.
- La longitud de contexto no esta documentada, lo que impide garantizar ventanas largas en produccion.
- Los idiomas soportados no estan documentados.
- El repo tiene muy pocas descargas (5) y likes (1), y fue creado en diciembre de 2026; no hay evidencia comunitaria de estabilidad en produccion.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones derivadas del modelo base deben verificarse en su propia ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.0bpw
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Coleccion EXL3 SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-uncensored-exl3-sc-6b273fa211a248fd09b9e3ba
- Coleccion Base SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Variante 2.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.0bpw
- Variante 2.5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-2.5bpw
- Variante 3.5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-3.5bpw
- Variante 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-4.0bpw
- Variante 5.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-5.0bpw
- Variante 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Uncensored-exl3-SC-6.0bpw
- Drafter 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter 6.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter 8.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
