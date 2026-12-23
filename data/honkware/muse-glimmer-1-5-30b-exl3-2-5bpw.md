# Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-2.5bpw es una cuantizacion en formato EXL3 a 2,5 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B, publicado por Honkware y pensado para su uso con ExLlamaV3. El modelo base, de meta-models, es un modelo de 30.000 millones de parametros con capacidad de vision (pipeline image-text-to-text) y conversacion multirronda. Esta variante comprime el modelo original hasta un repositorio de 13,1 GB, con una huella de VRAM de 8,3 GiB, lo que permite ejecutar un modelo de 30B en GPUs de gama alta de consumo.

La relevancia de esta ficha radica en que demuestra que es posible servir un modelo multimodal de 30B en tarjetas de 12-16 GB mediante cuantizacion agresiva (2,5 bpw) y decodificacion especulativa con un drafter DFlash-2, manteniendo una degradacion de perplejidad del +5,01 % frente a la referencia BF16. El repositorio incluye una coleccion de cuantizaciones hermanas desde 2,5 hasta 6,0 bpw, lo que permite escoger el punto de equilibrio entre calidad y memoria.

La licencia es Apache 2.0 y el formato de pesos es safetensors con configuracion EXL3, cargable mediante ExLlamaV3, TabbyAPI o text-generation-webui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; detalles de arquitectura no especificados) |
| Parametros totales | 30B en el modelo base; 6.514.497.920 parametros en los pesos cuantizados del repositorio |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,5 bpw (codebook mul1, head bits 6, vision tower 6 bits, out-scales yaqa); la coleccion incluye 3,0, 3,25, 3,5, 4,0, 4,5, 5,0 y 6,0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con configuracion EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un modelo multimodal de tipo image-text-to-text con 30.000 millones de parametros, orientado a conversacion. La informacion disponible no detalla la arquitectura interna (transformer denso, MoE, hibrida, etc.), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la longitud de contexto nativa.

La innovacion tecnica destacable de esta publicacion es la cuantizacion EXL3 a 2,5 bits por peso realizada por Honkware, con una receta documentada: codebook mul1, 6 bits para la cabeza de salida, 6 bits para la torre de vision, out-scales yaqa, 250 filas y 2048 columnas de calibracion, y ExLlamaV3 1.7.5. Segun la evaluacion con `qbench` sobre `wiki2, 32x2048`, esta cuantizacion obtiene una perplejidad de 6,89 frente a 6,56 en BF16 (+5,01 %), con KL mediana de 0,0208 y KL media de 0,0655. Ademas, el repositorio documenta decodificacion especulativa con drafters DFlash-2 (familia `Muse-Glimmer-1.5-30B-assistant`) en ExLlamaV3 >= 1.7.5 o TabbyAPI mediante `draft_model`.

## Capacidades

- Generacion de texto conversacional multirronda (pipeline image-text-to-text).
- Comprension de imagenes y texto combinados (vision), con torre de vision cuantizada a 6 bits.
- Razonamiento y generacion de codigo: no disponible como capacidad verificada en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Decodificacion especulativa con drafters DFlash-2 para acelerar la inferencia.
- Modo thinking: no disponible.

## Casos de uso

- Asistente multimodal local en GPU de consumo: con 8,3 GiB de VRAM, el modelo cabe en tarjetas de 12-16 GB y permite conversaciones image-text-to-text sin depender de la nube, usando TabbyAPI como servidor compatible con OpenAI.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o formularios escaneados en un flujo conversacional; la cuantizacion de la torre de vision a 6 bits mantiene la funcionalidad visual con bajo coste de memoria.
- Prototipado de agentes conversacionales en entornos con VRAM limitada: al servir el modelo con ExLlamaV3 y un drafter DFlash-2 de 1,4-2,4 GB, se reduce la latencia de generacion en GPUs de 12-16 GB, adecuado para iterar rapidamente en desarrollo.
- Despliegue en estaciones de trabajo con una sola RTX 4090 o similar: la variante 2,5 bpw deja margen para el contexto y el drafter, permitiendo servir un modelo de 30B en una unica GPU consumer.
- Evaluacion comparativa de cuantizaciones: la coleccion de 2,5 a 6,0 bpw con metricas KL y PPL documentadas permite seleccionar el punto de equilibrio calidad/memoria para un caso concreto (por ejemplo, 3,5 bpw con +1,30 % de PPL para mayor fidelidad).
- Integracion en pipelines de generacion aumentada por recuperacion (RAG) con entrada multimodal: el modelo puede recibir texto e imagenes y responder en formato conversacional; la licencia Apache 2.0 facilita su uso en productos comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion documentada es la de cuantizacion con `qbench` sobre `wiki2, 32x2048`, comparada con la referencia BF16 (PPL 6,56):

| BPW | Tamano | VRAM | KL mediana | KL media | PPL | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|
| 2,5 (este repo) | 13,1 GB | 8,3 GiB | 0,0208 | 0,0655 | 6,89 | +5,01 % |
| 3,0 | 14,6 GB | 9,7 GiB | 0,0103 | 0,0331 | 6,72 | +2,35 % |
| 3,25 | 15,4 GB | 10,5 GiB | 0,0091 | 0,0297 | 6,71 | +2,18 % |
| 3,5 | 16,5 GB | 11,5 GiB | 0,0058 | 0,0187 | 6,65 | +1,30 % |
| 4,0 | 18,1 GB | 13,0 GiB | 0,0032 | 0,0103 | 6,61 | +0,68 % |
| 4,5 | 19,3 GB | 14,1 GiB | 0,0026 | 0,0080 | 6,59 | +0,47 % |
| 5,0 | 20,9 GB | 15,6 GiB | 0,0013 | 0,0042 | 6,58 | +0,22 % |
| 6,0 | 24,1 GB | 18,5 GiB | 3,24e-04 | 0,0011 | 6,57 | +0,09 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 8,3 GiB para los pesos a 2,5 bpw (segun la model card), mas el contexto y el drafter si se usa decodificacion especulativa.
- GPU recomendadas: el rango objetivo son GPUs de 12-16 GB para esta cuantizacion; la model card menciona explicitamente GPUs de 12-16 GB para los drafters compactos y de 24-32 GB o mas para el drafter de 8,0 bpw.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o superiores (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090), siempre que se deje margen para el contexto.
- Opciones de despliegue: ExLlamaV3 (API Python directa), TabbyAPI (servidor HTTP compatible con OpenAI) y text-generation-webui (cargador ExLlamaV3).
- Decodificacion especulativa: drafters DFlash-2 de 1,4 GB (receta mixta para 12-16 GB), 1,7 GB (16 GB), 2,4 GB (recomendado por defecto) y 3,0 GB (24-32 GB+), con ExLlamaV3 >= 1.7.5 o TabbyAPI (`draft_model`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La comparativa mas directa disponible es con las cuantizaciones hermanas del mismo modelo base, que se recogen en la tabla de benchmarks anterior (2,5 bpw frente a 3,0-6,0 bpw). No se han encontrado datos de rendimiento de otros modelos de la misma categoria para comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw introduce una degradacion medible de calidad: +5,01 % de perplejidad y KL mediana de 0,0208 frente a BF16. Para tareas sensibles a la fidelidad, se recomienda valorar 3,5 bpw (+1,30 %) o superior.
- La torre de vision esta cuantizada a 6 bits, por lo que la calidad en tareas visuales puede diferir de la referencia BF16.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no disponible como dato especifico; se aplica el riesgo general de los modelos generativos.
- Limitaciones de contexto o idioma: no disponibles (longitud de contexto e idiomas no especificados).
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat de produccion: el modelo requiere el runtime ExLlamaV3 (y ExLlamaV3 >= 1.7.5 para decodificacion especulativa); no es compatible con otros runtimes como llama.cpp u Ollama.
- El campo `inference: false` en la model card indica que no se ofrece inferencia alojada en el Hub para este repositorio.
- El repositorio tiene 222 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es limitada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-2.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de cuantizaciones EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Cuantizacion 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.0bpw
- Cuantizacion 3,25 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.25bpw
- Cuantizacion 3,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-3.5bpw
- Cuantizacion 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.0bpw
- Cuantizacion 4,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw
- Cuantizacion 5,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-5.0bpw
- Cuantizacion 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-6.0bpw
- Drafter DFlash-2 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-3.0bpw
- Drafter DFlash-2 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-4.0bpw
- Drafter DFlash-2 6,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-6.0bpw
- Drafter DFlash-2 8,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-8.0bpw
- Drafter BF16 de referencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
