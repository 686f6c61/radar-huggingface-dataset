# flintglass/Gemma-4-26B-A4B-PrismTool-Clean-GGUF

## Resumen

Flintglass Gemma-4-26B-A4B-PrismTool-Clean-GGUF es una cuantizacion en formato GGUF del modelo afinado flintglass/Gemma-4-26B-A4B-PrismTool-Clean, desarrollado por Flintglass Labs sobre la base google/gemma-4-26b-a4b-it. El modelo esta especializado en function calling, uso de herramientas y abstención (abstention): es decir, no solo genera llamadas a herramientas en JSON valido, sino que aprende a no emitir una llamada cuando la peticion no requiere ninguna. Esta cuantizacion concreta se distribuye en dos variantes, Q4_K_M y Q5_K_M, verificadas para llama.cpp.

El modelo parte de una arquitectura Mixture of Experts (MoE) con 25.233.142.046 parametros totales y aproximadamente 4B parametros activos por token (de ahi el sufijo A4B). Se ha afinado exclusivamente sobre el corpus flintglass/PrismTool-Clean-Corpus, declarado 100% Apache-2.0, sin datos de Salesforce xLAM. La licencia del modelo es Apache-2.0.

Su relevancia practica radica en el salto medido frente a la base: en una evaluacion greedy identica sobre 500 ejemplos sinteticos de test, el modelo afinado alcanza un 99,40% de exactitud global frente al 29,80% de la base, con un 100% de abstención correcta y un 100% de JSON valido, reduciendo ademas la longitud media de salida un 73,8%. Es, por tanto, un modelo pensado para pipelines de agentes y orquestacion de herramientas donde la fiabilidad del formato y la disciplina de no llamar herramientas innecesariamente son criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), derivada de google/gemma-4-26b-a4b-it |
| Parametros totales | 25.233.142.046 |
| Parametros activos | aproximadamente 4B (sufijo A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M (GGUF); pesos completos en BF16 en el repo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura Mixture of Experts heredada de la familia Gemma 4, con 25.233 millones de parametros totales y aproximadamente 4B activos por token. El afinado se realizo sobre el checkpoint epoch 2, seleccionado estrictamente sobre el conjunto de validacion (n = 500, exactitud de validacion del 100,00%). El entrenamiento se hizo sobre el corpus flintglass/PrismTool-Clean-Corpus, que el autor declara integramente Apache-2.0 y sin datos de Salesforce xLAM, un detalle relevante para equipos con requisitos estrictos de procedencia de datos.

La innovacion principal no es arquitectonica sino de especializacion: el modelo esta entrenado para tres comportamientos simultaneos: emitir llamadas a herramientas en JSON valido, seleccionar correctamente la herramienta y los argumentos, y abstenerse de llamar cuando no procede. La evaluacion se realizo con decodificacion greedy identica (temperature=0.0, max_tokens=512, enable_thinking=False) sobre cuatro dominios sinteticos disjuntos de test. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool use: emision de llamadas a herramientas en JSON valido con seleccion de herramienta y argumentos.
- Abstención: capacidad de no emitir llamada a herramienta cuando la peticion no la requiere, con un 100% de exactitud medida en el conjunto de test.
- Salidas JSON estructuradas y validas (100% de JSON valido en la evaluacion).
- Razonamiento multi-paso orientado a agentes y orquestacion de herramientas.
- Modo thinking desactivable (la evaluacion se realizo con enable_thinking=False).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Orquestacion de agentes: el modelo actua como capa de decision que traduce lenguaje natural en llamadas a herramientas JSON validas, lo que permite encadenar pasos en frameworks de agentes con un formato de salida predecible y verificable.
- Backend de function calling en produccion: al garantizar JSON valido y seleccion de herramienta correcta, se puede integrar como router de herramientas detras de una API sin necesidad de parsers tolerantes a errores.
- Asistentes que deben saber cuando no actuar: la abstención del 100% lo hace adecuado para sistemas donde una llamada erronea a una herramienta tiene coste (operaciones financieras, envio de correos, modificacion de datos), evitando acciones no solicitadas.
- Automatizacion de soporte tecnico: interpretacion de peticiones de usuario y derivacion a la herramienta o workflow interno adecuado, con respuestas mas cortas (76,4 tokens de media frente a 291,7 de la base) que reducen coste de inferencia.
- Despliegue local y en el borde: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo con llama.cpp en hardware modesto, util para entornos con requisitos de privacidad o sin acceso a APIs externas.
- Pipelines de CI/CD y pruebas de agentes: al ser determinista con decodificacion greedy y tener un formato de salida estricto, sirve como componente estable en tests automatizados de orquestacion de herramientas.
- Extraccion estructurada de intenciones: conversion de texto libre en objetos JSON con campos definidos, aprovechando la tasa de JSON valido del 100%.

## Benchmarks y rendimiento

Evaluacion sobre test (n = 500, cuatro dominios sinteticos disjuntos), decodificacion greedy identica (temperature=0.0, max_tokens=512, enable_thinking=False):

| Modelo | Modo | Exactitud global | Tool call exact | Abstencion exact | JSON valido | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| google/gemma-4-26b-a4b-it (base) | Greedy identico | 29,80% | 35,11% | 20,44% | 30,40% | 291,7 |
| flintglass/Gemma-4-26B-A4B-PrismTool-Clean | Greedy identico | 99,40% | 99,06% | 100,00% | 100,00% | 76,4 |
| Delta vs base | — | +69,60 pts | +63,95 pts | +79,56 pts | +69,60 pts | -215,3 (-73,8%) |

Baselines de referencia sin ajuste (JSON guardados, API de OpenRouter, n = 500):

| Modelo | Exactitud global | Tool call exact | Abstencion exact | JSON valido |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (referencia OpenRouter) | 100,00% | 100,00% | 100,00% | 100,00% |
| GPT-OSS-120B (referencia OpenRouter) | 98,80% | 99,06% | 98,34% | 100,00% |
| Qwen3.8-27B (referencia OpenRouter) | 98,00% | 99,06% | 96,13% | 99,80% |
| DeepSeek-V3.2 (referencia OpenRouter) | 95,80% | 99,37% | 89,50% | 100,00% |
| Qwen3.6-35B-A3B (referencia OpenRouter) | 93,60% | 94,04% | 92,82% | 96,40% |

Nota: los resultados del modelo afinado se midieron sobre el modelo BF16 fusionado sin cuantizar, antes de la cuantizacion GGUF; el Q4_K_M paso una prueba de humo con llama-cli. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo GGUF ocupa 35,9 GB en total; una unica variante Q4_K_M requiere del orden de 15-16 GB y Q5_K_M del orden de 18-20 GB, aunque estas cifras son estimaciones a partir del tamano de los pesos y no estan publicadas en la model card.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para las cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con Q4_K_M, aunque el contexto disponible no esta documentado.
- Opciones de despliegue: llama.cpp (verificado), llama-cli, y por extension servidores compatibles con GGUF como Ollama o llama-cpp-python; no se documenta soporte verificado de vLLM ni TGI para esta cuantizacion.
- Latencia y throughput: no disponibles. La reduccion del 73,8% en tokens de salida frente a la base reduce el coste por peticion de forma significativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud global (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flintglass Gemma-4-26B-A4B-PrismTool-Clean | 25,2B totales / ~4B activos | no disponible | 99,40% | Apache-2.0 | GGUF en HF |
| google/gemma-4-26b-a4b-it (base) | 25,2B totales / ~4B activos | no disponible | 29,80% | no disponible en la informacion | HF |
| Qwen3.6-35B-A3B | ~35B totales / ~3B activos | no disponible | 93,60% | no disponible en la informacion | OpenRouter |
| Qwen3.8-27B | ~27B | no disponible | 98,00% | no disponible en la informacion | OpenRouter |
| DeepSeek-V3.2 | no disponible | no disponible | 95,80% | no disponible en la informacion | OpenRouter |

La comparativa se limita a la tarea de function calling y abstención evaluada por el autor; no hay datos de benchmarks generales que permitan comparar capacidades de razonamiento o codigo.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- La evaluacion se realizo sobre dominios sinteticos disjuntos generados por el propio autor (Gemma-4-31B-IT genero y GPT-OSS-120B verifico el corpus), lo que puede no reflejar la distribucion de peticiones reales.
- Riesgo de alucinacion en argumentos de herramientas no contemplados en el corpus de entrenamiento; la abstención del 100% se midio en test sintetico, no en produccion.
- La exactitud del 99,40% corresponde al modelo BF16 sin cuantizar; el impacto de Q4_K_M y Q5_K_M en la calidad no esta cuantificado mas alla de una prueba de humo.
- El modelo esta especializado en tool use y abstención; su utilidad como modelo generalista de conversacion o codigo no esta documentada y probablemente sea inferior a la de modelos no especializados.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones de la licencia del modelo base google/gemma-4-26b-a4b-it, que no se detalla en la informacion proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTool-Clean-GGUF
- Modelo base afinado (BF16): https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismTool-Clean
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- Modelo original de Google: google/gemma-4-26b-a4b-it (referenciado en la model card, sin URL directa en la informacion disponible)
