# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Honkware. El modelo base es un modelo de 30.000 millones de parametros nominales con capacidad image-text-to-text y orientado a tareas agenticas, uso de herramientas y programacion asistida. Esta version concreta comprime los pesos a 5,0 bits por peso en modo SC (con codebook `mul1` y tasas semi-enteras), reduciendo el repositorio a 20,9 GB y el requisito de VRAM a unos 15,6 GiB, lo que permite ejecutar un modelo de 30B en GPUs de consumo de 16 GB o superiores.

La relevancia de esta ficha radica en que las cuantizaciones de baja precision de modelos grandes son hoy la via practica para desplegar modelos de 30B en hardware asequible sin depender de la nube. Honkware publica una coleccion completa de cuantizaciones (desde 2,0 hasta 6,0 bpw) con metricas de divergencia KL y perplejidad frente al modelo sin cuantizar, lo que permite elegir el punto de equilibrio entre calidad y memoria de forma informada. Los datos de la model card indican que la variante de 5,0 bpw iguala practicamente al modelo de referencia (PPL 6,01 frente a 6,05, con un delta de -0,60 %).

La informacion disponible sobre el modelo base (contexto, composicion del entrenamiento, benchmarks) es limitada: la model card se centra en el proceso de cuantizacion, no en las capacidades del modelo original. Todo dato no presente en la informacion proporcionada se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 10.446.330.240 (metadatos del Hub); el nombre comercial indica 30B, discrepancia no aclarada en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 5,0 bpw (SC, codebook `mul1` con tasas semi-enteras, head bits 6, vision bits 6, out-scales auto, 250 filas de calibracion); la coleccion ofrece 2,0, 2,5, 3,0, 3,5, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para ExLlamaV3) |

## Arquitectura y entrenamiento

La model card describe la cuantizacion, no el entrenamiento del modelo base. Se sabe que el modelo original es un transformer multimodal con entrada de imagen y texto (pipeline `image-text-to-text`) y que el ecosistema de cuantizacion emplea tecnicas especificas: codebook `mul1` con tasas semi-enteras, fusion de atencion Q/K/V/G con tying, y un suelo de atencion completa NoPE de al menos 4 bits. El proceso de calibracion utiliza 250 filas y cuantiza las cabezas y la parte de vision a 6 bits.

El autor proporciona metricas de fidelidad frente al modelo sin cuantizar (PPL de referencia 6,05, evaluado en wiki2 con 10x2048). Para esta variante de 5,0 bpw: KL mediana 0,0019, KL media 0,0223, KL p95 0,0676 y PPL 6,01, lo que supone una divergencia muy baja respecto al original. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Capacidad multimodal de entrada imagen y texto (pipeline `image-text-to-text`).
- Programacion asistida por agentes (tag `agentic-coding`).
- Uso de herramientas y function calling (tag `tool-use`).
- Razonamiento multi-paso orientado a tareas agenticas (segun los tags del repositorio).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito, vision avanzada o audio: no disponible.

## Casos de uso

- Asistente de programacion con acceso a herramientas: el tag `agentic-coding` y `tool-use` indican que el modelo esta pensado para flujos donde el modelo invoca funciones externas (ejecutar tests, consultar APIs, editar ficheros) dentro de un bucle de agente; su cuantizacion a 5,0 bpw permite ejecutarlo en una workstation con GPU de 16 GB.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones donde el usuario adjunta capturas de pantalla o fotos de productos, con un coste de memoria de 15,6 GiB que cabe en una RTX 4080/4090 o en una A4000.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos combinando OCR visual y generacion de texto estructurado, desplegado localmente mediante TabbyAPI con API compatible con OpenAI.
- Automatizacion de tareas de desarrollo en CI/CD: integrado como servidor OpenAI-compatible (TabbyAPI) para revisar diffs, generar parches o redactar mensajes de commit, con decodificacion especulativa DFlash-2 para reducir latencia en pipelines interactivos.
- Prototipado de agentes en local: investigadores que necesitan un modelo de 30B con soporte de herramientas sin enviar datos a la nube pueden usar esta cuantizacion en una GPU de 24 GB con margen para el contexto y el drafter.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y PPL por nivel de bpw, util para estudiar el impacto de la cuantizacion en tareas agenticas y multimodales antes de fijar un despliegue en produccion.
- Despliegue en entornos con VRAM limitada: la variante de 5,0 bpw (15,6 GiB) o la de 4,0 bpw (12,7 GiB) permiten servir el modelo en GPUs de 16 GB y 12 GB respectivamente, con perdidas de perplejidad de -0,60 % y +0,33 %.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta metricas de fidelidad de la cuantizacion frente al modelo sin cuantizar:

| Metrica | Valor (5,0 bpw SC) | Referencia sin cuantizar |
|---|---|---|
| PPL (wiki2, 10x2048) | 6,01 | 6,05 |
| Delta PPL | -0,60 % | - |
| KL mediana | 0,0019 | - |
| KL media | 0,0223 | - |
| KL p95 | 0,0676 | - |

Comparativa interna de la coleccion (mismo modelo, distintos bpw):

| BPW | Tamano | VRAM | PPL | Delta PPL |
|---|---:|---:|---:|---:|
| 2,0 (SC) | 11,4 GB | 6,8 GiB | 7,42 | +22,79 % |
| 2,5 (SC) | 13,1 GB | 8,3 GiB | 6,58 | +8,76 % |
| 3,0 (SC) | 14,6 GB | 9,8 GiB | 6,23 | +3,05 % |
| 3,5 (SC) | 16,2 GB | 11,3 GiB | 6,14 | +1,61 % |
| 4,0 (SC) | 17,8 GB | 12,7 GiB | 6,07 | +0,33 % |
| 5,0 (SC) | 20,9 GB | 15,6 GiB | 6,01 | -0,60 % |
| 6,0 (SC) | 24,1 GB | 18,6 GiB | 6,06 | +0,29 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 15,6 GiB para los pesos a 5,0 bpw; hay que sumar la memoria del contexto KV y, si se usa, el drafter de decodificacion especulativa (1,4 a 3,0 GB adicionales).
- GPUs recomendadas: RTX 4080/4090 (16-24 GB), RTX 3090 (24 GB), A4000/A5000, L4, A10G; en GPUs de 12 GB conviene bajar a la variante de 4,0 bpw (12,7 GiB) y en 8 GB a la de 2,5 bpw (8,3 GiB).
- Cabe en GPU de consumo: si, en RTX 4080/4090 y RTX 3090 con la variante de 5,0 bpw; en RTX 3060 12 GB o RTX 4070 con la de 4,0 bpw.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3), API directa de ExLlamaV3 (version >= 1.7.5). No es compatible con llama.cpp, Ollama ni vLLM en el formato EXL3.
- Latencia y throughput: no disponibles; la model card recomienda decodificacion especulativa con drafters DFlash-2 (3,0 bpw de 1,4 GB para GPUs de 12-16 GB; 6,0 bpw de 2,4 GB como opcion por defecto) para mejorar el rendimiento.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada (no hay benchmarks ni especificaciones del modelo base). Como referencia interna, la comparativa entre cuantizaciones del mismo modelo se recoge en la seccion de benchmarks. Cualquier comparacion con otros modelos de 30B multimodales requeriria datos que no estan disponibles.

## Limitaciones y advertencias

- La cuantizacion a 5,0 bpw introduce una divergencia pequena pero no nula (KL media 0,0223, p95 0,0676); en tareas sensibles a la precision (codigo, matematicas) conviene validar frente al modelo sin cuantizar.
- Los metadatos del Hub indican 10.446.330.240 parametros, mientras que el nombre del modelo indica 30B; la discrepancia no se aclara en la informacion disponible y debe verificarse antes de planificar recursos.
- El formato EXL3 solo es ejecutable con ExLlamaV3 (>= 1.7.5), TabbyAPI o text-generation-webui; no hay soporte para llama.cpp, Ollama ni vLLM.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto ni riesgos de alucinacion del modelo base.
- La licencia es Apache 2.0, lo que permite uso comercial, pero se recomienda revisar la licencia del modelo base (meta-models/Muse-Glimmer-1.5-30B) por si impone condiciones adicionales.
- El repositorio tiene muy pocas descargas (6) y ningun like, por lo que no hay validacion comunitaria del artefacto.
- El tag `inference: false` en los metadatos indica que el Hub no ejecuta inferencia sobre este repositorio; debe desplegarse en infraestructura propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-5.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion EXL3 SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion EXL3 estandar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafters DFlash-2: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw, https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Cuantizaciones hermanas: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.5bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw, https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
