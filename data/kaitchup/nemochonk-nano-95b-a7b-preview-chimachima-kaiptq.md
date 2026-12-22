# kaitchup/NemoChonk-Nano-95B-A7B-Preview-chimachima-kaiPTQ

## Resumen

NemoChonk-Nano-95B-A7B-Preview-chimachima-kaiPTQ es una cuantización de 29,5 GB de VRAM del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview), publicada por el usuario kaitchup. Se distribuye como un único fichero GGUF de 31,1 GB pensado para ejecutarse con el runtime kaiLLM, y no es compatible con llama.cpp. El modelo base es un MoE de Mistral AI con 95B de parámetros totales y 7B activos por token, según su nomenclatura; los metadatos del Hub reportan 29.802.676.959 parámetros en los pesos.

La relevancia de esta ficha radica en que demuestra una técnica de cuantización específica para MoE: cuantización trellis por experto (kaiPTQ) sobre los expertos, manteniendo en alta precisión las capas de atención, los expertos compartidos y los embeddings de tokens. El embedding de 1,61 GB se mantiene en RAM del sistema en lugar de en VRAM, lo que permite ajustar el peso del modelo a una GPU de 32 GB o a dos GPU de 24 GB con reparto.

El autor publica métricas de fidelidad frente al modelo oficial (KL@10 y EAR@10 en varios dominios) y GPQA Diamond, comparándolas con otras cuantizaciones públicas (Unsloth, ggml-org MXFP4). La licencia es la Mistral 5 Ecosystem Open-Weight License, con atribución a Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según el modelo base Mistral 5 Nano Preview; detalles internos no disponibles) |
| Parametros totales | 95B (nomenclatura del modelo base); 29.802.676.959 parámetros reportados en metadatos del Hub |
| Parametros activos | 7B (según nomenclatura A7B) |
| Longitud de contexto | 262.144 tokens (indicado en el comando de servicio con `--max-model-len 262144`) |
| Tipos de cuantizacion | GGUF con cuantización trellis por experto (kaiPTQ) en expertos MoE; atención, expertos compartidos y embeddings en alta precisión |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (Attribution: 2026 - Mistral) |
| Formato de pesos | GGUF (fichero único, 31,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) de Mistral AI, con 95B de parámetros totales y aproximadamente 7B activos por token. Esta ficha corresponde a una cuantización post-entrenamiento (PTQ) realizada por kaitchup: los expertos MoE se comprimen con cuantización trellis por experto (kaiPTQ), mientras que las capas de atención, los expertos compartidos y los embeddings de tokens se mantienen en alta precisión. El resultado es un único GGUF de 31,1 GB cuyo peso en VRAM es de 29,5 GB, con el embedding de tokens (1,61 GB) fijado en RAM del sistema.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones de arquitectura específicas del modelo base más allá de su naturaleza MoE. La cuantización se apoya en métodos citados por el autor: SLQ (para la métrica EAR), YAQA y QTIP, referenciados en los papers incluidos en los enlaces.

## Capacidades

- Generación de texto en inglés y otros idiomas no especificados (idiomas no disponibles en la ficha).
- Razonamiento de largo alcance y modo de razonamiento configurable (`reasoning_effort="high"` en las evaluaciones, con parser de razonamiento de Mistral).
- Generación de código, incluyendo código 3D (evaluado en el dominio `voxel-dev`).
- Soporte de tool calling y function calling, con parser de tool calls de Mistral y `--enable-auto-tool-choice` en el comando de servicio.
- Capacidades de agente y razonamiento multi-paso (implícitas en el soporte de tool calling y en el modo de razonamiento).
- Contexto largo de hasta 262.144 tokens.
- No se mencionan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales largos y documentación de referencia en la misma ventana sin truncar.
- Generación de código en producción: el soporte de tool calling y el parser de Mistral permiten integrarlo en pipelines de CI/CD para generar parches, revisar código o invocar herramientas externas de forma estructurada.
- Agentes autónomos multi-paso: con function calling y razonamiento de largo alcance, puede orquestar tareas que requieran varias llamadas a herramientas y mantener el estado en contexto largo.
- Razonamiento científico y técnico: los resultados de GPQA Diamond (89,4% en esta cuantización frente al 91,4% del oficial) lo hacen adecuado para preguntas de nivel experto en dominios STEM.
- Generación de código 3D y activos voxel: el autor evalúa específicamente el dominio `voxel-dev` con un EAR@10 del 95,07%, lo que indica utilidad para pipelines de modelado 3D basado en código.
- Despliegue en una única GPU de 32 GB: al ocupar 29,5 GB de VRAM más 1,61 GB en RAM, cabe en GPU como la RTX 5090 o A6000, lo que facilita servir el modelo en infraestructura de gama alta de consumo o profesional.
- Evaluación de cuantizaciones: sirve como referencia para comparar técnicas de cuantización MoE (trellis por experto frente a IQ2 o MXFP4) en términos de fidelidad KL@10 y EAR@10.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al modelo oficial Mistral 5 Nano Preview en tres dominios: `hc2` (texto general), `hc2-L` (razonamiento largo y código) y `voxel-dev` (código 3D). KL@10 mide divergencia (menor es mejor) y EAR@10 mide fidelidad (mayor es mejor). Los tamaños de VRAM excluyen el embedding fijado en CPU.

| Checkpoint | VRAM (GB) | `hc2` KL@10 ↓ | `hc2` EAR@10 ↑ | `hc2-L` EAR@10 ↑ | `voxel-dev` EAR@10 ↑ | GPQA Diamond ↑ |
|---|---:|---:|---:|---:|---:|---:|
| chimachima 29.5 GB | 29.5 | 0.0393 | 93.69% | 93.53% | 95.07% | 89.4% |
| unsloth UD-IQ2_XXS | 26.3 | 0.1499 | 87.03% | 86.72% | 91.19% | 84.3% |
| unsloth UD-Q2_K_XL | 37.8 | 0.0366 | 93.67% | 93.52% | 95.70% | — |
| ggml-org MXFP4 | 52.5 | 0.0040 | 97.85% | 97.78% | 98.40% | 90.4% |
| Mistral 5 Nano Preview (Official) | — | — | — | — | — | 91.4% |

Diferencia pareada de GPQA Diamond frente al oficial (± 1 SE): chimachima 29.5 GB (−2,0 ± 1,9 pts), ggml-org MXFP4 (−1,0 ± 1,8 pts), unsloth UD-IQ2_XXS (−7,1 ± 2,4 pts). La evaluación de GPQA Diamond usa 198 preguntas, `reasoning_effort="high"` y contexto de 262k. Los GGUF con tensores MXFP4 se midieron con activaciones de 8 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: 29,5 GB de pesos en VRAM más 1,61 GB de embedding de tokens en RAM del sistema (total de fichero 31,1 GB).
- GPU recomendadas: una GPU con 32 GB o más (RTX 5090, A6000, A100 40 GB, H100) permite cargar todo el modelo en una sola tarjeta. En dos GPU de 24 GB (RTX 4090) el reparto es posible pero no está documentado por el autor.
- Cabe en GPU de consumo: sí, en tarjetas de 32 GB como la RTX 5090; no cabe en una RTX 4090 de 24 GB sin reparto entre varias GPU.
- Opciones de despliegue: exclusivamente kaiLLM con el plugin `vllm_gguf_plugin` y el formato de carga `mistral5_gguf` (comando de servicio documentado en la model card). No es compatible con llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (hc2 EAR@10) | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chimachima 29.5 GB (esta ficha) | 95B totales / 7B activos | 262.144 | 93,69% | 89,4% | Mistral 5 Ecosystem Open-Weight | GGUF para kaiLLM |
| unsloth UD-IQ2_XXS | 95B / 7B activos | no disponible | 87,03% | 84,3% | Mistral 5 Ecosystem Open-Weight | GGUF (llama.cpp) |
| unsloth UD-Q2_K_XL | 95B / 7B activos | no disponible | 93,67% | no disponible | Mistral 5 Ecosystem Open-Weight | GGUF (llama.cpp) |
| ggml-org MXFP4 | 95B / 7B activos | no disponible | 97,85% | 90,4% | Mistral 5 Ecosystem Open-Weight | GGUF (llama.cpp) |
| Mistral 5 Nano Preview (oficial) | 95B / 7B activos | 262.144 | referencia | 91,4% | Mistral 5 Ecosystem Open-Weight | Pesos originales |

La comparativa muestra que chimachima ofrece una fidelidad cercana a UD-Q2_K_XL con menos VRAM (29,5 GB frente a 37,8 GB) y muy superior a UD-IQ2_XXS, pero por debajo de ggml-org MXFP4, que requiere 52,5 GB. La principal diferencia operativa es la compatibilidad: chimachima solo funciona en kaiLLM, mientras que las alternativas son GGUFs estándar para llama.cpp.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona con llama.cpp; requiere kaiLLM y el plugin vllm_gguf_plugin con el formato `mistral5_gguf`.
- Pérdida de fidelidad frente al modelo oficial: KL@10 de 0,0393 y GPQA Diamond 2,0 puntos por debajo (dentro del margen de error de ± 1,9 pts), pero inferior a ggml-org MXFP4 en todos los dominios evaluados.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de tasas de alucinación para esta cuantización.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe más allá de lo que indique el modelo base.
- Sesgos: no se han publicado análisis de sesgos para esta cuantización ni para el modelo base en la información disponible.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License con atribución obligatoria (2026 - Mistral); deben revisarse las cláusulas de uso comercial en el fichero LICENSE.md antes de desplegar en producción.
- El embedding de tokens debe permanecer en RAM del sistema (1,61 GB), lo que añade un requisito de memoria host no reflejado en la VRAM.
- Los datos de benchmarks provienen del propio autor de la cuantización; la model card recomienda probar el modelo antes de confiar en las cifras.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/kaitchup/NemoChonk-Nano-95B-A7B-Preview-chimachima-kaiPTQ
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Guía de Mistral 5 en kaiLLM: https://github.com/the-kaitchup/kaiLLM/blob/main/docs/mistral5.md#serving-a-gguf
- Cuantizaciones Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Cuantizaciones ggml-org: https://huggingface.co/ggml-org/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Cuantizaciones Xylolabs: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Xylolabs GSQ-RCO: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- AtomicChat GGUF: https://huggingface.co/AtomicChat/NemoChonk-Nano-95B-A7B-GGUF
- Paper SLQ (métrica EAR): https://arxiv.org/abs/2605.02404
- Paper YAQA: https://arxiv.org/abs/2505.22988
- Paper QTIP: https://arxiv.org/abs/2406.11235
- Repositorio SLQ (IST-DASLab): https://github.com/IST-DASLab/SLQ
- Newsletter del autor: https://kaitchup.substack.com/subscribe
