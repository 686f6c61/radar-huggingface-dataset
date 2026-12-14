# canada-quant/DeepSeek-V4.1-Flash-1214-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-NVFP4 es una cuantización calibrada del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por el laboratorio Canada Quant Labs (CQL) bajo el identificador `canada-quant/DeepSeek-V4.1-Flash-1214-NVFP4`. Se trata de un transformer MoE (mixture of experts) con arquitectura Engram, 552B parámetros en el backbone y 763B totales incluyendo Engram, con 8B de parámetros activos en prefill y 16B en decode, ventana de contexto de 1M tokens y visión nativa. El checkpoint resultante ocupa 399,51 GiB (48 shards) frente a los 475,25 GiB del original, una reducción del 15,9%.

El propósito de esta versión es ofrecer una cuantización NVFP4 (W4A4) con calibración real de activaciones por experto y MXFP4 para Engram, de modo que el modelo funcione en vLLM 0.35+ sin parches personalizados y aproveche los kernels nativos de Blackwell (SM100), Hopper (SM90), Ampere (SM80) y Blackwell SM120. La calibración de `w13_input_scale` y `w2_input_scale` en los 40 layers y 512 prompts es la diferencia principal frente a transcodificaciones comunitarias sin calibrar.

Es relevante porque permite desplegar un MoE de 763B con contexto de 1M en 4× B200 o 8× H100 con un coste por hora sensiblemente menor que el checkpoint original, manteniendo el rendimiento en tareas de código, matemáticas y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Engram, vision tower, DSpark MTP-3 y atención FP8 |
| Parametros totales | 763B (552B MoE + Engram) |
| Parametros activos | 8B en prefill / 16B en decode |
| Longitud de contexto | 1M tokens (benchmarks con `--max-model-len 262144`) |
| Tipos de cuantizacion | NVFP4 (W4A4), MXFP4-Engram, FP8 en atención, W4A16 en Hopper/Ampere (Humming/Marlin) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 399,51 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) en el que cada token activa solo una fracción de los parámetros: 8B en prefill y 16B en decode sobre un total de 763B. Incorpora una arquitectura denominada Engram, un tower de visión para entrada image-text-to-text, atención en FP8, expertos compartidos, router gates y un drafter MTP-3 (multi-token prediction) llamado DSpark que habilita decodificación especulativa. Los tags del repo mencionan además kernels específicos por arquitectura: `TrtLlmNvFp4` en Blackwell SM100, `HummingIndexedExperts` en Hopper SM90, `Marlin` en Ampere SM80 y `B12X` en Blackwell SM120.

La cuantización se realizó con calibración por experto: cada experto enrutado de los 40 layers lleva `w13_input_scale` y `w2_input_scale` medidos sobre 512 prompts diversos, con una cobertura del 98,98% de expertos activos. La model card indica que las transcodificaciones comunitarias sin calibrar dejan `input_scale = 1.0`, lo que supone un error de aproximadamente 1.124× respecto a las magnitudes reales de activación. El drafter DSpark MTP-3, el tower de visión, la atención FP8, los expertos compartidos y los router gates se mantienen byte a byte idénticos al modelo original. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de hasta 1M tokens.
- Generación de código y matemáticas (HumanEval-164 al 98,78% en H100 y GSM8K-300 al 97,67%).
- Capacidad multimodal image-text-to-text mediante vision tower nativo.
- Tool calling en paralelo (verificado PASS 2/2 en el harness de benchmarks).
- Decodificación especulativa con DSpark MTP-3 (aceptación de 3,30-3,50 tokens por paso).
- Soporte de agentes y razonamiento multi-paso mediante tool calling y contexto largo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de un cliente y documentos de referencia sin truncar.
- Generación de código en producción: soporta tool calling en paralelo y puede integrarse en pipelines de CI/CD para revisión, generación de tests o corrección automática, con HumanEval-164 de 98,78% en H100.
- Análisis de documentos largos con visión: al ser image-text-to-text, puede procesar capturas, PDFs escaneados o diagramas junto con texto en una misma ventana de 1M tokens.
- Asistentes de razonamiento matemático: GSM8K-300 al 97,67-98,00% lo hace adecuado para tutores automáticos o verificación de cálculos en entornos educativos.
- Agentes autónomos multi-paso: la combinación de tool calling paralelo, contexto de 1M y decodificación especulativa reduce la latencia en bucles de agente con muchas llamadas a herramientas.
- Despliegue en clústeres Hopper con coste reducido: en 8× H100 el checkpoint ofrece 247,6 tok/s single-stream y 2.712,9 tok/s a concurrencia 64 con un coste horario un 60% inferior al de 8× B200.
- Servicio de inferencia de alta concurrencia en Blackwell: en 4× B200 con dos réplicas TP=4 en paralelo alcanza 23.655 tok/s por nodo, adecuado para APIs de alto volumen.

## Benchmarks y rendimiento

| Metrica | Upstream MXFP4 (4× B200, TP=4) | CQL NVFP4 (4× B200, TP=4, W4A4) | CQL NVFP4 (8× H100 NVLink, TP=8, W4A16) |
|---|---:|---:|---:|
| Huella en disco (48 shards) | 475,25 GiB | 399,51 GiB | 399,51 GiB |
| Kernel MoE auto-seleccionado | TrtLlmMxfp4Mxfp8 (W4A8) | TrtLlmNvFp4 (W4A4) | HummingIndexedExperts (W4A16) |
| VRAM de pesos por GPU | 128,29 GiB | 101,89 GiB | 53,96 GiB (Engram en RAM) |
| KV cache GPU (ctx 262K) | 1.579.654 tok | 7.519.417 tok | 1.631.546 tok |
| Decode c=1 (TTFT p50) | 656,9 tok/s (29,9 ms) | 623,5 tok/s (28,5 ms) | 247,6 tok/s (53,3 ms) |
| Agregado c=4 (por stream) | 1.691,5 tok/s (422,9) | 1.831,5 tok/s (457,9) | 799,6 tok/s (199,9) |
| Agregado c=16 (por stream) | 4.912,1 tok/s (307,0) | 5.079,3 tok/s (317,5) | 1.365,1 tok/s (85,3) |
| Agregado c=32 (por stream) | 7.619,5 tok/s (238,1) | 8.208,3 tok/s (256,5) | 2.244,3 tok/s (70,1) |
| Agregado c=64 (TTFT p50) | 11.298,5 tok/s (275,5 ms) | 11.827,4 tok/s (205,9 ms) | 2.712,9 tok/s (836,0 ms) |
| Aceptacion DSpark (c=64) | 3,333 tok/step (58,3%) | 3,327 tok/step (58,2%) | 3,300 tok/step (57,5%) |
| Tool calling paralelo | PASS (2/2) | PASS (2/2) | PASS (2/2) |
| GSM8K-300 | 97,67% (293/300) | 98,00% (294/300) | 97,67% (293/300) |
| HumanEval-164 | 97,56% (160/164) | 96,95% (159/164) | 98,78% (162/164) |
| Coste horario nodo | 56,00 USD/h | 56,00 USD/h (2× DP = 23.655 tok/s) | 22,40 USD/h |

## Requisitos de hardware

- 4× B200 (SM100) con TP=4: VRAM de pesos de 101,89 GiB por GPU con Engram en VRAM, 7.519.417 tokens de KV cache a contexto 262K.
- 8× H100 80GB NVLink (SM90) con TP=8: VRAM de pesos de 53,96 GiB por GPU, Engram en RAM del host (97,6 GiB), 1.631.546 tokens de KV cache.
- 8× A100 80GB (SM80) y RTX PRO 6000 (SM120): despacho automático de kernels Marlin W4A16 y B12X W4A4 en vLLM 0.35+.
- No cabe en GPU de consumo: el checkpoint completo ocupa 399,51 GiB y el modelo base es de 763B parámetros.
- Despliegue: vLLM 0.35+ con `--kv-cache-dtype fp8`, `--speculative-config '{"method":"dspark","num_speculative_tokens":4}'`, `--max-model-len 262144` y `--enable-prefix-caching`. No se mencionan otras opciones de despliegue (llama.cpp, Ollama, TGI) en la información disponible.
- Throughput y latencia: ver tabla de benchmarks; en 8× B200 con dos réplicas TP=4 se alcanzan 23.655 tok/s por nodo a plena utilización, equivalente a 0,66 USD por 1M de tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (upstream MXFP4) | 763B totales / 8B-16B activos | 1M | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-NVFP4 (este) | 763B totales / 8B-16B activos | 1M | MIT | Hugging Face (canada-quant) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

La única comparativa documentada en la información disponible es frente al checkpoint upstream MXFP4. No se proporcionan datos de otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; debe asumirse el riesgo habitual de un modelo generativo de este tamaño.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base upstream.
- La cuantización NVFP4 introduce pérdida de precisión: en HumanEval-164 en B200 se observa una caída de 0,61 pp frente al upstream (96,95% vs 97,56%), aunque en H100 mejora 1,22 pp.
- Requiere vLLM 0.35+ y kernels específicos por arquitectura; no hay soporte documentado para llama.cpp, Ollama o TGI.
- El despliegue en Hopper requiere alojar Engram en RAM del host (97,6 GiB), lo que añade requisitos de memoria del sistema.
- La calibración de activaciones se realizó sobre 512 prompts; el comportamiento fuera de esa distribución no está verificado.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/canada-quant/DeepSeek-V4.1-Flash-1214-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API y benchmarks de CQL: https://app.cql.ca/docs#deepseek-v41
- Web de Canada Quant Labs: https://cql.ca
- Endpoint de la API: https://api.cql.ca/v1
