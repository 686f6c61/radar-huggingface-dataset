# Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw es una cuantizacion EXL3 de 3,06 bits efectivos por peso (bpw) del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview, un transformer MoE de 422,1B parametros totales y 24,1B activos. La cuantizacion la ha realizado Mia-AiLab y reduce el checkpoint a 161,1 GiB (155 GiB de backbone de texto mas 6,07 GiB de un drafter MTP de tres tokens para decodificacion especulativa), lo que permite ejecutarlo en 2x NVIDIA RTX PRO 6000 Blackwell (192 GiB) o 2x DGX Spark (256 GiB de memoria unificada).

El modelo base fue desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. La relevancia de esta version cuantizada estriba en que hace viable en hardware de estacion de trabajo un MoE de 422B con calidad practicamente identica al original: la evaluacion sobre 204 conversaciones held-out de hasta 8.192 tokens reporta una divergencia KL media de 0,00274, un Top-1 match del 98,57% y una variacion de perplejidad de solo +0,01% respecto a la referencia MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral Large 5), con drafter MTP de 3 tokens para decodificacion especulativa |
| Parametros totales | 422,1B (texto) |
| Parametros activos | 24,1B |
| Longitud de contexto | no disponible (evaluado hasta 8.192 tokens; el vocabulario Tekken v15 tiene 262.144 entradas) |
| Tipos de cuantizacion | EXL3 3,00 bpw nominal (3,06 bpw efectivo, codebook `mul1`); el drafter MTP se mantiene en MXFP4/BF16 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (atribucion: 2026 - Mistral) |
| Formato de pesos | EXL3 en safetensors (37 shards, 161,1 GiB totales) + `model-mtp.safetensors` (2.072 tensores, 6,07 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Mistral Large 5, coentrenado por Mistral AI y NVIDIA dentro de la Nemotron Coalition. Esta version no es un reentrenamiento: es una cuantizacion post-entrenamiento en formato EXL3 (ExLlamaV3 v1.7.1) con 3,06 bpw efectivos sobre el backbone de texto, manteniendo el drafter MTP de tres tokens en su precision original (MXFP4/BF16) para no degradar la decodificacion especulativa.

La evaluacion de calidad se realizo con un protocolo estricto: 204 conversaciones multi-dominio held-out de hasta 8.192 tokens (747.569 tokens totales, 441.573 tokens de asistente, 110.425 posiciones KL exactas sobre el vocabulario de 262.144 entradas, formato Tekken v15), sin solapamiento con los datos de calibracion y sin excluir outliers. El subconjunto de contexto largo con Sparse-DSA (mas de 2.048 tokens, 112 filas, 273.052 tokens de asistente) obtiene KL media de 0,00241, Top-1 del 98,72% y delta de perplejidad de -0,001%. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en contexto largo: el modelo base soporta ventanas largas y la cuantizacion mantiene la calidad en el regimen Sparse-DSA evaluado por encima de 2.048 tokens.
- Razonamiento de codigo y matematicas: los dominios Code Reasoning y Math Reasoning alcanzan Top-1 match del 98,69% y 98,86% respectivamente frente a la referencia MXFP4.
- Edicion de codigo: dominio Code Edit evaluado con Top-1 del 98,64% y delta de perplejidad de +0,23%.
- Tool calling y function calling: dominios Tools (Hermes) y Tools (Multi-Step) evaluados, con Top-1 del 99,19% y 97,76%.
- Razonamiento agente multi-paso: dominio Agentic SWE (8K) con Top-1 del 99,06% y delta de perplejidad de +0,03%.
- Decodificacion especulativa nativa: incluye un drafter MTP de tres tokens en `model-mtp.safetensors` que acelera la generacion sin perdida de calidad.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion agente en local: el modelo puede ejecutar tareas de tipo Agentic SWE con hasta 8K tokens de contexto manteniendo el 99,06% de Top-1 respecto al modelo original, lo que permite desplegarlo en un puesto de trabajo con 2x RTX PRO 6000 sin depender de API externas.
- Edicion de codigo en pipelines de integracion continua: con soporte de tool calling y edicion de codigo verificada (Top-1 98,64%), puede integrarse en flujos de revision y parcheo automatico de repositorios.
- Razonamiento matematico de largo alcance: el dominio Math Reasoning se evaluo con 139.033 tokens de asistente y un delta de perplejidad de +0,02%, adecuado para resolucion de problemas paso a paso con cadenas de razonamiento extensas.
- Orquestacion de herramientas multi-paso: los dominios Tools (Hermes) y Tools (Multi-Step) muestran que el modelo mantiene la fidelidad en llamadas encadenadas, util para agentes que consultan APIs o bases de datos.
- Chat general de alta calidad en servidor propio: el dominio General Chat obtiene Top-1 del 97,51% y delta de perplejidad de +0,45%, suficiente para atencion al cliente o asistentes internos con datos sensibles que no pueden salir a la nube.
- Inferencia acelerada con decodificacion especulativa: el drafter MTP de tres tokens incluido permite reducir la latencia de generacion en despliegues con ExLlamaV3, especialmente en tarjetas Blackwell.
- Evaluacion comparativa de cuantizaciones: el protocolo de evaluacion publicado (KL, Top-1, perplejidad sobre 204 conversaciones) sirve como referencia reproducible para validar otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

Evaluacion de calidad frente a la referencia nativa MXFP4 (204 conversaciones held-out, hasta 8.192 tokens):

| Dominio | Filas | Tokens asst. | KL media | Top-1 match | Ref Top-1 en Top-5 | PPL (MXFP4 → EXL3) | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tools (Hermes) | 28 | 13.993 | 0,00167 | 99,19% | 100,00% | 1,593 → 1,589 | -0,26% |
| Code Reasoning | 28 | 118.196 | 0,00168 | 98,69% | 100,00% | 1,675 → 1,675 | +0,00% |
| Math Reasoning | 28 | 139.033 | 0,00188 | 98,86% | 100,00% | 1,451 → 1,451 | +0,02% |
| Agentic SWE (8K) | 30 | 49.349 | 0,00230 | 99,06% | 100,00% | 1,377 → 1,378 | +0,03% |
| Code Edit | 30 | 18.699 | 0,00317 | 98,64% | 99,99% | 1,678 → 1,682 | +0,23% |
| General Chat | 30 | 26.298 | 0,00534 | 97,51% | 100,00% | 2,621 → 2,632 | +0,45% |
| Tools (Multi-Step) | 30 | 76.005 | 0,00543 | 97,76% | 100,00% | 2,366 → 2,362 | -0,16% |
| **Overall** | **204** | **441.573** | **0,00274** | **98,57%** | **100,00%** | **1,7046 → 1,7048** | **+0,01%** |

Subconjunto de contexto largo Sparse-DSA (mas de 2.048 tokens, 112 filas, 273.052 tokens de asistente): KL media 0,00241 (p50 0,00003, p95 0,01107), Top-1 98,72%, Ref Top-1 en Top-5 100,00%, PPL 1,5936 → 1,5936 (-0,001%).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 161,1 GiB de checkpoint (155 GiB de backbone EXL3 mas 6,07 GiB de drafter MTP); con overhead de contexto KV hay que prever algo mas de 161 GiB.
- Hardware objetivo declarado: 2x NVIDIA RTX PRO 6000 Blackwell (192 GiB de VRAM) o 2x NVIDIA DGX Spark (256 GiB de memoria unificada).
- No cabe en GPUs de consumo (RTX 4090, 5090, etc.) por el tamano del checkpoint.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato, version v1.7.1), con soporte del drafter MTP para decodificacion especulativa. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw | 422,1B totales / 24,1B activos | no disponible | EXL3 3,06 bpw efectivo, 161,1 GiB | mistral-5-ecosystem-open-weight-license | Incluye drafter MTP de 3 tokens |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B totales / 24,1B activos | no disponible | Pesos originales (referencia MXFP4) | mistral-5-ecosystem-open-weight-license | Modelo base sin cuantizar; referencia de calidad |
| Otras cuantizaciones del mismo modelo base | 422,1B totales / 24,1B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | No se dispone de datos de otras cuantizaciones en la informacion proporcionada |

No se dispone de informacion sobre modelos alternativos de otros fabricantes con los que comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- La cuantizacion a 3,06 bpw introduce una degradacion pequena pero medible: la mayor divergencia se observa en General Chat (KL media 0,00534, delta de perplejidad +0,45%) y Tools (Multi-Step) (KL media 0,00543).
- El recuento de parametros no esta verificado por la plataforma; no debe inferirse el tamano de pesos ni la VRAM exclusivamente a partir de las cifras de parametros.
- La evaluacion de calidad se limita a 204 conversaciones de hasta 8.192 tokens; el comportamiento mas alla de esa longitud no esta documentado en la informacion disponible.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y exige atribucion ("2026 - Mistral"); deben revisarse los terminos de `LICENSE.md` antes de un uso comercial.
- El despliegue requiere ExLlamaV3 y hardware de gama profesional o superior (2x RTX PRO 6000 o 2x DGX Spark); no es viable en GPUs de consumo.
- El drafter MTP solo es util si el runtime de inferencia lo soporta; sin el, se pierde la aceleracion por decodificacion especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Mistral AI en Hugging Face: https://huggingface.co/mistralai
- NVIDIA en Hugging Face: https://huggingface.co/nvidia
- Repositorio de Mistral AI: https://github.com/mistral
- Implementacion de referencia Mistral5-NemoChonk-Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- turboderp: https://github.com/turboderp-org
- Mia's AI Lab: https://huggingface.co/Mia-AiLab
