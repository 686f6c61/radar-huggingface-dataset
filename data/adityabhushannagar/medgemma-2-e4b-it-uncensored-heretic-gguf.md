# adityabhushannagar/medgemma-2-E4B-it-UNCENSORED-heretic-GGUF

## Resumen

Esta ficha describe una coleccion de cuantizaciones GGUF del modelo `xtools-at/medgemma-2-E4B-it-UNCENSORED-heretic`, publicadas por el usuario adityabhushannagar. No se trata de un modelo entrenado desde cero, sino de una conversion de los pesos originales en safetensors a formato GGUF y su posterior cuantizacion con llama.cpp (build 12366, commit 31953bcf7) dentro del Space BYOGGUF. El repositorio contiene seis ficheros que van desde Q2_K (4,08 GB) hasta Q8_0 (7,43 GB).

El modelo base se presenta como una variante "UNCENSORED-heretic" de MedGemma 2 E4B instruct, es decir, un ajuste derivado de la familia MedGemma orientado a eliminar restricciones de rechazo (el termino "heretic" se asocia habitualmente a tecnicas de ablacion de direcciones de rechazo). El nombre E4B sugiere un modelo de la familia Gemma con aproximadamente 4.000 millones de parametros efectivos, aunque los metadatos del Hub declaran 7.463.013.674 parametros de pesos completos, lo que es coherente con un modelo MoE o con un recuento que incluye componentes adicionales.

La relevancia de esta publicacion es practica: permite ejecutar el modelo en llama.cpp y en hardware de consumo mediante cuantizaciones de 4-8 bits, sin necesidad de infraestructura de GPU de datacenter. No obstante, el repositorio no aporta informacion propia sobre arquitectura, datos de entrenamiento, benchmarks ni licencia detallada, por lo que buena parte de las especificaciones tecnicas debe remitirse al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de la familia Gemma/MedGemma; el repositorio no la detalla) |
| Parametros totales | 7.463.013.674 (metadatos del Hub); el nombre indica E4B (aprox. 4B efectivos) |
| Parametros activos | no disponible (el nombre E4B sugiere un esquema con parametros efectivos, pero no se confirma) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_L, Q2_K (y F16 como paso intermedio de conversion) |
| Idiomas soportados | no disponible |
| Licencia | other (remite a la licencia del modelo original) |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors |
| Tamano del repositorio | 34,5 GB (incluye todos los ficheros GGUF) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base. Por el nombre y la familia declarada (MedGemma 2 E4B), se trata presumiblemente de un transformer derivado de Gemma adaptado al dominio medico, pero no se confirman en la informacion disponible ni el tipo exacto de atencion, ni el numero de capas, ni la dimension de las cabezas. Tampoco se detalla si emplea mezcla de expertos (MoE), aunque la notacion E4B y el recuento de pesos del Hub son compatibles con esa hipotesis.

Respecto al entrenamiento, el repositorio de cuantizacion no aporta datos sobre numero de tokens, composicion del dataset, fases de RLHF/DPO ni tecnicas de alineacion. El sufijo "UNCENSORED-heretic" indica que el modelo base ha sido modificado para reducir los rechazos de seguridad, presumiblemente mediante tecnicas de ablacion de direcciones (direction ablation) o fine-tuning especifico, pero no se documenta el procedimiento. La unica innovacion tecnica verificable en este repositorio es el propio pipeline de cuantizacion: conversion a F16 y generacion de seis niveles de cuantizacion K-quant con llama.cpp.

## Capacidades

- Generacion de texto conversacional en formato instruct (etiqueta `conversational` en el Hub).
- Razonamiento y respuesta a preguntas de dominio medico, heredado del modelo base MedGemma.
- Comportamiento "uncensored": menor tendencia a rechazar peticiones que el modelo original.
- Ejecucion local en llama.cpp, con soporte para servidor compatible con la API de OpenAI mediante `llama-server`.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se declaran idiomas).

## Casos de uso

- Despliegue local de un asistente medico conversacional: las cuantizaciones Q4_K_M (4,94 GB) y Q5_K_M (5,33 GB) permiten ejecutar el modelo en una GPU de consumo de 8 GB o en CPU con RAM suficiente, util para prototipos y demos sin conexion.
- Investigacion sobre alineacion y seguridad: al ser una variante "uncensored", sirve para estudiar el comportamiento de modelos sin capas de rechazo, comparando respuestas frente al MedGemma original en tareas sensibles.
- Evaluacion de cuantizacion: la disponibilidad de seis niveles (Q2_K a Q8_0) permite medir la degradacion de calidad en funcion de los bits por peso en tareas medicas concretas.
- Integracion en pipelines con llama.cpp: mediante `llama-server` se puede exponer el modelo como API compatible con OpenAI y conectarlo a aplicaciones existentes.
- Educacion y formacion: uso en entornos controlados para mostrar como funcionan los modelos medicos y sus limites, con la advertencia explicita de que no sustituye criterio clinico.
- Procesamiento de texto en entornos con recursos limitados: la variante Q2_K (4,08 GB) permite ejecucion en equipos modestos, a costa de una perdida de calidad que debe validarse por caso de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio de cuantizacion no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones clinicas, y el modelo base tampoco aporta cifras en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q8_0 ~7,4 GB; Q6_K ~5,8 GB; Q5_K_M ~5,3 GB; Q4_K_M ~4,9 GB; Q3_K_L ~4,7 GB; Q2_K ~4,1 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 3060 de 12 GB o superior puede alojar Q4_K_M y Q5_K_M con contexto moderado; una RTX 4090 (24 GB) permite Q8_0 con contexto amplio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones Q4-Q5; las variantes Q2-Q3 caben en 6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-server -hf adityabhushannagar/medgemma-2-E4B-it-UNCENSORED-heretic-GGUF:Q4_K_M`), Ollama (previa importacion del GGUF), y el Space BYOGGUF para chat en linea.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento del modelo base ni de alternativas comparables, por lo que no es posible establecer una comparativa rigurosa de parametros, contexto o benchmarks frente a otros modelos medicos o de proposito general.

## Limitaciones y advertencias

- El modelo es una variante "uncensored": reduce deliberadamente los rechazos de seguridad, lo que aumenta el riesgo de generar contenido danino, inexacto o inapropiado, especialmente en contexto medico.
- Riesgo elevado de alucinacion en contenido clinico: no debe usarse como herramienta de diagnostico ni de decision terapeutica sin supervision profesional.
- La licencia es "other" y remite al modelo original; no se detallan condiciones de uso comercial, por lo que es imprescindible revisar la licencia del modelo base antes de cualquier despliegue productivo.
- No se declaran idiomas soportados; el rendimiento en castellano no esta verificado.
- No se documenta la longitud de contexto, lo que impide planificar aplicaciones con conversaciones largas o documentos extensos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no incluye evaluaciones propias; la calidad de las cuantizaciones no esta validada por terceros.
- Las cuantizaciones de 2 y 3 bits (Q2_K, Q3_K_L) degradan notablemente la calidad en tareas de razonamiento; no se recomiendan para uso medico real.
- El autor de la cuantizacion no es el autor del modelo; la responsabilidad sobre el comportamiento recae en el modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/adityabhushannagar/medgemma-2-E4B-it-UNCENSORED-heretic-GGUF
- Modelo base: https://huggingface.co/xtools-at/medgemma-2-E4B-it-UNCENSORED-heretic
- Space BYOGGUF: https://huggingface.co/spaces/juiceb0xc0de/BYOGGUF
- Fichero Q8_0: https://huggingface.co/adityabhushannagar/medgemma-2-E4B-it-UNCENSORED-heretic-GGUF/blob/main/medgemma-2-E4B-it-UNCENSORED-heretic-Q8_0.gguf
- Fichero Q6_K: https://huggingface.co/adityabhushannagar/medgemma-2-E4B-it-UNCENSORED-heretic-GGUF/blob/main/medgemma-2-E4B-it-UNCENSORED-heretic-Q6_K.gguf
- Fichero Q5_K_M: https://huggingface.co/adityabhushannagar/medgemma-2-E4B-it-UNCENSORED-heretic-GGUF/blob/main/medgemma-2-E4B-it-UNCENSORED-heretic-Q5_K_M.gguf
- Fichero Q4_K_M: https://huggingface.co/adityabhushannagar/medgemma-2-E4B-it-UNCENSORED-heretic-GGUF/blob/main/medgemma-2-E4B-it-UNCENSORED-heretic-Q4_K_M.gguf
- Fichero Q3_K_L: https://huggingface.co/adityabhushannagar/medgemma-2-E4B-it-UNCENSORED-heretic-GGUF/blob/main/medgemma-2-E4B-it-UNCENSORED-heretic-Q3_K_L.gguf
- Fichero Q2_K: https://huggingface.co/adityabhushannagar/medgemma-2-E4B-it-UNCENSORED-heretic-GGUF/blob/main/medgemma-2-E4B-it-UNCENSORED-heretic-Q2_K.gguf
