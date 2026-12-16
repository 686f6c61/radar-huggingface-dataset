# flintglass/Gemma-4-26B-A4B-PrismPydantic-GGUF

## Resumen

`flintglass/Gemma-4-26B-A4B-PrismPydantic-GGUF` es la version cuantizada en formato GGUF del modelo `flintglass/Gemma-4-26B-A4B-PrismPydantic`, un ajuste fino de la familia Gemma-4 con arquitectura Mixture-of-Experts (MoE) de 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token (según la nomenclatura A4B). El modelo esta especializado en la generacion de codigo Python que cumple esquemas Pydantic v2, un caso de uso muy concreto orientado a pipelines de validacion estructurada y agentes que devuelven objetos tipados.

El autor, flintglass, publica esta variante GGUF para su uso directo con `llama.cpp` y Ollama, con una unica cuantizacion disponible: `Q4_K_M` (15,64 GB). La model card reporta un 91,20 % de Pass@1 en la metrica All-12 Pydantic v2 Exec sobre el corpus `PrismPydantic-Hard-Corpus`, lo que supone una mejora de 4,20 puntos frente al modelo base. La licencia es Apache-2.0 y el unico idioma declarado es ingles.

Su relevancia radica en que ofrece una via de despliegue local (Ollama/llama.cpp) para un modelo especializado en salidas estructuradas validadas por Pydantic, un requisito frecuente en aplicaciones de agentes y function calling que necesitan respuestas parseables sin post-procesado fragil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun la nomenclatura A4B del nombre del modelo |
| Parametros totales | 25.233.142.046 (~25,2 B) |
| Parametros activos | ~4 B (inferido de la nomenclatura A4B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base es `flintglass/Gemma-4-26B-A4B-PrismPydantic`, un ajuste fino de Gemma-4 con arquitectura Mixture-of-Experts de ~25,2 B de parametros totales y ~4 B activos por token. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El dataset de ajuste referenciado es `flintglass/PrismPydantic-Hard-Corpus`, orientado a tareas de generacion de codigo Python con validacion Pydantic v2.

La innovacion principal es la especializacion en salidas estructuradas validadas por Pydantic v2, con metricas reportadas de ejecucion (Exec Pass@1) en lugar de metricas de coincidencia textual. Esta version GGUF es una cuantizacion Q4_K_M del modelo ajustado, generada para su ejecucion en `llama.cpp` y Ollama; no se reportan cambios arquitectonicos adicionales respecto al modelo base.

## Capacidades

- Generacion de texto y codigo Python con enfasis en objetos Pydantic v2 validos.
- Generacion de salidas estructuradas verificables mediante ejecucion (Exec Pass@1).
- Soporte de conversacion multi-turno (tag `conversational`).
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Integracion con `llama.cpp` y Ollama via formato GGUF.
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de modelos Pydantic v2 en pipelines de datos: el modelo produce clases Python que cumplen el esquema solicitado, con un 91,20 % de Pass@1 en el corpus de evaluacion, lo que reduce el post-procesado necesario para validar objetos.
- Function calling en agentes: al devolver objetos validados por Pydantic, el modelo encaja en arquitecturas de agentes que requieren argumentos tipados y parseables antes de invocar herramientas.
- Extraccion estructurada de informacion: conversion de texto libre en objetos Pydantic con campos definidos, util en pipelines de ingestion donde se necesita validacion estricta de tipos.
- Generacion de codigo para APIs internas: creacion de modelos de request/response con validacion Pydantic v2, adecuado para entornos donde se exige conformidad con el esquema antes de desplegar.
- Despliegue local en Ollama: la cuantizacion Q4_K_M (15,64 GB) permite ejecutar el modelo con `ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismPydantic-GGUF:Q4_K_M` en estaciones de trabajo con GPU de 24 GB o superiores.
- Evaluacion de conformidad de esquemas en CI: el modelo puede integrarse en pipelines de validacion que comprueban que el codigo generado cumple los esquemas Pydantic antes de aceptar un cambio.

## Benchmarks y rendimiento

| Metrica | Resultado | Referencia |
|---|---|---|
| All-12 Pydantic v2 Exec Pass@1 | 91,20 % | +4,20 pts frente al modelo base |
| Pydantic v2 Clean | 99,80 % | Reportado en la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB con la cuantizacion Q4_K_M (tamano del archivo 15,64 GB); se recomienda margen adicional para el contexto y overhead de `llama.cpp`.
- GPU recomendadas: RTX 4090 (24 GB), RTX A6000 (48 GB), A100 (40/80 GB), H100 (80 GB).
- Cabe en GPU consumer: si, en GPUs con 24 GB o mas (RTX 3090, RTX 4090) usando Q4_K_M.
- Opciones de despliegue: `llama.cpp`, Ollama (comando documentado en la model card), servidores compatibles con endpoints de inferencia.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Pydantic v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-26B-A4B-PrismPydantic-GGUF (Q4_K_M) | ~25,2 B totales / ~4 B activos | no disponible | 91,20 % All-12 Exec Pass@1 | Apache-2.0 | GGUF en Hugging Face |
| flintglass/Gemma-4-26B-A4B-PrismPydantic (base) | ~25,2 B totales / ~4 B activos | no disponible | 87,00 % (4,20 pts menos) | Apache-2.0 | Pesos completos en Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El unico idioma declarado es ingles; el rendimiento en castellano no esta evaluado.
- La especializacion en Pydantic v2 puede implicar un rendimiento inferior en tareas generales de texto o codigo fuera de ese dominio.
- Riesgo de alucinacion de campos o tipos en esquemas Pydantic complejos; la metrica Clean del 99,80 % no garantiza correccion semantica de los valores generados.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos originales; no se reportan metricas de degradacion tras cuantizar.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Gemma-4 puede tener condiciones adicionales que no se detallan en la model card.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de casos de uso con entradas largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPydantic-GGUF
- Modelo base: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismPydantic
- Dataset de evaluacion: https://huggingface.co/datasets/flintglass/PrismPydantic-Hard-Corpus
