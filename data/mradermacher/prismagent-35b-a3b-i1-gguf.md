# mradermacher/PrismAgent-35B-A3B-i1-GGUF

## Resumen

PrismAgent-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) de 35.505 millones de parametros totales, desarrollado por flintglass y especializado en tareas de agente: function calling, tool use, generacion de JSON conforme a esquema y text-to-SQL. La ficha que nos ocupa es la cuantizacion GGUF realizada por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y derivados. El modelo base se apoya en la arquitectura Qwen3.5 MoE (etiqueta qwen3_5_moe) y se ha afinado mediante RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO sobre el dataset flintglass/PrismAgent-RLVR-Dataset, lo que lo orienta a tareas donde la correccion es verificable automaticamente.

El interes practico del modelo reside en su enfoque: en lugar de competir en conocimiento general, se optimiza para que el modelo emita llamadas a herramientas y estructuras JSON validas, un cuello de botella habitual en pipelines de agentes. Con licencia Apache 2.0 y soporte declarado para siete idiomas (ingles, chino, coreano, espanol, frances, aleman y japones), es candidato directo a despliegues de automatizacion internos.

Esta ficha documenta la version cuantizada i1-GGUF (imatrix), que incluye 15 variantes de cuantizacion desde Q2_K hasta Q6_K, con tamanos que van de 13,3 GB a 29,3 GB, lo que la hace viable en GPUs de consumo de gama alta y en configuraciones multi-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen3.5 MoE (etiqueta qwen3_5_moe) |
| Parametros totales | 35.505.251.456 (35,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | en, zh, ko, es, fr, de, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors |
| Tamano del repo | 279,4 GB |
| Modelo base | flintglass/PrismAgent-35B-A3B |
| Dataset de entrenamiento | flintglass/PrismAgent-RLVR-Dataset |
| Descargas | 4.269 |
| Fecha de creacion | 2026-12-01 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con capas Mixture of Experts, identificada por el autor con la etiqueta qwen3_5_moe, lo que sugiere que reutiliza el diseno de la familia Qwen3.5 MoE. Al tratarse de un modelo MoE de 35,5 mil millones de parametros totales, solo un subconjunto de expertos se activa por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamano; sin embargo, el numero exacto de parametros activos no se especifica en la informacion disponible.

El entrenamiento se realizo mediante RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO sobre el dataset PrismAgent-RLVR-Dataset, un enfoque que recompensa al modelo cuando la salida es comprobable programaticamente (por ejemplo, una llamada a funcion con argumentos correctos o una consulta SQL que devuelve el resultado esperado). Este esquema es especialmente adecuado para tareas de agente y estructuracion de salida, y menos dependiente de preferencias humanas subjetivas que el RLHF clasico. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Function calling y tool use: emision de llamadas a herramientas con argumentos estructurados.
- Salida estructurada conforme a JSON Schema (structured output).
- Text-to-SQL: traduccion de lenguaje natural a consultas SQL.
- Generacion de codigo en contextos de agente (el tag code aparece en la model card).
- Razonamiento multi-paso orientado a agentes (multi-step reasoning).
- Capacidades multilingues declaradas en siete idiomas: ingles, chino, coreano, espanol, frances, aleman y japones.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en servicios de inferencia.
- No se declara soporte de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion disponible.

## Casos de uso

- Automatizacion de atencion al cliente con agentes: el modelo puede decidir cuando invocar herramientas como consulta de pedidos o gestion de incidencias, gracias a su entrenamiento especifico en function calling y a su capacidad de mantener conversaciones multi-turno.
- Pipelines de text-to-SQL: traduccion de preguntas en lenguaje natural a consultas SQL validadas, util para asistentes de analitica de datos internos donde la correccion de la consulta es verificable contra la base de datos.
- Orquestacion de agentes en produccion: emision de JSON conforme a esquema para encadenar llamadas a APIs, con la ventaja de que el modelo ha sido reforzado con recompensas verificables, lo que reduce la tasa de salidas malformadas.
- Extraccion de datos estructurados: conversion de documentos o correos en objetos JSON con campos definidos, aprovechando la especializacion en structured output.
- Asistentes de desarrollo integrados en CI/CD: generacion de parches o scripts con llamadas a herramientas de build y test, donde el modelo puede invocar comandos y procesar sus resultados.
- Despliegue en entornos con hardware limitado: las cuantizaciones i1-Q4_K_M (21,8 GB) o i1-Q3_M (15,9 GB) permiten ejecutar el modelo en estaciones de trabajo con una sola GPU de 24 GB o en configuraciones con memoria unificada, algo impensable con el modelo en precision completa.
- Prototipado rapido de agentes en local: uso con llama.cpp u Ollama para iterar sobre prompts y esquemas de herramientas sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (tamano de fichero, mas overhead de contexto y KV cache):
  - i1-Q2_K: 13,3 GB.
  - i1-IQ3_S / i1-IQ3_M: 15,7-15,9 GB.
  - i1-Q3_K_M: 17,3 GB.
  - i1-IQ4_XS: 19,3 GB.
  - i1-Q4_K_S: 20,5 GB; i1-Q4_K_M: 21,8 GB (recomendada por el autor como rapida).
  - i1-Q5_K_M: 25,4 GB; i1-Q6_K: 29,3 GB.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente; para Q5/Q6 se recomienda A100 40 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB con cuantizaciones IQ3 (con contexto reducido) y en tarjetas de 24 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser MoE, el throughput dependera del numero de parametros activos, dato no publicado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se apoya en la familia Qwen3.5 MoE, por lo que sus alternativas naturales serian otros modelos MoE de ~30-35B con licencia permisiva y orientacion a agentes; sin embargo, no se han facilitado cifras que permitan una comparacion rigurosa de rendimiento, contexto o parametros activos.

| Modelo | Parametros totales | Contexto | Licencia | Formato |
|---|---|---|---|---|
| PrismAgent-35B-A3B (i1-GGUF) | 35,5B | no disponible | Apache 2.0 | GGUF |
| Alternativas Qwen3.5 MoE de ~30B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se han publicado datos de benchmarks, por lo que el rendimiento real en tareas generales es desconocido y debe validarse antes de produccion.
- El numero de parametros activos y la longitud de contexto no estan documentados, lo que dificulta el dimensionamiento preciso de infraestructura.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la especializacion en recompensas verificables reduce errores en tareas estructuradas, pero no los elimina en texto libre.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) pueden degradar notablemente la fidelidad de las salidas JSON y las llamadas a herramientas; el autor recomienda IQ3 o superior.
- El soporte multilingue esta declarado, pero no hay evaluaciones publicadas por idioma; el rendimiento en espanol puede ser inferior al de ingles.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base y el dataset de entrenamiento deben verificarse por separado para confirmar que no arrastran restricciones adicionales.
- Al ser una cuantizacion de terceros, no hay garantia de equivalencia exacta con el modelo base en safetensors; conviene comparar salidas en tareas criticas.

## Enlaces

- Repositorio Hugging Face (esta cuantizacion): https://huggingface.co/mradermacher/PrismAgent-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAgent-35B-A3B
- Cuantizaciones estaticas del mismo autor: https://huggingface.co/mradermacher/PrismAgent-35B-A3B-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#PrismAgent-35B-A3B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- Guia de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
