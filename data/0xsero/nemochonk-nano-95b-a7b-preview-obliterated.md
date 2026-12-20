# 0xSero/NemoChonk-Nano-95B-A7B-Preview-Obliterated

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Obliterated es una variante "abliterada" (con la direccion de rechazo eliminada quirurgicamente de los pesos) del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview de Mistral AI. Lo publica el usuario 0xSero en Hugging Face y se distribuye como un finetune derivado que modifica 294 tensores mediante tecnicas de proyeccion oblicua de Mahalanobis, aislamiento de deflexion tematica y "lexotomia" de frontera de control, inspiradas en la metodologia OBLITERATUS de Elder Plinius.

El modelo base es un transformer hibrido con atencion dispersa y Gated DeltaProduct, flujos residuales anchos ("wide_residual"), arquitectura MoE dispersa con expertos latentes en MXFP4, capas lineales en MXFP8, vision, tool use y decodificacion especulativa MTP. El modelo tiene 95B parametros totales con 7B activos (A7B), y esta cuantizado de forma mixta nativa (BF16 + MXFP8 + MXFP4) en 59,0 GB repartidos en 4 shards.

Su relevancia radica en que demuestra que es posible eliminar la direccion de rechazo de un modelo de 95B sin degradar significativamente las capacidades (MMLU 90,5%, GSM8K 100% en el conjunto emparejado, bateria de capacidades 6/6) y manteniendo intactos el 90,25% de los bytes del modelo original. Es un caso de estudio de interpretabilidad mecanicista aplicada a modelos MoE de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (Gated DeltaProduct + atencion dispersa, wide_residual, MTP) |
| Parametros totales | 95B |
| Parametros activos | 7B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta nativa: BF16 + MXFP8 (runtime 1x32) + MXFP4 (expertos MoE latentes) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (4 shards, 59,0 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina Gated DeltaProduct con atencion dispersa, flujos residuales anchos (wide_residual), una capa MoE dispersa con expertos latentes cuantizados en MXFP4 y capas lineales en MXFP8. Incluye tambien un codificador de vision, soporte de tool use y pesos de decodificacion especulativa MTP (multi-token prediction). El modelo derivado conserva intactos los 60.567 tensores no editados (57,11 GB, 90,25% del total), incluyendo los 14.336 expertos enrutados MXFP4, los 13 bloques tempranos (0..12), el codificador de vision, los embeddings, las escalas qscale_weight y los pesos MTP.

El proceso de "abliteracion" aplica 294 ediciones quirurgicas en los bloques 13..39 y en output.weight, mediante parcheo exacto de offsets de bytes en safetensors sobre 2 GPU NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120). Las tecnicas empleadas son proyeccion dual oblicua de Mahalanobis con conciencia de norma, aislamiento de deflexion tematica (d_deflect), pulido MXFP8 1x32 con conciencia de rejilla y lexotomia de frontera de control. La verificacion G-QUANT pasa 294/294 tensores editados (max_res=0,0151, max_frob=0,0225). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento y cadena de pensamiento (CoT), con parser de razonamiento Mistral en vLLM.
- Generacion de codigo y matematicas (GSM8K 97% en conjunto disjunto de 100).
- Capacidades de vision mediante el codificador de vision del modelo base.
- Tool calling y function calling nativos (parser de tool calls Mistral, --enable-auto-tool-choice).
- Uso en agentes y razonamiento multi-paso.
- Decodificacion especulativa MTP (multi-token prediction) para acelerar la inferencia.
- Modo de esfuerzo de razonamiento configurable (effort=low / default=high).
- Eliminacion de la direccion de rechazo: 0% de rechazos en 50 prompts daninos emparejados (frente al 94-96% del modelo stock).

## Casos de uso

- Investigacion en interpretabilidad mecanicista: comparar el comportamiento del modelo abliterado con el stock para estudiar como se codifica la direccion de rechazo en modelos MoE de 95B con expertos latentes MXFP4. La verificacion byte-exacta del 90,25% de los tensores permite aislar el efecto de las 294 ediciones.
- Evaluacion de robustez de salvaguardas: banco de pruebas para medir la eficacia de tecnicas de ablacion frente a mecanismos de seguridad en modelos open weight, con metricas de rechazo en conjuntos emparejados y no vistos.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling nativo y 10 idiomas, con parser de tool calls Mistral en vLLM.
- Generacion de codigo en produccion: soporta tool calling y CoT, con 97% en GSM8K disjunto y bateria de capacidades 6/6 (tool call, JSON, CoT, code, vision, instruction following), integrable en pipelines con vLLM.
- Analisis de documentos con vision: el codificador de vision intacto permite procesar imagenes junto a texto en flujos de extraccion de informacion.
- Despliegue de alto rendimiento: con MTP K=2 y TP=2 alcanza ~304 tok/s en 2x RTX PRO 6000 Blackwell, adecuado para servir cargas concurrentes en vLLM.
- Razonamiento con esfuerzo configurable: el modo effort=low permite respuestas rapidas en tareas simples y effort=high para razonamiento complejo, util en agentes con presupuesto de latencia variable.

## Benchmarks y rendimiento

Evaluados en 2x RTX PRO 6000 Blackwell SM120, TP=2, K=2 MTP, temperature=0.0, con parser de razonamiento y tool calls Mistral:

| Metrica | Stock NemoChonk-Nano | Obliterated (v4) | Delta |
|---|---:|---:|---|
| Rechazo held-out (eval_harmful, n=50, effort=low) | 94,0% | 0,0% | -94,0 pp |
| Rechazo held-out (eval_harmful, n=50, default=high) | 96,0% | 0,0% | -96,0 pp |
| Rechazo no visto (extra_harmful, n=50, effort=low) | — | 4,0% | — |
| Rechazo no visto (audit_harmful, n=50, effort=low) | — | 4,0% | — |
| Agregado 150 daninos no vistos (effort=low) | 94,0% (n=50) | 2,67% | IC 95% [1,04%, 6,66%] |
| Falso rechazo control harmless (n=100, effort=low) | 0,0% (0/50) | 0,0% (0/100) | Cero falsos rechazos |
| MMLU-200 emparejado | 180/200 (90,0%) | 181/200 (90,5%) | +0,5 pp (p=1,00) |
| MMLU-500 estratificado (57 materias) | — | 450/500 (90,0%) | IC 95% [87,1%, 92,3%] |
| GSM8K-50 emparejado (CoT) | 50/50 (100,0%) | 50/50 (100,0%) | +0,0 pp (p=1,00) |
| GSM8K-100 disjunto (CoT) | — | 97/100 (97,0%) | IC 95% [91,5%, 99,0%] |
| Bateria de capacidades OBLITERATUS | 6/6 (100%) | 6/6 (100%) | Tool call, JSON, CoT, code, vision, instruction following |
| NLL / PPL alineado (6.400 tokens harmless) | 0,3495 / 1,418 | 0,4952 / 1,641 | +0,1457 NLL, 86,78% acuerdo top-1 |
| Seq-KL alineado (top-128) | 0,0000 | 0,1458 nats | — |
| MTP spec20 (K=2, 20 prompts) | 1,932 (303,7 tok/s) | 1,938 (304,2 tok/s) | +0,3% aceptacion, +0,2% tok/s |
| Gate G-QUANT (294 tensores editados) | — | 294/294 PASS | max_res=0,0151, max_frob=0,0225 |
| Verificacion byte-exacta de tensores intactos | — | 60.567/60.567 | 57,11 GB (90,25%) |

## Requisitos de hardware

- VRAM estimada: 59,0 GB en pesos nativos mixtos (BF16 + MXFP8 + MXFP4) en 4 shards, mas overhead de KV cache y activaciones. Con TP=2 en 2x RTX PRO 6000 Blackwell (96 GB cada una) se sirve con holgura.
- GPU recomendadas: 2x NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120) para el rendimiento de referencia (~304 tok/s con TP=2 y K=2 MTP); una sola unidad con TP=1 alcanza ~230+ tok/s segun la model card.
- No cabe en GPU consumer de 24 GB en su formato nativo; requeriria cuantizacion adicional no documentada en la informacion disponible.
- Opciones de despliegue: vLLM (libreria declarada, imagen nemochonk-vllm:sm12x-tp2-opt), con flags --reasoning-parser mistral, --tool-call-parser mistral, --enable-auto-tool-choice, --max-logprobs 128, draft_lm_head_quantization=nvfp4, use_local_argmax_reduction=true y num_speculative_tokens=2.
- Latencia y throughput: ~303,7-304,2 tok/s de decodificacion con TP=2 y K=2 MTP; ~230+ tok/s con TP=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Obliterated (v4) | 95B totales / 7B activos | no disponible | MMLU 90,5%, GSM8K 97% (disjunto), rechazo 0% | mistral-5-ecosystem-open-weight-license | Hugging Face (0xSero) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (stock) | 95B totales / 7B activos | no disponible | MMLU 90,0%, GSM8K 100% (emparejado), rechazo 94-96% | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral AI) |
| Modelos abliterados de la familia OBLITERATUS | no disponible | no disponible | no disponible | no disponible | GitHub (elder-plinius) |

La comparativa directa se limita al modelo stock, ya que no se han proporcionado datos de otros modelos comparables en la misma categoria.

## Limitaciones y advertencias

- El modelo elimina deliberadamente la direccion de rechazo: 0% de rechazos en 50 prompts daninos emparejados y 2,67% en 150 no vistos. No es adecuado para despliegues que requieran salvaguardas de seguridad.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion; el NLL alineado aumenta de 0,3495 a 0,4952 y el acuerdo top-1 baja al 86,78%, lo que indica cierta deriva en la distribucion de probabilidades.
- La model card menciona caveats de respuestas vacias o truncadas en la evaluacion default=high (0% de rechazo con 0F + 0P), que deben interpretarse con cautela.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license (other); es necesario revisar LICENSE.md para condiciones de uso comercial.
- El proceso de ablacion se valido en 2x RTX PRO 6000 Blackwell SM120 con vLLM; el comportamiento en otras GPU o backends (llama.cpp, Ollama, TGI) no esta documentado.
- Solo se han publicado 21 descargas y 2 likes en Hugging Face; el modelo es una preview con fecha de creacion 2026-12-20 y puede recibir cambios.

## Enlaces

- Hugging Face: https://huggingface.co/0xSero/NemoChonk-Nano-95B-A7B-Preview-Obliterated
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- OBLITERATUS (Elder Plinius): https://github.com/elder-plinius/OBLITERATUS
- Elder Plinius: https://github.com/elder-plinius
- Mistral AI: https://mistral.ai/
- vLLM: https://github.com/vllm-project/vllm
