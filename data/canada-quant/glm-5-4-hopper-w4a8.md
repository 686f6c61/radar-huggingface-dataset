# canada-quant/GLM-5.4-Hopper-W4A8

## Resumen

GLM-5.4-Hopper-W4A8 es una cuantización mixta W4A8 (MXFP4 para los expertos MoE enrutados y FP8 por bloques de 128 para el resto de proyecciones) del modelo multimodal zai-org/GLM-5.4, realizada por Canada Quant Labs Inc. (CQL) directamente desde los pesos BF16 originales, sin doble cuantización. El modelo base es un LoopLM multimodal de tipo MoE con 78 capas físicas que se expanden a 106 slots de ejecución efectivos (26 prelude, un núcleo en bucle de 28 capas ejecutado dos veces y 24 coda), más una capa MTP física (NextN, capa 78) y un codificador de visión de 24 capas. El autor indica que el modelo base tiene 754B parámetros.

La cuantización reduce el peso del repositorio a 388,4 GiB, frente a los 705 GiB del modelo FP8 de referencia, lo que permite ejecutar el contexto nativo completo de 1.048.576 tokens (1M) con MTP-3 y CUDA graphs tanto en 8× H100 80GB (DCP=8) como en 8× H200 141GB (TP=8). Es relevante porque demuestra que una cuantización agresiva a 4 bits en la parte MoE, manteniendo BF16 en embeddings, normas, gates del router, indexadores DSA y el codificador de visión, conserva la calidad del modelo FP8 en GSM8K, HumanEval, MMLU-Pro y AIME 2025 en los tres niveles de esfuerzo de razonamiento (low, high y max).

El repositorio está orientado exclusivamente a vLLM sobre hardware Hopper (SM90a) mediante el formato compressed-tensors, con licencia MIT heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoopLM multimodal MoE: 78 capas físicas / 106 slots efectivos (26 prelude + bucle de 28 capas ×2 + 24 coda), Dual-Bank MLA + DSA Top-2048, atención deslizante de 128 tokens en el ciclo 1, codificador de visión de 24 capas, capa MTP física (NextN, capa 78) |
| Parámetros totales | 754B (según el autor del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | Mixta: MXFP4 E2M1 (grupo 32, W4A8) en 75 capas MoE del tronco; FP8 E4M3 por bloques [128,128] (W8A8) en atención, indexadores, MLP denso (capas 0-2), expertos compartidos y expertos MoE de la capa MTP 78; BF16 sin cuantizar en 892 tensores (embeddings, lm_head, normas, gates del router, pesos de proyección del indexador DSA, codificador de visión y merger) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato compressed-tensors, mixed-precision para vLLM) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura LoopLM: un tronco de 78 capas físicas que se despliega en 106 slots de ejecución efectivos, con una región en bucle de 28 capas ejecutada dos veces (`loop_cycles=2`), un prelude de 26 capas y una coda de 24 capas. La atención combina Dual-Bank MLA con DSA de top-2048 y ventana deslizante de 128 tokens en el ciclo 1. Incluye una capa MTP (NextN) para decodificación especulativa y un codificador de visión de 24 capas con merger para la entrada multimodal. El tamaño total indicado por el autor es de 754B parámetros.

La versión W4A8 se ha obtenido cuantizando directamente desde los pesos BF16 con búsqueda de escalas `UE8M0` por minimización del error cuadrático medio (Min-MSE) para MXFP4 en los 57.600 expertos enrutados del tronco (coseno medio 0,993771, mínimo 0,992604, cero valores no finitos), mientras que 1.444 tensores no enrutados y de la capa MTP se han cuantizado a FP8 por bloques de 128 (coseno medio 0,999650). En vLLM se despachan kernels nativos Hopper: `HummingGroupedExperts [w=float4e2m1, a=float8_e4m3fn]` en las 75 capas MoE del tronco, `FlashInferFp8DeepGEMMDynamicBlockScaledKernel` en 510 lineales del tronco y 8 de MTP, y `FlashInferExperts` FP8 en la capa MoE MTP. No se dispone de información sobre datos de entrenamiento, composición del dataset ni procesos de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso con tres niveles nativos de esfuerzo de razonamiento (`low`, `high`, `max`) y salida máxima de 131.072 tokens.
- Generación de código verificada en HumanEval (157-162 aciertos de 164 según nivel de esfuerzo).
- Resolución de problemas matemáticos (GSM8K, AIME 2025) con decodificación verificada de hasta 100% de tasas de parada.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`) mediante codificador de visión de 24 capas preservado íntegramente en BF16.
- Decodificación especulativa mediante capa MTP (NextN) integrada, con MTP-3 verificado a contexto completo de 1M.
- Atención dispersa DSA (top-2048) y ventana deslizante para mantener latencia acotada en contextos de 1M de tokens.
- Compatibilidad con cuantización mixta nativa de vLLM (`compressed-tensors`).

## Casos de uso

- Atención sobre documentos masivos: el contexto nativo de 1M de tokens permite procesar legalizaciones, expedientes o bases de código completas en una sola petición, manteniendo 175,9 tok/s de decode en 8× H100 y 197,6 tok/s en 8× H200 a 1.012.125 tokens de contexto.
- Servicio de inferencia de alta concurrencia: con 1.115 tok/s en H200 y 1.052 tok/s en H100 a concurrencia C=128, es adecuado para API multi-cliente con lotes grandes.
- Razonamiento matemático y competiciones: la combinación de nivel `max` de esfuerzo y FP8 preserva el 96,7% en AIME 2025 `max` con cero bucles repetitivos verificados.
- Generación y revisión de código en procesos de integración continua: HumanEval del 98,78% en `high` (162/164) permite usar el modelo como generador o validador en pipelines de revisión.
- Análisis visual documental a escala: el codificador de visión BF16 sin degradar y el contexto de 1M simplifican el análisis de documentos extensos con páginas escaneadas en una sola pasada.
- Investigación sobre cuantización en hardware Hopper: sirve como referencia reproducible para estudiar el impacto de MXFP4 W4A8 en arquitecturas LoopLM con kernels nativos de vLLM.

## Benchmarks y rendimiento

Resultados medidos por el autor en 8× H100 80GB SXM5 con `vllm/vllm-openai:glm54` y `max_output_tokens=131072`, comparados con GLM-5.4-FP8 (705 GiB) en 8× H200 (`sglang`, `max_output_tokens=65536`):

| Benchmark | Esfuerzo | GLM-5.4-FP8 (705 GiB) | GLM-5.4-Hopper-W4A8 (388 GiB) | Parada % |
|---|---|---|---|---|
| GSM8K (n=100) | low | 99,00% | 98,00% | 100,0% |
| GSM8K (n=100) | high | 98,00% | 98,00% | 100,0% |
| GSM8K (n=100) | max | 98,00% | 97,00% | 100,0% |
| HumanEval (n=164) | low | 94,51% (155/164) | 95,73% (157/164) | 100,0% |
| HumanEval (n=164) | high | 98,17% (161/164) | 98,78% (162/164) | 100,0% |
| HumanEval (n=164) | max | 98,78% (162/164) | 98,17% (161/164) | 100,0% |
| MMLU-Pro (n=100) | low | 86,00% | 84,00% | 100,0% |
| MMLU-Pro (n=100) | high | 88,00% | 88,00% | 100,0% |

No se han publicado resultados adicionales de benchmarks en la información disponible (MMLU-Pro `max`, AIME 2025 y otras variaciones aparecen truncados o sin cifras completas en la model card consultada).

Rendimiento verificado por el autor:
- 8× H100 80GB (DCP=8): contexto completo 1M con MTP-3; 175,9 tok/s decode a 1.012.125 tokens; 1.052 tok/s en lote a C=128.
- 8× H200 141GB (TP=8): 65,6 GiB/GPU de caché KV; 197,6 tok/s decode a 1.012.125 tokens; 1.115 tok/s en lote a C=128.

## Requisitos de hardware

- El repositorio pesa 388,4 GiB, con lo que requiere un nodo multi-GPU Hopper; no cabe en una única GPU H100 80GB ni en GPUs de consumo individuales.
- Configuración verificada en 8× H100 80GB SXM5 (DCP=8, ~1,43M tokens de KV) y 8× H200 141GB SXM5 (TP=8, 65,6 GiB/GPU de caché KV).
- Solo se soportan kernels nativos SM90a (H100 y H200); en hardware no Hopper los kernels MXFP4/FP8 no están disponibles.
- Despliegue: exclusivamente vLLM (`vllm/vllm-openai:glm54`) con soporte `compressed-tensors`; no se menciona soporte para llama.cpp, Ollama ni TGI.
- El autor indica que puede ejecutarse con contexto nativo completo de 1M solo con DCP=8 en H100; con TP=8 el contexto máximo efectivo baja a 229K.

## Comparativa con modelos similares

| Modelo | Precisión | Tamaño (GiB) | Contexto | Mejor caso | Calidad AIME25 / HumanEval |
|---|---|---|---|---|---|
| GLM-5.4-Hopper-W4A8 (este) | MXFP4 + FP8 | 388,4 | 1M (DCP=8) / 229K (TP=8) | Lote alta concurrencia | 96,7% AIME25 max / 98,78% HumanEval high |
| GLM-5.4-Hopper-W4A8-MXFP8Src | MXFP4 + FP8 | 384,2 | 1M (DCP=8) / 229K (TP=8) | Menor huella | Sin datos completos en la información disponible |
| GLM-5.4-W4A16-GPTQ-MTP | GPTQ INT4 + FP8 | 418,7 | 1M (DCP=8) / 172K (TP=8) | Máxima calidad y C=1 | 100% AIME25 max (30/30) / 99,4% HumanEval |
| GLM-5.4-FP8 (referencia) | FP8 | 705 | 1M | Máximo contexto de referencia | 98,78% HumanEval max / 99,00% GSM8K low |

Las tres variantes cuantizadas comparten kernel stack vLLM/Hopper y licencia MIT; la variante W4A8+FP8 ofrece el mejor compromiso entre lote a alta concurrencia y calidad, mientras la GPTQ obtiene la calidad más alta y el mejor rendimiento a C=1.

## Limitaciones y advertencias

- No hay cifras de sesgos ni evaluación multilingüe publicadas; los idiomas soportados no se detallan en la model card.
- Riesgo de alucinación y de bucles repetitivos en razonamiento largo no cuantificado más allá de los conjuntos reportados; el autor mide "Rep Loops = 0" en los benchmarks mostrados, pero sin suite exhaustiva.
- Requiere exclusivamente hardware Hopper (SM90a); las GPUs Ampere o Ada no pueden ejecutar los kernels MXFP4/FP8 seleccionados.
- El contexto de 1M solo se alcanza con DCP=8 en 8× H100; configuraciones TP=8 quedan limitadas a 229K tokens en H100 y 1M en H200.
- La model card reporta datos de parámetros marcados como no verificados por la plataforma; no se debe inferir VRAM a partir del conteo.
- Los números de rendimiento proceden de un único entorno (8× H100 SXM5 y 8× H200 SXM5 con la imagen `vllm/vllm-openai:glm54`); pueden variar en otros clústeres.
- Licencia MIT heredada del modelo base según el autor, pero conviene verificar los términos reales del modelo `zai-org/GLM-5.4` antes de uso comercial en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/canada-quant/GLM-5.4-Hopper-W4A8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Variante MXFP8Src: https://huggingface.co/canada-quant/GLM-5.4-Hopper-W4A8-MXFP8Src
- Variante GPTQ: https://huggingface.co/canada-quant/GLM-5.4-W4A16-GPTQ-MTP
- Autores (Canada Quant Labs): https://cql.ca
- No se han encontrado artículos, blogs o papers adicionales en la información proporcionada.
