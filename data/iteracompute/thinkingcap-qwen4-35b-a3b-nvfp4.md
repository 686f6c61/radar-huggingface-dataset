# IteraCompute/ThinkingCap-Qwen4-35B-A3B-NVFP4

## Resumen

ThinkingCap-Qwen4-35B-A3B-NVFP4 es una cuantización de precisión mixta publicada por IteraCompute sobre el modelo base bottlecapai/ThinkingCap-Qwen4-35B-A3B, un modelo multimodal de arquitectura MoE (Qwen4MoeForConditionalGeneration) orientado a razonamiento eficiente en tokens. El checkpoint aplica NVFP4 (E2M1, group_size=16) a los expertos enrutados FusedMoE y comprime la tabla Per-Layer Embedding (PLE) de 128 fragmentos a FP8-E4M3, reduciendo los pesos residentes en GPU a 24,57 GiB y el tamaño total en disco a 43,64 GiB frente a los 105,84 GiB del BF16 original.

La relevancia de esta versión radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en una única GPU de 32 GB (RTX 5090) o 40 GB (A100), manteniendo en BF16 nativo todos los subsistemas sensibles: capas Gated DeltaNet y Sparse-Attention, expertos compartidos, routers MoE, codificador visual, embeddings y tensores de decodificación especulativa (mtp). El modelo base reduce el número de tokens de razonamiento un 29 % de media (hasta un 47,4 % en GPQA-Diamond) manteniendo un 76,7 % de precisión media frente al 77,9 % de Qwen4-35B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal (Qwen4MoeForConditionalGeneration) con capas Gated DeltaNet y Sparse-Attention |
| Parametros totales | 35B (denominación del modelo; recuento sin verificar) |
| Parametros activos | 3B (denominación A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 group_size=16 en expertos FusedMoE; FP8-E4M3 en tabla PLE; BF16 nativo en el resto |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, W4A16) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 40 capas que combinan 30 capas Gated DeltaNet (atención lineal recurrente) y 10 capas de Sparse-Attention con indexador, más 256 expertos enrutados por capa (20.480 slices de expertos en total) y expertos compartidos. Incluye además un codificador visual (model.visual.*) para entrada image-text-to-text y tensores de decodificación especulativa (mtp.*). La cuantización NVFP4 se aplica exclusivamente a los stacks 3D FusedMoE (gate_up_proj y down_proj) con escalas por bloque FP8-E4M3 y weight_global_scale FP32 por experto; el resto de subsistemas permanece en BF16 byte a byte.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. El checkpoint cuantizado se construyó desde el commit fijado 1f67197aef0a39b03312a079d5cb2d745dd76b53 con verificación estructural previa y sumas SHA256 publicadas. La fidelidad de la cuantización se reporta con un SQNR medio de 20,476 dB (mínimo 20,41 dB) y un RMSE aproximado del 9,47 %.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think), con reducción media del 29 % en tokens de razonamiento respecto al base.
- Procesamiento multimodal image-text-to-text mediante codificador visual integrado.
- Razonamiento matemático y de dominio científico (el modelo base reporta GPQA-Diamond con un 47,4 % menos de tokens de pensamiento).
- Soporte multilingüe, con inglés y chino como idiomas principales.
- Decodificación especulativa mediante tensores mtp preservados en BF16.
- Capacidad de ejecución en una sola GPU de 32 GB gracias a la cuantización NVFP4 y al offload opcional de la tabla PLE a RAM o SSD.
- No se documenta en la información disponible soporte explícito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Razonamiento científico en GPU de consumo: el modelo puede ejecutar tareas de tipo GPQA-Diamond en una RTX 5090 de 32 GB gracias a sus 24,57 GiB de pesos residentes, con un modo de pensamiento que reduce hasta un 47,4 % los tokens generados en ese benchmark.
- Asistente multimodal local: al incluir codificador visual y pipeline image-text-to-text, permite describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados sin salir de una única GPU.
- Despliegue en servidores con A100 de 40 GB: la huella de 24,57 GiB deja margen para KV cache y lotes concurrentes en vLLM, adecuado para servicios internos de razonamiento con latencia controlada.
- Evaluación de cuantizaciones en investigación: el checkpoint publica SQNR, SHA256SUMS y quantization-run.json, lo que lo convierte en una referencia reproducible para estudiar el impacto de NVFP4 frente a BF16 en modelos MoE.
- Prototipado de razonamiento eficiente en tokens: útil para aplicaciones donde el coste por token de salida importa, como resúmenes analíticos o clasificación con justificación, aprovechando la reducción del 29 % de tokens de pensamiento.
- Inferencia multilingüe inglés-chino: adecuado para equipos que necesitan un modelo bilingüe con capacidades de razonamiento y visión en el mismo checkpoint.
- Offload de la tabla PLE a RAM o NVMe: en entornos con VRAM limitada pero con memoria de sistema abundante, permite servir el modelo con vLLM usando disk_offload para la tabla de 19,07 GiB.

## Benchmarks y rendimiento

| Metrica | ThinkingCap-Qwen4-35B-A3B | Qwen4-35B-A3B (base) |
|---|---|---|
| Precisión media | 76,7 % | 77,9 % |
| Reducción de tokens de pensamiento | -29 % de media (rango 19 % a 47 %) | referencia |
| GPQA-Diamond (reducción de tokens) | -47,4 % | referencia |
| SQNR medio de pesos (checkpoint NVFP4) | 20,476 dB (mín. 20,41 dB) | no aplica |
| RMSE de cuantización | ~9,47 % | no aplica |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 24,57 GiB de pesos residentes en GPU; la tabla PLE de 19,07 GiB puede residir en RAM o SSD con `--engram-config '{"disk_offload":true}'` en vLLM.
- GPU recomendadas: RTX 5090 de 32 GB (objetivo principal, arquitectura Blackwell con soporte NVFP4), A100 de 40 GB; el BF16 original requería ~67,69 GiB en GPU (96 GB o 2×48/80 GB).
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB; en GPUs sin soporte NVFP4 nativo el rendimiento puede degradarse.
- Opciones de despliegue: vLLM (librería declarada del checkpoint, con compressed-tensors); no se documentan soportes de llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantización | Licencia | Huella en GPU |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-NVFP4 | 35B (3B activos) | no disponible | NVFP4 + FP8 PLE, safetensors | Apache-2.0 | 24,57 GiB |
| bottlecapai/ThinkingCap-Qwen4-35B-A3B | 35B (3B activos) | no disponible | BF16 | Apache-2.0 | ~67,69 GiB |
| IteraCompute/ThinkingCap-Qwen4-35B-A3B-MXFP4 | 35B (3B activos) | no disponible | MXFP4 | Apache-2.0 | no disponible |

La alternativa MXFP4 del mismo autor está orientada a plataformas sin soporte NVFP4 nativo; la información disponible no detalla su huella exacta ni su SQNR.

## Limitaciones y advertencias

- La cuantización NVFP4 introduce un RMSE aproximado del 9,47 % en los expertos enrutados; aunque el SQNR es alto, puede haber degradación en tareas sensibles a precisión numérica.
- El recuento de parámetros (35B totales, 3B activos) no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- El soporte de NVFP4 depende de hardware Blackwell (RTX 5090) o de kernels compatibles en vLLM; en otras GPUs el rendimiento o la compatibilidad pueden verse reducidos.
- No se documentan longitudes de contexto máximas ni cobertura completa de idiomas más allá de inglés, chino y multilingüe genérico.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de seguridad o sesgos en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los tensores de decodificación especulativa en producción.
- El checkpoint tiene solo 41 descargas y 0 likes, por lo que su validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Variante MXFP4: https://huggingface.co/IteraCompute/ThinkingCap-Qwen4-35B-A3B-MXFP4
- Colección de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Sitio del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
