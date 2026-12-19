# Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview en EXL3 3.00 bpw es una cuantizacion de tipo Mixture of Experts (MoE) del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. El modelo original cuenta con 422,1 mil millones de parametros totales y 24,1 mil millones activos en el backbone de texto, lo que permite un coste de inferencia muy inferior al de un modelo denso de tamano equivalente. Esta version cuantizada, publicada por Mia's AI Lab, reduce el checkpoint a 155 GiB en 36 shards safetensors con un formato EXL3 de 3,06 bpw efectivos.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de clase 422B en hardware de estacion de trabajo de gama alta: dos NVIDIA RTX PRO 6000 Blackwell (192 GiB de VRAM) o dos DGX Spark (256 GiB de memoria unificada). La cuantizacion se ha evaluado contra la referencia nativa MXFP4 en 204 conversaciones retenidas de hasta 8.192 tokens, con una perdida de calidad medida en KL media de 0,00274 y un delta de perplejidad de +0,01 %, lo que la hace viable para despliegues en produccion donde el presupuesto de VRAM es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), backbone de texto |
| Parametros totales | 422,1 mil millones (422B) |
| Parametros activos | 24,1 mil millones (24B) |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado hasta 8.192 tokens; se menciona Sparse-DSA en contexto largo) |
| Tipos de cuantizacion | EXL3 (3,06 bpw efectivos, codebook `mul1`); referencia nativa MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (atribucion: 2026 - Mistral) |
| Formato de pesos | Safetensors (EXL3, 36 shards, 155 GiB) |
| Libreria | exllamav3 v1.7.1 |
| Tamano del repo | 165,7 GB |
| Parametros de pesos completos (metadatos Hub) | 82.757.769.259 |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Mistral AI, preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. La arquitectura MoE activa 24,1B de parametros de un total de 422,1B, lo que reduce el coste computacional por token a aproximadamente una decimosesta parte del modelo completo. El backbone es de texto y la model card menciona un mecanismo denominado Sparse-DSA para contexto largo, evaluado por encima de 2.048 tokens en 112 filas con 273.052 tokens de asistente.

La cuantizacion EXL3 ha sido realizada por Mia's AI Lab con ExLlamaV3 v1.7.1 y un codebook `mul1`, alcanzando 3,06 bpw efectivos y un checkpoint de 155 GiB en 36 shards safetensors (154,1 GiB de huella viva multi-GPU). La evaluacion se hizo sobre 204 conversaciones multi-dominio estrictamente retenidas de hasta 8.192 tokens (747.569 tokens totales, 441.573 tokens de asistente, 110.425 posiciones KL exactas sobre un vocabulario de 262.144 tokens, formato Tekken v15), con cero solapamiento de calibracion y sin exclusion de outliers. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en dominios generales, con evaluacion especifica en chat general, razonamiento de codigo, razonamiento matematico, edicion de codigo, agentes de ingenieria de software (SWE) y uso de herramientas.
- Soporte de tool calling y function calling, evaluado en las categorias Tools (Hermes) y Tools (Multi-Step).
- Razonamiento multi-paso y comportamiento agentico, con evaluacion especifica en Agentic SWE (8K) y Tools (Multi-Step).
- Razonamiento de codigo y matematicas, con perplejidad de referencia de 1,675 y 1,451 respectivamente.
- Capacidad de contexto largo mediante Sparse-DSA, evaluada por encima de 2.048 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se mencionan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su mecanismo Sparse-DSA y a un contexto evaluado de hasta 8.192 tokens, con una perdida de calidad minima frente a la referencia MXFP4 (KL media de 0,00534 en chat general).
- Generacion de codigo en produccion: soporta tool calling y razonamiento de codigo, con un Top-1 Match del 98,69 % frente a la referencia y un delta de perplejidad de +0,00 % en la categoria Code Reasoning, lo que permite integrarlo en pipelines de CI/CD sin degradacion medible.
- Agentes de ingenieria de software: la categoria Agentic SWE (8K) muestra un Top-1 Match del 99,06 % y un delta de perplejidad de +0,03 %, adecuado para tareas de edicion y resolucion de issues en repositorios.
- Edicion de codigo asistida: la categoria Code Edit presenta un Top-1 Match del 98,64 % y un delta de perplejidad de +0,23 %, util para refactorizaciones y parcheo automatico.
- Razonamiento matematico asistido: la categoria Math Reasoning mantiene un Top-1 Match del 98,86 % y un delta de perplejidad de +0,02 %, adecuado para tutoria y resolucion de problemas.
- Orquestacion de herramientas multi-paso: la categoria Tools (Multi-Step) con 76.005 tokens de asistente y un delta de perplejidad de -0,16 % permite construir agentes que encadenan llamadas a APIs y funciones.
- Despliegue en estaciones de trabajo de gama alta: al caber en 2x RTX PRO 6000 (192 GiB) o 2x DGX Spark (256 GiB), es viable para prototipado y produccion en entornos con presupuesto de VRAM limitado.

## Benchmarks y rendimiento

Evaluacion de calidad de la cuantizacion EXL3 3.00 bpw frente a la referencia nativa MXFP4, sobre 204 conversaciones retenidas de hasta 8.192 tokens:

| Dominio | Filas | Tokens asistente | KL media | KL mediana por fila | Top-1 Match | Ref Top-1 en Top-5 | PPL (MXFP4 -> EXL3) | Delta PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tools (Hermes) | 28 | 13.993 | 0,00167 | 0,00129 | 99,19 % | 100,00 % | 1,593 -> 1,589 | -0,26 % |
| Code Reasoning | 28 | 118.196 | 0,00168 | 0,00166 | 98,69 % | 100,00 % | 1,675 -> 1,675 | +0,00 % |
| Math Reasoning | 28 | 139.033 | 0,00188 | 0,00189 | 98,86 % | 100,00 % | 1,451 -> 1,451 | +0,02 % |
| Agentic SWE (8K) | 30 | 49.349 | 0,00230 | 0,00207 | 99,06 % | 100,00 % | 1,377 -> 1,378 | +0,03 % |
| Code Edit | 30 | 18.699 | 0,00317 | 0,00236 | 98,64 % | 99,99 % | 1,678 -> 1,682 | +0,23 % |
| General Chat | 30 | 26.298 | 0,00534 | 0,00470 | 97,51 % | 100,00 % | 2,621 -> 2,632 | +0,45 % |
| Tools (Multi-Step) | 30 | 76.005 | 0,00543 | 0,00540 | 97,76 % | 100,00 % | 2,366 -> 2,362 | -0,16 % |
| Overall (204 filas) | 204 | 441.573 | 0,00274 | 0,00216 | 98,57 % | 100,00 % | 1,7046 -> 1,7048 | +0,01 % |

Contexto largo Sparse-DSA (>2.048 tokens, 112 filas, 273.052 tokens de asistente): KL media de 0,00241 (p50 0,00003, p95 0,01107), Top-1 Match del 98,72 %, Ref Top-1 en Top-5 del 100,00 % y PPL de 1,5936 -> 1,5936 (-0,001 % de delta PPL).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 154,1 GiB de huella viva multi-GPU; checkpoint de 155 GiB en 36 shards safetensors.
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell (192 GiB de VRAM) o 2x NVIDIA DGX Spark (256 GiB de memoria unificada).
- Cabe en consumer GPU: no en una unica GPU de consumo; requiere configuracion multi-GPU o memoria unificada de gama alta.
- Opciones de despliegue: ExLlamaV3 (libreria oficial de la cuantizacion, `exllamav3 v1.7.1`); no se mencionan otras opciones de despliegue en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview EXL3 3.00 bpw (este modelo) | 422B / 24B | No disponible (evaluado hasta 8.192 tokens) | EXL3 3,06 bpw | Mistral 5 Ecosystem Open-Weight License | Hugging Face, Mia-AiLab |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (referencia) | 422B / 24B | No disponible | MXFP4 nativo | Mistral 5 Ecosystem Open-Weight License | Hugging Face, Mistral AI |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de calidad medible, aunque pequena: KL media de 0,00274 y delta de perplejidad de +0,01 % en el conjunto global, con el mayor delta en General Chat (+0,45 %).
- El Top-1 Match en General Chat es el mas bajo de la evaluacion (97,51 %), por lo que conviene validar en dominios conversacionales antes de produccion.
- La licencia Mistral 5 Ecosystem Open-Weight License impone una atribucion obligatoria ("2026 - Mistral") y puede tener restricciones adicionales de uso comercial; es necesario revisar `LICENSE.md` antes de desplegar.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico del modelo.
- El modelo requiere al menos 192 GiB de VRAM o memoria unificada en configuracion multi-GPU, lo que excluye su despliegue en GPUs de consumo individuales.
- La evaluacion se limita a 8.192 tokens de contexto; el comportamiento mas alla de esa longitud no esta cuantificado en la informacion disponible.
- Es una version Preview del modelo base, por lo que puede haber cambios en versiones posteriores.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan comparar directamente con otros modelos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-3.0bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Mistral AI en Hugging Face: https://huggingface.co/mistralai
- NVIDIA en Hugging Face: https://huggingface.co/nvidia
- Implementacion de referencia (Mistral5-NemoChonk-Preview): https://github.com/mistral/Mistral5-NemoChonk-Preview
- Repositorio de Mistral AI: https://github.com/mistral
- ExLlamaV3 (formato y cuantizador EXL3): https://github.com/turboderp-org/exllamav3
- Organizacion turboderp: https://github.com/turboderp-org
- Mia's AI Lab: https://huggingface.co/Mia-AiLab
