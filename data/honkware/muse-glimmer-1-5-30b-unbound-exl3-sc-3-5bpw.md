# Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw

## Resumen

Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw es una distribucion cuantizada del modelo multimodal nokeepai/Muse-Glimmer-1.5-30B-Unbound, publicada por Honkware en formato EXL3 (ExLlamaV3) con una tasa de 3,5 bits por peso y cabecera H6. El paquete ocupa 16,2 GB en disco (unos 11,2 GiB de VRAM en GPU) y se genero con la herramienta pack-llama aplicando una calibracion denominada SC/P (autocalibrada con asignacion por sondas), orientada a reducir la deriva de la distribucion de salida frente al modelo original en BF16.

El problema que resuelve es el despliegue de un modelo de 30B de parametros con capacidades de vision en tarjetas graficas de consumo o en nodos con poca memoria: la cuantizacion a 3,5 bpw reduce el peso a aproximadamente el 44% del que tendria en BF16, a cambio de un incremento medido del 1,80% de perplejidad en wiki2 y del 2,14% en trazas generadas por el propio modelo.

La relevancia actual es de tipo practico: aunque los pesos completos se declaran como 30B por nombre, los metadatos del Hub indican 8.087.124.352 parametros en los pesos almacenados, y la model card no aclara esa discrepancia. El repositorio es de creacion muy reciente (24 de diciembre de 2026), sin descargas ni likes registrados, y no dispone de resultados de benchmarks de tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de libreria `exllamav3`; tipo de red no especificado) |
| Parametros totales | 30B segun el nombre del modelo; 8.087.124.352 segun los metadatos de pesos del Hub (dato discrepante) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,5 bpw, cabecera H6; 2-sided YAQA (`--out_scales auto -hreg 0.10`, `-ks 0.5 -mink 2 -maxk 6`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato EXL3 (requiere exllamav3) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura del modelo base: no se indica si es un transformer denso, un Mixture of Experts o una arquitectura hibrida, ni el numero de capas, dimensiones de atencion o tokens de entrenamiento. Las etiquetas del repositorio indican que es un modelo multimodal de tipo `image-text-to-text` con capacidad de vision y de conversacion, derivado por cuantizacion de nokeepai/Muse-Glimmer-1.5-30B-Unbound. No hay informacion sobre dataset, proceso de alineacion (RLHF, DPO) ni innovaciones tecnicas de entrenamiento.

Lo que si documenta la model card es el procedimiento de cuantizacion. Se parte de una compilacion EXL3 de 3,5 bits por peso con cabecera H6, generada con pack-llama mediante YAQA bilateral completo y una calibracion SC/P consistente en una mezcla 85/15 de autogeneracion y datos generales, mas asignacion de precision por sondas. El autor publica una tabla comparativa interna que evalua cada variante contra la misma referencia BF16 con la herramienta `qbench`. Para esta build de 3,5 bpw, el resultado es KL 0,0275 y perplejidad 6,63 (+1,80%) en `wiki2` sin plantilla (32x2048, referencia 6,51), y KL 0,0245 y perplejidad 1,65 (+2,14%) en la traza autogenerada de BF16 (referencia 1,61). Frente a la build estandar de 4,0 bpw (KL 0,0096 en wiki2), la variante SC gana en eficiencia de memoria pero empeora la fidelidad distribucional.

Tambien documenta el uso de decodificacion especulativa con borradores DFlash-2 en exllamav3 >= 1.7.5 o TabbyAPI mediante `draft_model`, con un borrador publicado a 2,8 bpw.

## Capacidades

- Generacion de texto conversacional en modelo de instrucciones y chat.
- Procesamiento de imagenes: el pipeline declarado es `image-text-to-text`, es decir, entrada conjunta de imagen y texto.
- Razonamiento de varios turnos, segun la etiqueta `conversational`.
- Capacidad de vision confirmada por la etiqueta `vision`.
- Compatibilidad con decodificacion especulativa mediante borradores DFlash-2, que acelera la generacion.
- Soporte de tool calling, function calling, agentes y modo de pensamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo acepta imagenes y texto, por lo que puede gestionar consultas de usuarios con capturas de pantalla o fotos de productos; al ejecutarse en 11,2 GiB de VRAM, es viable en un servidor modesto con TabbyAPI expuesto como API compatible con OpenAI.
- Asistencia sobre documentacion visual: extraccion de informacion de capturas de interfaz, diagramas o formularios, con respuestas conversacionales de varios turnos; el formato EXL3 reduce el coste por instancia.
- Chat multimodal en local para desarrollo: uso en estaciones de trabajo con una GPU de 12 a 16 GB mediante text-generation-webui con el cargador ExLlamaV3, sin depender de APIs externas.
- Integracion en pipelines propios en Python: mediante la API directa de exllamav3, el modelo puede incrustarse en codigo para clasificacion de imagenes acompanadas de texto o resumenes de contenido visual.
- Sustitucion de un modelo BF16 en produccion con restricciones de memoria: al estar publicado en 3,5 bpw, permite pasar de un despliegue que requeria mas de 24 GiB a uno de 11,2 GiB, con una perdida medida del 1,80% de perplejidad en wiki2 y del 2,14% en trazas propias.
- Evaluacion comparativa de tecnicas de cuantizacion: el autor publica variantes de 2,5, 3,0, 3,5 y 4,0 bpw con KL y perplejidad medidas contra la misma referencia BF16, lo que sirve como banco de pruebas para estudiar el compromiso calidad-memoria en EXL3.
- Aceleracion mediante decodificacion especulativa: combinado con el borrador DFlash-2 de 2,8 bpw, puede usarse para descargar latencia en tareas interactivas donde el tiempo de respuesta es critico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta metricas de fidelidad de la cuantizacion frente a la referencia BF16, medidas con `qbench`:

| Build | Huella | wiki2 KL | wiki2 PPL (delta) | self-gen KL | self-gen PPL (delta) |
|---|---|---|---|---|---|
| Estandar 4,0 bpw H6 | 17,8 GB (12,7 GiB) | 0,0096 | 6,55 (+0,51%) | 0,0150 | 1,64 (+1,49%) |
| SC/P 2,5 bpw H6 | 13,0 GB (8,3 GiB) | 0,1214 | 7,17 (+9,99%) | 0,0971 | 1,78 (+10,06%) |
| SC/P 3,0 bpw H6 | 14,6 GB (9,7 GiB) | 0,0583 | 6,81 (+4,54%) | 0,0439 | 1,68 (+3,95%) |
| SC/P 3,5 bpw H6 (esta) | 16,2 GB (11,2 GiB) | 0,0275 | 6,63 (+1,80%) | 0,0245 | 1,65 (+2,14%) |
| SC/P 4,0 bpw H6 | 17,8 GB (12,7 GiB) | 0,0149 | 6,58 (+1,05%) | 0,0115 | 1,63 (+0,91%) |
| SC/P 4,0 bpw H5 | 17,6 GB (12,5 GiB) | 0,0158 | 6,58 (+1,04%) | 0,0118 | 1,63 (+1,12%) |

Referencia BF16: `wiki2` sin plantilla, 32x2048, perplejidad 6,51; traza `self-gen` en BF16, perplejidad 1,61.

## Requisitos de hardware

- VRAM estimada de inferencia: 11,2 GiB segun la model card, a partir de un repositorio de 16,2 GB. Hay que anadir la memoria de la cache KV, que depende del contexto configurado y del numero de usuarios concurrentes, y que no se cuantifica en EXL3.
- GPU recomendadas: tarjetas con al menos 12 GB de VRAM. Encajan con holgura una RTX 3060 de 12 GB, RTX 4070 Ti o superior, RTX 4080/4090, A10G, L4, A6000, A100, H100 o L40S.
- No cabe en GPU de consumo de 8 GB ni en tarjetas integradas; en 12 GB queda muy justo y obliga a limitar el tamano de contexto y el batching.
- Opciones de despliegue: TabbyAPI (servidor HTTP compatible con OpenAI), text-generation-webui con cargador ExLlamaV3 y la API de Python de exllamav3 directamente. Los servidores de la familia llama.cpp, Ollama y TGI no son compatibles con el formato EXL3.
- Descarga: `hf download Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw --local-dir ./Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw`.
- Latencia y throughput estimados: no disponibles; la model card no publica medidas de tokens por segundo. Se menciona que la decodificacion especulativa con borradores DFlash-2 acelera la generacion, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Formato y tamano | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw (esta build) | 30B segun nombre; 8,08B segun metadatos | EXL3 3,5 bpw, 16,2 GB, 11,2 GiB VRAM | no disponible | apache-2.0 | PPL wiki2 6,63 (+1,80% vs BF16) | Publica en HF, 0 descargas |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | no disponible | pesos base sin cuantizar | no disponible | no disponible | referencia BF16 (PPL wiki2 6,51) | Publica en HF |
| Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw | mismo modelo base | EXL3 4,0 bpw, 17,8 GB, 12,7 GiB VRAM | no disponible | apache-2.0 | PPL wiki2 6,58 (+1,05%) | Publica en HF |
| Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw | mismo modelo base | EXL3 3,0 bpw, 14,6 GB, 9,7 GiB VRAM | no disponible | apache-2.0 | PPL wiki2 6,81 (+4,54%) | Publica en HF |
| Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw | mismo modelo base | EXL3 2,5 bpw, 13,0 GB, 8,3 GiB VRAM | no disponible | apache-2.0 | PPL wiki2 7,17 (+9,99%) | Publica en HF |

Alternativas de la misma categoria (modelos multimodales de 30B en cuantizacion de 3 a 4 bits) no disponibles: la informacion proporcionada no incluye otros modelos.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni contexto maximo, por lo que no se pueden evaluar riesgos de sesgo ni limites de idioma a priori.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las metricas publicadas son de perplejidad y no miden fidelidad factual.
- La cuantizacion a 3,5 bpw eleva la perplejidad un 1,80% en wiki2 y un 2,14% en trazas autogeneradas respecto a BF16, y la KL tambien empeora frente a la build estandar de 4,0 bpw (0,0275 frente a 0,0096 en wiki2). Para tareas sensibles a la precision, la variante SC de 4,0 bpw es preferible si hay memoria suficiente.
- Discrepancia de parametros: el nombre indica 30B pero los metadatos del Hub declaran 8.087.124.352 parametros. Conviene verificar antes de planificar el despliegue.
- Restricciones de licencia: la build indica apache-2.0, pero la licencia del modelo base nokeepai/Muse-Glimmer-1.5-30B-Unbound no se especifica en la informacion disponible; hay que comprobar la del modelo base antes de un uso comercial.
- Dependencia estricta de exllamav3: no es usable con llama.cpp, Ollama, TGI ni transformers habituales.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, creado el 24 de diciembre de 2026. No hay evidencia de uso en produccion.
- Los resultados de calidad se limitan a perplejidad y KL sobre dos conjuntos; no hay evaluacion de vision, dialogos reales ni tareas de codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.5bpw
- Modelo base: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Coleccion de variantes: https://huggingface.co/collections/Honkware/muse-glimmer-15-30b-unbound-6b2c564d858bf807cc120ab2
- Variante estandar de 4,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-4.0bpw
- Variante SC de 2,5 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-2.5bpw
- Variante SC de 3,0 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-3.0bpw
- Variante SC de 4,0 bpw H6: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw
- Variante SC de 4,0 bpw H5: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-Unbound-exl3-SC-4.0bpw-H5
- Borrador DFlash-2 de 2,8 bpw: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-assistant-exl3-2.8bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- pack-llama: https://github.com/Honkware/pack-llama
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
