# mradermacher/PrismAgent-9B-i1-GGUF

## Resumen

PrismAgent-9B-i1-GGUF es la version cuantizada en formato GGUF del modelo PrismAgent-9B, desarrollado originalmente por flintglass y cuantizado por mradermacher. Se trata de un modelo de 9.197.093.888 parametros (aproximadamente 9,2 mil millones) construido sobre la arquitectura Qwen3.5 y especializado en tareas de agente: function calling, tool calling, salidas estructuradas, text-to-SQL y generacion de codigo. Su entrenamiento se ha realizado mediante RLVR (Reinforcement Learning with Verifiable Rewards) y GRPO (Group Relative Policy Optimization) sobre el dataset PrismAgent-RLVR-Dataset, lo que lo orienta especificamente a tareas verificables y ejecutables.

La relevancia de esta publicacion radica en dos factores. Primero, ofrece un modelo orientado a agentes con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Segundo, la cuantizacion mediante imatrix y el formato GGUF facilitan su despliegue en hardware de consumo, algo poco habitual en modelos especializados en tool calling de esta categoria. El repositorio incluye 24 variantes de cuantizacion que van desde IQ1_S hasta Q6_K, cubriendo desde 4,1 GB hasta 7,7 GB.

Este repositorio concreto contiene unicamente los pesos cuantizados en GGUF; los pesos originales en safetensors se encuentran en el modelo base flintglass/PrismAgent-9B. La fecha de creacion del repositorio es el 1 de diciembre de 2026 y la ultima actualizacion el 10 de diciembre de 2026, con 2.754 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (tag qwen3_5) |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (imatrix) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5, un transformer decoder-only. El tag qwen3_5 en la model card confirma la familia arquitectonica, aunque no se detallan en la informacion disponible el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud de contexto nativa. Tampoco se especifica si emplea atencion lineal, decodificacion especulativa u otras innovaciones de eficiencia.

El entrenamiento combina RLVR (Reinforcement Learning with Verifiable Rewards) con GRPO (Group Relative Policy Optimization), tecnicas orientadas a optimizar el modelo en tareas donde la correccion de la respuesta puede verificarse automaticamente, como la ejecucion de codigo, la validez de llamadas a funciones o la correccion de consultas SQL. El dataset empleado es flintglass/PrismAgent-RLVR-Dataset. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni si hubo fases adicionales de RLHF o DPO. La cuantizacion del repositorio actual se ha realizado con imatrix (importance matrix), lo que mejora la calidad de las cuantizaciones de baja precision respecto a las estaticas.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Function calling y tool calling: el modelo esta disenado para emitir llamadas a herramientas en formato estructurado.
- Salidas estructuradas (structured outputs): generacion de JSON y otros formatos validables.
- Text-to-SQL: traduccion de lenguaje natural a consultas SQL.
- Generacion de codigo.
- Razonamiento orientado a agentes y ejecucion multi-paso (multi-step reasoning).
- Capacidades multilingues (etiqueta multilingual, aunque el idioma principal declarado es en).
- Entrenamiento con RLVR/GRPO orientado a tareas con recompensa verificable.

## Casos de uso

- Agentes de automatizacion de flujos de trabajo: el modelo puede emitir llamadas a funciones estructuradas para orquestar APIs y servicios, gracias a su entrenamiento especifico en tool calling con RLVR.
- Asistentes de bases de datos: conversion de preguntas en lenguaje natural a consultas SQL validadas, adecuado para herramientas de business intelligence y paneles internos.
- Generacion de codigo en pipelines de CI/CD: su capacidad de codigo y salidas estructuradas permite integrarlo en tareas de generacion y validacion de parches o scripts.
- Atencion al cliente automatizada: conversaciones multi-turno con soporte de llamadas a herramientas para consultar estado de pedidos, cuentas o tickets.
- Extraccion de datos estructurados: conversion de texto libre en JSON validable para ingestas ETL y procesos de enriquecimiento de datos.
- Despliegue en local o en el borde: las cuantizaciones de 4-6 GB permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo para prototipado de agentes sin depender de la nube.
- Evaluacion de agentes en investigacion: al estar entrenado con RLVR y GRPO sobre un dataset publico de tareas verificables, sirve como referencia para experimentos de agentes y function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con cuantizaciones Q4 (Q4_K_M: 5,9 GB; Q4_K_S: 5,6 GB), alrededor de 7-8 GB con Q5_K_M (6,8 GB) y Q6_K (7,7 GB), y en torno a 4,5-5 GB con cuantizaciones IQ3.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8 GB o mas de VRAM usando cuantizaciones Q4 o IQ4; las cuantizaciones Q6_K requieren 8-10 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| PrismAgent-9B (este) | ~9,2 B | no disponible | Agentes, tool calling, text-to-SQL | Apache 2.0 | GGUF / safetensors |
| Qwen2.5-Coder-7B | 7,6 B | 32 K (nativo ampliable) | Codigo | Apache 2.0 | safetensors / GGUF |
| Llama-3.1-8B-Instruct | 8,0 B | 128 K | Instrucciones generales, tool calling | Llama 3.1 Community | safetensors / GGUF |
| Hermes-3-Llama-3.1-8B | 8,0 B | 128 K | Function calling y agentes | Llama 3.1 Community | safetensors / GGUF |

La comparativa se ofrece a titulo orientativo; no se dispone de resultados de benchmarks de PrismAgent-9B que permitan una comparacion cuantitativa directa con estas alternativas.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos del modelo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de text-to-SQL y tool calling puede generar llamadas o consultas sintacticamente validas pero semanticamente incorrectas.
- La longitud de contexto no esta documentada, lo que dificulta planificar su uso en conversaciones o documentos largos.
- El idioma principal declarado es el ingles; el soporte multilingue no esta cuantificado y puede degradarse fuera del ingles.
- La licencia Apache 2.0 permite uso comercial, pero el autor original del modelo base es flintglass y conviene revisar la model card original por si hubiera condiciones adicionales.
- Este repositorio contiene solo pesos GGUF cuantizados; para fine-tuning o uso con frameworks que requieran safetensors debe acudirse al modelo base.
- Las cuantizaciones de muy baja precision (IQ1, IQ2) pueden degradar notablemente la calidad en tareas de function calling y generacion de codigo; se recomienda Q4_K_M o superior para produccion.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/mradermacher/PrismAgent-9B-i1-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismAgent-9B
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/PrismAgent-9B-GGUF
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#PrismAgent-9B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAgent-RLVR-Dataset
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
