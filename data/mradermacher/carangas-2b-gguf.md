# mradermacher/Carangas-2B-GGUF

## Resumen

Carangas-2B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Carangas-2B, publicado por el usuario mradermacher a partir de los pesos originales de Carangueijo-Labs. El repositorio no contiene un modelo entrenado desde cero, sino conversiones estaticas del modelo base a distintos niveles de cuantizacion para su uso con motores de inferencia compatibles con GGUF, como llama.cpp u Ollama.

El modelo base tiene 2.000 millones de parametros, lo que lo situa en la categoria de modelos pequenos aptos para ejecucion en hardware de consumo. La relevancia de esta publicacion radica en que facilita el despliegue local del modelo original en equipos con recursos limitados, ofreciendo desde versiones de alta precision (x-f16) hasta cuantizaciones agresivas de 2 bits (Q2_K).

La informacion disponible es muy escasa: no se proporcionan datos sobre arquitectura, entrenamiento, licencia, idiomas ni benchmarks. Esta ficha se limita a documentar lo que consta en el repositorio y marca explicitamente como "no disponible" todo aquello que no ha sido publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 2B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | x-f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas generadas con quantize_version 2, convert_type hf) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base Carangas-2B en la documentacion disponible. El nombre sugiere un transformer de 2.000 millones de parametros, pero no se confirma ni el tipo de arquitectura, ni el numero de capas, ni la dimension de las cabezas de atencion.

Tampoco hay datos sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de alineacion (RLHF, DPO) o innovaciones tecnicas. El repositorio unicamente documenta el proceso de cuantizacion: conversion desde pesos en formato Hugging Face (convert_type: hf) con quantize_version 2, generando cuantizaciones estaticas en GGUF.

## Capacidades

- Generacion de texto: capacidad esperable en un modelo de lenguaje de 2B, aunque no se documenta explicitamente.
- Razonamiento y codigo: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Despliegue local en equipos de consumo: las cuantizaciones Q4_K_M y Q3_K_M permiten ejecutar el modelo en GPUs consumer o incluso en CPU con llama.cpp, facilitando pruebas de prototipos sin infraestructura cloud.
- Integracion en Ollama: el formato GGUF es el estandar de Ollama, por lo que estas cuantizaciones pueden importarse directamente para asistentes locales de escritorio.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 12 variantes de cuantizacion, lo que permite medir el impacto de la precision en la calidad de salida y en el consumo de memoria para un modelo de 2B.
- Aplicaciones embebidas y edge computing: las versiones Q2_K e IQ4_XS reducen el peso a un rango manejable para dispositivos con poca memoria, aunque con perdida de calidad esperable.
- Filtrado y clasificacion de texto en pipelines locales: un modelo de 2B cuantizado a 4 bits puede ejecutarse en una RTX 3060 o similar para tareas de clasificacion y extraccion sin depender de APIs externas.
- Base para fine-tuning o experimentacion: la version x-f16 conserva la precision original y sirve como punto de partida para investigacion o ajuste fino antes de cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (2B parametros):
  - x-f16: aproximadamente 4-5 GB.
  - Q8_0: aproximadamente 2,5-3 GB.
  - Q4_K_M: aproximadamente 1,5-2 GB.
  - Q2_K: aproximadamente 1-1,5 GB.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para cuantizaciones de 4 bits o superiores; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para versiones de mayor precision.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas para cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF (LM Studio, text-generation-webui, KoboldCpp). vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Carangas-2B-GGUF | 2B | no disponible | no disponible | GGUF | Hugging Face |
| Gemma 2 2B | 2B | 8K | Gemma Terms | safetensors, GGUF | Hugging Face |
| Qwen2.5 1.5B | 1.5B | 32K | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama 3.2 1B | 1B | 128K | Llama 3.2 Community | safetensors, GGUF | Hugging Face |

La comparativa se ofrece a titulo orientativo por categoria de tamano; no se dispone de datos de rendimiento de Carangas-2B para una comparacion cuantitativa.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay model card del modelo base, ni datos de arquitectura, entrenamiento, licencia o idiomas.
- Licencia desconocida: la licencia del modelo base no aparece en el repositorio, lo que impide determinar si se permite uso comercial. Es imprescindible consultar el repositorio original de Carangueijo-Labs antes de cualquier uso en produccion.
- Riesgo de alucinacion: no evaluado; en modelos de 2B es habitual un mayor riesgo de alucinacion que en modelos de mayor tamano.
- Cuantizaciones agresivas: Q2_K e IQ4_XS pueden degradar notablemente la calidad de salida respecto a x-f16.
- Sin benchmarks: no hay evidencia publicada de rendimiento en tareas estandar (MMLU, HumanEval, GSM8K).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria del modelo.
- Fecha de creacion del repositorio: 2026-12-23, segun los metadatos de Hugging Face.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Carangas-2B-GGUF
- Modelo base: https://huggingface.co/Carangueijo-Labs/Carangas-2B
