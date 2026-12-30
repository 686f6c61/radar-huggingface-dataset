# IteraCompute/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-MXFP4

## Resumen

Uni-Merge-Qwen3.5-9B-DomainMix-16in1-MXFP4 es la version cuantizada en OCP MXFP4 del modelo multimodal Uni-Merge-Qwen3.5-9B-DomainMix-16in1, publicado por IteraCompute. El modelo base es un merge de Qwen/Qwen3.5-9B con 16 especialistas de dominio, lo que da lugar a un modelo de 9 B de parametros con capacidades de vision y lenguaje (pipeline image-text-to-text) y licencia Apache 2.0.

La relevancia de esta version concreta esta en la cuantizacion: aplica el formato OCP MXFP4 (E2M1, group size 32, exponente compartido E8M0 en uint8 elegido mediante busqueda MSE de tres candidatos) sobre las matrices lineales del decodificador, reduciendo el artefacto de 17,98 GiB en BF16 a 8,53 GiB (-52,6 %). Mantiene en BF16 protegido el codificador visual, los tensores de decodificacion especulativa (mtp.*), las puertas de estado de DeltaNet, los embeddings, el lm_head y todas las normalizaciones.

El resultado es un modelo multimodal de 9 B desplegable en una unica GPU de 12-16 GB, con soporte en vLLM sobre Blackwell (SM100+), Ampere/Ada/Hopper (via Marlin W4A16) y AMD ROCm. La release se publico el 30 de diciembre de 2026 y, en el momento de la consulta, cuenta con 0 descargas y 0 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido DeltaNet + atencion completa (3 capas descritas como 32 capas hibridas) con codificador visual y cabezas MTP |
| Parametros totales | 9 B (segun el nombre del modelo y el modelo base Qwen3.5-9B; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (max-model-len usado en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, group size 32, escala E8M0 en uint8); 200 matrices lineales cuantizadas, resto en BF16 |
| Idiomas soportados | en, zh, fr, th; etiqueta multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (2 shards, 8,53 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-9B combinada mediante merging con 16 especialistas de dominio. La torre de lenguaje usa un diseno hibrido de DeltaNet (atencion lineal con estado recurrente y convolucion) y capas de atencion completa, distribuidas en 32 capas. Se incluyen un codificador visual (`model.visual.*`, 27 bloques) con su modulo merger para entrada de imagenes, y 15 tensores `mtp.*` correspondientes a cabezas de decodificacion especulativa multi-token, lo que permite acelerar la inferencia con speculative decoding.

La cuantizacion MXFP4 de IteraCompute afecta solo a 200 matrices lineales del decodificador (3,42 GiB empaquetados). El resto del modelo permanece en BF16 (5,11 GiB), incluyendo el codificador visual, los tensores MTP, las puertas de estado de DeltaNet (A_log, conv1d, dt_bias, in_proj_a, in_proj_b), embed_tokens, lm_head y todas las normalizaciones. El autor reporta un SQNR medio de reconstruccion de pesos de 18,932 dB (minimo 18,22 dB, RMSE equivalente 11,31 %) medido sobre 975 tensores de salida frente a la revision 1a1982b9 del modelo upstream. Se verifico integridad con SHA256SUMS y ausencia de NaN/Inf.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, ni sobre si el modelo base empleo RLHF/DPO, ya que la model card no incluye esos detalles.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) gracias al codificador visual protegido en BF16.
- Capacidad multimodal: el codificador visual se conserva en precision completa, evitando degradacion en tareas de vision.
- Decodificacion especulativa mediante 15 tensores MTP (`mtp.*`), orientada a reducir latencia en produccion.
- Soporte multilingue en ingles, chino, frances y tailandes, con etiqueta multilingual.
- Despliegue con vLLM >= 0.8.5 y transformers >= 4.51.0 usando compressed-tensors.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se menciona soporte explicito de tool calling ni de agentes en la model card.

## Casos de uso

- Despliegue multimodal en GPU de consumo: el modelo cabe en una unica GPU de 12-16 GB (RTX o ROCm) gracias a la compresion a 8,53 GiB, lo que permite ejecutar vision y lenguaje localmente sin necesitar A100/H100.
- Atencion al cliente con imagenes: conversaciones multi-turno con hasta 32 768 tokens de contexto en las que el usuario envia capturas, documentos o fotos y el modelo responde; el codificador visual en BF16 evita perdida de calidad en la interpretacion de imagenes.
- Analisis documental con OCR asistido: combinar el pipeline image-text-to-text con prompts en ingles o chino para extraer informacion estructurada de facturas, tickets o formularios.
- Servidores de inferencia con vLLM: el formato compressed-tensors es soportado por vLLM >= 0.8.5, lo que permite servir el modelo mediante `vllm serve` con gestion de memoria configurable (`--gpu-memory-utilization 0.90`).
- Despliegue en AMD ROCm: el tag `rocm` indica soporte oficial de IteraCompute para GPUs AMD, util en granjas mixtas o entornos con presupuesto de hardware AMD.
- Aceleracion de latencia con speculative decoding: los tensores MTP en BF16 permiten activar decodificacion especulativa multi-token para reducir la latencia por token en aplicaciones interactivas.
- Aplicaciones multilingues en frances y tailandes: el modelo declara cobertura de estos idiomas, util para mercados regionales donde otros modelos open-weight tienen poca calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye resultados de MMLU, HumanEval, GSM8K ni otros benchmarks, y el bloque model-index aparece con `results: []`.

En su lugar, el autor publica telemetria de cuantizacion:

| Metrica | BF16 upstream | MXFP4 IteraCompute |
|---|---|---|
| Tamano del artefacto | 17,98 GiB (5 shards) | 8,53 GiB (2 shards), -52,6 % |
| SQNR medio de reconstruccion | referencia | 18,932 dB (min. 18,22 dB, RMSE 11,31 %) |
| Matrices cuantizadas | 0 | 200 (3,42 GiB empaquetados) |
| Tensores protegidos en BF16 | todos | 5,11 GiB |
| GPU minima | 1x 24 GB | 1x 12-16 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: 8,53 GiB de pesos mas overhead de activaciones y cache KV; con contexto de 32 768 y `--gpu-memory-utilization 0.90` cabe en 12-16 GB.
- GPU recomendadas: NVIDIA Blackwell (SM100+ con ejecucion nativa FP4), Ampere/Ada/Hopper mediante Marlin W4A16 (A100, H100, RTX 4090, RTX 3090), y GPUs AMD con ROCm.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070 Ti 12 GB, RTX 4070 Super/Ti 16 GB, RTX 4080/4090 16-24 GB, y tarjetas AMD equivalentes.
- Opciones de despliegue: vLLM >= 0.8.5 con `compressed-tensors`, transformers >= 4.51.0; el autor solo documenta vLLM en la model card.
- Latencia y throughput: no disponibles. El modelo incluye tensores MTP para speculative decoding, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-MXFP4 | 9 B | 32 768 (documentado en ejemplo vLLM) | OCP MXFP4 + BF16 protegido | Apache 2.0 | Hugging Face |
| inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1 | 9 B | no disponible en la informacion | BF16 (17,98 GiB) | Apache 2.0 | Hugging Face |
| IteraCompute/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-NVFP4 | 9 B | no disponible en la informacion | NVFP4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | 9 B | no disponible en la informacion | BF16 (base) | no disponible en la informacion | Hugging Face |

La alternativa mas directa es la version NVFP4 del mismo autor, que ofrece una cuantizacion equivalente orientada a hardware NVIDIA FP4; la MXFP4 es la opcion orientada a cross-vendor (NVIDIA y AMD ROCm). El modelo upstream BF16 de inclusionAI comparte pesos sin cuantizar y requiere al menos 24 GB en una sola GPU.

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce un error de reconstruccion de pesos de 18,932 dB de SQNR medio (RMSE equivalente 11,31 %), lo que puede degradar tareas numericas o de razonamiento fino respecto al modelo BF16 original.
- No se han publicado benchmarks de calidad tras la cuantizacion; no es posible verificar el impacto real en MMLU, HumanEval u otras tareas.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- La cobertura de idiomas declarada es limitada (en, zh, fr, th); el castellano no aparece en la lista de idiomas soportados.
- El tag `8-bit` presente en los metadatos de Hugging Face no coincide con la cuantizacion MXFP4 (4 bits de datos mas escala E8M0); debe usarse el detalle de la model card y no el tag.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, heredada del modelo upstream.
- El modelo requiere vLLM >= 0.8.5 y transformers >= 4.51.0; versiones anteriores pueden no cargar el formato compressed-tensors.
- El modelo se publico el 30 de diciembre de 2026 con 0 descargas y 0 likes; el ecosistema de validacion comunitaria es inexistente en el momento de la consulta.
- El tag `region:us` y el estado experimental no impiden el uso, pero aconsejan verificar la integridad con SHA256SUMS antes de desplegar en produccion.
- La ventana de contexto de 32 768 corresponde al ejemplo de despliegue documentado; no se garantiza que el modelo upstream soporte contextos mayores con la misma calidad.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-MXFP4
- Modelo upstream: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-9B-DomainMix-16in1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante NVFP4: https://huggingface.co/IteraCompute/Uni-Merge-Qwen3.5-9B-DomainMix-16in1-NVFP4
- Coleccion IteraCompute de cuantizaciones FP4/FP8: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-171-models-6b17b7402d966c3919ccd775
- Repositorio compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/51_colab_uni_merge_qwen3_5_9b_domainmix_16in1_nvfp4_mxfp4.ipynb
- Plataforma API de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- IteraBot Desktop en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
