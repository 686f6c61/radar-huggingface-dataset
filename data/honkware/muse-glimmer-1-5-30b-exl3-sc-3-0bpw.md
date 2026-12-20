# Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por meta-models y cuantizado por Honkware. Se trata de un modelo de tipo image-text-to-text orientado a tareas de codigo agentico y uso de herramientas (tool-use), empaquetado a 3,0 bits por peso con codebook `mul1` y tasas semi-enteras.

El objetivo de esta version es reducir el peso del modelo base de 30B a un repositorio de 14,6 GB (aproximadamente 9,8 GiB de VRAM en inferencia), lo que permite desplegarlo en GPU de consumo de gama alta (24 GB) y en GPU de datacenter de gama media. Segun la model card, la cuantizacion a 3,0 bpw introduce una degradacion minima frente al modelo sin cuantizar: PPL de 6,23 frente a 6,05 de referencia (+3,05%) y un KL medio de 0,0703 sobre `wiki2, 10x2048`.

La relevancia actual radica en que combina un modelo de 30B con capacidades multimodales y de agente en un unico archivo de 14,6 GB, con soporte de decodificacion especulativa mediante drafters DFlash-2 de la misma familia, lo que permite acelerar la inferencia sin salir del ecosistema ExLlamaV3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 7.272.270.208 (metadatos del Hub; el nombre del modelo indica 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 3,0 bpw (SC, codebook `mul1`); existen variantes hermanas a 2,0, 2,5, 3,5, 4,0, 5,0 y 6,0 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base. Los metadatos indican que es un modelo multimodal de tipo image-text-to-text con etiquetas de codigo agentico y tool-use, lo que sugiere un transformer con torre de vision y capacidad de function calling. El repositorio es una cuantizacion del modelo `meta-models/Muse-Glimmer-1.5-30B`, no un entrenamiento nuevo.

La receta de cuantizacion EXL3 emplea 3,0 bits por peso con codebook `mul1` (`k_step=0.5`, tasas semi-enteras), 5 bits para cabezas, 6 bits para la parte de vision, out-scales en modo `auto` y 250 filas de calibracion. Segun la model card, la receta incluye atencion fusionada Q/K/V/G, tying de atencion y un suelo de atencion completa NoPE de al menos 4 bits. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `conversational`).
- Procesamiento de imagen y texto combinados (image-text-to-text).
- Codigo agentico y uso de herramientas (tool-use / function calling), segun las etiquetas del repositorio.
- Razonamiento multi-paso orientado a agentes, segun la etiqueta `agentic-coding`.
- Compatibilidad con decodificacion especulativa mediante drafters DFlash-2 de la familia Muse-Glimmer-1.5-30B-assistant.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo agentico en local: el modelo puede ejecutar bucles de tool calling sobre herramientas de desarrollo (lectura de ficheros, ejecucion de tests, parches) gracias a su soporte de function calling y a un peso de 14,6 GB que cabe en GPU de 24 GB.
- Atencion al cliente multimodal: al aceptar imagen y texto, puede gestionar conversaciones donde el usuario envia capturas de pantalla o documentos, con la ventana de contexto del modelo base (no disponible en la ficha).
- Automatizacion de pipelines CI/CD con revision de codigo: integrado via TabbyAPI (servidor compatible con OpenAI), el modelo puede recibir diffs y registrar comentarios de revision como herramienta.
- Analisis de documentacion tecnica con imagenes: extraccion de informacion de diagramas, esquemas y capturas combinada con texto en un unico flujo.
- Agente de escritorio o IDE: con 9,8 GiB de VRAM en inferencia, es viable en estaciones de trabajo con RTX 4090 o similar y drafters DFlash-2 para reducir latencia.
- Prototipado de agentes con bajo presupuesto de memoria: la variante a 3,0 bpw permite probar flujos agenticos multimodales en GPU de 12-16 GB usando cuantizaciones hermanas de 2,0-2,5 bpw o el drafter compacto de 1,4 GB.
- Servidor de inferencia OpenAI-compatible: despliegue con TabbyAPI para clientes que ya consumen la API de OpenAI, con la ventaja de ejecucion local y licencia Apache 2.0.

## Benchmarks y rendimiento

La model card solo publica metricas de calidad de cuantizacion frente al modelo sin cuantizar (PPL de referencia 6,05, evaluado en `wiki2, 10x2048`). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| BPW | Tamano | VRAM | med KL | mean KL | p95 KL | PPL | Delta PPL |
|---|---|---|---|---|---|---|---|
| 2,0 (SC) | 11,4 GB | 6,8 GiB | 0,0953 | 0,2662 | 1,0564 | 7,42 | +22,79% |
| 2,5 (SC) | 13,1 GB | 8,3 GiB | 0,0369 | 0,1163 | 0,4392 | 6,58 | +8,76% |
| **3,0 (SC)** | **14,6 GB** | **9,8 GiB** | **0,0194** | **0,0703** | **0,2826** | **6,23** | **+3,05%** |
| 3,5 (SC) | 16,2 GB | 11,3 GiB | 0,0098 | 0,0381 | 0,1558 | 6,14 | +1,61% |
| 4,0 (SC) | 17,8 GB | 12,7 GiB | 0,0054 | 0,0288 | 0,1141 | 6,07 | +0,33% |
| 5,0 (SC) | 20,9 GB | 15,6 GiB | 0,0019 | 0,0223 | 0,0676 | 6,01 | -0,60% |
| 6,0 (SC) | 24,1 GB | 18,6 GiB | 0,0005 | 0,0017 | 0,0063 | 6,06 | +0,29% |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,8 GiB con la cuantizacion de 3,0 bpw segun la model card; el repositorio ocupa 14,6 GB en disco.
- GPU recomendadas: RTX 4090 (24 GB) y GPU de datacenter como A100 o H100 para mayor margen de contexto y concurrencia; el modelo cabe en GPU de consumo de 12-16 GB si se usan cuantizaciones de 2,0-2,5 bpw.
- Cabe en GPU de consumo: si, en RTX 4090 con holgura y en GPUs de 16 GB con cuantizaciones menores o con el drafter compacto.
- Opciones de despliegue: ExLlamaV3 (>= 1.7.5) via API Python, TabbyAPI (servidor HTTP compatible con OpenAI) y text-generation-webui con el loader ExLlamaV3.
- Decodificacion especulativa: drafters DFlash-2 de 1,4 GB, 1,7 GB, 2,4 GB, 3,0 GB y la referencia BF16 de 5,5 GB; el de 6,0 bpw se recomienda como opcion por defecto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks del modelo base ni de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y disponibilidad dentro de la propia familia de cuantizaciones.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw | 7.272.270.208 (metadatos) | No disponible | Apache 2.0 | EXL3 / safetensors | Esta ficha; 14,6 GB, 9,8 GiB VRAM |
| Muse-Glimmer-1.5-30B-exl3-SC-2.5bpw | Mismo base | No disponible | Apache 2.0 | EXL3 / safetensors | 13,1 GB, 8,3 GiB VRAM, +8,76% PPL |
| Muse-Glimmer-1.5-30B-exl3-SC-4.0bpw | Mismo base | No disponible | Apache 2.0 | EXL3 / safetensors | 17,8 GB, 12,7 GiB VRAM, +0,33% PPL |
| meta-models/Muse-Glimmer-1.5-30B | Modelo base | No disponible | Apache 2.0 | No disponible | Referencia sin cuantizar, PPL 6,05 |

## Limitaciones y advertencias

- La cuantizacion a 3,0 bpw introduce una perdida medible frente al modelo sin cuantizar (+3,05% de PPL y KL medio de 0,0703); para tareas sensibles a la precision conviene valorar 4,0 bpw o superior.
- El repositorio tiene 9 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion comunitaria extensa.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplican las precauciones habituales en modelos generativos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B`.
- Requiere ExLlamaV3 >= 1.7.5; no es compatible con llama.cpp, Ollama ni TGI en este formato.
- Los metadatos del Hub indican 7.272.270.208 parametros mientras que el nombre del modelo indica 30B; la discrepancia no se explica en la model card y debe verificarse antes de planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-3.0bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones SC: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Coleccion EXL3 estandar: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafter DFlash-2 6.0 bpw (recomendado): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter DFlash-2 3.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter DFlash-2 4.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter DFlash-2 8.0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter de referencia BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
