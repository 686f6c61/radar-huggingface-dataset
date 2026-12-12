# AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24

## Resumen

Swift-Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24 es un checkpoint cuantizado de forma mixta, sin datos de calibración, del modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez es un fine-tune eficiente en tokens de Qwen/Qwen4-35B-A3B. Lo publica AdrienBrault y combina dos esquemas de precisión reducida sobre un transformer MoE multimodal: FP8 E4M3 en los expertos enrutados de las capas 15 a 24 y NVFP4 W4A16 con receta Four-Over-Six en las otras 30 capas.

El objetivo es reducir el peso en VRAM de un modelo de 44.700 millones de parámetros totales hasta unos 29,9 GB de VRAM más 20,5 GB en RAM de host, manteniendo las capas densas, de atención, GDN, visión y MTP en BF16 exacto respecto al original. Esto permite servir el modelo con 512K de contexto en dos RTX 5090 mediante tensor parallelism 2 y vLLM, algo inviable con el checkpoint BF16 completo.

Es relevante ahora porque demuestra una receta de cuantización reproducible byte a byte y determinista en CPU, con evaluación sobre un conjunto held-out público de 560 ítems que cubre AIME 2025, MATH-500 y BFCL v3. El repositorio ocupa 50,4 GB y contiene 85.867 tensores, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con capas densas, atención, GDN, visión y MTP; tipo qwen4_moe |
| Parametros totales | 44.743.666.323 |
| Parametros activos | no disponible (modelo base etiquetado A3B, sin cifra exacta en la información) |
| Longitud de contexto | 524.288 tokens (512K) en la receta de servicio publicada |
| Tipos de cuantizacion | NVFP4 W4A16 (receta Four-Over-Six, grupo 16) en expertos enrutados de capas 0-14 y 25-39; FP8 E4M3 con escala por canal en expertos de capas 15-24; BF16 exacto en densas, atención, GDN, visión y MTP; tabla PLE en FP8 E4M3 con escala por tensor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, compressed-tensors, librería vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer MoE multimodal con pipeline image-text-to-text, derivado de Qwen4-35B-A3B mediante un fine-tune de ukisai orientado a eficiencia de tokens. La cuantización no altera la topología: mantiene en BF16 las capas densas, de atención, GDN (probablemente gated delta network), el codificador de visión y el módulo MTP, y solo comprime los expertos enrutados. Las capas 15 a 24 usan FP8 E4M3 con escala por canal, mientras que las 30 restantes usan NVFP4 W4A16 con la receta Four-Over-Six (arXiv:2512.02010) y grupo de 16.

La innovación principal es la cuantización mixta data-free: no se usa ningún dato de calibración y la aritmética corre de forma determinista en CPU con numpy, consumiendo 6-8 GiB de RAM y unos 25 minutos. El repositorio incluye un directorio recipe/ bajo licencia MIT que reproduce el checkpoint byte a byte desde el BF16 fuente, con manifiesto de digests SHA-256 por script y registros por capa. La tabla PLE de n-gramas (20B, 128 shards) se mantiene en FP8 con escala por tensor y se coloca en RAM de host.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modos de esfuerzo bajo y alto verificados en AIME 2025 y MATH-500.
- Razonamiento matemático: 27/30 en AIME 2025 y 66/70 en MATH-500 en modo de esfuerzo alto.
- Tool calling y function calling: parser qwen4 habilitado en vLLM, evaluado con BFCL v3 AST (155-156/180).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con torre de visión conservada en BF16.
- Modo de razonamiento con etiquetas think, gestionado por el reasoning-parser qwen4.
- Soporte de agentes y razonamiento multi-paso gracias a la ventana de 512K tokens y al tool calling nativo.
- Decodificación especulativa mediante drafter DFlash2 en la receta de servicio publicada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de razonamiento matemático en producción: el modelo resuelve problemas de competición (AIME, MATH-500) con esfuerzo configurable; el modo alto prioriza precisión y el bajo reduce tiempo de respuesta, útil en plataformas de tutoría o evaluación automática.
- Agentes con tool calling: la integración con BFCL v3 AST y el parser qwen4 permiten construir agentes que invocan APIs externas, consultan bases de datos o ejecutan funciones en pipelines de automatización.
- Análisis de documentos e imágenes: al conservar la torre de visión en BF16, puede procesar capturas, diagramas o formularios junto a texto largo dentro de la ventana de 512K.
- Asistencia sobre repositorios o corpus extensos: los 512K tokens de contexto y el pool KV de 3,19 millones de tokens permiten cargar múltiples documentos completos en una sola sesión.
- Despliegue en hardware de consumo de gama alta: la receta de 2× RTX 5090 con TP2 y offload de KV a NVMe hace viable servir el modelo en una estación de trabajo, sin clúster de datacenter.
- Investigación en cuantización: el directorio recipe/ y el manifiesto permiten reproducir el checkpoint y estudiar el impacto de la cuantización mixta FP8/NVFP4 sobre tareas de razonamiento y tool calling.
- Evaluación comparativa de fine-tunes: el conjunto held-out de 560 ítems y las métricas de tiempo-a-respuesta-correcta sirven para comparar variantes cuantizadas del mismo modelo base.

## Benchmarks y rendimiento

Evaluación sobre suite held-out pública de 560 ítems (30 AIME 2025 + 70 MATH-500 + 180 BFCL v3 AST), en 2× RTX 5090, TP2, contexto 512K, KV en NVFP4, MoE Humming y drafter DFlash2, concurrencia 4:

| Suite / esfuerzo | Este checkpoint | ThinkingCap misma receta | Base Qwen4 misma receta |
|---|--:|--:|--:|
| Gate estricto de contrato de servicio | 46/46 PASS (0 exenciones) | 86/87 (1 exención de formato) | 87/87 PASS |
| Razonamiento / bajo (AIME 2025 + MATH-500) | 89/100 (AIME 24/30, MATH 65/70) | 91/100 (AIME 21/30) | 98/100 (AIME 28/30) |
| Razonamiento / alto (AIME 2025 + MATH-500) | 93/100 (AIME 27/30, MATH 66/70) | 93/100 (AIME 27/30) | 95/100 (AIME 28/30) |
| Tools / bajo (BFCL v3 AST) | 156/180 (86,7%) | 155/180 (86,1%) | 155/180 (86,1%) |
| Tools / alto (BFCL v3 AST) | 155/180 (86,1%) | 155/180 (86,1%) | 156/180 (86,7%) |
| Tiempo-a-respuesta-correcta emparejado vs ThinkingCap | 0,81× (bajo) / 0,90× (alto) | 1,00× | — |

Rendimiento de servicio en 2× RTX 5090, TP2, 512K, KV NVFP4 + DFlash2 (pool KV de 3.193.210 tokens):

| Celda | p50 por stream (tok/s) | Agregado (tok/s) | Prefill (tok/s) | TTFT p50 (s) |
|---|--:|--:|--:|--:|
| floor@c1 (12 req) | 543,4 | 569,6 | — | 0,1 |
| floor@c4 (40 req) | 322,6 | 1.286,7 | — | 0,1 |
| floor@c8 (40 req) | 257,9 | 2.088,5 | — | 0,1 |
| floor@c16 (40 req) | 175,8 | 2.872,9 | — | 0,1 |
| ceiling@c1 | 823,0 | 823,0 | — | 0,1 |
| ceiling@c16 | 308,2 | 4.886,4 | — | 0,9 |
| prefill@4k | 508,6 | — | 21.529,4 | 0,2 |
| prefill@64k | 561,0 | — | 21.550,5 | 1,6 |
| prefill@256k | 499,8 | — | 19.890,4 | 6,7 |
| prefill@501k | 501,7 | — | 18.151,3 | 14,0 |

La divergencia KL frente al BF16 verdadero (TP4 BF16 en 4× 80 GB) está pendiente de publicación según la model card.

## Requisitos de hardware

- VRAM estimada: 29,9 GB en total (14,60 GiB por GPU con TP2), más 20,5 GB de RAM de host para la tabla PLE en FP8.
- Desglose: expertos enrutados NVFP4 13,6 GB en VRAM; expertos FP8 8,1 GB en VRAM; densas, atención, GDN, visión y MTP en BF16 8,3 GB en VRAM; PLE 20,5 GB en RAM.
- GPU recomendadas: 2× RTX 5090 con TP2 es la receta validada; el checkpoint BF16 de referencia se sirvió en TP4 sobre 4× 80 GB (A100/H100).
- Cabe en GPU de consumo: sí, en dos RTX 5090; no se documenta configuración de una sola GPU.
- Despliegue: vLLM con `--trust-remote-code`, `--tensor-parallel-size 2`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--moe-backend humming`, `--enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4`.
- Throughput y latencia: hasta 4.886,4 tok/s agregados en ceiling@c16; prefill de 18.151-21.550 tok/s según longitud; TTFT p50 de 0,1 s en cargas cortas y 14,0 s a 501K tokens.
- Almacenamiento: repositorio de 50,4 GB; se recomienda offload de KV a NVMe en la receta de 2× RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (suite) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 44,7B totales | 512K | AIME alto 27/30, BFCL 86,1-86,7% | Apache 2.0 | Hugging Face, vLLM |
| ThinkingCap misma receta (cuantizado) | no disponible | no disponible | AIME alto 27/30, BFCL 86,1% | no disponible | no disponible |
| Base Qwen4 misma receta (cuantizado) | no disponible | no disponible | AIME alto 28/30, BFCL 86,1-86,7% | no disponible | no disponible |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 44,7B totales | no disponible | referencia de divergencia KL, pendiente | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantización mixta introduce pérdida de precisión: en razonamiento con esfuerzo bajo el checkpoint obtiene 89/100 frente a 98/100 del base cuantizado con la misma receta, una caída notable en AIME (24/30 frente a 28/30).
- La divergencia KL frente al BF16 verdadero no está publicada; no hay garantía cuantificada de fidelidad respecto al original.
- La receta de servicio validada exige 2× RTX 5090 con TP2; no se documentan configuraciones de una sola GPU ni de otros aceleradores.
- La tabla PLE de 20,5 GB debe residir en RAM de host; en hosts pequeños es necesario el pin exacto de vLLM (#59848) y queda poca RAM libre (19,8 GiB en un host de 60 GiB).
- Idiomas soportados no disponibles: no se puede confirmar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base y su fine-tune.
- El checkpoint depende de kernels y flags específicos de vLLM (humming MoE, KV NVFP4, parser qwen4); versiones distintas pueden no cargarlo o degradar el rendimiento.
- Solo se han verificado 46 ítems del gate de contrato de servicio; la evaluación amplia cubre 560 ítems, por lo que la cobertura de casos límite es limitada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del fine-tune intermedio.

## Enlaces

- Hugging Face: https://huggingface.co/AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint con la misma receta sobre el base: https://huggingface.co/AdrienBrault/Qwen4-35B-A3B-NVFP4A16-4o6-FP8-15-24
- Paper de la receta Four-Over-Six NVFP4: https://arxiv.org/abs/2512.02010
- Receta de servicio 2× RTX 5090: https://github.com/adrienbrault/qwen4-35b-a3b-2x-rtx5090
