# mradermacher/finerich_8B-GGUF

## Resumen

`finerich_8B-GGUF` es la coleccion de cuantizaciones en formato GGUF del modelo `inclusionAI/finerich_8B`, publicada por el usuario mradermacher. Se trata de una conversion estatica (sin cuantizacion dinamica) pensada para ejecutar el modelo de 8.190.735.360 parametros en entornos con recursos limitados mediante llama.cpp y derivados (Ollama, LM Studio, text-generation-webui, entre otros).

El modelo base pertenece a inclusionAI, aunque la model card de esta publicacion no aporta informacion sobre arquitectura interna, datos de entrenamiento, licencia ni idiomas. La unica documentacion disponible es la referencia al repositorio original y la lista de cuantizaciones generadas, lo que limita la evaluacion tecnica a los metadatos del Hub.

Su relevancia practica radica en que permite desplegar un modelo conversacional de 8B en GPU de consumo, con hasta 12 variantes de cuantizacion que cubren desde Q2_K (para VRAM muy reducida) hasta x-f16 (precision completa en formato GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `inclusionAI/finerich_8B`, probable transformer decoder-only) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion estatica, convert_type: hf) |
| Tamano del repositorio | 49.7 GB |
| Fecha de publicacion | 2026-12-22 |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo en la documentacion proporcionada. Los metadatos del Hub apuntan a un modelo de 8.190.735.360 parametros, cifra compatible con un transformer decoder-only de ~8B, pero no se especifica si emplea atencion estandar, atencion lineal, arquitectura hibrida o mezcla de expertos.

Tampoco se dispone de datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, ni sobre si se aplicaron tecnicas de alineamiento como RLHF, DPO o instruccion supervisada. La model card solo documenta el proceso de cuantizacion: conversion desde pesos Hugging Face (`convert_type: hf`) con `quantize_version: 2` y `output_tensor_quantised: 1`, generando las variantes listadas en la tabla anterior.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del Hub sugiere un modelo ajustado para dialogos multi-turno, aunque no se detalla el formato de prompt.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse mediante la infraestructura de inferencia de Hugging Face.
- Ejecucion local via GGUF: todas las variantes son compatibles con llama.cpp y sus derivados.
- Razonamiento, codigo, matematicas, vision, tool calling, agentes y modo thinking: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portatil o estacion de trabajo con GPU de consumo usando las variantes Q4_K_M o Q5_K_M, ofreciendo un chatbot privado sin dependencia de la nube. La etiqueta `conversational` respalda este uso, aunque el formato exacto de prompt no esta documentado.
- Despliegue en entornos sin GPU: la variante Q2_K o Q3_K_S permite inferencia en CPU con llama.cpp, util para prototipos o entornos de desarrollo sin acelerador.
- Integracion en aplicaciones de escritorio: al ser GGUF, puede embeberse en herramientas como LM Studio, Jan o GPT4All, permitiendo a usuarios finales ejecutar el modelo sin configuracion avanzada.
- Servicio de API autoalojada: usando llama.cpp server o vLLM (con soporte GGUF experimental), se puede exponer el modelo como endpoint compatible con OpenAI para integrarlo en pipelines internos.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes, lo que permite medir el impacto de la cuantizacion en calidad y velocidad sobre un mismo modelo base.
- Filtrado y generacion de texto en lotes: para tareas de generacion masiva sin requisitos estrictos de licencia comercial (pendiente de confirmar), la variante Q8_0 ofrece un equilibrio razonable entre fidelidad y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun cuantizacion y sin overhead de contexto):
  - x-f16: ~16,4 GB
  - Q8_0: ~8,7 GB
  - Q6_K: ~6,7 GB
  - Q5_K_M: ~5,7 GB
  - Q4_K_M: ~4,9 GB
  - Q3_K_M: ~4,0 GB
  - Q2_K: ~3,0 GB
- GPU recomendadas: RTX 4090 (24 GB) para x-f16 y Q8_0 con contexto amplio; RTX 4080/4070 Ti (12-16 GB) para Q6_K y Q5_K_M; RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M; GPUs de 8 GB para Q3_K_M o Q2_K.
- Cabe en GPU de consumo: si, en todas las cuantizaciones desde Q4_K_M hacia abajo; x-f16 requiere GPU de 24 GB o superior.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, Jan, GPT4All; vLLM con soporte GGUF experimental.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| finerich_8B-GGUF | 8,19B | no disponible | no disponible | GGUF | Hugging Face |
| Llama 3.1 8B Instruct (GGUF) | 8,03B | 128K | Llama 3.1 Community | GGUF | Hugging Face |
| Qwen2.5 7B Instruct (GGUF) | 7,62B | 128K | Apache 2.0 | GGUF | Hugging Face |
| Mistral 7B Instruct v0.3 (GGUF) | 7,24B | 32K | Apache 2.0 | GGUF | Hugging Face |

La comparativa se ofrece como referencia de categoria (modelos ~7-8B en GGUF), ya que no hay datos de rendimiento del modelo evaluado. La ausencia de licencia e idiomas documentados impide confirmar si `finerich_8B` es apto para uso comercial o multilingue en comparacion con alternativas de licencia permisiva como Qwen2.5 o Mistral.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el modelo permite uso comercial, modificacion o redistribucion. Es imprescindible consultar el repositorio base `inclusionAI/finerich_8B` antes de desplegarlo en produccion.
- Idiomas no documentados: se desconoce si el modelo esta entrenado en castellano o solo en ingles/chino, lo que afecta a su idoneidad para aplicaciones en espanol.
- Contexto desconocido: no se especifica la longitud de ventana, por lo que no se puede garantizar el rendimiento en conversaciones largas o tareas de retrieval.
- Riesgo de alucinacion: inherente a modelos de 8B sin datos de alineamiento publicados; no hay informacion sobre RLHF o DPO.
- Sesgos: no disponible.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en comunidad ni validacion externa de la calidad de las cuantizaciones.
- Cuantizaciones agresivas (Q2_K, Q3_K_S): degradan notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- Sin benchmarks publicados: no es posible comparar objetivamente su rendimiento frente a alternativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/finerich_8B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/finerich_8B
