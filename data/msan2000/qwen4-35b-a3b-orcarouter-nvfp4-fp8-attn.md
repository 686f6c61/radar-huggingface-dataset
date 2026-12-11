# msan2000/Qwen4-35B-A3B-OrcaRouter-NVFP4-FP8-Attn

## Resumen

Qwen4-35B-A3B-OrcaRouter-NVFP4-FP8-Attn es una cuantización comunitaria independiente del checkpoint abliterado `orcarouter/Qwen4-35B-A3B-abliterated`, que a su vez deriva de la arquitectura Qwen4-35B-A3B de Alibaba. El autor, msan2000, reproduce el esquema de cuantización híbrida NVFP4 + FP8 del checkpoint de referencia de Kenwaylabs, orientado específicamente al stack de inferencia optimizado de vLLM sobre hardware NVIDIA GB10 (DGX Spark, Lenovo ThinkStation PGX). El resultado es un modelo multimodal (image-text-to-text) de tipo Mixture of Experts con 40.717 millones de parámetros totales y aproximadamente 3.000 millones activos por token.

La relevancia de este checkpoint es fundamentalmente de despliegue: comprime el modelo original en BF16 a un formato de ~42,39 GiB físicos que cabe y se ejecuta eficientemente en una única GPU GB10 con memoria unificada, manteniendo el codificador de visión, los pesos MTP nativos y los embeddings Engram en FP8. Incluye decodificación especulativa mediante un modelo draft DFlash2, con un throughput medio de benchmark especulativo de 112,9 tokens/s y picos de 188,7 tokens/s.

Al tratarse de una derivación "abliterated" (sin mecanismos de rechazo), el modelo no aplica las capas de seguridad del Qwen original. Es un checkpoint de comunidad, no oficial de Qwen, OrcaRouter ni Kenwaylabs, distribuido bajo licencia Apache 2.0 heredada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (qwen4_moe) con atención, Gated DeltaNet (GDN), Engram/PLE y encoder de visión |
| Parametros totales | 40.717.134.483 (~40,7 B) |
| Parametros activos | ~3 B (denominación A3B) |
| Longitud de contexto | 1.048.576 tokens (configurado) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados), FP8 E4M3 block 128x128 (atención densa, GDN, shared experts), FP8 E4M3FN (embeddings Engram/PLE); BF16 preservado en visión, MTP, LM head, embeddings de tokens, routers y norms |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), ~45,5 GB de repo, ~42,39 GiB físicos |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4-35B-A3B: un transformer MoE con 40 capas de expertos enrutados, proyecciones de atención densa, capas Gated DeltaNet (GDN), expertos compartidos y un mecanismo Engram (PLE, *per-layer embeddings*) con 128 shards de `ngram_embedding`. Incorpora además un encoder de visión para tareas image-text-to-text y pesos de Multi-Token Prediction (MTP) nativos, almacenados en `model_mtp.safetensors`. El checkpoint base fue sometido a un proceso de "abliteration" por OrcaRouter que elimina los mecanismos de rechazo del modelo original.

La cuantización se realizó con `llmcompressor` en un pipeline secuencial capa por capa con offloading a disco y checkpoints reanudables por subgrafo. La calibración usó 256 muestras de `HuggingFaceH4/ultrachat_200k` (split `train_sft`), semilla 42 y longitud máxima de 2048 tokens. Los expertos MoE enrutados se cuantizaron a NVFP4 (grupo 16, escalas FP8 E4M3, escalas globales FP32) con observador `nvfp4_expanded_imatrix`; las 160 capas lineales densas (atención, GDN, shared experts) usaron FP8 E4M3 con bloques 128x128 y escalas BF16, con cuantización dinámica de activaciones. Una nota material del autor indica que `group_0` cayó a MSE uniforme por falta de soporte de `imatrix_mse` para bloques. En runtime sobre GB10, vLLM ejecuta los expertos enrutados con el kernel weight-only Marlin (`MarlinExperts [w=nvfp4, a=none]`) en lugar de cómputo W4A4. Los embeddings Engram se convirtieron a FP8 en un paso posterior de dos pasadas por shards. No se especifican datos de entrenamiento adicionales ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento de propósito general, con resultados de MMLU del 88,2 % en configuración Low a 4K.
- Razonamiento matemático: GSM8K del 98,5 % (197/200).
- Seguimiento de instrucciones: IFEval con 80,6 % de precisión de prompt y 86,6 % de precisión de instrucción.
- Tool calling / function calling: Tool-Eval-Bench del 89,91 % y tool calling estándar del 92,03 %.
- Capacidades multimodales image-text-to-text mediante el encoder de visión preservado en BF16 (smoke test de visión superado).
- Soporte de contexto largo: ventana configurada de 1.048.576 tokens.
- Decodificación especulativa con modelo draft DFlash2 de RadixArk para acelerar la generación.
- Pesos MTP nativos para predicción multi-token.
- Modo sin censura (abliterated): no aplica rechazos de seguridad del modelo base.
- Capacidades multilingües: no disponible (no se documentan idiomas).

## Casos de uso

- Despliegue en estación de trabajo GB10: el checkpoint está calibrado para ejecutarse en una única NVIDIA GB10 (DGX Spark / ThinkStation PGX) con vLLM, lo que permite servir un MoE de ~40 B en hardware de escritorio profesional con memoria unificada.
- Procesamiento de documentos largos: con 1.048.576 tokens de contexto, se puede ingerir código, contratos o corpus completos en una sola pasada sin truncado, útil para resumen y extracción de información.
- Asistentes con tool calling: el 92,03 % en tool calling estándar lo hace adecuado para agentes que invocan APIs, consultan bases de datos o ejecutan funciones en pipelines automatizados.
- Automatización de razonamiento matemático y verificación: el 98,5 % en GSM8K permite integrarlo en flujos de cálculo, validación de operaciones y generación de problemas resueltos.
- Aplicaciones multimodales: al conservar el encoder de visión, puede describir imágenes, extraer texto de capturas o responder preguntas sobre gráficos en pipelines image-text-to-text.
- Generación de código y asistencia en IDE: con decodificación especulativa y throughput de hasta 188,7 tokens/s en benchmark, es viable para autocompletado y generación en producción.
- Investigación en alineación y seguridad: al ser un modelo abliterated, sirve para estudiar comportamiento sin capas de rechazo en entornos controlados.
- Fine-tuning y experimentación: el formato compressed-tensors y la licencia Apache 2.0 facilitan adaptaciones posteriores.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| MMLU | Low, 4K | 88,2 % (441/500) |
| GSM8K | Low, 4K | 98,5 % (197/200) |
| IFEval (prompt accuracy) | Low, 4K | 80,6 % (436/541) |
| IFEval (instruction accuracy) | Low, 4K | 86,6 % (722/834) |
| Tool-Eval-Bench | Low, 4K | 89,91 % (196/218) |
| Tool calling estándar | Low, 4K | 92,03 % (127/138) |
| Throughput especulativo medio | Benchmark | 112,9 tokens/s |
| Throughput especulativo pico | Benchmark | 188,7 tokens/s |

Los datos de throughput corresponden a benchmark especulativo y no equivalen a la velocidad conversacional de una sola petición. No se publican comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM / memoria: el checkpoint ocupa ~42,39 GiB físicos (42,33 GiB de datos tensoriales), por lo que requiere al menos esa cantidad de memoria disponible para los pesos, más overhead de contexto KV y activaciones.
- GPU validadas: una única NVIDIA GB10 (Lenovo ThinkStation PGX / DGX Spark). El stack está orientado a arquitectura Blackwell.
- GPU consumer: no se documenta compatibilidad con GPUs consumer (RTX 4090, etc.); el formato NVFP4 y los kernels Marlin/DeepGemm requieren soporte Blackwell.
- Opciones de despliegue: vLLM con el stack optimizado de Djordje Stojanovic (`dgx-spark-inferencetune`), formato compressed-tensors. No se mencionan llama.cpp, Ollama ni TGI.
- Decodificación especulativa: soportada con el draft model `RadixArk/Qwen4-35B-A3B-Dflash2`.
- Latencia y throughput: 112,9 tokens/s de media y 188,7 tokens/s de pico en benchmark especulativo sobre GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este checkpoint (msan2000) | ~40,7 B (3 B activos) | 1.048.576 | NVFP4 + FP8 | Apache 2.0 | Optimizado para GB10, abliterated, visión |
| orcarouter/Qwen4-35B-A3B-abliterated | ~40,7 B (3 B activos) | no disponible | BF16 | Apache 2.0 | Base abliterada sin cuantizar; mayor huella de memoria |
| kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn | ~40,7 B (3 B activos) | no disponible | NVFP4 + FP8 | no disponible | Referencia del layout de cuantización; sin abliteration |
| Qwen/Qwen4-35B-A3B | ~40,7 B (3 B activos) | no disponible | BF16 | Apache 2.0 | Modelo original oficial con alineación de seguridad |

No se dispone de datos de rendimiento comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: no aplica rechazos de seguridad, lo que implica riesgo de generar contenido dañino, sesgado o inapropiado sin filtro. No apto para aplicaciones de cara al público sin moderación adicional.
- Es una cuantización comunitaria independiente: no está respaldada por Qwen, OrcaRouter ni Kenwaylabs, y puede contener degradaciones respecto al BF16 original.
- Riesgo de alucinación inherente a los modelos de lenguaje; los benchmarks no lo eliminan.
- La cuantización NVFP4 de expertos y FP8 de capas densas introduce pérdida de precisión; la calibración con solo 256 muestras y 2048 tokens de longitud puede no representar todos los dominios.
- El autor documenta una desviación en la calibración de `group_0` (MSE uniforme en lugar de `imatrix_mse`), lo que puede afectar la calidad de las capas densas.
- Idiomas soportados no documentados: no se garantiza un rendimiento multilingüe equilibrado.
- Compatibilidad de hardware muy restringida: orientado a GB10/Blackwell con vLLM; los kernels NVFP4 y Marlin no están disponibles en GPUs más antiguas.
- El throughput reportado es de benchmark especulativo, no de inferencia conversacional real.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por un modelo sin alineación recae en el desplegador.

## Enlaces

- Hugging Face: https://huggingface.co/msan2000/Qwen4-35B-A3B-OrcaRouter-NVFP4-FP8-Attn
- Modelo base abliterado: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Cuantización de referencia: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Draft model especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Optimizaciones vLLM para GB10: https://github.com/Djordje-Stojanovic/dgx-spark-inferencetune
- Licencia: https://huggingface.co/msan2000/Qwen4-35B-A3B-OrcaRouter-NVFP4-FP8-Attn/blob/main/LICENSE
