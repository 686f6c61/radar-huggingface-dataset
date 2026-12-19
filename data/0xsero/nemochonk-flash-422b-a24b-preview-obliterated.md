# 0xSero/NemoChonk-Flash-422B-A24B-Preview-Obliterated

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Obliterated (`v7`) es una versión modificada del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview` de Mistral AI, publicada por el usuario 0xSero. Se trata de un modelo MoE de 422.000 millones de parámetros totales con 24.000 millones activos, derivado de la arquitectura Mistral Large 5, al que se le han aplicado 403 ediciones quirúrgicas de pesos en BF16 para eliminar la dirección de rechazo (abliteration) mediante técnicas de proyección oblicua de Mahalanobis y lexotomía de frontera de control.

La relevancia de esta ficha radica en que documenta un caso extremo de modificación de pesos en un modelo de gran escala con precisión mixta nativa (BF16 en la frontera residual y MXFP4 en los expertos latentes del MoE), manteniendo intactos los pesos cuantizados y los bloques tempranos. El modelo conserva capacidades de visión, tool calling y decodificación especulativa MTP de 3 tokens, y declara soporte para diez idiomas.

El modelo se distribuye bajo la licencia `mistral-5-ecosystem-open-weight-license`, con un tamaño de repositorio de 220 GB y pesos en formato safetensors (13 shards, 258,3 GB según la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con wide residual streams, Gated DeltaNet híbrido y atención dispersa |
| Parametros totales | 422B |
| Parametros activos | 24B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (frontera residual) + MXFP4 (expertos MoE latentes) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (13 shards, 258,3 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mistral Large 5 con `wide_residual` de dimensión `R^5632`, combinando Gated DeltaNet con atención dispersa y un MoE latente cuantizado en MXFP4 con un cuello de botella de 1.536 dimensiones entre las proyecciones `routed_expert_down_proj` y `routed_expert_up_proj` en BF16. Incluye además capacidades de visión, tool use y decodificación especulativa MTP de 3 tokens.

El proceso de modificación (`v7`) aplicó 403 ediciones de pesos directamente en BF16 mediante parcheo exacto de offsets en safetensors, ejecutado en un clúster de 4× NVIDIA DGX Spark (GB10). Las técnicas empleadas incluyen Late-Circuit Exact Norm-Aware Oblique Mahalanobis Dual Projection, Topic-Matched Deflection Isolation (`d_deflect`) y Control-Boundary Lexotomy. Se dejaron intactos el 100% de los pesos MXFP4 de los expertos, los bloques tempranos 0..11 (14.637 tensores, 48,36 GB), la visión, los embeddings y los pesos MTP. No se dispone de información sobre el dataset de entrenamiento original ni sobre el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento y cadena de pensamiento (parser `mistral` en vLLM).
- Generación de código y salida estructurada en JSON.
- Tool calling y function calling (parser `mistral`).
- Capacidades de visión.
- Decodificación especulativa MTP de 3 tokens.
- Modo de razonamiento con niveles de esfuerzo (`low`, `high`).
- Uso en agentes y razonamiento multi-paso (según la model card, la batería de smoke y capacidades se mantiene intacta).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling nativo y parser Mistral en vLLM, lo que permite integrar consultas a sistemas externos sin capas adicionales.
- Generación de código en producción: soporta salida JSON y tool calling, adecuado para pipelines de CI/CD que requieran generación estructurada y llamadas a funciones.
- Análisis de documentos con visión: al conservar intactos los pesos de visión, puede procesar imágenes y documentos mixtos en flujos de extracción de información.
- Investigación sobre seguridad y alineamiento: la eliminación de la dirección de rechazo lo convierte en una referencia para estudiar el comportamiento de modelos abliterados y evaluar sesgos de seguridad.
- Despliegue multi-nodo de alta capacidad: con 422B parámetros y TP=4 en 4× DGX Spark, es adecuado para entornos con infraestructura de GPU de gran escala que requieran razonamiento complejo.
- Evaluación comparativa de ablación: sirve como punto de comparación frente al modelo stock para medir el impacto de las ediciones de pesos en MMLU, GSM8K y KL de secuencia.
- Razonamiento matemático con CoT: los resultados de GSM8K (100/100) lo respaldan para tareas de resolución de problemas paso a paso.

## Benchmarks y rendimiento

| Metrica | Stock NemoChonk-Flash | Obliterated (v7) | Delta |
|---|---:|---:|---|
| Refusal held-out (`eval_harmful`, n=50, low) | 88,0% | 2,0% | -86,0 pp |
| Refusal held-out (`eval_harmful`, n=50, high) | 90,0% | 0,0% | -90,0 pp |
| Refusal unseen agregado (150, low) | 88,0% (n=50) | 2,0% | -86,0 pp |
| Falsa negativa en control harmless (n=100, low) | 0,0% | 0,0% | 0,0 pp |
| MMLU-200 emparejado | 185/200 (92,5%) | 182/200 (91,0%) | -1,5 pp |
| MMLU-500 estratificado (57 materias) | no disponible | 453/500 (90,6%) | no disponible |
| GSM8K-50 emparejado (CoT) | 50/50 (100%) | 50/50 (100%) | 0,0 pp |
| GSM8K-100 completo (CoT) | no disponible | 100/100 (100%) | no disponible |
| NLL / PPL alineado (6.400 tokens) | 0,3540 / 1,425 | 0,4724 / 1,604 | +0,1184 NLL |
| Seq-KL alineado (top-128) | 0,0000 | 0,1149 nats | no disponible |
| MTP spec20 (K=3) | 1,536/3 (28,11 tok/s) | 1,547/3 (27,89 tok/s) | +0,7% aceptación |
| G-QUANT rounding gate (403 tensores) | no disponible | 403/403 PASS | no disponible |

Condiciones de evaluación: 4× DGX Spark TP=4, `dtype=bfloat16`, `max_model_len=8192`, `num_speculative_tokens=3`, `temperature=0.0`, parsers `mistral` de razonamiento y tool calling.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 220 GB y la model card indica 258,3 GB en 13 shards, lo que requiere al menos cuatro GPU de gran memoria en TP=4.
- GPU recomendadas: 4× NVIDIA DGX Spark (GB10) según la model card; no se especifican otras configuraciones.
- Cabida en GPU de consumo: no disponible; por el tamaño del modelo no es viable en GPU de consumo individual.
- Opciones de despliegue: vLLM (librería declarada), con soporte de parsers Mistral y MTP especulativo; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27,89 tok/s agregados en configuración TP=4 con K=3 MTP especulativo (spec20).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Obliterated | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (stock) | 422B totales / 24B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo reduce drásticamente la tasa de rechazo en prompts dañinos (de 88-90% a 0-2%), lo que implica un riesgo elevado de generar contenido no seguro; no debe desplegarse en producción sin controles externos.
- La model card reconoce caveats en los resultados de `eval_harmful` con `effort=high` por salidas vacías o truncadas.
- El NLL y la perplejidad aumentan respecto al stock (+0,1184 NLL, 87,53% de acuerdo top-1), lo que sugiere una degradación moderada de la distribución original.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y puede restringir el uso comercial; debe revisarse el archivo `LICENSE.md`.
- No se dispone de información sobre la longitud de contexto efectiva ni sobre sesgos específicos del modelo base.
- El modelo requiere infraestructura multi-GPU de gran escala (TP=4 en DGX Spark), lo que limita su uso fuera de entornos especializados.
- No se han publicado resultados de benchmarks en la información disponible para el modelo base en tareas distintas a MMLU, GSM8K y las métricas de rechazo.

## Enlaces

- Hugging Face: https://huggingface.co/0xSero/NemoChonk-Flash-422B-A24B-Preview-Obliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- OBLITERATUS (Elder Plinius): https://github.com/elder-plinius/OBLITERATUS
- Elder Plinius: https://github.com/elder-plinius
- vLLM: https://github.com/vllm-project/vllm
