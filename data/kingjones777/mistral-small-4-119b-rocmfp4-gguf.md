# kingjones777/Mistral-Small-4-119B-ROCmFP4-GGUF

## Resumen
Mistral-Small-4-119B-ROCmFP4-GGUF es una cuantizacion en formato GGUF de 4 bits del modelo Mistral-Small-4-119B-2603, publicada por el usuario kingjones777. El modelo original, desarrollado por Mistral AI, es un transformer de tipo Mixture of Experts (MoE) con 118.972.826.624 parametros totales y aproximadamente 6.500 millones activos (A6.5B), pensado para generacion de texto conversacional.

La relevancia de esta variante concreta es su optimizacion para hardware AMD: emplea el tipo de cuantizacion propietario `Q4_0_ROCMFP4_COHERENT` (ftype 102), disenado especificamente para GPUs AMD con arquitectura gfx1151 (Ryzen AI MAX+ 395 / Strix Halo). El clasificador del repositorio ocupa 63,07 GiB, lo que permite cargar un modelo de 119B en la memoria unificada de 128 GB de un Strix Halo, algo imposible con las cuantizaciones de 8 bits del mismo modelo.

La cuantizacion se genero directamente desde los pesos BF16 originales (222 GiB), no como recuantizacion de una version de menor precision. Requiere una build modificada de llama.cpp, ya que los tipos ROCmFP4 no existen en el repositorio principal.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mixture of Experts (MoE) |
| Parametros totales | 118.972.826.624 (119B) |
| Parametros activos | ~6.5B (A6.5B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0_ROCMFP4_COHERENT (ftype 102, 4,55 bits por peso, 63,07 GiB); Q8_0_ROCMFPX (ftype 111, 8,26 bpw, 114,38 GiB); ROCmFPX 8-bit AGENT (ftype 115, 8,39 bpw, 116,15 GiB) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (sharded en el caso de 4 bits) |

## Arquitectura y entrenamiento
El modelo base es Mistral-Small-4-119B-2603 de Mistral AI, un transformer MoE con enrutador y expertos compartidos. Los routers se conservan en FP32 en la cuantizacion, y los expertos compartidos se almacenan en Q8_0 (108 tensores) para evitar el error sistematico que introduciria cuantizarlos a 4 bits, ya que procesan todos los tokens. Las normas (145 tensores) y los routers (36 tensores) permanecen en F32; `output.weight` y `token_embd` en Q6_K. El resto del bulk usa el tipo TYPE_100.

ROCmFP4 es un formato de cuantizacion de 4 bits optimizado para AMD: 4,5 bits por peso con dos escalas por cada 32 pesos. La build 4-bit COHERENT se obtuvo directamente desde BF16 (222 GiB), lo que evita perdida propia de una recuantizacion. La cuantizacion se realizo con la opcion `--tensor-type shexp=q8_0`. No hay informacion disponible sobre el dataset de entrenamiento original, la composicion del dataset, ni las tecnicas de alineacion (RLHF/DPO) aplicadas al modelo base.

## Capacidades
- Generacion de texto conversacional en ingles.
- Razonamiento aritmetico y datos factuales basicos (verificados en pruebas de memorizacion: 17x23=391, capital de Japon=Tokyo, dias de 2024=366).
- Modo MoE con 6,5B parametros activos por token, lo que reduce el coste computacional respecto a un dense de 119B.
- Soporte de tool calling y function calling: no evaluado ni confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no evaluadas.
- Capacidades multilingues: el modelo declara unicamente ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso
- Inferencia local en Strix Halo: la build 4-bit (63,07 GiB) cabe en la memoria unificada de 128 GB de un Ryzen AI MAX+ 395, permitiendo ejecutar un modelo de 119B MoE a 37,86 tokens/s de decodificacion. Adecuado para entornos sin GPUs discretas de gran VRAM.
- Asistentes conversacionales en ingles con baja latencia: el MoE de 6,5B activos reduce el coste por token respecto a un dense equivalente, lo que lo hace adecuado para chat interactivo en local.
- Generacion de codigo y razonamiento asistido en local si el modelo base mantiene las capacidades de Mistral Small: debe verificarse con evaluaciones propias, ya que no hay benchmarks en la informacion disponible.
- Prototipado de pipelines de agentes en equipos con hardware AMD: el modelo puede servir como backend local en llama.cpp modificado, aunque el soporte de tool calling no esta verificado.
- Sustitucion de modelos de 70B en entornos con restricciones de VRAM: el modelo ofrece 119B totales con menor tamano de clasificador (63,07 GiB) que un Q4_K_XL de 70 GiB comparable.
- Experimentacion con cuantizacion ROCmFP4: la build sirve como referencia para validar formato, tablas de quant y comportamiento en gfx1151 antes de aplicar tecnicas similares a otros modelos.

## Benchmarks y rendimiento
| Metrica | Este build (Q4_0_ROCMFP4) | UD-Q4_K_XL (baseline) |
|---|---|---|
| Tamano del archivo | 63,07 GiB | 70 GiB |
| Decodificacion (mediana, Ryzen AI MAX+ 395, ROCm 7.2.4) | 37,86 tok/s | 18,75 tok/s |
| Rango de decodificacion | [37,83 – 38,65] | [15,99 – 34,30] |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, perplexity) en la informacion disponible. Las unicas pruebas de correccion son de memorizacion de tres hechos puntuales.

## Requisitos de hardware
- VRAM/unified memory para inferencia: 63,07 GiB en la cuantizacion 4-bit COHERENT (63,07 GiB de fichero, con overhead adicional de KV cache y buffers).
- GPUs compatibles: AMD Ryzen AI MAX+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada y ROCm 7.2.4 o superior. Las builds de 8 bits (114-116 GiB) no caben en un Strix Halo.
- GPU consumer: no esta documentado su rendimiento en RTX 4090 u otras; el formato ROCmFP4 esta disenado para AMD y no se espera soporte rocm en el repositorio upstream de llama.cpp.
- Despliegue: requiere una build modificada de llama.cpp desde `charlie12345/ROCmFPX` que implemente los tipos ftype 102/111/115. Las build oficiales de llama.cpp no cargaran el modelo.
- Latencia/throughput medidos: 37,86 tok/s de decodificacion mediano en Strix Halo; no se reporta tiempo de prefill ni latencia a primer token.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Small-4-119B-ROCmFP4 (este) | 119B total / 6,5B activos | no disponible | 37,86 tok/s en Strix Halo (4-bit) | Apache 2.0 | HF, requiere llama.cpp ROCmFPX |
| UD-Q4_K_XL del mismo modelo | 119B / 6,5B activos | no disponible | 18,75 tok/s en Strix Halo | Apache 2.0 | HF, llama.cpp upstream |
| Mistral-Small-4-119B-ROCmFPX Q8_0 | 119B / 6,5B activos | no disponible | No medible en Strix Halo (no cabe) | Apache 2.0 | HF, repo `kingjones777/Mistral-Small-4-119B-ROCmFPX-Q8_0-GGUF` |
| Mistral-Small-4-119B-ROCmFPX Q8_0 AGENT | 119B / 6,5B activos | no disponible | No medible en Strix Halo (no cabe) | Apache 2.0 | HF, repo `kingjones777/Mistral-Small-4-119B-ROCmFPX-Q8_0-AGENT-GGUF` |

## Limitaciones y advertencias
- No es compatible con llama.cpp upstream: requiere la build modificada de ROCmFPX.
- Sin evaluacion de perplejidad ni comparativa de calidad frente al modelo base o al baseline Q4_K_XL. Las pruebas de correccion son solo de memorizacion de hechos y no garantizan calidad generativa.
- No se ha realizado testing de contexto largo ni de tool calling.
- Solo declara soporte de ingles.
- La calidad puede degradarse en tareas de razonamiento complejo por la cuantizacion 4-bit, aunque la cuantizacion se genero desde BF16 y preserva routers/normas en F32 y expertos compartidos en Q8_0.
- La licencia Apache 2.0 del modelo base se hereda; el credito del modelo es de Mistral AI.
- Riesgo de alucinacion: no evaluado; el modelo base puede alucinar en tareas factuales no memorizadas.
- El rendimiento de 37,86 tok/s se midio en un unico entorno (Strix Halo, ROCm 7.2.4, sistema en reposo); no hay validacion en otras configuraciones.
- El repo ocupa 190,5 GB en total por incluir tambien la build Q8_0 dentro del mismo espacio.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/kingjones777/Mistral-Small-4-119B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-4-119B-2603
- Repositorio ROCmFPX (llama.cpp modificado): https://github.com/charlie12345/ROCmFPX
- Q8_0 plain: https://huggingface.co/kingjones777/Mistral-Small-4-119B-ROCmFPX-Q8_0-GGUF
- Q8_0 AGENT: https://huggingface.co/kingjones777/Mistral-Small-4-119B-ROCmFPX-Q8_0-AGENT-GGUF
