# Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw es una cuantización EXL3 (ExLlamaV3) de 1,75 bits por peso del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, desarrollado por Mistral AI en colaboración con NVIDIA dentro de la Nemotron Coalition. El modelo original es un transformer MoE de 422,1 B de parámetros totales con 24,1 B activos, orientado a generación de texto, razonamiento, código y uso agéntico. La cuantización la ha realizado Mia-AiLab.

El objetivo de esta versión es reducir el peso del modelo hasta 101,3 GiB (95,2 GiB de backbone de texto + 6,07 GiB de drafter MTP sin pérdida) para que quepa en una única NVIDIA DGX Spark de 128 GiB de memoria unificada, dejando unos 27 GiB de margen para el sistema operativo y la caché KV. Se trata de una cuantización de 1,85 bpw efectivos con codebook `mul1` y un drafter MTP nativo de 3 tokens para decodificación especulativa.

Su relevancia radica en que hace viable ejecutar un modelo MoE de más de 400 B de parámetros en hardware de escritorio de gama alta (DGX Spark o 2× RTX PRO 6000 Blackwell), con una degradación de perplejidad medida de solo +0,25 % frente a la referencia MXFP4 en 204 conversaciones de evaluación multidominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Mistral Large 5, tag `mistral_large5`) con drafter MTP nativo |
| Parametros totales | 422,1 B (modelo base; recuento no verificado en esta ficha) |
| Parametros activos | 24,1 B (texto) |
| Longitud de contexto | No disponible (la evaluación cubre hasta 8.192 tokens; se menciona vocabulario de 262.144 y Sparse-DSA en contexto largo) |
| Tipos de cuantizacion | EXL3 1,75 bpw nominal / 1,85 bpw efectivos, codebook `mul1`; drafter MTP en MXFP4/BF16 sin pérdida |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | safetensors (EXL3, 14 shards; librería `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Mistral Large 5, con 422,1 B de parámetros totales y 24,1 B activos por token, preentrenado conjuntamente por Mistral AI y NVIDIA a través de la Nemotron Coalition. La model card de esta cuantización no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; esos datos corresponden al modelo base y no están disponibles en la información proporcionada.

La innovación técnica de esta ficha es la cuantización EXL3 realizada con ExLlamaV3 v1.7.1: pesos de texto comprimidos a 1,85 bpw efectivos con codebook `mul1`, más un drafter MTP (multi-token prediction) nativo de 3 tokens en `model-mtp.safetensors` (2.072 tensores, 6,07 GiB) que se mantiene sin pérdida en MXFP4/BF16 para habilitar decodificación especulativa. La evaluación se hizo con el formato Tekken v15, vocabulario de 262.144 tokens y atención dispersa Sparse-DSA en contexto largo (>2.048 tokens).

## Capacidades

- Generación de texto en dominios generales, con evaluación específica en chat general, razonamiento matemático y razonamiento sobre código.
- Razonamiento de código y edición de código (dominios Code Reasoning y Code Edit evaluados).
- Razonamiento matemático multi-paso.
- Tool calling y function calling, incluyendo cadenas de herramientas multi-paso (dominios Tools Hermes y Tools Multi-Step).
- Uso agéntico en tareas de ingeniería de software (dominio Agentic SWE evaluado a 8K de contexto).
- Contexto largo con atención dispersa Sparse-DSA por encima de 2.048 tokens.
- Decodificación especulativa mediante drafter MTP nativo de 3 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think: no confirmado en la información proporcionada.

## Casos de uso

- Asistente de programación en local: el modelo puede generar y editar código con un rendimiento medido de 97,64 % de Top-1 match frente a la referencia MXFP4 en el dominio Code Reasoning, ejecutándose íntegramente en una DGX Spark sin depender de la nube.
- Agente de ingeniería de software autónomo: con 24,1 B de parámetros activos y soporte de tool calling multi-paso, puede encadenar lecturas de ficheros, ediciones y ejecuciones de tests en pipelines de CI/CD; el dominio Agentic SWE muestra 98,36 % de Top-1 match a 8K de contexto.
- Atención al cliente con herramientas: el dominio Tools (Hermes) obtiene 98,92 % de Top-1 match y 100 % de coincidencia de la referencia en el Top-5, lo que lo hace adecuado para agentes que consultan APIs y bases de datos en conversaciones multi-turno.
- Razonamiento matemático asistido: el dominio Math Reasoning mantiene una perplejidad de 1,452 frente a 1,451 de la referencia (+0,08 %), útil para tutores o sistemas de resolución de problemas paso a paso.
- Despliegue en hardware de escritorio de gama alta: al ocupar 101,3 GiB, cabe en una DGX Spark (128 GiB) o en 2× RTX PRO 6000 Blackwell (192 GiB), lo que permite ofrecer un modelo de 422 B a equipos de investigación sin clúster.
- Evaluación de cuantizaciones y reproducibilidad: la model card publica KL, Top-1 match y perplejidad por dominio frente a MXFP4, lo que sirve como referencia para validar otras cuantizaciones del mismo modelo base.
- Procesamiento de documentos largos: la atención Sparse-DSA y la evaluación hasta 8.192 tokens (con 273.052 tokens de asistente en contexto largo) permiten resumir o analizar contratos y código extenso en una sola pasada.

## Benchmarks y rendimiento

La model card publica una evaluación de calidad de la cuantización frente a la referencia MXFP4 nativa en 204 conversaciones retenidas de hasta 8.192 tokens (747.569 tokens totales, 441.573 tokens de asistente, 110.425 posiciones KL):

| Dominio | Filas | Tokens asist. | KL medio | Top-1 match | Ref. Top-1 en Top-5 | PPL (MXFP4 → EXL3) | ΔPPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tools (Hermes) | 28 | 13.993 | 0,00345 | 98,92 % | 100,00 % | 1,593 → 1,589 | -0,27 % |
| Code Reasoning | 28 | 118.196 | 0,00551 | 97,64 % | 100,00 % | 1,675 → 1,675 | -0,02 % |
| Math Reasoning | 28 | 139.033 | 0,00719 | 97,81 % | 100,00 % | 1,451 → 1,452 | +0,08 % |
| Agentic SWE (8K) | 30 | 49.349 | 0,00758 | 98,36 % | 99,98 % | 1,377 → 1,380 | +0,21 % |
| Code Edit | 30 | 18.699 | 0,01101 | 97,76 % | 99,97 % | 1,678 → 1,685 | +0,41 % |
| General Chat | 30 | 26.298 | 0,02353 | 94,66 % | 99,95 % | 2,621 → 2,649 | +1,08 % |
| Tools (Multi-Step) | 30 | 76.005 | 0,02985 | 94,89 % | 99,88 % | 2,366 → 2,383 | +0,74 % |
| Overall (204 filas) | 204 | 441.573 | 0,01170 | 97,17 % | 99,97 % | 1,7046 → 1,7088 | +0,25 % |

Contexto largo Sparse-DSA (>2.048 tokens, 112 filas, 273.052 tokens de asistente): KL medio 0,01139 (p50 0,00012, p95 0,04643), Top-1 97,41 %, Ref. Top-1 en Top-5 99,97 %, PPL 1,5936 → 1,5980 (+0,28 % ΔPPL).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del checkpoint: 101,3 GiB en 14 shards safetensors (95,2 GiB de backbone de texto + 6,07 GiB de drafter MTP).
- Memoria recomendada: 128 GiB de memoria unificada en una NVIDIA DGX Spark, con ~27 GiB de margen para sistema operativo y caché KV.
- Alternativa multi-GPU: 2× NVIDIA RTX PRO 6000 Blackwell (192 GiB de VRAM totales).
- GPU consumer: no cabe en GPUs consumer de 24-48 GiB; el modelo está diseñado explícitamente para DGX Spark o RTX PRO 6000 Blackwell.
- Opciones de despliegue: ExLlamaV3 (librería `exllamav3`, formato EXL3); no se mencionan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada; el drafter MTP de 3 tokens está pensado para reducir la latencia mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw | 422,1 B totales / 24,1 B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face (Mia-AiLab) | Cuantización EXL3 de 101,3 GiB para DGX Spark |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1 B totales / 24,1 B activos | No disponible | Mistral 5 Ecosystem Open-Weight | Hugging Face (Mistral AI) | Modelo base sin cuantizar; no cabe en una DGX Spark |
| Otras cuantizaciones EXL3 del mismo base | 422,1 B totales / 24,1 B activos | No disponible | Mistral 5 Ecosystem Open-Weight | No disponible | No se dispone de datos de comparación en la información proporcionada |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1,85 bpw efectivos introduce degradación medible: +1,08 % de perplejidad en chat general y +0,74 % en tools multi-paso, con KL medio de 0,02353 y 0,02985 respectivamente, muy superior al de los dominios de código y matemáticas.
- La evaluación se limita a 204 conversaciones de hasta 8.192 tokens; el comportamiento más allá de ese contexto no está validado en la información disponible.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Mistral 5 Ecosystem Open-Weight: es una licencia `other` con atribución obligatoria (`2026 - Mistral`); es necesario revisar `LICENSE.md` antes de uso comercial.
- Dependencia de ExLlamaV3: el formato EXL3 requiere `exllamav3` v1.7.1 o superior; no hay soporte documentado para otros runtimes.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización está pensada para DGX Spark (128 GiB) o 2× RTX PRO 6000 Blackwell; no cabe en GPUs consumer.

## Enlaces

- Hugging Face: https://huggingface.co/Mia-AiLab/NemoChonk-Flash-422B-A24B-Preview-EXL3-1.75bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Mistral AI en Hugging Face: https://huggingface.co/mistralai
- NVIDIA en Hugging Face: https://huggingface.co/nvidia
- Implementación de referencia: https://github.com/mistral/Mistral5-NemoChonk-Preview
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Perfil de Mia's AI Lab: https://huggingface.co/Mia-AiLab
