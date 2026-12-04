# eidonix/GLM-5.3-Flash-FP4-Local-MXFP8

## Resumen

GLM-5.3-Flash-FP4-Local-MXFP8 es una derivación cuantizada del modelo multimodal GLM-5.3-Flash, publicado por el usuario eidonix sobre el checkpoint intermedio de NVIDIA `nvidia/GLM-5.3-Flash-FP4-Local`. El modelo original lo desarrolla zai-org (Zhipu AI / Z.ai) y NVIDIA lo redistribuye ya optimizado para hardware Blackwell. Esta variante recombina precisión por componente: mantiene los expertos enrutados del MoE en NVFP4 con escalas comprimidas, reemplaza todas las proyecciones BlockFP8 por MXFP8 y restaura la torre de visión en BF16 sin pérdida.

El interés técnico reside en que elimina las 170 proyecciones `FP8_PB_WO [128, 128]` del checkpoint de NVIDIA, sustituyéndolas por MXFP8 `[1, 32]` de forma nativa, y recupera la fidelidad del codificador visual (coseno 1.000000 frente a 0.8499 del original cuantizado). Con 341.965.141.662 parámetros totales y un peso de repositorio de 178,3 GB, está pensado para servir en 2× DGX Spark de 128 GB o en 4× RTX PRO 6000 Blackwell, con un footprint de aproximadamente 42 GiB por GPU en la configuración de cuatro tarjetas.

La relevancia es práctica: demuestra que es posible recortar precisión en atención y expertos compartidos sin degradar apenas la divergencia KL respecto al profesor BF16 (0.04015 frente a 0.03788 del original), y ganando ligeramente en velocidad de decodificación (144,3 t/s frente a 141,4 t/s). Es una ficha orientada a quien despliega GLM-5.3-Flash en clústeres Blackwell y necesita equilibrio entre memoria, calidad y throughput.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención MLA (11 capas) y KDA (34 capas), torre de visión ViT de 24 capas, capa MTP (layer 45) |
| Parámetros totales | 341.965.141.662 (≈342 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el checkpoint soporta al menos 100k tokens en pruebas de prefill; ventana máxima no especificada) |
| Tipos de cuantización | NVFP4 (expertos enrutados, `csf_32x2_v1`), MXFP8 `[1, 32]` UE8M0 (atención, MLPs densos, expertos compartidos, `lm_head`), BF16 (torre de visión, routers, norms), W4A16_NVFP4 (expertos draft de la capa MTP) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement (heredada de `nvidia/GLM-5.3-Flash-FP4-Local`) |
| Formato de pesos | safetensors (librería Model Optimizer) |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer de mezcla de expertos con dos mecanismos de atención conviviendo: 11 capas con atención MLA (Multi-head Latent Attention) y 34 capas con KDA (atención de tipo lineal), más 3 capas iniciales con MLP denso. El bloque MoE contiene 288 expertos enrutados por capa en las capas 3 a 44, además de expertos compartidos (42 en total, 126 proyecciones) y una capa MTP (Multi-Token Prediction) en la posición 45 que actúa como cabecera de decodificación especulativa. La parte multimodal la aporta una torre ViT de 24 capas con su merger.

El proceso de cuantización de esta variante es el diferenciador: los expertos enrutados conservan el ajuste QAD (Quantization-Aware Distillation) de NVIDIA sin tocar; las 44 proyecciones de las 11 capas MLA se cuantizan directamente desde los pesos BF16 originales (commit `378ca545`) a MXFP8 `[1, 32]`, sin doble cuantización; los 42 expertos compartidos se desconvierten desde FP8 `[128, 128]` a FP32 y se recodifican a MXFP8, preservando la coadaptación QAD entre expertos compartidos y enrutados. La torre de visión se restaura íntegra en BF16 (1.075 MiB, 347 tensores). No se documenta en la información disponible el volumen de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo (probado hasta 100k tokens en prefill).
- Procesamiento de imagen y texto (`image-text-to-text`): la torre ViT en BF16 ofrece embeddings de fidelidad exacta respecto al profesor.
- Razonamiento matemático y generación de código, heredados del modelo base GLM-5.3-Flash.
- Decodificación especulativa mediante la capa MTP (layer 45) con expertos draft en W4A16_NVFP4.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada, aunque es esperable en la familia GLM-5; verificar en la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no enumera idiomas.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en clústeres Blackwell de gama alta: el modelo está pensado para 4× RTX PRO 6000 (96 GB) o 2× DGX Spark (128 GB), con 42,07 GiB de pesos por GPU y 14,54 GiB de caché KV (3,83 M tokens) en la configuración Spark. Es el escenario natural para servir GLM-5.3-Flash con la máxima calidad posible en hardware SM120/SM121.
- Asistencia multimodal de documentos: la torre de visión en BF16 preserva la fidelidad de los embeddings (coseno 1.000000), lo que resulta crítico en tareas de OCR, extracción de tablas y comprensión de gráficos donde una deriva del 52,77% en L2 relativa del checkpoint cuantizado original degradaría los resultados.
- Inferencia de contexto largo en producción: con 3,83 M tokens de caché KV disponible en 2× DGX Spark, se pueden mantener sesiones de análisis de código, auditoría de contratos o resumen de repositorios extensos sin truncar.
- Servicio de chat con throughput alto: 144,3 t/s de decodificación y 10.735 t/s de prefill en 4× RTX PRO 6000 permiten atender varias conversaciones concurrentes; con batch 4 se alcanzan 502,9 t/s agregados.
- Pipelines de generación de código asistida: el modelo hereda las capacidades de código de GLM-5.3-Flash y la capa MTP acelera la decodificación especulativa, adecuada para autocompletado en IDE o revisión automática de pull requests.
- Investigación en cuantización: sirve como referencia reproducible para estudiar el impacto de MXFP8 frente a BlockFP8 en atención y expertos compartidos, con métricas KLD completas publicadas (2.047 posiciones, N=5 pasadas).
- Evaluación comparativa de derivados: al mantener routers y norms en BF16/FP32 y publicar KLD exacto sobre vocabulario completo, es útil como baseline para nuevas recetas de cuantización sobre la familia GLM-5.

## Benchmarks y rendimiento

Divergencia KL exacta sobre vocabulario completo frente al profesor BF16 (2.047 posiciones, N=5 pasadas, 4× RTX PRO 6000 Max-Q SM120):

| Checkpoint | Modo | KLD medio ± std | KLD mediana | KLD máx. | Top-1 | Top-5 | decode1 | prefill |
|---|---|---|---|---|---|---|---|---|
| GLM-5.3-Flash-NVFP4 (attn BF16) | std (2k) | 0,04438 ± 0,0013 | 0,04389 | 2,007 | 91,77% | 87,31% | 124,0 t/s | 11.328 t/s |
| GLM-5.3-Flash-NVFP4-attn-mxfp8 | std (2k) | 0,05395 ± 0,0203 | 0,04420 | 2,406 | 91,30% | 86,64% | 136,0 t/s | 11.537 t/s |
| nvidia/GLM-5.3-Flash-FP4-Local | std (2k) | 0,03788 ± 0,0014 | 0,03711 | 1,374 | 92,80% | 88,33% | 141,4 t/s | 10.562 t/s |
| Este modelo (FP4-Local-MXFP8) | std (2k) | 0,04015 ± 0,0015 | 0,03954 | 2,084 | 92,28% | 88,26% | 144,3 t/s | 10.735 t/s |
| GLM-5.3-Flash-NVFP4 (attn BF16) | row_shard (12k) | 0,05568 ± 0,0169 | 0,04607 | 3,166 | 91,13% | 86,38% | 124,2 t/s | 17.190 t/s |
| GLM-5.3-Flash-NVFP4-attn-mxfp8 | row_shard (12k) | 0,05037 ± 0,0028 | 0,04908 | 3,018 | 91,26% | 86,81% | 135,1 t/s | 22.219 t/s |
| Este modelo (FP4-Local-MXFP8) | row_shard (12k) | 0,04155 ± 0,0011 | 0,04199 | 1,440 | 91,88% | 88,05% | 144,0 t/s | 19.908 t/s |
| Este modelo (TP4, escalas expandidas) | row_shard (12k) | 0,04131 ± 0,0002 | 0,04131 | 1,598 | 92,25% | 87,89% | 142,5 t/s (502,9 @ B=4) | 20.472 t/s |

Fidelidad del codificador visual frente a BF16:

| Torre de visión | Tamaño | Similitud coseno | Error L2 relativo |
|---|---|---|---|
| nvidia/GLM-5.3-Flash-FP4-Local | 372,5 MiB | 0,8499 | 52,77% |
| Visión todo-MXFP8 | ~540 MiB | 0,9522 | 31,33% |
| Este modelo (visión BF16) | 1.075 MiB | 1,000000 | 0,00% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 42,07 GiB de pesos por GPU en configuración de 4 GPUs; 83,5 GiB por GPU (91,22 GiB cargados) en 2× DGX Spark, dejando 14,54 GiB para caché KV (3,83 M tokens).
- GPU recomendadas: 4× NVIDIA RTX PRO 6000 Blackwell (96 GB, SM120) o 2× NVIDIA DGX Spark (128 GB, SM121, RoCE a 200 Gbps). Requiere arquitectura Blackwell; no funciona en Ampere, Hopper ni Ada sin recompilación del runtime.
- Consumer GPU: no cabe en ninguna GPU de consumo actual (RTX 4090 con 24 GB, RTX 5090 con 32 GB). El modelo completo exige al menos 84 GiB agregados en el mejor caso.
- Opciones de despliegue: el checkpoint está preparado para el runtime Flare / b12x del autor; vLLM, llama.cpp, Ollama o TGI no están documentados como compatibles con este formato NVFP4/MXFP8 mixto en la información disponible.
- Latencia y throughput: 144,3 t/s de decodificación (batch 1) y 10.735 t/s de prefill a 2k tokens en 4× RTX PRO 6000; prefill en frío de 2.302 / 2.564 / 2.852 tok/s a 8k / 32k / 100k en 2× DGX Spark. Con batch 4 se alcanzan 502,9 t/s agregados.

## Comparativa con modelos similares

| Modelo | Parámetros | Precisión | KLD vs BF16 (std 2k) | decode1 | Licencia |
|---|---|---|---|---|---|
| Este modelo (FP4-Local-MXFP8) | 342 B | NVFP4 + MXFP8 + BF16 visión | 0,04015 | 144,3 t/s | NVIDIA Open Model Agreement |
| nvidia/GLM-5.3-Flash-FP4-Local | 342 B | NVFP4 + BlockFP8 + visión cuantizada | 0,03788 | 141,4 t/s | NVIDIA Open Model Agreement |
| GLM-5.3-Flash-NVFP4 (attn BF16) | 342 B | NVFP4 + atención BF16 | 0,04438 | 124,0 t/s | según modelo base (no disponible) |
| GLM-5.3-Flash-NVFP4-attn-mxfp8 | 342 B | NVFP4 + atención MXFP8 | 0,05395 | 136,0 t/s | según modelo base (no disponible) |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base GLM-5.3-Flash, que no se detallan en esta ficha.
- Riesgo de alucinación: inherente a los modelos generativos de gran escala; la divergencia KL de 0,04015 frente al profesor BF16 implica una degradación pequeña pero no nula de la distribución de salida.
- KLD máximo de 2,084 en modo std y 1,440 en row_shard: existen posiciones concretas con divergencia notable, relevante en tareas de alta precisión (código, matemáticas).
- Restricción de hardware severa: solo funciona en Blackwell (SM120/SM121); no hay soporte documentado para Hopper, Ada, Ampere ni GPUs de consumo.
- Compatibilidad de runtime limitada: el formato NVFP4/MXFP8 mixto con escalas comprimidas `csf_32x2_v1` no está soportado por los stacks de inferencia convencionales; requiere Flare / b12x.
- Idiomas: no se especifican; no se puede garantizar cobertura multilingüe sin consultar el modelo base.
- Licencia: NVIDIA Open Model Agreement, no licencia open source clásica; revisar los términos para uso comercial, redistribución y despliegue en producción.
- Contexto máximo: no declarado; las pruebas llegan a 100k tokens de prefill, pero la ventana oficial debe confirmarse en la model card de `zai-org/GLM-5.3-Flash`.
- Torre de visión en BF16: añade 1.075 MiB frente a los 372,5 MiB del checkpoint cuantizado; en exportaciones `--language-model-only` el sobrecoste es de 0 B, pero en multimodal incrementa la huella.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/GLM-5.3-Flash-FP4-Local-MXFP8
- Modelo base NVIDIA: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Modelo base original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Checkpoint NVFP4 de referencia: https://huggingface.co/local-inference-lab/GLM-5.3-Flash-NVFP4
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
