# flintglass/Gemma-4-26B-A4B-PrismRegex-GGUF

## Resumen

Gemma-4-26B-A4B-PrismRegex-GGUF es la distribucion en formato GGUF del modelo Flintglass/Gemma-4-26B-A4B-PrismRegex, un ajuste fino del modelo google/gemma-4-26b-a4b-it orientado especificamente a la sintesis de expresiones regulares seguras frente a ReDoS (Regular Expression Denial of Service). Lo publica Flintglass Labs bajo licencia Apache-2.0 y esta pensado para ejecucion local en llama.cpp, Ollama y agentes integrados en IDE.

El modelo parte de una arquitectura Gemma 4 con 25.233.142.046 parametros totales, presumiblemente en configuracion Mixture-of-Experts con aproximadamente 4.000 millones de parametros activos (la nomenclatura A4B del identificador lo sugiere, aunque la model card no desglosa el dato). El ajuste fino se realizo sobre el corpus flintglass/PrismRegex-Hard-Corpus y se evalua con la suite PrismRegex-Hard de 500 tareas y 6.000 cadenas de prueba.

Su relevancia actual radica en que aborda un problema de seguridad concreto en produccion: la generacion automatica de regexes que no solo sean correctas funcionalmente, sino que no provoquen retroceso catastrofico. El modelo base sin ajustar obtiene un 71,40% en la metrica All-12 Safe Pass@1, mientras que esta version alcanza el 74,20%, con una tasa de regexes validas del 98,60% frente al 93,00% del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 (MoE segun nomenclatura A4B; no detallada en la model card) |
| Parametros totales | 25.233.142.046 |
| Parametros activos | no disponible (la nomenclatura A4B sugiere ~4.000 millones, sin confirmacion oficial) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,64 GB) y Q5_K_M (17,82 GB) publicadas; otras no disponibles |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tambien existen pesos BF16 y LoRA del modelo base en el repositorio original) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint google/gemma-4-26b-a4b-it, presumiblemente mediante LoRA, dado que la model card menciona explicitamente que las metricas se midieron sobre el modelo BF16 fusionado con el adaptador LoRA. La arquitectura subyacente es la de Gemma 4 con 26B de parametros totales y 4B activos segun la nomenclatura, lo que indica un diseno Mixture-of-Experts orientado a eficiencia de inferencia.

El entrenamiento se realizo sobre el dataset flintglass/PrismRegex-Hard-Corpus, un corpus especifico de tareas de sintesis de regex con requisitos de seguridad ReDoS. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron fases de RLHF o DPO. La innovacion principal es el objetivo de optimizacion: no solo generar regexes funcionalmente correctas, sino evitar patrones con retroceso catastrofico, lo que se refleja en la metrica All-12 Safe Pass@1.

## Capacidades

- Generacion de expresiones regulares seguras frente a ReDoS, con validacion implicita contra cadenas de prueba adversariales.
- Generacion de texto general heredada del modelo base Gemma 4.
- Razonamiento y sintesis de codigo orientados a la construccion de patrones regex.
- Capacidad conversacional (tag conversational en el Hub).
- Compatibilidad con tool calling y function calling heredada del modelo base instruct (no confirmado explicitamente en la model card).
- Soporte de agentes multi-paso mediante integracion en llama.cpp, Ollama y agentes de IDE.
- Capacidades multilingues limitadas al ingles segun el campo language.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Validacion de formularios en produccion: el modelo genera patrones regex para validar emails, telefonos, identificadores y otros campos, con garantia de que no provocan retroceso catastrofico ante entradas maliciosas.
- Sanitizacion de entradas en APIs publicas: sintesis de regex de filtrado que resisten ataques ReDoS, adecuado para endpoints expuestos a trafico no confiable.
- Integracion en pipelines de CI/CD: generacion y validacion automatica de regex en tests, con la metrica de regexes validas del 98,60% como garantia de baja tasa de fallos.
- Asistentes de IDE para desarrolladores: el formato GGUF permite ejecucion local en llama.cpp u Ollama, integrable en extensiones de editor para sugerir regex seguras sin enviar codigo a la nube.
- Migracion de reglas de validacion legacy: conversion de patrones antiguos propensos a ReDoS a versiones seguras, usando el corpus de evaluacion como referencia de calidad.
- Analisis de seguridad de codigo: deteccion y reescritura de regex vulnerables en bases de codigo existentes, aprovechando la capacidad de razonamiento sobre patrones.
- Generacion de parsers ligeros: construccion de gramaticas basadas en regex para logs, formatos de texto o protocolos, con enfasis en robustez ante entradas adversarias.

## Benchmarks y rendimiento

Resultados sobre PrismRegex-Hard (n = 500 tareas, 6.000 cadenas de prueba, evaluacion en BF16):

| Modelo | All-12 Safe Pass@1 | Visible-6 Exact | Tasa de regex validas | Tokens medios |
|---|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismRegex (BF16) | 74,20% (+2,80 pts) | 82,00% | 98,60% | 53,1 (-15,2%) |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 71,40% | 76,60% | 93,00% | 62,6 |

Las metricas se midieron sobre el modelo BF16 fusionado con LoRA; las cuantizaciones GGUF solo se probaron con llama-cli (smoke test), sin evaluacion cuantitativa publicada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16 GB para Q4_K_M y 18 GB para Q5_K_M, mas overhead de contexto.
- GPU recomendadas: A100, H100, L40S para despliegue en servidor; RTX 4090 (24 GB) y RTX 3090 (24 GB) para Q5_K_M con contexto moderado.
- Cabe en GPU consumer de gama alta: RTX 4090, RTX 3090, y potencialmente RTX 4080 (16 GB) solo con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; no se mencionan vLLM ni TGI para esta distribucion.
- Latencia y throughput: no disponibles; la reduccion del 15,2% en tokens medios (53,1 frente a 62,6) sugiere menor coste de generacion que el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-12 Safe Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gemma-4-26B-A4B-PrismRegex-GGUF | 25,2B totales | no disponible | 74,20% (BF16) | Apache-2.0 | GGUF en HF |
| google/gemma-4-26b-a4b-it | 25,2B totales | no disponible | 71,40% | Gemma license | HF oficial |
| Alternativas especializadas en regex | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos especializados en sintesis de regex segura para una comparativa mas amplia.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo language; el rendimiento en otros idiomas no esta documentado.
- La evaluacion se realizo en BF16; las cuantizaciones GGUF solo pasaron smoke tests, por lo que el rendimiento real en Q4_K_M y Q5_K_M puede degradarse.
- Riesgo de alucinacion en la generacion de regex: aunque la tasa de validez es del 98,60%, un 1,40% de patrones generados no son validos.
- El modelo hereda sesgos del checkpoint base Gemma 4, no documentados en la model card.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Google.
- Longitud de contexto no documentada, lo que dificulta planificar tareas con entradas largas.
- No hay informacion sobre tool calling, capacidades de agente ni modo thinking en la model card; estas capacidades son inferidas del modelo base y no estan confirmadas.
- El repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismRegex-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismRegex
- Modelo original de Google: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismRegex-Hard-Corpus
