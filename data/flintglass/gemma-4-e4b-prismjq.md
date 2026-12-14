# flintglass/Gemma-4-E4B-PrismJQ

## Resumen

Gemma-4-E4B-PrismJQ es un ajuste fino por LoRA SFT (r=64) del modelo google/gemma-4-e4b-it, desarrollado por Flintglass Labs. El modelo esta especializado en la generacion de filtros jq correctos para transformaciones de JSON en contextos de DevOps y APIs. Se entrena exclusivamente sobre el corpus sintetico flintglass/PrismJQ-Hard-Corpus, compuesto por tareas verificadas por ejecucion con jq-1.6 en 14 dominios de DevOps y APIs.

El problema que aborda es concreto: los modelos generalistas producen filtros jq sintacticamente invalidos o semanticamente incorrectos con alta frecuencia, lo que rompe pipelines de automatizacion. PrismJQ ataca esta carencia mediante datos sinteticos generados por un oraculo de ejecucion dual y evaluacion contra payloads JSON ocultos, lo que fuerza al modelo a generalizar la logica de transformacion en lugar de memorizar la muestra visible.

El modelo se distribuye en BF16 bajo licencia Apache-2.0, con cuantizaciones GGUF publicadas en un repositorio separado. Su relevancia radica en que supera en la tarea especifica a modelos de mayor tamano como Gemma-4-31B-IT, DeepSeek-V3.2 o GPT-OSS-120B, con un coste de inferencia mucho menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-e4b-it) |
| Parametros totales | no disponible (el autor no publica el recuento; el alcance del conteo de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF en repositorio separado (variantes no detalladas) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de google/gemma-4-e4b-it y se ajusta mediante LoRA SFT con rango r=64 sobre el corpus PrismJQ-Hard-Corpus. El entrenamiento es exclusivamente supervisado (SFT); la model card no menciona RLHF ni DPO. El checkpoint publicado corresponde a la epoca 3, seleccionada estrictamente sobre validation.jsonl (300 tareas) por el mejor All-3 Pass@1 de validacion (57,00%).

El corpus de entrenamiento es 100% sintetico y fue generado por un pipeline oraculo dual bajo licencia Apache-2.0 que combina google/gemma-4-26b-a4b-it y openai/gpt-oss-120b para verificar la ejecucion de jq-1.6. Cubre 14 dominios de DevOps y APIs, con splits estrictamente disjuntos entre entrenamiento, validacion y test. La innovacion metodologica clave es la evaluacion contra dos payloads JSON de casos limite ocultos que nunca aparecen en el prompt, lo que mide la capacidad de generalizacion del filtro jq generado y no solo la coincidencia con la muestra visible.

## Capacidades

- Generacion de filtros jq para transformaciones de JSON en dominios DevOps y APIs.
- Razonamiento sobre estructuras JSON anidadas y casos limite no vistos en el prompt.
- Generacion de texto conversacional heredada del modelo base (pipeline text-generation).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles (unico idioma declarado).
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pipelines CI/CD: el modelo genera filtros jq para extraer y transformar campos de manifiestos JSON, respuestas de API o artefactos de build, reduciendo la tasa de filtros invalidos que rompen los jobs.
- Procesamiento de respuestas de APIs REST: conversion de payloads JSON de servicios externos a esquemas internos normalizados mediante filtros jq ejecutables directamente, con una tasa de validez sintactica del 89,40% en la evaluacion.
- Enriquecimiento de logs estructurados: generacion de expresiones jq para seleccionar, aplanar y agregar campos de logs JSON en herramientas de observabilidad, aprovechando el bajo consumo de tokens de salida (85,6 de media).
- Gestion de configuracion como codigo: transformacion de ficheros JSON de configuracion (Kubernetes, Terraform state, inventarios de Ansible) con filtros verificados por ejecucion durante el entrenamiento.
- Asistentes CLI para operaciones: integracion en herramientas de terminal que traducen una peticion en lenguaje natural a un filtro jq, con la ventaja de que el modelo fue entrenado contra casos limite ocultos y tiende a generalizar mejor que el base.
- Extraccion de datos en ETL ligero: filtros jq para aplanar y reestructurar documentos JSON antes de cargarlos en almacenes analiticos, con un coste de inferencia inferior al de modelos de 27B a 120B parametros.
- Generacion de tests de transformacion: produccion de pares filtro/resultado esperado para validar pipelines de datos en entornos de integracion.

## Benchmarks y rendimiento

Evaluacion sobre PrismJQ-Hard (hard_test, n=500 tareas, 1.500 ejecuciones JSON, 4 dominios no vistos), con temperatura 0,0, max_tokens 384 y ejecucion real de jq -c contra la muestra visible y 2 payloads ocultos:

| Modelo | All-3 Exec Pass@1 | Sample Exact | Tasa jq valido | Tokens medios |
|---|---:|---:|---:|---:|
| Gemma-4-E4B-PrismJQ (Ep 3) | 59,20% | 65,80% | 89,40% | 85,6 |
| google/gemma-4-e4b-it (base sin ajustar) | 9,40% | 11,00% | 23,00% | 114,4 |
| Qwen3.8-27B | 54,20% | 60,80% | 82,60% | 82,9 |
| Gemma-4-31B-IT | 48,40% | 54,80% | 72,00% | 120,9 |
| DeepSeek-V3.2 | 42,80% | 50,60% | 68,80% | 80,1 |
| GPT-OSS-120B | 39,60% | 45,20% | 56,20% | 298,9 |
| Qwen3.6-35B-A3B | 34,60% | 42,40% | 66,40% | 108,8 |

El ajuste aporta +49,80 puntos porcentuales sobre el modelo base en All-3 Exec Pass@1 y reduce el consumo de tokens de salida un 25,2%. Los baselines de modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el recuento de parametros no esta verificado y el autor advierte de que no se infiera el tamano a partir del mismo. El repositorio ocupa 15,9 GB en BF16.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Viabilidad en GPU de consumo: no confirmada; depende del tamano real del modelo base, no declarado.
- Opciones de despliegue: llama.cpp u Ollama mediante las cuantizaciones GGUF del repositorio flintglass/Gemma-4-E4B-PrismJQ-GGUF; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; los benchmarks solo reportan tokens de salida medios (85,6), no tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-3 Pass@1 (PrismJQ-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismJQ | no disponible | no disponible | 59,20% | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| google/gemma-4-e4b-it | no disponible | no disponible | 9,40% | segun modelo base | Hugging Face |
| Qwen3.8-27B | 27B (nominal) | no disponible | 54,20% | no disponible | Hugging Face / OpenRouter |
| Gemma-4-31B-IT | 31B (nominal) | no disponible | 48,40% | segun modelo base | Hugging Face |
| GPT-OSS-120B | 120B (nominal) | no disponible | 39,60% | no disponible | Hugging Face / OpenRouter |

La comparacion es especifica de la tarea jq; en capacidades generales los modelos de mayor tamano probablemente superan a PrismJQ, pero no hay datos publicados al respecto en la informacion disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste se centra en jq y JSON; el rendimiento en tareas generales de texto puede haberse degradado respecto al modelo base y no se ha medido.
- Idioma: solo se declara ingles, lo que limita su uso en prompts en castellano u otras lenguas.
- Distribucion sintetica: todos los splits provienen de un unico pipeline oraculo, por lo que la diversidad de dominios esta acotada a los 14 dominios de DevOps y APIs cubiertos; dominios fuera de ese conjunto pueden degradar el rendimiento.
- Riesgo de alucinacion: aunque la tasa de jq valido es del 89,40%, un 10,60% de las salidas no son filtros ejecutables; en produccion es imprescindible validar la sintaxis antes de ejecutar.
- Casos limite ocultos: la evaluacion usa solo 2 payloads ocultos; el comportamiento ante estructuras JSON muy distintas a las del corpus no esta caracterizado.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-e4b-it, ya que la model card no las detalla.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Recuento de parametros no verificado: no deben inferirse requisitos de memoria ni latencia a partir del tamano del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJQ
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJQ-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
