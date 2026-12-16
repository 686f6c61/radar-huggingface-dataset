# IteraCompute/Qwen4-35B-A3B-Unbound-NVFP4

## Resumen

Qwen4-35B-A3B-Unbound-NVFP4 es una cuantización mixta publicada por IteraCompute del modelo base nokeepai/Qwen4-35B-A3B-Unbound, un modelo MoE multimodal de la familia Qwen4 con arquitectura `Qwen4MoeForConditionalGeneration`. El objetivo de esta build es reducir el peso en GPU lo suficiente para servir el modelo en una única GPU de 32 GB (RTX 5090) mediante vLLM, comprimiendo los expertos enrutados `FusedMoE` a NVFP4 (W4A16, `group_size=16`) y la tabla Per-Layer Embedding (PLE) a FP8-E4M3, mientras se mantienen en BF16 nativo los subsistemas sensibles (atención lineal Gated DeltaNet, atención dispersa QSA, expertos compartidos, routers, encoder de visión, embeddings y cabezales de decodificación especulativa).

El resultado declarado por el autor es de 24,57 GiB de pesos residentes en GPU y 43,64 GiB de disco total, frente a 105,84 GiB del checkpoint BF16 upstream, con un SQNR medio de 20,476 dB. El modelo base reporta 81,3 % en MMLU, 94 % en BFCL tool-calling y 40/40 en recuperación RULER a 32K. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal `Qwen4MoeForConditionalGeneration`: 30 capas Gated DeltaNet (atención lineal) + 10 capas QSA de atención dispersa con indexer, más encoder de visión |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado en la información disponible) |
| Parametros activos | 3B (según el nombre del modelo; recuento no verificado en la información disponible) |
| Longitud de contexto | No disponible de forma explícita; se menciona recuperación RULER a 32K |
| Tipos de cuantizacion | NVFP4 E2M1 (W4A16, `group_size=16`) con escalas FP8-E4M3 por bloque y `weight_global_scale` FP32 por experto en los expertos `FusedMoE`; FP8-E4M3 en la tabla PLE; BF16 nativo en el resto de subsistemas; formato `compressed-tensors` |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), librería vLLM |

## Arquitectura y entrenamiento

El modelo base combina 40 capas: 30 capas de Gated DeltaNet (atención lineal recurrente) y 10 capas de QSA (atención dispersa con indexer), lo que da un híbrido entre atención lineal y atención dispersa pensado para contexto largo y eficiencia en inferencia. El bloque MoE consta de 40 capas con 256 expertos enrutados por capa (80 stacks 3D `FusedMoE`, 20.480 slices de experto en total entre `gate_up_proj` y `down_proj`), además de 40 expertos compartidos y routers `mlp.gate`/`shared_expert_gate`. Incluye 333 tensores de encoder de visión, 248K de `embed_tokens` + `lm_head`, 31 tensores `mtp.*` de decodificación especulativa y una tabla PLE de 128 shards.

La cuantización de IteraCompute aplica NVFP4 únicamente a los expertos enrutados (`targets: ["FusedMoE"]`) y deja intacto en BF16 todo lo demás (`ignore: ["re:^(?!.*experts).*$", "lm_head"]`). El checkpoint se construyó desde el commit fijado `51d1db697eb4613ba5aa478d485f0df0feb06190` con verificación estructural previa, `SHA256SUMS` y `quantization-run.json`. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento, con MMLU de 81,3 % reportado en el modelo base.
- Tool calling / function calling: 94 % de llamadas exactas en BFCL según el autor.
- Capacidades multimodales: el checkpoint conserva el encoder de visión (`model.visual.*`) en BF16.
- Contexto largo: recuperación RULER 32K de 40/40 según el autor.
- Decodificación especulativa mediante los tensores `mtp.*` preservados en BF16.
- Multilingüe con inglés, chino y otros idiomas; el modelo base reduce el script drift multilingüe un 87 % respecto a la versión anterior (18 vs 136 respuestas marcadas de 408).
- Modo de razonamiento: la model card no detalla etiquetas think ni modo thinking explícito.
- Reducción de rechazos: unboundBench pasa de 37,0 % a 0,2 % de rechazos en el modelo base.

## Casos de uso

- Asistente de código con tool calling en local: el modelo mantiene routers, expertos compartidos y capas de atención en BF16, lo que preserva la precisión de las llamadas a herramientas (94 % BFCL) mientras cabe en una RTX 5090 de 32 GB.
- Agentes multi-paso sobre documentos largos: la combinación de 30 capas Gated DeltaNet y 10 capas QSA con recuperación RULER 32K de 40/40 permite mantener estado recurrente y recuperar información en ventanas de 32K tokens.
- Atención al cliente multilingüe: soporte de inglés, chino y multilingüe con reducción del script drift del 87 %, adecuado para conversaciones multi-turno en varios idiomas.
- Análisis de documentos con visión: el encoder de visión en BF16 permite procesar imágenes y documentos escaneados junto con texto en el mismo pipeline.
- Despliegue en estación de trabajo con una sola GPU: el offload de la tabla PLE a RAM o NVMe mediante `--engram-config '{"disk_offload":true}'` en vLLM deja 24,57 GiB de pesos en GPU, viable en una RTX 5090.
- Generación aumentada con decodificación especulativa: los 31 tensores `mtp.*` en BF16 permiten usar speculative decoding en vLLM para reducir latencia en producción.
- Evaluación de cuantizaciones: el repositorio incluye `SHA256SUMS`, `quantization-run.json` y un notebook de Colab en el repo `IteraCompute/qwen4-35b-a3b-quant`, útil para reproducir y comparar frente a la variante MXFP4.

## Benchmarks y rendimiento

Datos reportados por el autor para el modelo base y la build cuantizada:

| Benchmark | Valor | Notas |
|---|---|---|
| MMLU (BF16, modelo base) | 81,3 % | Frente a 72,0 % de la versión anterior según el autor |
| BFCL tool-calling | 94 % | Llamadas exactas; 88 % en la versión anterior |
| RULER 32K retrieval | 40/40 | Recuperación en contexto de 32K |
| Script drift multilingüe | 18/408 respuestas marcadas | Reducción del 87 % frente a 136/408 |
| unboundBench refusals | 0,2 % | Frente a 37,0 % en la versión anterior |
| SQNR medio de pesos | 20,476 dB | Mínimo 20,42 dB; RMSE ≈ 9,47 % |
| Compresión de disco | 43,64 GiB (-58,8 %) | Frente a 105,84 GiB en BF16 |

No se han publicado resultados de benchmarks específicos de la build NVFP4 frente a BF16 en la información disponible, más allá de las métricas de fidelidad de cuantización (SQNR y RMSE).

## Requisitos de hardware

- VRAM estimada: 24,57 GiB de pesos residentes en GPU con offload de la tabla PLE a RAM o SSD; la tabla PLE FP8 ocupa 19,07 GiB adicionales en host o NVMe.
- GPU recomendadas: RTX 5090 de 32 GB (objetivo declarado, arquitectura Blackwell con soporte NVFP4); GPUs Blackwell en general.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB con el offload de PLE activado.
- Opciones de despliegue: vLLM con `--engram-config '{"disk_offload":true}'`; el formato `compressed-tensors` NVFP4 requiere soporte de vLLM en hardware Blackwell.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Qwen4-35B-A3B-Unbound-NVFP4 | 35B totales / 3B activos (no verificado) | 32K (RULER) | MMLU 81,3 %, BFCL 94 %, SQNR 20,476 dB | Apache-2.0 | Hugging Face, vLLM |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B totales / 3B activos (no verificado) | 32K (RULER) | MMLU 81,3 %, BFCL 94 % | Apache-2.0 | Hugging Face, 105,84 GiB en disco |
| IteraCompute/Qwen4-35B-A3B-Unbound-MXFP4 | 35B totales / 3B activos (no verificado) | No disponible | No disponible | Apache-2.0 | Hugging Face, variante MXFP4 |

## Limitaciones y advertencias

- El recuento de parámetros del nombre (35B totales, 3B activos) no está verificado en la información disponible.
- La cuantización NVFP4 introduce error de cuantización en los expertos enrutados: SQNR medio de 20,476 dB y RMSE aproximado del 9,47 %; puede afectar a tareas sensibles a precisión numérica.
- El modelo base reduce los rechazos a 0,2 %, por lo que el autor recomienda moderación, filtros de política y aprobación humana en el bucle cuando se conecte a herramientas externas o flujos automatizados.
- El despliegue NVFP4 requiere hardware Blackwell y soporte de vLLM para `compressed-tensors` NVFP4; no es portable a GPUs anteriores sin reconversión.
- La tabla PLE debe residir en RAM o NVMe con el offload activado; sin él, el requisito de VRAM aumenta en 19,07 GiB.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación medido ni límites de contexto más allá de los 32K reportados en RULER.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base proviene de un checkpoint de terceros (nokeepai) y conviene verificar sus términos adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-Unbound-NVFP4
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Variante MXFP4: https://huggingface.co/IteraCompute/Qwen4-35B-A3B-Unbound-MXFP4
- Colección de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de cuantización y notebook: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
