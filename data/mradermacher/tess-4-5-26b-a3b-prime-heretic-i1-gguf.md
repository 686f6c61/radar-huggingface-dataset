# mradermacher/Tess-4.5-26B-A3B-Prime-heretic-i1-GGUF

## Resumen

Tess-4.5-26B-A3B-Prime-heretic-i1-GGUF es una distribucion de cuantizaciones GGUF del modelo WaveCut/Tess-4.5-26B-A3B-Prime-heretic, preparada por mradermacher. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 26.070.385.152 parametros totales (segun los safetensors del modelo base) y aproximadamente 3.000 millones de parametros activos por token, segun indica la nomenclatura "A3B". El modelo base es una variante "heretic" (abliterated/decensored) del modelo Tess-4.5, orientada a eliminar los mecanismos de rechazo de contenido.

La relevancia de esta ficha radica en que ofrece un formato GGUF cuantizado con tecnicas i1 (imatrix), lo que permite ejecutar un modelo MoE de 26B en hardware de consumo con cuantizaciones que van desde 8,7 GB (IQ1_S) hasta 23,6 GB (Q6_K). El modelo base incorpora la etiqueta "nvfp4" y "inkling2-loop" en sus metadatos, y la model card lo describe como un modelo de vision, lo que amplia sus capacidades mas alla del texto.

El repositorio acumula 2086 descargas y esta publicado bajo licencia Apache 2.0. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que varios apartados de esta ficha se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE); etiquetas del autor: moe, inkling2, inkling2-loop |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | Aproximadamente 3 B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_S, i1-Q3_K_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; mas fichero imatrix |
| Idiomas soportados | en (segun model card); resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base en safetensors |
| Tamano del repo | 311,6 GB |
| Vision | Si (model card indica "This is a vision model"; los mmproj estan en el repo estatico) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna mas alla de las etiquetas proporcionadas por el autor: "moe" (Mixture of Experts), "inkling2" e "inkling2-loop", que sugieren una variante de transformer con mecanismos de enrutamiento por expertos y posiblemente alguna forma de bucle o recurrencia en el calculo. La etiqueta "nvfp4" apunta a que el modelo base pudo entrenarse o distribuirse con precision NVFP4 (formato de 4 bits de NVIDIA). No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

El aspecto mas destacable en terminos tecnicos es el proceso de cuantizacion: mradermacher ha generado cuantizaciones i1 (imatrix) a partir del modelo base, usando un fichero imatrix de 0,2 GB. Las cuantizaciones i1 suelen ofrecer mejor calidad que las estaticas equivalentes en tamano. La model card indica que se trata de un modelo de vision, con ficheros mmproj (proyector multimodal) alojados en el repositorio estatico hermano. El modelo base es una variante "heretic" (abliterated/decensored), lo que implica que se ha modificado para eliminar los comportamientos de rechazo de contenido.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational").
- Capacidades multimodales de vision, segun la model card (requiere ficheros mmproj del repo estatico).
- Razonamiento y respuesta a instrucciones, heredadas del modelo base Tess-4.5.
- Modelo "uncensored"/"decensored"/"abliterated": no aplica rechazos de contenido tipicos de modelos alineados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo se declara ingles (en).
- Capacidad especial: etiqueta "inkling2-loop" sugiere algun mecanismo de razonamiento iterativo o en bucle, sin detalle disponible.

## Casos de uso

- Despliegue local en hardware de consumo: con cuantizaciones desde 8,7 GB (IQ1_S) hasta 23,6 GB (Q6_K), el modelo puede ejecutarse en GPUs de consumo como RTX 3090/4090 (24 GB) usando Q4_K_M (17,6 GB) o Q5_K_M (20 GB), lo que permite disponer de un MoE de 26B en una sola GPU.
- Investigacion sobre modelos sin censura: la variante "heretic" permite estudiar el comportamiento de modelos abliterated en tareas de generacion abierta, analisis de sesgos y evaluacion de mecanismos de rechazo.
- Prototipado de asistentes conversacionales: el modelo esta etiquetado como conversacional y soporta multi-turno, adecuado para construir demos de chat con llama.cpp u Ollama.
- Experimentacion con vision: al ser un modelo de vision (con mmproj), puede usarse para tareas de descripcion de imagenes o VQA en local, cargando el proyector multimodal del repo estatico.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece una matriz completa de cuantizaciones (desde IQ1 hasta Q6_K) que permite estudiar el impacto de la compresion en la calidad de un MoE, con fichero imatrix incluido para generar cuantizaciones propias.
- Fine-tuning o destilacion sobre el modelo base: al estar bajo Apache 2.0, el modelo base en safetensors puede usarse como punto de partida para ajuste fino, aunque el repositorio GGUF esta orientado a inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): 8,7 GB (IQ1_S), 10,8 GB (IQ2_M), 12,7 GB (IQ3_S), 14,5 GB (IQ4_XS), 17,6 GB (Q4_K_M), 20,0 GB (Q5_K_M), 23,6 GB (Q6_K). Hay que anadir overhead de contexto y, si se usa vision, el proyector mmproj.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M o Q5_K_M; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) para IQ3_S o IQ4_XS; GPUs de 12 GB para IQ2_M o inferiores. Para Q6_K se recomienda 24 GB o mas (A100, H100, RTX 4090).
- Cabe en GPU de consumo: si, en la mayoria de cuantizaciones con GPUs de 12-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base es compatible con transformers y la etiqueta "endpoints_compatible" sugiere soporte en endpoints de Hugging Face. Para vision se requiere cargar el mmproj correspondiente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-Prime-heretic (este) | 26,07 B | ~3 B | no disponible | Apache 2.0 | GGUF, safetensors |
| mradermacher/Tess-4.5-26B-A3B-Prime-heretic-GGUF (estatico) | 26,07 B | ~3 B | no disponible | Apache 2.0 | GGUF |
| WaveCut/Tess-4.5-26B-A3B-Prime-heretic (base) | 26,07 B | ~3 B | no disponible | Apache 2.0 | safetensors |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated/decensored: no aplica rechazos de contenido, lo que implica riesgo de generar contenido inapropiado, ofensivo o danino. No recomendado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo modelo generativo, puede inventar informacion.
- Contexto e idiomas: solo se declara ingles; no hay datos sobre longitud de contexto, lo que limita su uso en tareas de contexto largo sin verificacion previa.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo ni sobre la legalidad del contenido generado.
- Cuantizaciones de baja calidad: las cuantizaciones IQ1_S, IQ1_M y Q2_K_S degradan notablemente la calidad (la propia model card las describe como "for the desperate" o "very low quality"); para produccion se recomienda Q4_K_M o superior.
- Vision: requiere descargar los ficheros mmproj del repositorio estatico; la model card no detalla el rendimiento multimodal.
- Fecha de creacion: el repositorio figura creado el 2026-12-08, lo que puede indicar una fecha futura o un error de metadatos; conviene verificar la vigencia del modelo base.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Tess-4.5-26B-A3B-Prime-heretic-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/Tess-4.5-26B-A3B-Prime-heretic-GGUF
- Modelo base: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-Prime-heretic
- Pagina de descargas del autor: https://hf.tst.eu/model#Tess-4.5-26B-A3B-Prime-heretic-i1-GGUF
- README de referencia para uso de GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
