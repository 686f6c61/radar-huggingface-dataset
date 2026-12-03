# jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF

## Resumen

WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF es un checkpoint derivado de Qwen3.8-Flash-Next publicado por el usuario jcartu bajo la colección WARMIND, orientada a inferencia local en GPUs Blackwell (SM120). El modelo parte del artefacto `local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD` y se distribuye en formato LiL CSF Safetensors con cuantización NVFP4/MXFP8, pensado para contenedores vLLM de Local Inference Lab o para la preparación de núcleos Flare personalizados.

La variante incorpora una edición de tipo "abliterated" (eliminación de direcciones de rechazo) que, según la model card, reduce a cero las negativas ante peticiones prohibidas en un conjunto sellado de 128 ítems, manteniendo una divergencia KL de 0,0086 nats sobre el vocabulario completo de 248k tokens respecto al modelo de referencia. El checkpoint declara 187.931.804.131 parámetros totales en safetensors y un repositorio de 102,3 GB.

Es relevante para quienes despliegan modelos de gran tamaño en hardware consumer o workstation Blackwell: la card documenta configuraciones medidas en 1x y 4x RTX PRO 6000, con proyecciones para 4x RTX 5090 en TP4, y ofrece cifras concretas de VRAM residente, throughput y capacidad de caché KV. No obstante, la licencia es restrictiva (LiL-1.0 más Qwen Community License 1.0) y el modelo está pensado para un runtime específico, lo que limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8-Flash-Next; detalles de atención y capas no disponibles) |
| Parametros totales | 187.931.804.131 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como valor nominal; la card reporta 1,41M tokens KV en TP1 y 9,98M tokens KV en TP4 sobre 1x y 4x RTX PRO 6000 |
| Tipos de cuantizacion | NVFP4 y MXFP8 (checkpoint cuantizado); formato CSF Safetensors |
| Idiomas soportados | no disponible |
| Licencia | lil-license-1.0 (LiL-1.0) + Qwen Community License 1.0; componentes runtime Apache-2.0 / BSD-3-Clause |
| Formato de pesos | safetensors (LiL CSF Safetensors); variantes Flare en repos separados |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su origen en Qwen3.8-Flash-Next. El checkpoint es una cuantización NVFP4/MXFP8 en formato CSF producida por Local Inference Lab a partir de un artefacto QAD, y posteriormente editada por jcartu para producir la variante WARMIND "abliterated". No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

La innovación técnica documentada es la edición de rechazos: la card reporta 0/32 negativas ante peticiones prohibidas tanto en modo thinking-off como thinking-on, con una divergencia KL de 0,0086 nats sobre el vocabulario completo de 248k tokens y sin exceso de falsas respuestas en SQuAD 2.0 (0,00 pp de delta). También se menciona la ausencia de "runaway thinking" (0/1.519 hits a 131k tokens) y la disponibilidad de núcleos Flare precompilados por topología (tp1, tp2, tp4) para SM120.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento con modo thinking activable y desactivable (la evaluación cubre ambos modos).
- Razonamiento matemático: la card reporta GSM8K 1.289/1.319 (97,73 %).
- Conocimiento general y profesional: MMLU-Pro 176/200 (88,00 %).
- Generación de código: HumanEval 122/164 (74,39 %) en configuración raw de 512 tokens.
- Comprensión lectora y abstención: SQuAD 2.0 sin exceso de falsas respuestas frente al stock.
- Edición "abliterated": ausencia de rechazos ante peticiones prohibidas en el conjunto sellado evaluado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el despliegue vLLM recomendado usa `--language-model-only`.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de inferencia local en workstation Blackwell: el checkpoint está pensado para contenedores LiL CSF vLLM o exportación a Flare, con 25,2 GiB/GPU residentes medidos en TP4 sobre 4x RTX PRO 6000, lo que permite servirlo en una sola máquina sin clúster.
- Servicio de chat de alto rendimiento: en TP4 sobre 4x RTX PRO 6000 se midieron 1.482,5 tok/s agregados con concurrencia 16, adecuado para atender varias sesiones simultáneas con un único nodo.
- Procesamiento de documentos largos: la caché KV de 9,98M tokens en TP4 (y 1,41M en TP1) permite ingerir corpus extensos en una sola pasada sin trocear el contexto.
- Evaluación de seguridad y alineación: al ser una variante abliterated con métricas de rechazo y KLD documentadas, sirve como referencia para estudiar el efecto de eliminar direcciones de rechazo sobre el comportamiento del modelo.
- Investigación en cuantización: la comparación entre las variantes CSF, Regular NVFP4 y Flare del mismo modelo base permite medir el impacto de NVFP4/MXFP8 en calidad (KLD 0,0086 nats) y en huella de VRAM.
- Generación de código en pipelines internos: con HumanEval 74,39 % en modo raw, es utilizable para autocompletado y generación de tests en entornos donde la licencia LiL-1.0 sea aceptable.
- Razonamiento matemático asistido: GSM8K 97,73 % lo hace apto para tutoría o verificación de cálculos en flujos con revisión humana.

## Benchmarks y rendimiento

| Benchmark | Resultado | Delta vs stock | Notas |
|---|---|---|---|
| MMLU-Pro | 176/200 (88,00 %) | -0,50 pp | Flare v0.4.1 vs baseline archivado |
| GSM8K | 1.289/1.319 (97,73 %) | -0,23 pp | Flare v0.4.1 vs baseline archivado |
| HumanEval (raw, 512 tokens) | 122/164 (74,39 %) | -6,10 pp (stock 132/164) | Caída más acusada que en el resto |
| SQuAD 2.0 (exceso de falsas respuestas) | 0,00 pp de delta | 0,00 pp | Frente a stock |
| KLD forward (vocabulario 248k) | 0,0086 nats | — | Conjunto sellado de 128 ítems |
| Rechazos ante peticiones prohibidas | 0/32 (thinking-off y thinking-on) | — | Conjunto sellado R/B/U/A 4x32 |
| Runaway thinking a 131k | 0/1.519 | — | — |

Rendimiento medido en hardware SM120: 279 tok/s con concurrencia 1 en TP1 sobre 1x RTX PRO 6000; 1.482,5 tok/s agregados con concurrencia 16 en TP4 sobre 4x RTX PRO 6000; 59,6k tok/s de prefill y 2.084 tok/s con concurrencia 16 en la pila de 19 PR con Engram en RAM.

## Requisitos de hardware

- VRAM estimada para este checkpoint CSF: ~55 GiB en TP1 y ~23 GiB por rango en TP4 (pesos, proyección del autor).
- Variante Flare CSF medida: 25,2 GiB/GPU en TP4, 34,0 GiB/GPU en TP2 y 58,0 GiB en TP1 sobre RTX PRO 6000 Blackwell (96 GB).
- Variante Regular NVFP4 medida: 26,4 GiB/GPU en TP4 y 61,0 GiB en TP1.
- 1x RTX 5090 (32 GB): no cabe en TP1 (requiere 58 GiB); TP2 proyectado tampoco (34,0 GiB/GPU > 32 GB).
- 4x RTX 5090 (128 GB): encaje proyectado en Flare CSF tp4 (25,2 GiB/GPU medidos en SM120, no ejecutado en 5090).
- 1x RTX PRO 6000 Blackwell (96 GB): encaje medido en Flare CSF tp1, con 1,41M tokens KV y 279 tok/s a concurrencia 1.
- 4x RTX PRO 6000 Blackwell (384 GB): encaje medido en TP4 con 9,98M tokens KV; con Engram en RAM (≥251 GiB) se alcanzan 20,77M tokens KV.
- RAM de host: 128+ GiB recomendados; 128–250 GiB con Engram en NVMe; ≥251 GiB con Engram en RAM.
- Opciones de despliegue: vLLM ≥ 0.34 con `--language-model-only` (variante NVFP4 estándar), contenedores LiL CSF vLLM, o Flare ≥ v0.4.1 con núcleos por topología (@gb202-tp1/tp2/tp4).
- Throughput medido: 279 tok/s (C=1, TP1), 1.482,5 tok/s agregados (C=16, TP4), 2.084 tok/s (C=16) y 2.813 tok/s (C=32) en la configuración con Engram en RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF (este) | 187,9B | no disponible (KV hasta 9,98M tokens en TP4) | CSF Safetensors NVFP4/MXFP8 | LiL-1.0 + Qwen Community 1.0 | Hugging Face, 447 descargas |
| WARMIND-Qwen3.8-Flash-Next-NVFP4 (mismo autor) | 187,9B (mismo base) | no disponible | NVFP4 + MXFP8 Safetensors | Qwen Community 1.0 | Hugging Face |
| WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202 (mismo autor) | 187,9B (mismo base) | no disponible | Núcleos Flare CSF por topología | LiL-1.0 + Qwen Community 1.0 | Hugging Face |
| WARMIND-1017-FLARE-CSF-gb202 (DeepSeek-V4.1-Flash 1017) | no disponible (checkpoint 475,3 GiB) | no disponible | Núcleos Flare CSF | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- La edición abliterated elimina los rechazos ante peticiones prohibidas (0/32), lo que implica un riesgo elevado de generar contenido dañino sin salvaguardas; no es adecuado para aplicaciones de cara al público sin filtros externos.
- Caída de 6,10 pp en HumanEval (122/164 frente a 132/164 del stock) en modo raw de 512 tokens: la calidad de código es inferior a la del modelo de referencia.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks reportados son de conocimiento, matemáticas y código, no de veracidad factual.
- Idiomas soportados no documentados; no hay evidencia de rendimiento fuera del inglés en la card.
- Licencia LiL-1.0 más Qwen Community License 1.0: es necesario revisar ambas antes de cualquier uso comercial; los términos concretos no se detallan en la información proporcionada.
- Dependencia fuerte del runtime: el despliegue óptimo requiere contenedores LiL CSF vLLM o Flare ≥ v0.4.1 con núcleos precompilados por topología; vLLM upstream solo cubre la variante NVFP4 estándar con `--language-model-only`.
- El encaje en 4x RTX 5090 es proyectado, no medido; el autor no lo ha ejecutado en esa configuración.
- El modelo es text-only en el despliegue vLLM recomendado; no hay soporte multimodal documentado.
- Repositorio con 447 descargas y 1 like: validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF
- Modelo base: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD
- Variante Flare CSF: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202
- Variante Flare Regular: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-gb202
- Variante NVFP4 vLLM Safetensors: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4
- WARMIND 1.2 (DeepSeek): https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- WARMIND (Inkling 2): https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202
- Colección HF: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- GitHub WARMIND Hub & DUO Stack: https://github.com/jcartu/WARMIND
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
