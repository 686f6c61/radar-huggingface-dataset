# Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw

## Resumen

Muse-Glimmer-1.5-30B-exl3-4.5bpw es una cuantizacion EXL3 de 4,5 bits por peso del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Honkware el 18 de diciembre de 2026. El modelo base es un vision-language de 30.000 millones de parametros nominales orientado a tareas image-text-to-text; esta variante lo comprime a un repositorio de 19,3 GB (14,1 GiB de VRAM) para hacer viable su despliegue en GPUs de consumo y estaciones de trabajo con menos de 24 GB.

La cuantizacion se ha generado con pack-llama mediante asignacion de bits sensible a la sensibilidad y un pulido posterior a la cuantizacion, manteniendo el formato EXL3 que consume ExLlamaV3. Segun la evaluacion del autor con qbench, la perdida de calidad frente a BF16 es de +0,48 % de perplejidad en wiki2 (6,60 frente a 6,56) y de +1,55 % en trazas auto-generadas, con una divergencia KL de 0,0080.

La relevancia de esta ficha es doble: permite ejecutar un modelo de 30B con vision en GPUs consumer y sirve de referencia para comparar el compromiso calidad-memoria entre las distintas variantes de la coleccion (de 2,5 a 6,0 bpw).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal de vision-lenguaje; cuantizacion EXL3) |
| Parametros totales | 30B nominales (9.659.111.808 parametros de pesos segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 4,5 bpw (variante H6), generada con pack-llama |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (exllamav3) |

## Arquitectura y entrenamiento

No se dispone de datos sobre la arquitectura interna del modelo base (tipo de transformer, atencion lineal o hibrida, numero de capas, cabezas o dimensiones ocultas). Los metadatos del Hub indican un pipeline image-text-to-text y el tag vision, lo que confirma que el modelo procesa imagenes y texto de forma conjunta. Los 9.659.111.808 parametros registrados en los metadatos corresponden a los pesos almacenados, no al total nominal de 30B del modelo base, por lo que el recuento completo de parametros y la posible existencia de mezcla de expertos no se pueden determinar.

Tampoco hay informacion sobre tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Respecto a la cuantizacion, el autor indica que pack-llama aplica asignacion de bits sensible a la sensibilidad y pulido posterior; la variante de este repo usa clase H6 con 4,5 bpw. Existen ademas variantes EXL3-SC autocalibradas con las propias salidas del modelo, y borradores especulativos DFlash-2 compatibles con ExLlamaV3 >= 1.7.6 y TabbyAPI para decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en formato image-text-to-text.
- Comprension de imagenes combinada con texto (pipeline_tag image-text-to-text, tag vision).
- Razonamiento multimodal segun las aplicaciones tipicas del pipeline declarado.
- Capacidades de codigo, matematicas o tool calling: no disponibles en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Decodificacion especulativa mediante borradores DFlash-2 de Honkware (requiere ExLlamaV3 >= 1.7.6 o TabbyAPI).

## Casos de uso

- Despliegue de un modelo de 30B con vision en GPU consumer: la variante de 4,5 bpw ocupa 19,3 GB y requiere unos 14,1 GiB de VRAM, lo que permite ejecutarla en tarjetas de 16 GB o 24 GB con EXL3.
- Atencion al cliente con soporte visual: el pipeline image-text-to-text permite atender consultas que incluyen capturas, fotos de producto o documentos escaneados junto con texto.
- Analisis de documentos escaneados en local: al ejecutarse en una sola GPU y con licencia Apache 2.0, es adecuado para entornos con requisitos de privacidad donde no se quiere enviar imagenes a la nube.
- Prototipado rapido de aplicaciones multimodales: el formato EXL3 y la integracion con ExLlamaV3 facilitan iterar sin aprovisionar GPUs de datacenter.
- Generacion aumentada por recuperacion sobre imagenes: combinando el modelo con un indice de imagenes etiquetadas se pueden construir buscadores conversacionales que describan y respondan preguntas sobre contenido visual.
- Evaluacion comparativa de cuantizaciones: la tabla del autor (2,5 a 6,0 bpw con KL y perplejidad) servira como referencia para elegir el nivel de compresion adecuado en funcion del presupuesto de VRAM.
- Aceleracion de inferencia mediante decodificacion especulativa: emparejando el modelo con un borrador DFlash-2 de 1,3 GB (2,8 bpw) en ExLlamaV3 o TabbyAPI se reduce la latencia en generacion autoregresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas equivalentes). Lo unico publicado son metricas de degradacion por cuantizacion medidas con qbench frente a la referencia BF16 (wiki2 32x2048 sin plantilla con PPL 6,56; traza multi-dominio self-gen con PPL 1,55):

| Variante | Huella | wiki2 KL | wiki2 PPL (delta) | self-gen KL | self-gen PPL (delta) |
|---|---|---|---|---|---|
| 2,5 bpw H6 | 13,1 GB (8,3 GiB VRAM) | 0,0655 | 6,89 (+4,98 %) | 0,1234 | 1,75 (+12,99 %) |
| 3,0 bpw H6 | 14,6 GB (9,7 GiB VRAM) | 0,0333 | 6,72 (+2,38 %) | 0,0633 | 1,64 (+5,95 %) |
| 3,5 bpw H8 | 16,5 GB (11,5 GiB VRAM) | 0,0187 | 6,65 (+1,32 %) | 0,0334 | 1,59 (+2,97 %) |
| 4,0 bpw H8 | 18,1 GB (13,0 GiB VRAM) | 0,0102 | 6,61 (+0,69 %) | 0,0185 | 1,53 (-1,44 %) |
| 4,5 bpw H6 (esta) | 19,3 GB (14,1 GiB VRAM) | 0,0080 | 6,60 (+0,48 %) | 0,0153 | 1,57 (+1,55 %) |
| 5,0 bpw H6 | 20,9 GB (15,6 GiB VRAM) | 0,0043 | 6,58 (+0,22 %) | 0,0071 | 1,56 (+0,73 %) |
| 6,0 bpw H6 | 24,1 GB (18,5 GiB VRAM) | 0,0011 | 6,57 (+0,09 %) | 0,0017 | 1,55 (+0,14 %) |

## Requisitos de hardware

- VRAM estimada para inferencia: 14,1 GiB para la variante de 4,5 bpw, segun indica la model card (repositorio de 19,3 GB). Como referencia, el 3,5 bpw requiere 11,5 GiB y el 6,0 bpw, 18,5 GiB.
- GPU recomendadas: el autor no publica una lista oficial. Por presupuesto de VRAM, encajan tarjetas consumer de 16 GB y 24 GB (por ejemplo, RTX 4080/4090 de 16-24 GB) y GPUs de datacenter como A100 de 40 GB o H100.
- Cabe en GPU consumer: si, en modelos de 16 GB o superiores a 4,5 bpw; la variante de 2,5 bpw (8,3 GiB VRAM) permite GPUs de 12 GB.
- Opciones de despliegue: ExLlamaV3 (libreria declarada), TabbyAPI (compatible con borradores DFlash-2 en versiones >= 1.7.6) y el ecosistema de pack-llama. No esta pensado para vLLM, llama.cpp, Ollama ni TGI, dado el formato EXL3.
- Latencia y throughput: no disponibles; solo se anuncia ganancia mediante decodificacion especulativa con borradores DFlash-2 (2,8 bpw de 1,3 GB), sin cifras de tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Variante | Bits por peso | Huella | VRAM | wiki2 PPL delta | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-exl3-2.5bpw | 2,5 | 13,1 GB | 8,3 GiB | +4,98 % | Apache 2.0 |
| Muse-Glimmer-1.5-30B-exl3-3.5bpw | 3,5 | 16,5 GB | 11,5 GiB | +1,32 % | Apache 2.0 |
| Muse-Glimmer-1.5-30B-exl3-4.0bpw | 4,0 | 18,1 GB | 13,0 GiB | +0,69 % | Apache 2.0 |
| Muse-Glimmer-1.5-30B-exl3-4.5bpw (esta) | 4,5 | 19,3 GB | 14,1 GiB | +0,48 % | Apache 2.0 |
| Muse-Glimmer-1.5-30B-exl3-6.0bpw | 6,0 | 24,1 GB | 18,5 GiB | +0,09 % | Apache 2.0 |

Todas las alternativas comparadas son variantes de cuantizacion del mismo modelo base; no disponemos de datos de modelos comparables de otros laboratorios en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay analisis de sesgo publicado en la model card ni en los metadatos.
- Riesgo de alucinacion: propio de cualquier modelo generativo; no hay evaluaciones de fidelidad o grounding multimodal publicadas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados, por lo que no se pueden asumir capacidades de ventana larga ni cobertura multilingue.
- Restricciones de licencia: Apache 2.0, uso comercial permitido en principio; no obstante, conviene verificar la licencia y condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B antes de produccion.
- Caveats de produccion: el formato EXL3 (exllamav3) esta atado al ecosistema ExLlamaV3/TabbyAPI, sin soporte conocido en vLLM, llama.cpp u Ollama; la model card marca el campo inference como false, de modo que el modelo solo debe usarse con el runtime compatible. La cuantizacion introduce una perdida medible (+0,48 % de perplejidad en wiki2 y +1,55 % en trazas self-gen), y los borradores especulativos no muestran datos completos en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-4.5bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Herramienta pack-llama: https://github.com/Honkware/pack-llama
- Coleccion de variantes EXL3: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-6b25bb4c2d51fcef685abb9c
- Coleccion EXL3-SC (autocalibradas): https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-exl3-sc-6b273f9fa3e4fc79afbf9046
- Borrador especulativo DFlash-2 (2,8 bpw): https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
