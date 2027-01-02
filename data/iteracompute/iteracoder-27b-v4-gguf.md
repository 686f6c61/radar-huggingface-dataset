# IteraCompute/IteraCoder-27B-v4-GGUF

## Resumen

IteraCoder-27B-v4-GGUF es la distribucion cuantizada en formato GGUF de IteraCoder-27B-v4, un modelo de codigo y tool calling de 27.320.697.856 parametros desarrollado por IteraCompute y afinado sobre el modelo base Qwen/Qwen3.8-27B. El modelo esta orientado a agentes de codigo con presupuesto de salida ajustado: su propuesta diferencial es una reduccion del 61,4% en tokens de razonamiento consumidos (etiquetas think) y una velocidad 1,95x mayor que el modelo base, manteniendo precision en tareas de generacion de codigo y funcionamiento con llamadas a herramientas. El objetivo de despliegue declarado es una unica GPU de 24 GB (RTX 4090) o un Mac con 32 GB de memoria unificada.

El repositorio publica tres cuantizaciones (Q4_K_M, Q6_K y Q8_0) compatibles con Ollama, LM Studio y llama.cpp, con un tamano total de repo de 68,5 GB. El modelo declara soporte solo para ingles y chino, licencia Apache-2.0 y pipeline de text-generation con soporte conversacional.

La relevancia actual del release radica en que permite ejecutar un modelo de 27B con capacidad demostrada de tool calling (86,13% en BFCL v3) y de generacion de codigo (90,90% en HumanEval+) en hardware de consumo, algo poco habitual en modelos de esta escala con razonamiento extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.8-27B; formato de pesos GGUF) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (15,84 GiB), Q6_K (20,89 GiB), Q8_0 (27,05 GiB) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada; se sabe que es un afinamiento del modelo Qwen/Qwen3.8-27B, de 27B parametros, y que el resultado se distribuye en formato GGUF para inferencia con llama.cpp, Ollama y LM Studio. No se indica si se trata de un transformer denso o de una arquitectura MoE, ni el numero de parametros activos.

Respecto al entrenamiento, la model card no detalla el numero de tokens empleados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacada es la disciplina de cierre de las etiquetas think: frente al modelo base, que consume 889,0 tokens de media en razonamiento en HumanEval+, esta version consume 364,6 tokens (-59,0%), y en BFCL v3 pasa de 162,8 a 106,2 tokens (-34,8%). Esto reduce el riesgo de truncar la respuesta antes de emitir codigo bajo presupuestos de salida acotados (768 tokens). Las metricas de cierre de etiquetas think pasan de 92,1% a 94,5% en HumanEval+ y se mantienen en 99,5% en BFCL v3.

## Capacidades

- Generacion de codigo en Python y otros lenguajes, con resultados medidos en HumanEval (92,70%) y HumanEval+ (90,90%).
- Tool calling y function calling, con 86,13% en BFCL v3 (AST) y desglose por ejemplo: simple 89,5%, multiple 92,0%, parallel 86,5%, parallel_multiple 79,0%, irrelevance 81,2%.
- Modo de razonamiento con etiquetas think, pero con consumo de tokens acotado (134,5 tokens de media en el diagnostico interno de 36 tareas bajo presupuesto de 768 tokens).
- Capacidad conversacional con plantilla de chat nativa.
- Soporte multilingue limitado a ingles y chino.
- Capacidad de seguir presupuestos de salida estrictos, algo que se evalua explicitamente en el diagnostico interno (91,67% Pass@1 con un maximo de 768 tokens).

## Casos de uso

- Asistente de codigo en IDE con ventana de salida limitada: el modelo cierra las etiquetas think en el 94,4% de los casos del diagnostico interno y consume 134,5 tokens de razonamiento de media, lo que lo hace adecuado para entornos donde la respuesta debe entregarse en menos de 768 tokens sin truncarse.
- Agente de tool calling en produccion: con 86,13% en BFCL v3 y 99,5% de cierre de razonamiento, puede encadenar llamadas a funciones en pipelines automatizados con plantilla de chat nativa.
- Generacion de codigo en CI/CD: integrable como paso de generacion o revision de parches en pipelines, con la ventaja de que los resultados se reproducen en GPU de 24 GB o en un Mac de 32 GB.
- Evaluacion comparativa de modelos de codigo en local: el repositorio publica las trazas y ficheros de comparacion (peer_benchmark_comparison.json, official_benchmark_comparison.json), lo que facilita reproducir los benchmarks en hardware propio.
- Despliegue en entornos sin conexion o con restriccion de salida a internet: las cuantizaciones Q4_K_M (15,84 GiB) y Q6_K (20,89 GiB) caben en una RTX 4090 o en un Mac de 32 GB, permitiendo inferencia local con Ollama o llama.cpp.
- Prototipado de agentes multi-paso en chino e ingles: el modelo declara soporte para ambos idiomas y plantilla conversacional, adecuado para asistentes internos en organizaciones con documentacion bilingue.

## Benchmarks y rendimiento

Diagnostico interno de presupuesto acotado (36 tareas, maximo 768 tokens, decodificacion greedy, NF4 de 4 bits, L4/T4):

| Modelo | Parametros | Licencia | <=768t Pass@1 | Tool-Use (12) | Python SWE (12) | Algo Math (12) | Cierre de etiquetas think | Media de tokens think |
|---|---|---|---|---|---|---|---|---|
| IteraCoder-27B-v4 | 27B | Apache-2.0 | 91,67% | 91,7% | 91,7% | 91,7% | 94,4% | 134,5 |
| Qwen2.5-Coder-32B | 32B | Apache-2.0 | 88,89% | 100,0% | 83,3% | 83,3% | 100,0% | 0,0 |
| Mistral-Small-24B | 24B | Apache-2.0 | 86,11% | 100,0% | 83,3% | 75,0% | 100,0% | 0,0 |
| Mistral-Small-3.1-24B | 24B | Apache-2.0 | 83,33% | 100,0% | 75,0% | 75,0% | 100,0% | 0,0 |
| Qwen3.5-27B | 27B | Apache-2.0 | 66,67% | 100,0% | 50,0% | 50,0% | 77,8% | 392,5 |
| Qwen3.8-27B (Base) | 27B | Apache-2.0 | 63,89% | 91,7% | 16,7% | 83,3% | 77,8% | 348,5 |
| DeepSeek-R1-Distill-32B | 32B | MIT | 47,22% | 100,0% | 0,0% | 41,7% | 55,6% | 566,1 |
| Qwen3-32B | 32B | Apache-2.0 | 44,44% | 100,0% | 8,3% | 25,0% | 44,4% | 547,3 |

Benchmarks oficiales de terceros (presupuesto estandar de 4096 tokens, greedy, vllm bfloat16, A100-SXM4-80GB, enable_thinking=True):

| Benchmark | Tareas | Qwen/Qwen3.8-27B (Base) | IteraCoder-27B-v4 | Delta | Tokens think (Base -> Candidato) | Cierre think (Base -> Candidato) |
|---|---|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 89,60% | 90,90% | +1,30 pp | 889,0 -> 364,6 (-59,0%) | 92,1% -> 94,5% |
| BFCL v3 (Tool-Use AST) | 1240 | 85,97% | 86,13% | +0,16 pp | 162,8 -> 106,2 (-34,8%) | 99,7% -> 99,5% |

Otros datos publicados: EvalPlus HumanEval (base 164) 92,10% (base) frente a 92,70% (candidato), +0,60 pp.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M 15,84 GiB; Q6_K 20,89 GiB; Q8_0 27,05 GiB (solo pesos; hay que anadir memoria para el contexto y el KV cache).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y, segun el autor, el objetivo de despliegue es una unica GPU de 24 GB; A100-SXM4-80GB es el hardware usado en los benchmarks oficiales con vLLM.
- Compatibilidad con consumer GPU: si, cabe en una RTX 4090 con Q4_K_M y Q6_K; Q8_0 requiere 27,05 GiB solo de pesos y previsiblemente no cabe en 24 GB.
- Mac: el autor indica soporte en Mac de 32 GB de memoria unificada.
- Opciones de despliegue: Ollama (`ollama run hf.co/IteraCompute/IteraCoder-27B-v4-GGUF:Q4_K_M`), llama.cpp (`llama-cli -hf IteraCompute/IteraCoder-27B-v4-GGUF:Q4_K_M -cnv`), LM Studio y vLLM (usado en los benchmarks oficiales con el modelo base en bfloat16).
- Latencia y throughput: no se publican cifras absolutas; el autor afirma que es 1,95x mas rapido que el modelo base, sin detallar condiciones ni hardware de esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 <=768t | Tool-Use (12) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCoder-27B-v4-GGUF | 27,3B | no disponible | 91,67% | 91,7% | Apache-2.0 | GGUF en HF, Ollama, llama.cpp, LM Studio |
| Qwen2.5-Coder-32B | 32B | no disponible | 88,89% | 100,0% | Apache-2.0 | no disponible en la informacion |
| Mistral-Small-24B | 24B | no disponible | 86,11% | 100,0% | Apache-2.0 | no disponible en la informacion |
| Qwen3.8-27B (Base) | 27B | no disponible | 63,89% | 91,7% | Apache-2.0 | no disponible en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos en la informacion proporcionada; la evaluacion solo cubre tareas de codigo y tool-use con dataset propio (36 tareas internas) y dos benchmarks publicos (HumanEval+ y BFCL v3).
- Riesgo de alucinacion: el modelo consume tokens de razonamiento (134,5 de media en el diagnostico interno) y no siempre cierra la etiqueta think: el cierre es del 94,4% en el diagnostico interno y del 94,5% en HumanEval+, lo que implica que en aproximadamente el 5,5% de los casos puede no cerrar el razonamiento.
- Sesgo de evaluacion: el diagnostico de presupuesto acotado es interno, con prompts propios; el propio autor advierte que no mide el techo de razonamiento sin restricciones y remite a los benchmarks de terceros para esa comparacion. Las afirmaciones de "1,95x mas rapido" y "-61,4% de etiquetas think" no incluyen detalle de protocolo de medicion de velocidad.
- Las comparativas paralelas: en BFCL v3, el split parallel cae 2,5 pp respecto al modelo base (89,0% -> 86,5%).
- Idiomas: solo ingles y chino; no hay soporte declarado para castellano.
- Cobertura de benchmark: no hay resultados publicados de MMLU, GSM8K ni otros benchmarks generales.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repo no detalla condiciones adicionales de atribucion.
- Quantizacion: los benchmarks oficiales se ejecutaron en bfloat16 con vLLM, no con las cuantizaciones GGUF publicadas; el rendimiento con Q4_K_M puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-v4-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor: https://iteracompute.com/models/
- Ficheros de comparacion citados en el repo: peer_benchmark_comparison.json, official_benchmark_comparison.json (no se proporcionan URLs directas)
