# Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-4.5bpw es una cuantizacion en formato EXL3 a 4,5 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Honkware. El modelo base es un modelo de vision-lenguaje (pipeline image-text-to-text) de tipo conversacional, y esta version cuantizada ocupa 19,3 GB en disco con un requisito estimado de 14,1 GiB de VRAM, lo que permite ejecutar un modelo nominal de 30B en GPU de consumo de gama alta.

La relevancia de esta ficha radica en que ofrece una via practica de despliegue local del modelo base mediante ExLlamaV3, con perdida de calidad medida frente a la referencia BF16: perplejidad de 6,59 frente a 6,56 (+0,47 %) y KL media de 0,0080 sobre wiki2 con ventanas de 32x2048. El repositorio incluye ademas una coleccion de cuantizaciones hermanas entre 2,5 y 6,0 bpw y drafters para decodificacion especulativa DFlash-2.

Es importante senalar que los metadatos del Hub indican 9.659.111.808 parametros de pesos completos, cifra que no coincide con la denominacion "30B" del nombre del modelo; no se dispone de informacion adicional que explique esta discrepancia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; el repo es una cuantizacion EXL3) |
| Parametros totales | 9.659.111.808 segun metadatos del Hub (el nombre del modelo indica 30B; discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,5 bpw (codebook mul1, head bits 6, vision tower 6 bits, out-scales auto); la coleccion del autor incluye 2,5, 3,0, 3,25, 3,5, 4,0, 4,5, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

No se ha proporcionado informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico documentado es que se trata de un modelo multimodal de tipo image-text-to-text, base del modelo meta-models/Muse-Glimmer-1.5-30B, y que la version aqui descrita es una cuantizacion de pesos realizada con ExLlamaV3 1.7.4.

El proceso de cuantizacion si esta detallado: formato EXL3 a 4,5 bits por peso, codebook mul1, 6 bits para la cabeza de salida y para la torre de vision, out-scales en modo automatico, y calibracion con 250 filas de 2048 columnas. La evaluacion con qbench sobre wiki2 (32x2048) frente a la referencia BF16 (PPL 6,56) arroja una perplejidad de 6,59, un incremento del 0,47 %, y valores de KL de 0,0026 (mediana) y 0,0080 (media). El autor documenta tambien soporte para decodificacion especulativa mediante drafters DFlash-2 en exllamav3 >= 1.7.5 o TabbyAPI.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline conversational).
- Comprension de imagenes y texto combinados (image-text-to-text, vision).
- Capacidad de vision preservada en la cuantizacion: la torre de vision se mantiene a 6 bits.
- Decodificacion especulativa opcional con drafters DFlash-2 para acelerar la inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: el modelo puede procesar imagenes junto con prompts de texto en una GPU de 16-24 GB, usando TabbyAPI como servidor compatible con OpenAI para integrarlo en clientes existentes sin cambios de codigo.
- Analisis de documentos con imagenes: descripcion y extraccion de informacion de capturas, diagramas o documentos escaneados en un flujo conversacional, aprovechando la torre de vision cuantizada a 6 bits.
- Chatbot de atencion al cliente autoalojado: despliegue en infraestructura propia con licencia Apache 2.0, sin dependencia de APIs externas, mediante text-generation-webui o TabbyAPI.
- Prototipado de aplicaciones de vision-lenguaje: uso de la API Python de ExLlamaV3 para integrar el modelo en pipelines de investigacion con requisitos de VRAM moderados (14,1 GiB).
- Servicio de inferencia de bajo coste en GPU de consumo: con 4,5 bpw y 19,3 GB de pesos, cabe en GPUs de 24 GB (por ejemplo RTX 4090) dejando margen para el contexto y el drafter.
- Aceleracion de inferencia en produccion: combinacion con los drafters DFlash-2 (1,4-3,0 GB) para decodificacion especulativa en GPUs de 16-32 GB, segun el margen de VRAM disponible.
- Evaluacion comparativa de cuantizaciones: el repositorio y su coleccion permiten medir el compromiso calidad/VRAM (de 2,5 a 6,0 bpw) con metricas KL y PPL publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son las metricas de cuantizacion del autor:

| BPW | Tamano | VRAM | KL mediana | KL media | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| 2,5 | 13,1 GB | 8,3 GiB | 0,0208 | 0,0655 | 6,89 | +5,01 % |
| 3,0 | 14,6 GB | 9,7 GiB | 0,0103 | 0,0331 | 6,72 | +2,35 % |
| 3,25 | 15,4 GB | 10,5 GiB | 0,0091 | 0,0297 | 6,71 | +2,18 % |
| 3,5 | 16,5 GB | 11,5 GiB | 0,0058 | 0,0187 | 6,65 | +1,30 % |
| 4,0 | 18,1 GB | 13,0 GiB | 0,0032 | 0,0103 | 6,61 | +0,68 % |
| 4,5 (este repo) | 19,3 GB | 14,1 GiB | 0,0026 | 0,0080 | 6,59 | +0,47 % |
| 5,0 | 20,9 GB | 15,6 GiB | 0,0013 | 0,0042 | 6,58 | +0,22 % |
| 6,0 | 24,1 GB | 18,5 GiB | 3,24e-04 | 0,0011 | 6,57 | +0,09 % |

Referencia BF16: PPL 6,56. Evaluado con qbench sobre wiki2, 32x2048.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,1 GiB para los pesos a 4,5 bpw, mas el espacio de contexto (no cuantificado en la informacion disponible).
- GPU recomendadas: GPUs de 24 GB o mas (RTX 4090, A100, H100) para margen de contexto; el autor indica recetas de drafter para GPUs de 12-16 GB, 16 GB, 24-32 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090; con drafters de 1,4-1,7 GB puede ajustarse a GPUs de 16 GB.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3), API Python de ExLlamaV3; exllamav3 >= 1.7.5 para decodificacion especulativa DFlash-2.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria. Como referencia interna, las cuantizaciones hermanas del mismo modelo base permiten comparar el compromiso calidad/VRAM:

| Version | BPW | Tamano | VRAM | Delta PPL |
|---|---:|---:|---:|---:|
| exl3-3.0bpw | 3,0 | 14,6 GB | 9,7 GiB | +2,35 % |
| exl3-4.5bpw (este repo) | 4,5 | 19,3 GB | 14,1 GiB | +0,47 % |
| exl3-6.0bpw | 6,0 | 24,1 GB | 18,5 GiB | +0,09 % |

## Limitaciones y advertencias

- Discrepancia de parametros: los metadatos del Hub indican 9.659.111.808 parametros, mientras que el nombre del modelo indica 30B; conviene verificar el modelo base antes de planificar el despliegue.
- La cuantizacion a 4,5 bpw introduce una degradacion medible (+0,47 % de perplejidad y KL media de 0,0080 frente a BF16); para tareas sensibles a la precision puede ser preferible 5,0 o 6,0 bpw.
- El campo `inference: false` en la model card indica que el repositorio no esta pensado para ejecutarse con el pipeline generico de Transformers, sino con ExLlamaV3 y sus loaders (TabbyAPI, text-generation-webui).
- No se dispone de informacion sobre sesgos, tasas de alucinacion, idiomas soportados ni longitud de contexto; deben validarse empiricamente antes de usar en produccion.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B.
- El numero de descargas es muy bajo (148) y no hay likes, por lo que la cuantizacion carece de validacion comunitaria amplia.
- Los datos de rendimiento publicados se limitan a metricas de cuantizacion (KL, PPL); no hay benchmarks de tareas que respalden afirmaciones de calidad en aplicaciones concretas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Cuantizacion 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw
- Cuantizacion 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw
- Cuantizacion 3,25 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.25bpw
- Cuantizacion 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw
- Cuantizacion 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
- Cuantizacion 5,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw
- Cuantizacion 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
- Drafter assistant 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter assistant 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter assistant 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter assistant 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter assistant BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
