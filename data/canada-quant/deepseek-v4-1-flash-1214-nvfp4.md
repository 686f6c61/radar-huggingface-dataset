# canada-quant/DeepSeek-V4.1-Flash-1214-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-NVFP4 es una cuantización calibrada en NVFP4 y MXFP4-Engram del modelo DeepSeek-V4.1-Flash-1214, publicada por Canada Quant Labs Inc. (Victoria, Columbia Británica, Canadá). El modelo base es un Mixture-of-Experts de 552B parámetros (763B totales con Engram), con 8B activos en prefill y 16B en decode, ventana de contexto de 1M tokens y visión nativa.

La aportación principal de esta variante es una calibración por experto de las escalas de activación (`w13_input_scale` y `w2_input_scale`), medida sobre 512 prompts diversos con un 98,98% de cobertura de expertos activos. Esto evita el problema habitual de las transcodificaciones NVFP4 comunitarias sin calibrar, donde `input_scale = 1.0` queda hasta 1.124 veces fuera de la magnitud real de activación.

El checkpoint ocupa 399,51 GiB (−75,74 GiB respecto al upstream MXFP4 de 475,25 GiB) y funciona sobre vLLM mainline (`vllm/vllm-openai:nightly`) sin parches ni forks. Está orientado a Blackwell (B200, B300, RTX PRO 6000) con kernel nativo W4A4 `TrtLlmNvFp4`, con fallback automático a W4A16 en Hopper (`Humming`) y Ampere (`Marlin`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con Engram, torre de visión nativa y MTP-3 (DSpark) para decodificación especulativa |
| Parametros totales | 763B (552B MoE + Engram) |
| Parametros activos | 8B en prefill / 16B en decode |
| Longitud de contexto | 1.048.576 tokens (1M) en el modelo base; 262.144 tokens en los benchmarks publicados |
| Tipos de cuantizacion | NVFP4 (W4A4 en Blackwell), MXFP4-Engram, FP8 en atención y pesos compartidos; fallback W4A16 (Humming en Hopper, Marlin en Ampere) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 399,51 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con 552B parámetros en los expertos enrutados y un componente adicional denominado Engram que eleva el total a 763B. La activación es asimétrica: 8B parámetros activos durante prefill y 16B durante decode. Incorpora además una torre de visión nativa (pipeline `image-text-to-text`), atención en FP8, expertos compartidos, router gates y un drafter MTP-3 denominado DSpark para decodificación especulativa con 4 tokens especulativos.

La cuantización de Canada Quant Labs aplica NVFP4 con calibración de activaciones por experto en las 40 capas enrutadas, y MXFP4 para el bloque Engram. Los componentes críticos para la precisión —torre de visión, atención FP8, expertos compartidos, router gates y el drafter DSpark— se preservan byte a byte respecto al modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 1M tokens.
- Comprensión de imágenes (visión nativa, pipeline image-text-to-text).
- Generación de código: 98,78% en HumanEval-164 en la variante Hopper W4A16.
- Razonamiento matemático: 97,67% en GSM8K-300.
- Tool calling en paralelo: verificado PASS 2/2 en las tres configuraciones medidas.
- Decodificación especulativa mediante DSpark MTP-3, con aceptación de 3,30–3,50 tokens por paso.
- Capacidades de agente y razonamiento multi-paso (soportadas por tool calling paralelo y contexto largo).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno extensas gracias a su ventana de 1M tokens y a la caché KV en FP8, que en `4× B200` alcanza 7.519.417 tokens (28,68× concurrencia a 262K de contexto).
- Generación de código en producción: el soporte de tool calling paralelo (PASS 2/2) y la precisión de 98,78% en HumanEval-164 permiten integrarlo en pipelines de CI/CD para revisión, generación de tests y parcheo automático.
- Análisis de documentos extensos con imágenes: la combinación de visión nativa y contexto de 1M tokens permite procesar informes, contratos o expedientes completos con figuras y tablas en una sola pasada.
- Agentes autónomos multi-paso: el razonamiento multi-paso con tool calling y decodificación especulativa (3,3–3,5 tokens/paso) reduce la latencia en bucles de agente.
- Asistente matemático y analítico: con 97,67% en GSM8K-300, es adecuado para resolución de problemas aritméticos y tutoría.
- Despliegue soberano en infraestructura propia: la licencia MIT y la compatibilidad con vLLM mainline sin parches facilitan el despliegue en clústeres Hopper a coste reducido (−60% frente a B200 on-demand, 22,40 USD/h frente a 56,00 USD/h).
- Servicio de inferencia de alto rendimiento: en `4× B200` alcanza 11.827,4 tok/s agregados a concurrencia 64 con TTFT p50 de 205,9 ms.

## Benchmarks y rendimiento

| Metrica | Upstream MXFP4 (4× B200) | CQL NVFP4 (4× B200, W4A4) | CQL NVFP4 (8× H100, W4A16) |
|---|---:|---:|---:|
| Huella en disco (48 shards) | 475,25 GiB | 399,51 GiB | 399,51 GiB |
| Kernel MoE seleccionado | TrtLlmMxfp4Mxfp8 (W4A8) | TrtLlmNvFp4 (W4A4) | HummingIndexedExperts (W4A16) |
| VRAM de pesos por GPU | 128,29 GiB | 101,89 GiB | 53,96 GiB (Engram en RAM) |
| Caché KV GPU (262K ctx) | 1.579.654 tok (6,03×) | 7.519.417 tok (28,68×) | 1.631.546 tok (6,22×) |
| Decode c=1 (TTFT p50) | 656,9 tok/s (29,9 ms) | 623,5 tok/s (28,5 ms) | 247,6 tok/s (53,3 ms) |
| Agregado c=4 (por stream) | 1.691,5 tok/s (422,9) | 1.831,5 tok/s (457,9) | 799,6 tok/s (199,9) |
| Agregado c=16 (por stream) | 4.912,1 tok/s (307,0) | 5.079,3 tok/s (317,5) | 1.365,1 tok/s (85,3) |
| Agregado c=32 (por stream) | 7.619,5 tok/s (238,1) | 8.208,3 tok/s (256,5) | 2.244,3 tok/s (70,1) |
| Agregado c=64 (TTFT p50) | 11.298,5 tok/s (275,5 ms) | 11.827,4 tok/s (205,9 ms) | 2.712,9 tok/s (836,0 ms) |
| Aceptación DSpark (c=64) | 3,333 tok/step (58,3%) | 3,327 tok/step (58,2%) | 3,300 tok/step (57,5%) |
| Tool calling paralelo | PASS (2/2) | PASS (2/2) | PASS (2/2) |
| GSM8K-300 | 97,67% (293/300) | 98,00% (294/300) | 97,67% (293/300) |
| HumanEval-164 | 97,56% (160/164) | 96,95% (159/164) | 98,78% (162/164) |
| Coste por hora (CANADA-1) | 56,00 USD/h | 56,00 USD/h | 22,40 USD/h |

## Requisitos de hardware

- `4× B200` (TP=4, W4A4): 101,89 GiB/GPU con Engram en VRAM; 7.519.417 tokens de caché KV a 262K de contexto.
- `2× B200` (con Engram offloaded a CPU, 97,6 GiB de RAM): 152,83 GiB/GPU, 619.692 tokens KV.
- `2× B300`: 152,83 GiB/GPU con más de 120 GiB libres por GPU, o ~202 GiB/GPU con Engram en VRAM.
- `4× RTX PRO 6000 96GB` (SM120, W4A4 B12X): 77,56 GiB/GPU con Engram en CPU, encaja en 384 GiB totales con 7–12 GiB/GPU para activaciones y caché KV.
- `8× H100 80GB NVLink` (TP=8, W4A16 Humming): 53,96 GiB/GPU con Engram en RAM; 1.631.546 tokens KV a 262K.
- `4× H200`: soportado en la matriz de despliegue Hopper.
- `8× A100 80GB` (SM80): fallback automático Marlin W4A16.
- Despliegue: vLLM mainline (`vllm/vllm-openai:nightly`, tag fijado `nightly-44d15cc43dd72c1ef9eca8e37ff08704897eb7b8`), sin parches. Configuración medida: `--kv-cache-dtype fp8`, `--speculative-config '{"method":"dspark","num_speculative_tokens":4}'`, `--max-model-len 262144`, `--enable-prefix-caching`.
- Throughput medido: 11.827,4 tok/s agregados a c=64 en `4× B200`; 2.712,9 tok/s a c=64 en `8× H100`.
- No cabe en GPU de consumo (el propio repositorio ocupa 399,51 GiB en disco).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (upstream MXFP4) | 552B MoE / 763B total | 1M | HumanEval 97,56%, GSM8K 97,67% | no disponible en la informacion | Hugging Face |
| DeepSeek-V4.1-Flash-1214-NVFP4 (este) | 552B MoE / 763B total | 1M | HumanEval 96,95% (B200) / 98,78% (H100), GSM8K 98,00% / 97,67% | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1214-Hopper-W4A8 | 552B MoE / 763B total | 1M | hasta 7.866 tok/s a c=256 | no disponible en la informacion | Hugging Face (canada-quant) |

## Limitaciones y advertencias

- El recuento de parámetros del repositorio no está verificado; el tamaño de los pesos se ha obtenido de la model card del autor.
- Los benchmarks publicados corresponden a ventana de 262.144 tokens, no al máximo de 1M.
- En `4× B200`, HumanEval-164 cae 0,61 puntos porcentuales respecto al upstream MXFP4 (96,95% frente a 97,56%); la variante Hopper W4A16 es la que mejora (+1,22 pp).
- La calibración de activaciones se realizó sobre 512 prompts; no se documenta la cobertura en dominios fuera de esa muestra.
- El modelo requiere hardware de datacenter (B200, B300, H100, H200, A100 o RTX PRO 6000); no es desplegable en GPU de consumo.
- No se dispone de información sobre idiomas soportados ni sobre sesgos conocidos.
- Licencia MIT: permite uso comercial sin restricciones adicionales documentadas.
- El modelo base es de terceros (deepseek-ai); las garantías de precisión y seguridad dependen del checkpoint original y de la calibración aplicada.

## Enlaces

- Hugging Face: https://huggingface.co/canada-quant/DeepSeek-V4.1-Flash-1214-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint Hopper W4A8: https://huggingface.co/canada-quant/DeepSeek-V4.1-Flash-1214-Hopper-W4A8
- Canada Quant Labs: https://cql.ca
