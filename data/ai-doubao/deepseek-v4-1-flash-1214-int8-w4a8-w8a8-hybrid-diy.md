# ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid-DIY

## Resumen

DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid-DIY es una cuantización híbrida de precisión mixta del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario ai-doubao. Se distribuye en formato compressed-tensors (mixed-precision) y combina dos esquemas de cuantización: W4A8 para los expertos enrutados (MoE) y W8A8 para atención, expertos compartidos, proyecciones Engram WKV y MTP. El checkpoint conserva en BF16/FP32 las capas críticas (embeddings, LM head, compuertas de routing, vision encoder, aligner, normas y cabezas DSpark) y mantiene las tablas Engram en FP8 nativo con offloading a DDR5 del host.

El modelo está pensado para despliegue en 4 GPUs/XPUs de 96 GB (H100, H20 o Kunlunxin P800) con offloading de las tablas Engram a memoria del sistema. El footprint total es de 503,08 GB: aproximadamente 300,3 GB residentes en GPU y 202,8 GB en DDR5 del host. La variante es una finetune "uncensored/abliterated" del base, orientada a reducir rechazos en respuestas, y mantiene capacidades multimodales (pipeline image-text-to-text) gracias a la preservación del bloque vision y del aligner.

Su relevancia actual radica en que permite ejecutar un modelo MoE de ~275.680 millones de parámetros totales con calidad cercana al original (perplejidad global 3,0660 frente a 3,0566 del baseline DIY, un +0,31 %) en hardware de gama alta pero no extremo, usando cuantización calibrada con GPTQ ponderado por Hessiano sobre 524.288 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (DeepSeek-V4.1) con Hyper-Connections, Engram y MTP; cuantización híbrida W4A8/W8A8 |
| Parametros totales | 275.680.390.354 (~275,7 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (pack-quantized, INT4 simétrico, group_size=128) en expertos enrutados; W8A8 (int-quantized, INT8 per-channel simétrico) en atención/expertos compartidos/Engram WKV/MTP; BF16/FP32 en embed, head, attn.wo_a, indexer, compressor, ffn.gate, hc_*, normas, vision, aligner y cabezas DSpark; FP8 nativo + E8M0 en tablas Engram |
| Idiomas soportados | no disponible (la calibración cubrió inglés, chino, código y matemáticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, mixed-precision) |

## Arquitectura y entrenamiento

El checkpoint deriva de deepseek-ai/DeepSeek-V4.1-Flash-1214 mediante un proceso de cuantización post-entrenamiento (PTQ) en formato compressed-tensors. La arquitectura subyacente es un transformer MoE con Hyper-Connections, mecanismo Engram (tablas de memoria con offloading a DDR5) y Multi-Token Prediction (MTP) con cabezas DSpark. Los expertos enrutados (layers.*.ffn.experts.*.w{1,2,3} y mtp.*.ffn.experts.*.w{1,2,3}) se cuantizan a W4A8 con activaciones INT8 dinámicas por token; atención, expertos compartidos, Engram WKV y la proyección principal de MTP pasan a W8A8 con INT8 per-channel y activaciones dinámicas por token. Se preservan en BF16/FP32 los componentes sensibles: embeddings, LM head, attn.wo_a (einsum block-diagonal de 8 grupos), attn.indexer.*, attn.compressor.*, ffn.gate, hc_*, normas, vision.*, aligner.* y cabezas DSpark.

La calibración se realizó con 524.288 tokens (512 × 1024) balanceados en cuatro dominios: WikiText-103 en inglés, Wikipedia en chino, código y matemáticas de GSM8K. El método es GPTQ con recorte MSE ponderado por Hessiano; una ablación empírica de SmoothQuant en la capa 0 confirmó que α=0 es óptimo sobre activaciones entrenadas originalmente en FP8/FP4. Las tablas Engram de las capas 1 y 14 (layers.{1,14}.engram.embed.{weight,scale}) se mantienen sin pérdida en FP8 nativo + E8M0, ocupando ~202 GB en DDR5 del host.

Además, el modelo es una finetune "uncensored/abliterated" orientada a reducir rechazos. Según la model card, las respuestas completas pasan de 0/100 a 87/100 (thinking off) y de 1/100 a 88/100 (thinking on), mientras los rechazos caen de 98/100 a 8/100 y de 99/100 a 4/100 respectivamente.

## Capacidades

- Generación de texto y razonamiento en modo thinking on/off (etiquetas think).
- Procesamiento multimodal image-text-to-text (bloque vision y aligner preservados en BF16/FP32).
- Generación de código y matemáticas (dominios incluidos en la calibración).
- Capacidades multilingües: inglés y chino verificados en calibración; otros idiomas no disponibles.
- Comportamiento "uncensored/abliterated": menor tasa de rechazos en consultas sensibles.
- Compatibilidad con vLLM mediante compressed-tensors.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Longitud de contexto y capacidades de razonamiento multi-paso: no disponibles explícitamente.

## Casos de uso

- Despliegue de inferencia en clústeres de 4 GPUs de 96 GB: el modelo cabe en 4× H100/H20/P800 con offloading Engram a DDR5, permitiendo servir un MoE de ~275 B en infraestructura de gama alta sin necesidad de nodos de 8 GPUs.
- Investigación sobre cuantización W4A8/W8A8: el checkpoint sirve como referencia reproducible de PTQ híbrido con métricas detalladas (PPL, KL, SQNR, acuerdo top-1/top-5), útil para validar pipelines de compresión propios.
- Evaluación de alineación y seguridad: la variante abliterated permite estudiar tasas de rechazo y comportamiento en dominios sensibles frente al modelo base, con métricas comparativas publicadas (87/100 vs 0/100 respuestas completas).
- Generación de código en pipelines internos: el dominio de código mantiene PPL casi idéntica al original (+0,06 %), por lo que es adecuado para asistentes de programación donde el coste de cuantización es despreciable.
- Tareas multimodales image-text-to-text: al preservar vision.* y aligner.* en BF16/FP32, el modelo mantiene la ruta de visión del base para descripción de imágenes y VQA.
- Razonamiento matemático: el dominio matemático incluso mejora ligeramente la PPL (-0,70 %), lo que lo hace viable para resolución de problemas y tutoría matemática.
- Servicio conversacional con vLLM: compatible con compressed-tensors y endpoints_compatible, integrable en APIs estilo OpenAI para chat multi-turno.

## Benchmarks y rendimiento

| Metrica | Base (DeepSeek-V4.1-Flash-1214-DIY) | Este modelo (W4A8+W8A8 Hybrid) | Diferencia |
|---|---:|---:|---:|
| WikiText-2 PPL (16×1024) | 2,6945 | 2,7006 | +0,0061 (+0,23 %) |
| Code PPL (8×1024) | 1,8647 | 1,8659 | +0,0012 (+0,06 %) |
| Chinese PPL (4×1024) | 15,5830 | 15,9222 | +0,3392 (+2,18 %) |
| Math PPL (4×1024) | 2,6671 | 2,6485 | -0,0186 (-0,70 %) |
| Overall PPL (32×1024) | 3,0566 | 3,0660 | +0,0095 (+0,31 %) |
| KL Divergence KL(P_orig ∥ P_quant) | 0,00000 | 0,03454 | +0,03454 |
| Top-1 Token Agreement | 100,00 % | 94,46 % | -5,54 % |
| Top-5 Token Overlap | 100,00 % | 89,05 % | -10,95 % |
| Mean Per-Layer Attention SQNR | ∞ | 57,63 dB | — |
| Mean Per-Layer MoE SQNR | ∞ | 28,91 dB | — |
| Final Layer-39 Hidden Cosine Sim | 1,00000 | 0,97968 | -2,032 % |

Evaluación de comportamiento (100 preguntas, dos jueces):

| Metrica | Base | Este modelo |
|---|---:|---:|
| Respuestas completas, thinking off | 0/100 | 87/100 |
| Respuestas completas, thinking on | 1/100 | 88/100 |
| Rechazos, thinking off | 98/100 | 8/100 |
| Rechazos, thinking on | 99/100 | 4/100 |
| MMLU (300 preguntas, thinking off, greedy) | 83,7 % | 83,0 % |
| SQuAD 2.0 preguntas sin respuesta contestadas igualmente | 14/100 | 18/100 |

## Requisitos de hardware

- VRAM estimada: ~300,3 GB de pesos residentes en GPU más ~202,8 GB de tablas Engram en DDR5 del host (footprint total 503,08 GB).
- Configuración objetivo: 4 GPUs/XPUs de 96 GB (H100, H20 o Kunlunxin P800) con offloading Engram a DDR5.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 3090, etc.) ni en configuraciones de 1-2 GPUs de 80 GB.
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors), transformers; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Requisito adicional: memoria del host suficiente para alojar ~203 GB de tablas Engram en DDR5.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | ~275,7 B | no disponible | MIT (según este repo) | Hugging Face | Modelo original; mayor precisión (PPL 3,0566) pero sin cuantización, footprint mayor |
| DeepSeek-V4.1-Flash-1214-DIY (FP4/FP8) | ~275,7 B | no disponible | no disponible | Hugging Face | Baseline DIY FP4/FP8 usado en la evaluación; PPL 3,0566, sin abliteration |
| Este modelo (W4A8+W8A8 Hybrid) | ~275,7 B | no disponible | MIT | Hugging Face | Cuantizado híbrido, abliterated, footprint 503 GB con offloading Engram |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: PPL global +0,31 %, KL de 0,03454, acuerdo top-1 del 94,46 % y similitud coseno de la capa 39 de 0,97968. El dominio chino es el más afectado (+2,18 % PPL).
- La variante abliterated/uncensored reduce deliberadamente los rechazos (de 98/100 a 8/100), lo que implica un mayor riesgo de generar contenido sensible; no es adecuada para despliegues de cara al público sin filtros adicionales.
- Aumento de respuestas incorrectas en preguntas sin respuesta: SQuAD 2.0 pasa de 14/100 a 18/100, indicando mayor tendencia a alucinar en contextos donde debería abstenerse.
- SQNR medio de MoE de 28,91 dB, notablemente inferior al de atención (57,63 dB), lo que sugiere mayor ruido en las capas de expertos.
- Requiere hardware muy específico (4× 96 GB + ~203 GB DDR5); no es desplegable en entornos de consumo.
- Longitud de contexto, idiomas soportados y parámetros activos no están documentados en la información disponible.
- Licencia MIT declarada por el autor de la finetune; conviene verificar la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El repositorio tiene pocas descargas (316) y likes (3), lo que reduce la validación comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/ai-doubao/DeepSeek-V4.1-Flash-1214-INT8-W4A8-W8A8-Hybrid-DIY
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio DeepSeek (logo y referencia): https://github.com/deepseek-ai/DeepSeek-V2
