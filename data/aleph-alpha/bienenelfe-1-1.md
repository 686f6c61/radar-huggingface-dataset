# Aleph-Alpha/Bienenelfe-1.1

## Resumen

Kolibri 1.1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph Alpha Research GmbH, centrado en razonamiento y con foco explícito en alemán e inglés. Es el sucesor de Kolibri 1 y mantiene la misma filosofia de diseno: alta capacidad con un coste de servicio bajo, gracias a que solo activa 3,44B de parametros por token sobre un total de 75B. Incorpora atencion dispersa (sparse attention) para abaratar el procesamiento de contextos largos y mejora varias capacidades respecto a su predecesor.

El modelo soporta un modo de razonamiento explicito y tool calling, lo que lo situa en la categoria de modelos orientados a agentes y razonamiento multi-paso. Su ventana de contexto nativa es de 262.144 tokens, ampliable hasta 1.048.576 tokens, aunque el propio autor recomienda no superar los 262.144 en tareas complejas. Se distribuye bajo licencia Apache 2.0, lo que facilita su adopcion comercial.

Su relevancia actual radica en la combinacion de tres factores: una arquitectura MoE eficiente en coste, un rendimiento competitivo en la frontera de Pareto coste-rendimiento (segun el autor, 73,2% de puntuacion global a 0,21 GPU-horas por tarea) y un enfasis poco habitual en el idioma aleman dentro del ecosistema de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (Transformer con 2 capas densas + 48 capas MoE) |
| Parametros totales | 75B (75.128.393.984) |
| Parametros activos | 3,44B (3.439.874.304) por token |
| Longitud de contexto | 262.144 tokens nativo; hasta 1.048.576 tokens (recomendado ≤262.144) |
| Tipos de cuantizacion | Pesos FP8; cuantizaciones GGUF disponibles en repo aparte |
| Idiomas soportados | Aleman, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en repo separado |
| Expertos enrutados | 384 (6 seleccionados por token) + 1 experto compartido |
| Libreria recomendada | vLLM |
| Huella de memoria | ~77,6 GB |
| Fecha de publicacion | 23 de noviembre de 2026 |
| Corte de conocimiento | 18 de junio de 2026 (EN y DE) |

## Arquitectura y entrenamiento

Kolibri 1.1 es un transformer MoE con 2 capas densas iniciales seguidas de 48 capas MoE. Cada capa MoE contiene 384 expertos enrutados (se seleccionan 6 por token) mas un experto compartido. La atencion combina ventanas deslizantes con atencion dispersa en una proporcion 4:1, lo que reduce el coste de los contextos largos al hacer que la mayoria de capas atiendan solo al texto cercano mientras unas pocas seleccionan fragmentos relevantes del contexto global. El entrenamiento emplea Muon como optimizador y Exact Quantile Balancing para el enrutamiento de expertos.

El modelo se construye por entrenamiento continuado a partir de un checkpoint de mid-training de Kolibri 1. El preentrenamiento base acumula 20T tokens de preentrenamiento y 3,42T de mid-training; sobre esa base, Kolibri 1.1 anade 805B tokens de mid-training disperso y 201B tokens de contexto largo, ambos con atencion dispersa. El post-entrenamiento combina una mezcla de SFT con datos bilingues filtrados (open source y sinteticos) y una fase de RL sobre un conjunto amplio de entornos que cubren razonamiento, uso agentico y seguimiento de instrucciones. El computo total de las fases propias de Kolibri 1.1 asciende a 5,52×10²² FLOPs, excluyendo el entrenamiento heredado de Kolibri 1.

## Capacidades

- Generacion de texto y conversacion multi-turno en aleman e ingles.
- Modo de razonamiento explicito (reasoning mode) activable.
- Razonamiento multi-paso para tareas complejas.
- Tool calling / function calling para integracion con herramientas externas.
- Comportamiento agentico en entornos con multiples pasos.
- Generacion y asistencia de codigo.
- Extraccion estructurada de informacion.
- Procesamiento de documentos largos y generacion aumentada por recuperacion (RAG).
- Capacidad de contexto largo: hasta 1.048.576 tokens (calidad optima ≤262.144).
- Capacidad de usar informacion posterior al corte de conocimiento mediante tool use.

## Casos de uso

- Atencion al cliente automatizada en aleman e ingles: el modelo gestiona conversaciones multi-turno con contexto largo gracias a su ventana de 262.144 tokens, lo que permite mantener el historial completo de la sesion y documentacion de referencia sin truncar.
- Generacion de codigo en produccion: con soporte de tool calling, puede integrarse en pipelines de CI/CD para sugerir parches, ejecutar comprobaciones mediante herramientas y razonar sobre errores de compilacion en varios pasos.
- RAG sobre documentacion corporativa extensa: su contexto nativo de 262.144 tokens permite inyectar grandes lotes de fragmentos recuperados, y la atencion dispersa reduce el coste de prefill en contextos largos.
- Procesamiento de documentos legales o tecnicos largos: analisis, resumen y extraccion estructurada de contratos o informes que superan la ventana tipica de otros modelos, con la opcion de extenderse hasta 1M de tokens si la tarea lo tolera.
- Agentes autonomos con herramientas: el modo de razonamiento y el soporte agentico permiten construir flujos donde el modelo planifica, invoca APIs y verifica resultados en varios pasos.
- Asistente interno bilingue para empresas alemanas: cubre de forma nativa aleman e ingles, lo que evita depender de traduccion intermedia en flujos de trabajo mixtos.
- Extraccion de datos estructurados de informes: conversion de texto no estructurado a JSON u otros formatos mediante instrucciones y tool calling, adecuado para pipelines de ingestion de datos.

## Benchmarks y rendimiento

El autor publica una comparativa de puntuacion global frente a coste de servicio (GPU-horas por 1.000 tareas de evaluacion), medida con vLLM 0.33 sobre un nodo de 8×B200 con pesos de 8 bits. Los datos disponibles en la informacion proporcionada son:

| Modelo | Puntuacion global | GPU-horas / 1.000 tareas |
|---|---|---|
| Kolibri 1.1 | 73,2% | 0,21 |
| Kolibri 1.0 | 66,6% | 0,72 |
| Qwen3.8 Flash Next | en la frontera de Pareto con Kolibri 1.1 | no disponible |
| GLM-5.3 Flash | no disponible | 2,49 |
| Qwen3.8 27B | no disponible | 1,97 |

No se han publicado en la informacion disponible resultados desglosados por benchmark (MMLU, HumanEval, GSM8K, etc.). La puntuacion global se pondera con ingles y aleman al 50% cada uno.

## Requisitos de hardware

- Huella de memoria del modelo: aproximadamente 77,6 GB.
- Minimo recomendado por el autor: 2× H100 SXM5, 2× H200, 1× B200 o 1× B300.
- Configuracion recomendada: 4× H100 SXM5, 2× H200, 2× B200 o 1× B300.
- No cabe en GPU de consumo (RTX 4090, etc.) con los pesos completos; las cuantizaciones GGUF del repo separado pueden reducir requisitos, aunque no se detallan tamanos en la informacion disponible.
- Despliegue recomendado con vLLM; el autor midio throughput con vLLM 0.33 y distintas topologias (TP1, TP2, TP4, TP8, DP4+EP4, DP8+EP8, DP4×TP2+EP8, DP2×TP4+EP8, TP8+EP8), conservando la mas rapida por modelo.
- Throughput medido a ocho longitudes de contexto (1k, 2k, 4k, 16k, 32k, 64k, 128k y 256k tokens), sin cifras absolutas publicadas en la informacion disponible.
- Coste de referencia del autor: 0,21 GPU-horas por 1.000 tareas de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Puntuacion global | Coste (GPU-h/1k tareas) |
|---|---|---|---|---|---|
| Kolibri 1.1 | 75B totales / 3,44B activos | 262.144 (hasta 1M) | Apache 2.0 | 73,2% | 0,21 |
| Kolibri 1.0 | no disponible | no disponible | Apache 2.0 | 66,6% | 0,72 |
| Qwen3.8 Flash Next | no disponible | no disponible | no disponible | en frontera de Pareto con Kolibri 1.1 | no disponible |
| GLM-5.3 Flash | no disponible | no disponible | no disponible | no disponible | 2,49 |
| Qwen3.8 27B | 27B | no disponible | no disponible | no disponible | 1,97 |

Los datos de los modelos comparables son los que aparecen en la grafica de coste-rendimiento del autor; no se dispone de especificaciones completas de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a aleman e ingles de forma nativa; el rendimiento en otros idiomas no esta garantizado.
- La calidad en tareas complejas puede degradarse por encima de los 262.144 tokens, aunque el modelo acepte hasta 1.048.576; el autor recomienda ceñirse a la ventana nativa.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el corte de conocimiento (18 de junio de 2026) limita la informacion implicita y obliga a usar herramientas para datos posteriores.
- La arquitectura MoE exige mantener todos los pesos en memoria aunque solo se active una fraccion por token, lo que encarece el despliegue en comparacion con modelos densos del mismo tamano activo.
- Aunque la licencia es Apache 2.0, el autor publica una guia de uso responsable (RESPONSIBLE_USE.md) que conviene revisar antes de integrar el modelo en sistemas de produccion.
- Aleph Alpha es firmante del codigo de practicas GPAI de la UE, lo que puede implicar obligaciones adicionales de documentacion para despliegues en la Union Europea.
- No se dispone de resultados desglosados por benchmark en la informacion proporcionada, lo que dificulta evaluar capacidades especificas (codigo, matematicas) de forma aislada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Cuantizaciones GGUF: https://huggingface.co/Aleph-Alpha/Kolibri-1.1-GGUF
- Blog post de Kolibri 1.1: https://aleph-alpha.com/en/blog/kolibri-1-1/
- Tech report de Kolibri 1: https://aleph-alpha.com/downloads/tech-report.pdf
- Guia de uso responsable: https://huggingface.co/Aleph-Alpha/Kolibri-1.1/blob/main/RESPONSIBLE_USE.md
- Codigo de practicas GPAI de la UE: https://digital-strategy.ec.europa.eu/en/policies/contents-code-gpai
- Paper (arXiv 2512.11614): https://arxiv.org/abs/2512.11614
- Paper (arXiv 2601.17858): https://arxiv.org/abs/2601.17858
