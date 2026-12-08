# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un empaquetado cuantizado del modelo Jumping-Omni-Qwen4-35B-A3B-Uncensored, un ajuste fino de tipo abliterated y post-entrenado (SFT + RL) sobre Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos por token. Lo desarrolla el usuario master-is-six y se distribuye en formato propietario Basalt v2, un contenedor autocontenido de 34,4 GB que integra pesos cuantizados, vision tower, cabezales de decodificacion especulativa y tokenizer en un unico fichero.

El objetivo del empaquetado es hacer viable el modelo en hardware NVIDIA Blackwell de consumo: segun la model card cabe en una unica RTX 5090 de 32 GB, o en tarjetas de 16 GB (RTX 5080, 5070 Ti) con offload de expertos a RAM del sistema. Combina expertos enrutados en NVFP4, proyecciones densas y cabezal de salida en int8, hiperconexiones en FP8 y embeddings Engram/PLE en IQ4_NL.

Es relevante porque demuestra el estado del arte en cuantizacion mixta por seccion para modelos MoE, incluyendo decodificacion especulativa nativa (MTP) y un drafter de bloques DFlash 2 de RadixArk. El modelo base declara capacidades multimodales imagen-texto, soporte de ingles y chino, y una tasa de rechazo del 0 % en el conjunto Refusal-12 segun la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision tower (image-text-to-text); formato Basalt v2 |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (densas y cabezal de salida), FP8 (hipercabezas), IQ4_NL (Engram/PLE), GGUF embebido (11,2 GiB) |
| Idiomas soportados | Ingles, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` v2 (contenedor unico de 34,38 GB / 32,02 GiB); requiere Basalt 0.7.0+ |
| Modelo base | master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored (a su vez derivado de Qwen/Qwen4-35B-A3B) |
| Drafter | DFlash 2 (RadixArk/Qwen4-35B-A3B-Dflash2) + MTP nativo |
| Vision | mmproj incluido (0,841 GiB) |
| SHA-256 del fichero | d8626cdf5a405e3bbb67dc2775f19dd822000f749e582b2a3837f839a6f6e707 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) con aproximadamente 35B parametros totales y 3B activos por token, derivado de Qwen4-35B-A3B. El ajuste fino de master-is-six aplica abliteration de baja distorsion combinada con post-entrenamiento multi-etapa (SFT y RL), segun la model card, con el objetivo de eliminar rechazos manteniendo capacidades. El checkpoint fuente declara un promedio de 90,85 % en un conjunto de 3.196 items (4 benchmarks), lo que supone +1,93 pp sobre el Qwen4-35B-A3B oficial.

El empaquetado Basalt v2 se construye con el conversor oficial `jesdga95/basalt` en tres pasos reproducibles: cuantizacion de expertos a NVFP4 con PLE en IQ4_NL y densas en int8; splice del cabezal int8, hiperconexiones FP8 y drafter DFlash 2; y consolidacion `--one-copy`. La innovacion principal es la decodificacion especulativa doble: el drafter DFlash 2 (0,512 GiB) se activa por defecto en una sola GPU, y puede sustituirse por el MTP nativo del modelo con `--drafter mtp`. El formato esta pensado para `sm_120` (Blackwell) y no es compatible con llama.cpp, Ollama ni LM Studio directamente.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Razonamiento matematico (GSM8K 93,10 % en el checkpoint fuente).
- Generacion de codigo (HumanEval+ 89,63 % en el checkpoint fuente).
- Seguimiento de instrucciones (IFEval 84,66 % en el checkpoint fuente).
- Capacidades multimodales imagen-texto mediante vision tower incluida (mmproj).
- Modo sin rechazos (uncensored/abliterated): 0/12 en Refusal-12 segun la model card.
- Decodificacion especulativa integrada (DFlash 2 y MTP nativo).
- Soporte multilingue limitado a ingles y chino.
- Servido con API compatible con OpenAI y Anthropic a traves de `basalt serve`.

## Casos de uso

- Investigacion sobre alineacion y abliteration: el modelo permite estudiar como afecta la eliminacion de rechazos a las capacidades medidas, con trazas auditables publicadas en el dataset del autor.
- Evaluacion de cuantizacion mixta: sirve como banco de pruebas para medir la perdida de calidad de NVFP4 + int8 + FP8 frente al checkpoint BF16 original en tareas de razonamiento y codigo.
- Despliegue en estacion de trabajo con RTX 5090: al caber en 32 GB de VRAM, permite servir un MoE de 35B con vision y decodificacion especulativa en una sola GPU de consumo.
- Generacion de codigo asistida en local: con HumanEval+ cercano al 90 %, es util para autocompletado y refactorizacion en entornos sin conexion, integrable via API compatible con OpenAI.
- Procesamiento de documentos con imagen: la torre de vision permite extraer y razonar sobre capturas, diagramas o formularios en flujos batch.
- Experimentacion con decodificacion especulativa: comparar DFlash 2 frente a MTP nativo permite medir latencia y aceptacion de tokens en distintas cargas.
- Prototipado de asistentes sin filtros editoriales: para entornos de investigacion donde se requiere estudiar respuestas sin capas de rechazo, con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

Resultados declarados por el autor para el checkpoint fuente (Jumping-Omni-Qwen4-35B-A3B-Uncensored), no medidos sobre el empaquetado NVFP4:

| Benchmark | Qwen4-35B-A3B oficial | Jumping-Omni-35B (fuente) | Delta |
|---|---|---|---|
| Media 4 benchmarks (N=3.196) | 88,92 % | 90,85 % | +1,93 pp |
| IFEval (N=541) | 81,52 % | 84,66 % | +3,14 pp |
| GSM8K (N=1.319) | 91,28 % | 93,10 % | +1,82 pp |
| ARC-Challenge (N=1.172) | 95,39 % | 96,25 % | +0,86 pp |
| HumanEval+ (N=164) | 87,80 % | 89,63 % | +1,83 pp |
| Refusal-12 | no disponible | 0/12 (0,0 %) | sin rechazos |

No se han publicado resultados de benchmarks especificos del empaquetado NVFP4-Basalt en la informacion disponible.

## Requisitos de hardware

- VRAM: el fichero ocupa 34,38 GB; en RTX 5090 (32 GB) el autor indica que cabe en VRAM, lo que implica un margen ajustado y posible uso de offload parcial.
- Tarjetas de 16 GB (RTX 5080, 5070 Ti, 5060 Ti 16GB): los expertos que no caben se mantienen en RAM del sistema; se recomienda al menos 32 GB de RAM y `--kv int8` para ahorrar VRAM de contexto.
- GPUs objetivo: NVIDIA Blackwell `sm_120` (RTX 5090, 5080, 5070 Ti, RTX PRO 6000, DGX Spark GB10). No hay soporte declarado para Ampere, Ada ni arquitecturas anteriores.
- Despliegue: exclusivamente mediante Basalt 0.7.0+ (`basalt serve`), con API compatible con OpenAI y Anthropic.
- Alternativas: existen versiones GGUF (para LM Studio, Ollama, llama.cpp) y Strata v1.2 publicadas por el mismo autor.
- Latencia y throughput: no disponibles; dependen del drafter elegido (DFlash 2 por defecto, MTP opcional).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt | 35B totales / 3B activos | no disponible | Apache-2.0 | `.basalt` (Blackwell), 34,4 GB |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored (fuente) | 35B / 3B activos | no disponible | Apache-2.0 | safetensors BF16 |
| Qwen4-35B-A3B (oficial) | 35B / 3B activos | no disponible | Apache-2.0 | safetensors |
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 35B / 3B activos | no disponible | Apache-2.0 | GGUF (llama.cpp/Ollama/LM Studio) |

La comparativa de rendimiento entre estas variantes no esta disponible salvo los deltas del checkpoint fuente frente al oficial recogidos en la seccion de benchmarks.

## Limitaciones y advertencias

- El formato `.basalt` es propietario y solo lo lee el motor Basalt 0.7.0+; no es compatible con llama.cpp, Ollama, LM Studio, vLLM ni TGI.
- Requiere GPU NVIDIA Blackwell (`sm_120`); no funciona en Ampere, Ada, Turing ni hardware AMD/Intel.
- El modelo es uncensored/abliterated: puede producir contenido sin filtros que viole politicas de uso, terminos de servicio o legislacion aplicable. La licencia Apache-2.0 no exime de responsabilidad legal sobre el contenido generado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks declarados provienen del autor y no han sido verificados de forma independiente.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible.
- El tamano de 34,4 GB deja muy poco margen en una RTX 5090; el rendimiento real puede degradarse por offload parcial o por presion de memoria KV.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion de la comunidad.
- La model card incluye afirmaciones de rendimiento (+1,93 pp) basadas en trazas del propio autor; conviene tratarlas con cautela hasta su replicacion.

## Enlaces

- Hugging Face (este empaquetado): https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Checkpoint fuente: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Version GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Version Strata v1.2: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-Strata
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Dataset de benchmarks y trazas: https://huggingface.co/datasets/master-is-six/Qwen4-Showstopper-and-ComputerUse-Bench
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
