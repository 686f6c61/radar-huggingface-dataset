# canada-quant/GLM-5.4-W4A16-GPTQ-MTP

## Resumen
GLM-5.4-W4A16-GPTQ-MTP es una cuantización de precisión mixta de GLM-5.4, un modelo multimodal MoE (image-text-to-text) desarrollado por zai-org, publicada por Canada Quant Labs Inc. (CQL). Se trata de un checkpoint orientado a despliegue en vLLM sobre hardware Hopper (H100/H200) que combina GPTQ INT4 W4A16 en las 75 capas MoE del trunk, FP8 con bloque de 128 en la atención y MLP compartido, y mantiene en BF16 el cabezal MTP (NextN), las 24 capas del encoder de visión, gates, routers, embeddings y `lm_head`.

La relevancia del checkpoint reside en su proceso de calibración consciente del bucle: GLM-5.4 ejecuta un núcleo recurrente de 28 capas (capas 26-53) dos veces (Cycle 0 y Cycle 1), por lo que el autor acumula hessianas de entrada a partir de ambos ciclos antes de resolver el GPTQ con Cholesky y `group_size=32`, sobre 1.048.576 tokens de calibración y sin expertos sin impacto (0 de 19.200). El resultado ocupa 418,7 GiB, frente a los 705 GiB del baseline FP8, y reporta métricas equivalentes o superiores en AIME 2025, HumanEval y GSM8K según la tarjeta del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con núcleo recurrente (LoopLM / glm_loop) de 28 capas ejecutadas en dos ciclos y capa MTP NextN (capa 78) |
| Parametros totales | 754B (según la model card; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) verificada con DCP=8; 172K con TP=8 según la model card |
| Tipos de cuantizacion | GPTQ INT4 W4A16 (group_size=32, uint4b8) en 75 capas MoE del trunk; FP8 block-128 (W8A8) en atención/indexer/denso/MLP compartido; BF16 en MTP, visión, gates, routers, embeddings y lm_head |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compressed-tensors, librería vllm) |

## Arquitectura y entrenamiento
GLM-5.4 es un modelo de mezcla de expertos multimodal de 754B parámetros con un núcleo recurrente: las capas 26 a 53 se recorren dos veces (Cycle 0 y Cycle 1) con gates de mezcla entre ciclos (`loop_region_gate_1_{0,1}`). La familia incluye 75 capas MoE en el trunk, un encoder de visión de 24 bloques con su merger, y una capa MTP física NextN (capa 78) con sus propios expertos enrutados, atención y expertos compartidos.

Esta variante se obtiene por cuantización post-entrenamiento sin ajuste adicional: GPTQ de dos pasos con hessianas conjuntas de ambos ciclos del núcleo recurrente, calibrado sobre 512 secuencias de 2.048 tokens (1.048.576 tokens totales) con 0 expertos sin activaciones sobre 19.200, y solución Cholesky-damped en formato `uint4b8`. La model card reporta una similitud coseno de pesos de 0,9941-0,9943 en el núcleo recurrente y 0,993673 de media global INT4. El dispatch verificado en `vllm/vllm-openai:glm54` utiliza `HummingGroupedExperts` W4A16 para las 75 capas MoE, `FlashInferFp8DeepGEMMDynamicBlockScaledKernel` para 510 lineales del trunk y `FlashInferCuteDSLSm90Experts` en BF16 para la capa MTP.

## Capacidades
- Generación de texto y razonamiento multimodo con tres niveles nativos de `reasoning_effort` (`low`, `high`, `max`) y hasta 131.072 tokens de salida en las pruebas.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con encoder de visión de 24 bloques mantenido en BF16.
- Razonamiento multi-paso y modo "thinking" con etiquetas think nativas del modelo base.
- Generación de código: 99,39% en HumanEval con `max` según la model card.
- Razonamiento matemático competitivo: 30/30 en AIME 2025 `max`.
- Recuperación de información en contextos largos: 5/5 en NIAH hasta 1.012.125 tokens tanto en 8x H100 80GB (DCP=8) como en 8x H200 141GB.
- Decodificación especulativa acelerada mediante MTP (Multi-Token Prediction) en BF16.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Soporte multilingüe detallado: no disponible; la model card no lista idiomas.

## Casos de uso
- Atención y análisis de imágenes técnicas: el modelo acepta imagen y texto de entrada y mantiene el encoder de visión íntegro en BF16, por lo que es adecuado para tareas de inspección visual con descripciones largas y razonamiento posterior sobre el contenido.
- Razonamiento matemático en entornos de investigación: los resultados de AIME 2025 (30/30 en modo `max`) lo hacen apto para pipelines de evaluación competitiva y generación de soluciones paso a paso con verificación.
- Generación de código en producción: el 99,39% en HumanEval `max` y los kernels de vLLM con `glm54` permiten integrarlo en servicios de autocompletado y revisión de código, aunque no se documenta soporte explícito de tool calling.
- Procesamiento de documentos largos: con 1M de contexto verificado por NIAH, encaja en tareas de resumen y consulta sobre corpus extensos, contratos o codebases completos en una única ventana.
- Razonamiento con presupuesto ajustado: los niveles `low`, `high` y `max` permiten degradar la profundidad de razonamiento en servicios de alta concurrencia manteniendo 99% en GSM8K en `low`.
- Investigación en cuantización: el checkpoint es una referencia reproducible de GPTQ consciente de bucles (dos hessianas por capa recurrente) útil para estudios sobre cuantización de modelos MoE recurrentes.
- Despliegue batch en clústeres Hopper: sobre 8x H200 o 8x H100 con DCP=8 se alcanza el contexto completo de 1M y BF16 MTP-3 para generación especulativa.

## Benchmarks y rendimiento
Datos medidos por el autor sobre `vllm/vllm-openai:glm54` en 8x H100 80GB y 8x H200 141GB con contexto completo de 1.048.576 tokens, `max_output_tokens=131.072` y MTP-3 en BF16. Comparación con el baseline FP8 (705 GiB, referencia H200):

| Benchmark | Effort | GLM-5.4-FP8 (705 GiB) | GLM-5.4-W4A16-GPTQ-MTP (419 GiB) |
|---|---|---|---|
| GSM8K (n=100) | low | 99,00% | 99,00% |
| GSM8K (n=100) | high | 98,00% | 99,00% |
| GSM8K (n=100) | max | 98,00% | 97,00% |
| HumanEval (n=164) | low | 94,51% (155/164) | 96,34% (158/164) |
| HumanEval (n=164) | high | 98,17% (161/164) | 98,78% (162/164) |
| HumanEval (n=164) | max | 98,78% (162/164) | 99,39% (163/164) |
| MMLU-Pro (n=100) | low | 86,00% | 85,00% |
| MMLU-Pro (n=100) | high | 88,00% | 87,00% |
| MMLU-Pro (n=100) | max | no disponible | 89,00% |
| AIME 2025 | high | no disponible | 28/30 (93,33%) |
| AIME 2025 | max | no disponible | 30/30 (100,00%) |
| NIAH | - | no disponible | 5/5 hasta 1.012.125 tokens (8x H100 DCP=8 y 8x H200) |

Rendimiento de decodificación reportado: 147,9 tok/s (`C=1`) en 8x H200 y 135,2 tok/s (`C=1`) en 8x H100. En concurrencia batch, la model card posiciona este checkpoint por detrás de las variantes W4A8 del mismo autor (que reportan 1.115 tok/s en H200 y 1.052 tok/s en H100 a `C=128`).

## Requisitos de hardware
- Huella de pesos: 418,7 GiB en disco y en memoria para pesos, por lo que no cabe en GPU de consumo (RTX 4090 con 24 GB) ni en configuraciones de una o dos GPU.
- Despliegue de referencia: 8x H100 80GB o 8x H200 141GB. Con DCP=8 se alcanza el contexto completo de 1.048.576 tokens con MTP-3 en BF16.
- Configuración alternativa: TP=8 limita el contexto a 172K tokens según la model card.
- Requisitos de memoria (activaciones, KV cache de 1M tokens, buffers): no disponibles en la información proporcionada.
- Framework: vLLM con imagen `vllm/vllm-openai:glm54` y kernels para arquitectura Hopper SM90 (`FlashInferFp8DeepGEMMDynamicBlockScaledKernel`, `FlashInferCuteDSLSm90Experts`, `HummingGroupedExperts`).
- Compatibilidad con llama.cpp, Ollama o TGI: no disponible; la model card solo documenta vLLM.
- Throughput de referencia: 147,9 tok/s (`C=1`) en 8x H200 y 135,2 tok/s (`C=1`) en 8x H100. A `C=128`, esta variante es más lenta que W4A8 (1.115 tok/s H200 / 1.052 tok/s H100 reportados para aquella).
- Latencia por token no disponible de forma independiente al throughput.

## Comparativa con modelos similares

| Modelo | Precisión origen | Trunk MoE | Atención / shared MLP | MTP capa 78 | Tamaño (GiB) | 1M contexto en 8x H100 | Mejor uso |
|---|---|---|---|---|---|---|---|
| GLM-5.4-W4A16-GPTQ-MTP (este) | BF16 (GPTQ de 2 pasos) | GPTQ INT4 g=32 W4A16 | FP8 block-128 W8A8 | BF16 completo | 418,7 | Sí (DCP=8 + MTP-3) | Calidad máxima y `C=1` más rápido |
| GLM-5.4-Hopper-W4A8 | BF16 (sin doble cuantización) | MXFP4 g=32 W4A8 | FP8 block-128 W8A8 | FP8 block-128 | 388,4 | Sí (DCP=8 + MTP-3) | Batch de alta concurrencia |
| GLM-5.4-Hopper-W4A8-MXFP8Src | MXFP8 | MXFP4 g=32 W4A8 | FP8 block-128 W8A8 | MXFP4 g=32 | 384,2 | Sí (DCP=8 + MTP-3) | Huella mínima y W4A8 rápido |
| GLM-5.4-FP8 (baseline) | BF16 | FP8 | FP8 | no disponible | 705 | no disponible | Referencia de calidad |

Todas las variantes son del mismo autor, sobre el mismo modelo base (zai-org/GLM-5.4), y comparten licencia MIT. La comparativa con modelos de terceros de 700B+ o MoE multimodal no está disponible en la información proporcionada.

## Limitaciones y advertencias
- El recuento de parámetros (754B) no está verificado; el tamaño real del repositorio (449,6 GB) incluye ficheros auxiliares y no debe usarse para inferir tamaño en memoria.
- La cuantización GPTQ INT4 de las capas MoE introduce degradación no nula: en GSM8K `max` se observa 97% frente a 98% del baseline FP8, y en MMLU-Pro `low`/`high` una caída de 1 punto.
- Los benchmarks reportados provienen del propio autor, con muestras pequeñas (n=100 en GSM8K y MMLU-Pro), por lo que las diferencias de 1-2 puntos pueden no ser estadísticamente significativas.
- No se documentan idiomas soportados; no hay evidencia en la model card de rendimiento en castellano u otras lenguas distintas de las de los benchmarks (inglés).
- Riesgo de alucinación y sesgos: no se reportan evaluaciones específicas; aplican las limitaciones propias de un modelo LLM de 754B sin datos públicos de mitigación en esta variante.
- Licencia MIT declarada en la model card, pero conviene revisar las condiciones de la licencia del modelo base zai-org/GLM-5.4 antes de uso comercial, ya que la licencia MIT se aplica sobre un modelo derivado cuantizado.
- El despliegue está restringido a hardware Hopper (SM90) con la imagen `vllm/vllm-openai:glm54`; los kernels `FlashInferCuteDSLSm90Experts` y `FlashInferFp8DeepGEMMDynamicBlockScaledKernel` no son portables a GPUs anteriores.
- No hay evidencia de soporte documentado de tool calling, agentes o function calling en la información disponible.
- La verificación de 1M de contexto requiere DCP=8 sobre 8 GPU; configuraciones TP=8 reducen el contexto a 172K.
- Creado hace menos de 24 horas (23-12-2026), sin descargas ni likes registrados; el soporte a largo plazo y la reproducibilidad del entorno de kernels no están garantizados.

## Enlaces
- Hugging Face: https://huggingface.co/canada-quant/GLM-5.4-W4A16-GPTQ-MTP
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Variante W4A8: https://huggingface.co/canada-quant/GLM-5.4-Hopper-W4A8
- Variante W4A8-MXFP8Src: https://huggingface.co/canada-quant/GLM-5.4-Hopper-W4A8-MXFP8Src
- Sitio del autor: https://cql.ca
