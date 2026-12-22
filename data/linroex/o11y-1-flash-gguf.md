# linroex/o11y-1-flash-GGUF

## Resumen

O11y-1 Flash GGUF es la distribucion cuantizada en formato GGUF del modelo O11y-1 Flash de Grafana Labs, orientado a tareas de observabilidad (analisis de trazas, metricas y registros). El repositorio lo mantiene el usuario linroex y publica tres cuantizaciones (Q2_K, Q4_K_M y Q8_0) generadas con llama.cpp a partir de la revision `fa9d1604b16a9f6bbbca0604132d75925a3a186c` del modelo original.

El modelo base tiene 27.320.697.856 parametros (unos 27,3 mil millones) y se distribuye bajo licencia Apache-2.0. Esta release se etiqueta como preliminar: solo Q4_K_M dispone de la bateria completa de benchmarks, Q2_K tiene resultados sin resolver y Q8_0 no ha completado la suite. La inferencia multimodal queda incompleta y el soporte de vision y MTP esta por establecer.

Su relevancia practica radica en que permite ejecutar un modelo especializado en observabilidad con llama.cpp en hardware mas modesto que el BF16 original, con datos de divergencia KL frente a BF16 publicados para cada cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: grafanalabs/o11y-1-flash) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q4_K_M, Q8_0 (mas conversion BF16 intermedia de referencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors/BF16 como referencia intermedia) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste del modelo base grafanalabs/o11y-1-flash en la informacion proporcionada. El repositorio es una cuantizacion, no un entrenamiento nuevo: los pesos proceden de la revision `fa9d1604b16a9f6bbbca0604132d75925a3a186c` del modelo de Grafana Labs.

El proceso de cuantizacion se realizo con llama.cpp: conversion con el commit `171527522` y cuantizacion con llama.cpp b12973 (commit `59b716523`). La plantilla de chat GGUF es identica byte a byte a la del modelo original. Se incluye un proyector de vision BF16 separado para el modelo multimodal, que no constituye un cuarto modelo de lenguaje. Existe un mecanismo MTP (multi-token prediction) en el modelo base cuyo funcionamiento en esta cuantizacion esta por establecer.

## Capacidades

- Generacion de texto conversacional (el repositorio esta etiquetado como `conversational`).
- Especializacion en observabilidad: el tag `observability` y el origen en Grafana Labs indican orientacion a analisis de datos de telemetria, aunque no se detallan capacidades concretas.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Inferencia multimodal: el modelo base incluye proyector de vision BF16, pero la validacion multimodal en esta release esta incompleta.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de incidentes en produccion: el modelo puede recibir trazas y registros de aplicaciones para resumir la causa raiz de una incidencia, aprovechando su especializacion en observabilidad declarada por el autor.
- Asistente de consultas sobre metricas: integrado en un flujo conversacional, puede ayudar a interpretar series temporales y anomalias descritas en texto, gracias a su formato conversacional y compatibilidad con endpoints.
- Automatizacion de alertas: como componente de un pipeline que recibe el texto de una alerta y genera un diagnostico preliminar o una recomendacion de mitigacion.
- Despliegue en entornos con GPU limitada: las cuantizaciones Q4_K_M (17,0 GB) y Q2_K (11,2 GB) permiten ejecutar el modelo con llama.cpp en estaciones de trabajo sin necesidad de hardware de datacenter.
- Evaluacion comparativa de cuantizaciones: los datos de divergencia KL frente a BF16 publicados permiten elegir el equilibrio entre calidad y memoria para un caso de uso concreto.
- Chat interno de operaciones: asistente conversacional para equipos SRE que consultan documentacion y procedimientos operativos, con la plantilla de chat original preservada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente a BF16 sobre WikiText-2 raw test (primeros 32 chunks, contexto 512, batch 512, microbatch 256, llama.cpp b12973):

| GGUF | Divergencia KL media | Coincidencia del token mas probable con BF16 | Perplejidad media |
|---|---:|---:|---:|
| Q2_K | 0,245993 | 79,963 % | 6,622797 |
| Q4_K_M | 0,018378 | 94,203 % | 5,578903 |
| Q8_0 | 0,001457 | 98,039 % | 5,575488 |
| BF16 (referencia) | -0,000011 (autocomparacion) | 100 % | 5,572358 |

Estas metricas no miden la precision en benchmarks oficiales de observabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,2 GB para Q2_K, 17,0 GB para Q4_K_M y 29,0 GB para Q8_0, segun el tamano de los ficheros publicados.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, Q4_K_M encaja en GPU de 24 GB (por ejemplo RTX 4090 o A10G) y Q8_0 requiere GPU de 32 GB o superior (por ejemplo A100 40 GB o H100).
- Consumer GPU: Q2_K y Q4_K_M caben en GPU de consumo de 16-24 GB; Q8_0 no cabe en GPU de consumo de 24 GB.
- Opciones de despliegue: llama.cpp (probado con b12973 en una prueba de humo de texto); Gufo rechazo las tres cuantizaciones por no reconocer el SHA de la plantilla de chat oficial, por lo que su compatibilidad es desconocida. vLLM, Ollama y TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia de la misma familia, existe el modelo base sin cuantizar grafanalabs/o11y-1-flash en BF16, con los mismos 27,3 mil millones de parametros y licencia Apache-2.0; las cuantizaciones de este repositorio reducen el tamano a cambio de una divergencia KL creciente (ver tabla de benchmarks).

## Limitaciones y advertencias

- Release preliminar: Q2_K tiene resultados sin resolver, Q8_0 no ha completado la suite de benchmarks y la validacion multimodal esta incompleta; el autor indica que las pruebas se han detenido.
- La inferencia multimodal (vision) y el mecanismo MTP no estan validados en estas cuantizaciones.
- Q2_K presenta una divergencia KL alta (0,246) y solo un 79,963 % de coincidencia del token mas probable con BF16, lo que anticipa perdida de calidad apreciable.
- Compatibilidad con Gufo desconocida: las tres cuantizaciones fueron rechazadas por el SHA de la plantilla de chat.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles.
- Licencia Apache-2.0: permite uso comercial, pero el autor exige incluir la licencia y la atribucion del modelo fuente con los artefactos publicados.
- Las metricas publicadas son de fidelidad de cuantizacion sobre WikiText-2, no de rendimiento en tareas de observabilidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/linroex/o11y-1-flash-GGUF
- Modelo base: https://huggingface.co/grafanalabs/o11y-1-flash
- Informe de benchmarks de cuantizacion: REPORT.md dentro del repositorio (https://huggingface.co/linroex/o11y-1-flash-GGUF/blob/main/REPORT.md)
