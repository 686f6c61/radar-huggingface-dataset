# Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-3.5bpw es una cuantizacion en formato EXL3 (ExLlamaV3) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Honkware. Se trata de un modelo de vision-lenguaje (pipeline image-text-to-text) comprimido a 3,5 bits por peso, lo que reduce el peso en disco a 16,5 GB y el uso de VRAM a unos 11,5 GiB, frente al modelo base en BF16. La arquitectura subyacente es de tipo transformer con torre de vision, aunque los detalles concretos del modelo original no se documentan en esta ficha.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 30B con capacidad multimodal en GPUs de consumo de 12-16 GB, algo inviable con los pesos originales. El autor proporciona una coleccion completa de cuantizaciones (de 2,5 a 6,0 bpw) con metricas de degradacion (KL y perplejidad) evaluadas con `qbench`, lo que permite elegir el equilibrio entre calidad y memoria. Ademas, se ofrecen drafters para decodificacion especulativa DFlash-2, que aceleran la inferencia manteniendo la aceptacion cercana a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre de vision (detalles no disponibles) |
| Parametros totales | 8.255.388.032 (metadatos del Hub; el nombre indica 30B, discrepancia no aclarada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,5 bpw (codebook mul1, head bits 8, torre de vision 6 bits, out-scales yaqa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal de tipo image-text-to-text con torre de vision, segun los tags del repositorio. Esta ficha corresponde a una cuantizacion post-entrenamiento realizada con ExLlamaV3 (version 1.7.5) a 3,5 bits por peso, con codebook `mul1`, 8 bits para la cabeza, 6 bits para la torre de vision y escalas de salida `yaqa`. La calibracion se realizo con 250 filas y 2048 columnas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base utilizo RLHF o DPO. La innovacion tecnica destacable de esta publicacion es la cuantizacion EXL3 con evaluacion sistematica de degradacion: frente a la referencia BF16 (PPL 6,56), esta version a 3,5 bpw obtiene una PPL de 6,65 (+1,30 %) y una KL media de 0,0187, lo que representa una perdida de calidad moderada para una reduccion de memoria superior al 70 %. Tambien se documenta soporte de decodificacion especulativa mediante drafters DFlash-2 en exllamav3 >= 1.7.5.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Comprension de imagenes y texto (pipeline `image-text-to-text`, tag `vision`).
- Inferencia local en GPU mediante ExLlamaV3, TabbyAPI (servidor HTTP compatible con OpenAI) y text-generation-webui.
- Decodificacion especulativa con drafters DFlash-2 para acelerar la generacion.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Tool calling, function calling, agentes y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal local: el modelo puede mantener conversaciones con imagenes en equipos de 12-16 GB de VRAM, gracias a los 11,5 GiB estimados para esta cuantizacion, lo que permite desplegarlo en estaciones de trabajo sin GPU de datacenter.
- Descripcion y analisis de imagenes en flujos internos: integrado via TabbyAPI como servidor compatible con OpenAI, se puede conectar a aplicaciones existentes para generar descripciones, extraer informacion de capturas o clasificar imagenes sin enviar datos a la nube.
- Prototipado de aplicaciones de vision-lenguaje: la API Python de ExLlamaV3 permite embeber el modelo en pipelines de investigacion para experimentar con prompts multimodales a bajo coste de hardware.
- Servidor de inferencia para equipos pequenos: TabbyAPI ofrece un endpoint HTTP drop-in para clientes OpenAI, adecuado para entornos de desarrollo o demos internas donde no se justifica una GPU A100/H100.
- Evaluacion comparativa de cuantizaciones: la coleccion de 8 niveles bpw con metricas KL y PPL permite a investigadores medir el impacto de la compresion en tareas concretas antes de fijar un despliegue.
- Generacion acelerada con decodificacion especulativa: emparejando el modelo con un drafter DFlash-2 (por ejemplo, el de 6,0 bpw de 2,4 GB), se reduce la latencia en GPUs de 16 GB manteniendo una tasa de aceptacion cercana a BF16.
- Chat local con interfaz web: mediante text-generation-webui (loader ExLlamaV3), el modelo se puede usar como asistente multimodal en un entorno de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion proporcionada es la degradacion de perplejidad y KL frente a BF16 con `qbench` sobre `wiki2, 32x2048`:

| BPW | Tamano | VRAM | med KL | mean KL | PPL | ΔPPL |
|---|---|---|---|---|---|---|
| 2,5 | 13,1 GB | 8,3 GiB | 0,0208 | 0,0655 | 6,89 | +5,01 % |
| 3,0 | 14,6 GB | 9,7 GiB | 0,0103 | 0,0331 | 6,72 | +2,35 % |
| 3,25 | 15,4 GB | 10,5 GiB | 0,0091 | 0,0297 | 6,71 | +2,18 % |
| **3,5** | **16,5 GB** | **11,5 GiB** | **0,0058** | **0,0187** | **6,65** | **+1,30 %** |
| 4,0 | 18,1 GB | 13,0 GiB | 0,0032 | 0,0103 | 6,61 | +0,68 % |
| 4,5 | 19,3 GB | 14,1 GiB | 0,0026 | 0,0080 | 6,59 | +0,47 % |
| 5,0 | 20,9 GB | 15,6 GiB | 0,0013 | 0,0042 | 6,58 | +0,22 % |
| 6,0 | 24,1 GB | 18,5 GiB | 3,24e-04 | 0,0011 | 6,57 | +0,09 % |

Referencia BF16: PPL 6,56.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,5 GiB para esta cuantizacion de 3,5 bpw (16,5 GB en disco).
- GPU recomendadas: GPUs de 16 GB o mas para margen comodo (RTX 4080, RTX 4090, RTX 5080/5090, A5000, L40S); en GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) cabe con margen ajustado y contexto reducido.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070/4070 Ti, RTX 4080 y RTX 4090. Para GPUs de 8-10 GB se recomienda la cuantizacion de 2,5 bpw (8,3 GiB) o 3,0 bpw (9,7 GiB).
- Opciones de despliegue: ExLlamaV3 (API Python), TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui (loader ExLlamaV3). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Latencia y throughput: no disponibles. Se documenta soporte de decodificacion especulativa con drafters DFlash-2 (1,4-3,0 GB segun receta) para reducir latencia, pero sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparativa posible es dentro de la propia coleccion de cuantizaciones del mismo modelo base:

| Version | BPW | Tamano | VRAM | ΔPPL | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-2.5bpw | 2,5 | 13,1 GB | 8,3 GiB | +5,01 % | Apache 2.0 |
| Muse-Glimmer-1.5-30B-exl3-3.5bpw (esta) | 3,5 | 16,5 GB | 11,5 GiB | +1,30 % | Apache 2.0 |
| Muse-Glimmer-1.5-30B-exl3-6.0bpw | 6,0 | 24,1 GB | 18,5 GiB | +0,09 % | Apache 2.0 |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 16 | no disponible | no disponible | referencia | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 3,5 bpw introduce una degradacion medible de calidad (+1,30 % de perplejidad y KL media de 0,0187 frente a BF16); para tareas sensibles a la precision conviene evaluar versiones de 4,0-6,0 bpw.
- Existe una discrepancia entre el nombre del modelo (30B) y los parametros reportados en los metadatos del Hub (8.255.388.032); conviene verificar el modelo base antes de asumir capacidades.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al modelo base y a esta cuantizacion; conviene revisar la licencia del modelo original meta-models/Muse-Glimmer-1.5-30B, que no se detalla en esta ficha.
- El formato EXL3 solo es compatible con ExLlamaV3 y sus cargadores (TabbyAPI, text-generation-webui); no se puede usar con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- La model card indica `inference: false` en los metadatos, aunque la seccion de inferencia documenta cargadores; se recomienda verificar la compatibilidad con la version instalada de exllamav3 (>= 1.7.5 para decodificacion especulativa).
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar un rendimiento adecuado en castellano o en contextos largos sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
- Drafter DFlash-2 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter DFlash-2 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter DFlash-2 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter DFlash-2 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
