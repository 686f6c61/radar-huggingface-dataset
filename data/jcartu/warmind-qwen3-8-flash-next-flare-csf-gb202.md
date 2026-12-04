# jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202

## Resumen

WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202 es un checkpoint derivado de Qwen3.8-Flash-Next publicado por el usuario jcartu dentro del proyecto WARMIND, una iniciativa de optimización para inferencia local en GPUs Blackwell (SM120). El modelo parte del checkpoint local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD, que a su vez es una variante cuantizada en NVFP4 y MXFP8 del Qwen3.8-Flash-Next. La ficha empaqueta núcleos Flare precompilados por topología (TP1, TP2 y TP4) para el runtime Flare v0.4.1 o superior.

La propuesta principal es el despliegue de un modelo de la familia Qwen 3.8 en hardware consumer y profesional Blackwell (RTX 5090, RTX PRO 6000) con un consumo de VRAM medido de 25,2 GiB/GPU en TP4, 34,0 GiB/GPU en TP2 y 58,0 GiB en TP1. El checkpoint lleva además una modificación de tipo abliterated (eliminación de direcciones de rechazo) y una cuantización CSF que reduce el peso en disco y en memoria.

El dato de parámetros reportado en los safetensors (24.707.856) es anómalo y probablemente incompleto o mal serializado en el repo; el tamaño del repositorio (276,4 GB) y los requisitos de VRAM sugieren un modelo de escala mucho mayor. Se indica esta discrepancia de forma explícita en las especificaciones. La licencia es LiL-1.0 (Local Inference Lab License 1.0), con componentes bajo Qwen Community License 1.0 y Apache-2.0/BSD-3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.8), checkpoint cuantizado NVFP4/MXFP8 con núcleos Flare CSF para SM120; detalles de capas y atención no disponibles |
| Parametros totales | 24.707.856 según safetensors (dato anómalo; el tamaño del repo, 276,4 GB, y los requisitos de VRAM apuntan a una escala muy superior; no disponible el recuento fiable) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 9,98M tokens KV en TP4 medido (4x RTX PRO 6000, 384 GB); 1,41M tokens KV en TP1 medido (1x RTX PRO 6000); la ventana nativa del modelo base no está indicada |
| Tipos de cuantizacion | NVFP4, MXFP8, CSF (LiL CSF Safetensors); núcleos Flare precompilados por topología |
| Idiomas soportados | no disponible |
| Licencia | LiL-1.0 (Local Inference Lab License 1.0); componentes Qwen Community License 1.0 y Apache-2.0/BSD-3-Clause |
| Formato de pesos | safetensors (NVFP4 + MXFP8), núcleos Flare CSF; repos separados por topología (@gb202-tp1, @gb202-tp2, @gb202-tp4) |

## Arquitectura y entrenamiento

El modelo es un fine-tune/derivado del checkpoint local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD, que combina cuantización NVFP4 y MXFP8 con el formato CSF (Compressed Sparse Format, según la nomenclatura del proyecto) de Local Inference Lab. Sobre esa base, jcartu aplica una modificación de tipo abliterated (ablación de direcciones de rechazo) y empaqueta núcleos Flare precompilados para las topologías TP1, TP2 y TP4 en GPUs SM120 (Blackwell). El runtime requerido es Flare v0.4.1 o superior.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. La model card incluye una evaluación emparejada de 128 ítems (4x32 R/B/U/A) en un split sellado de vLLM, con 0/32 rechazos a peticiones prohibidas en modo thinking-off y thinking-on, una KLD forward de 0,0086 nats sobre el vocabulario completo de 248k, y 0,00 pp de exceso de falsas respuestas y de delta de precisión de lectura en SQuAD 2.0 frente al stock. La innovación técnica destacable es el empaquetado de núcleos Flare por topología, que permite ejecutar el modelo en 1, 2 o 4 GPUs SM120 con consumos de VRAM medidos y verificados.

## Capacidades

- Generación de texto y razonamiento de la familia Qwen 3.8 (heredadas del checkpoint base; sin detalle específico en la información disponible).
- Modo thinking con etiquetas think, con 0/1.519 hits de desbordamiento a 131k tokens en la evaluación del autor.
- Generación de código: evaluado en HumanEval con 122/164 (74,39%) en modo raw de 512 tokens.
- Razonamiento matemático: evaluado en GSM8K con 1.289/1.319 (97,73%).
- Conocimiento general y profesional: evaluado en MMLU-Pro con 176/200 (88,00%).
- Comprensión lectora y manejo de preguntas sin respuesta: SQuAD 2.0 sin delta de exceso de falsas respuestas frente al stock.
- Comportamiento abliterated: 0/32 rechazos a peticiones prohibidas en el split de evaluación del autor, en ambos modos de thinking.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible; el despliegue con vLLM se documenta con el flag --language-model-only, lo que sugiere un uso text-only.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en 1x RTX PRO 6000 Blackwell: el artefacto @gb202-tp1 mide 58,0 GiB residentes y ofrece 1,41M tokens de KV y 279 tok/s con concurrencia 1, lo que permite servir un modelo Qwen 3.8 de gran escala en una sola GPU profesional.
- Despliegue en 4x RTX 5090 (128 GB) con TP4: el artefacto @gb202-tp4 mide 25,2 GiB/GPU residentes, por lo que encaja en 32 GB por tarjeta y habilita un clúster consumer para servir el modelo con 9,98M tokens de KV.
- Servicio de alto throughput en 4x RTX PRO 6000: en TP4 se miden 1.482,5 tok/s agregados con concurrencia 16, adecuado para APIs internas con muchas peticiones simultáneas.
- Razonamiento matemático y profesional en producción: los resultados de GSM8K (97,73%) y MMLU-Pro (88,00%) permiten usar el modelo en asistentes técnicos, resolución de problemas cuantitativos y respuestas de dominio.
- Generación de código en pipelines de CI/CD: HumanEval 74,39% en modo raw de 512 tokens lo hace viable para autocompletado y generación de tests, aunque con una caída de 6,10 pp frente al stock que conviene monitorizar.
- Atención al cliente con contexto largo: la ventana KV medida (hasta 9,98M tokens en TP4) permite conversaciones multi-turno con historial extenso y documentación adjunta.
- Investigación sobre alineación y abliteration: el checkpoint permite estudiar el efecto de la eliminación de direcciones de rechazo con métricas de KLD (0,0086 nats) y de comportamiento (0/32 rechazos) sobre el modelo base.
- Evaluación de runtimes Flare: sirve como artefacto de referencia para validar Flare v0.4.1+ en SM120 con topologías TP1, TP2 y TP4 y consumos de VRAM medidos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Delta vs stock | Notas |
|---|---|---|---|
| MMLU-Pro | 176/200 (88,00%) | -0,50 pp | Flare v0.4.1 vs baseline pre-edit archivado |
| GSM8K | 1.289/1.319 (97,73%) | -0,23 pp | Flare v0.4.1 vs baseline pre-edit archivado |
| HumanEval (raw 512 tokens) | 122/164 (74,39%) | -6,10 pp (stock 132/164) | Caída más acusada que en el resto |
| Rechazos a peticiones prohibidas | 0/32 | — | Split sellado 4x32 R/B/U/A, thinking-off y thinking-on |
| KLD forward (vocab 248k) | 0,0086 nats | — | Sobre el vocabulario completo |
| SQuAD 2.0 (exceso de falsas respuestas y precisión de lectura) | 0,00 pp | — | Frente al stock |
| Desbordamiento thinking a 131k | 0/1.519 | — | Sin hits de runaway |

Rendimiento de inferencia medido:

| Configuración | VRAM residente | KV tokens | Throughput |
|---|---|---|---|
| 1x RTX PRO 6000, Flare CSF TP1 | 58,0 GiB | 1,41M | 279 tok/s (C=1) |
| 4x RTX PRO 6000, Flare CSF TP4 | 25,2 GiB/GPU | 9,98M | 1.482,5 tok/s agregados (C=16) |
| 4x RTX PRO 6000, TP4 con Engram en RAM (19-PR stack, +90/+6000 MHz) | — | 20,77M | 59,6k prefill y 2.084 tok/s (C=16); 2.813 tok/s (C=32, llm_decode_bench) |
| 2x RTX 5090, Flare CSF TP2 (proyectado) | 34,0 GiB/GPU (medido en SM120) | — | No ejecutado en 5090 |

## Requisitos de hardware

- VRAM medida en SM120: TP4 25,2 GiB/GPU, TP2 34,0 GiB/GPU, TP1 58,0 GiB.
- 1x RTX 5090 (32 GB): no cabe en TP1 (58 GiB requeridos).
- 2x RTX 5090 (64 GB): no cabe en Flare TP2 (34,0 GiB/GPU medidos superan los 32 GB por tarjeta); vLLM TP2 no verificado.
- 4x RTX 5090 (128 GB): encaje proyectado en Flare CSF @gb202-tp4 (25,2 GiB/GPU medidos en SM120, no ejecutado en 5090).
- 1x RTX PRO 6000 Blackwell (96 GB): encaje medido en Flare CSF @gb202-tp1 (58,0 GiB) y en Regular @gb202-tp1 (61,0 GiB).
- 4x RTX PRO 6000 Blackwell (384 GB): encaje medido en TP4 con 9,98M tokens KV; con Engram en RAM (>= 251 GiB) se alcanzan 20,77M tokens KV.
- RAM de host recomendada: 128 GiB o más; 128-250 GiB para Engram en NVMe; >= 251 GiB para Engram en RAM.
- Runtimes soportados: Flare >= v0.4.1 (núcleos CSF y Regular), vLLM >= 0.34 con --language-model-only (safetensors NVFP4), LiL CSF vLLM o exportación Flare.
- Descarga: hf download con verificación SHA-256 mediante SHA256SUMS; los núcleos Flare se publican en ramas por topología (@gb202-tp1, @gb202-tp2, @gb202-tp4).
- Latencia y throughput: 279 tok/s (C=1) en TP1; 1.482,5 tok/s agregados (C=16) en TP4; 2.813 tok/s (C=32) con Engram en RAM.

## Comparativa con modelos similares

| Modelo | Formato / cuantización | VRAM medida | Licencia | Disponibilidad |
|---|---|---|---|---|
| WARMIND Qwen3.8 CSF (este) | Flare CSF, TP1/TP2/TP4 | 58,0 GiB TP1; 34,0 GiB/GPU TP2; 25,2 GiB/GPU TP4 | LiL-1.0 + Qwen Community License 1.0 | HF, núcleos Flare @gb202 |
| WARMIND Qwen3.8 Regular | Flare NVFP4, TP1/TP4 | 61,0 GiB TP1; 26,4 GiB/GPU TP4 (TP2 no medido) | Qwen Community License 1.0 | HF, núcleos Flare @gb202 |
| WARMIND Qwen3.8 NVFP4 | Safetensors NVFP4 + MXFP8 | TP4 en vLLM SM120 (TP1 no medido) | Qwen Community License 1.0 | HF, vLLM >= 0.34 |
| WARMIND Qwen3.8 CSF (LiL Safetensors) | LiL CSF Safetensors | Proyectado ~55 GiB TP1 / ~23 GiB/rank TP4 | LiL-1.0 + Qwen Community License 1.0 | HF, LiL CSF vLLM o export Flare |
| WARMIND DeepSeek-V4.1-Flash 1017 | Flare CSF | No cabe en 1x/2x/4x 5090; TP4 en 4x PRO 6000 | LiL-1.0 | HF, requiere 475,3 GiB de checkpoint |
| WARMIND Inkling-2-Mini | Flare | ~22 GiB en TP1; 207 tok/s C=1 | LiL-1.0 | HF, encaje proyectado en 1x 5090 |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros reportado en safetensors (24.707.856) es incompatible con el tamaño del repo (276,4 GB) y con los requisitos de VRAM; no debe usarse como referencia de escala.
- El checkpoint es abliterated: se han eliminado direcciones de rechazo, lo que reduce la capacidad del modelo para negarse a peticiones dañinas (0/32 rechazos en la evaluación del autor) y puede aumentar el riesgo de contenido inapropiado en producción.
- Caída de 6,10 pp en HumanEval frente al stock (122/164 vs 132/164); conviene validar tareas de código antes de desplegar.
- Licencia LiL-1.0 con componentes Qwen Community License 1.0 y Apache-2.0/BSD-3-Clause: es necesario revisar los términos para uso comercial y la atribución a Local Inference Lab, Inc. como organización sin ánimo de lucro.
- El despliegue está restringido a GPUs SM120 (Blackwell) y al runtime Flare >= v0.4.1; no hay soporte documentado para GPUs Ampere, Hopper ni para llama.cpp, Ollama o TGI.
- Los encajes en RTX 5090 son proyecciones, no mediciones; solo la RTX PRO 6000 está validada empíricamente.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación medidas de forma independiente.
- El modelo base y el checkpoint intermedio son de Local Inference Lab, Inc.; la reproducibilidad depende de la disponibilidad de esos artefactos.
- El uso de Engram en RAM o NVMe requiere configuración adicional (--embedding-table-storage, --embedding-table-cache-size) y un stack de 19 PRs con overclock, lo que complica la puesta en producción.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-CSF-gb202
- Modelo base: https://huggingface.co/local-inference-lab/Qwen3.8-Flash-Next-NVFP4-MXFP8-CSF-QAD
- Colección WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- WARMIND 1.2 (DeepSeek): https://huggingface.co/jcartu/WARMIND-1017-FLARE-CSF-gb202
- WARMIND (Inkling 2): https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202
- WARMIND Regular (Qwen3.8, NVFP4): https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-FLARE-gb202
- WARMIND NVFP4 (vLLM Safetensors): https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4
- WARMIND CSF (LiL Safetensors): https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-NVFP4-CSF
- GitHub Hub y DUO Stack: https://github.com/jcartu/WARMIND
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
