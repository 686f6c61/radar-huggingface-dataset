# beanscrack/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización comunitaria de precisión mixta NVFP4/FP8 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario beanscrack. El modelo base es un transformer MoE multimodal (image-text-to-text) de Qwen con 56.800 millones de parámetros totales y, según la nomenclatura del nombre, 3.000 millones de parámetros activos por token. Esta versión reduce el peso del checkpoint de 113,7 GB en BF16 a 45,6 GB manteniendo el cabezal MTP en BF16 para que la decodificación especulativa siga funcionando.

La cuantización se ha realizado con NVIDIA Model Optimizer (ModelOpt) mediante PTQ y está calibrada con una mezcla de datos sesgada hacia código: trazas de agentes de ingeniería de software, programación competitiva, matemáticas, instrucciones multilingües e instrucciones generales. El resultado es un checkpoint con `quant_algo: MIXED_PRECISION` pensado para vLLM sobre GPUs NVIDIA Blackwell (SM100/SM120).

Su relevancia es doble: por un lado demuestra la viabilidad de NVFP4 con escalas estáticas en los expertos enrutados de un MoE grande; por otro, la calibración específica en código lo hace especialmente interesante para despliegues de agentes de programación en producción, un nicho donde las cuantizaciones genéricas suelen degradar más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atención lineal Gated DeltaNet, atención QSA, hyper-connections y cabezal MTP |
| Parametros totales | 56.823.261.843 (56,8 B) |
| Parametros activos | 3 B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo de vLLM (máximo del modelo base no disponible) |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados), FP8 W8A8 (atención Gated DeltaNet y QSA), FP8 weight-only (tabla de embeddings PLE), KV cache FP8 E4M3; resto en BF16 |
| Idiomas soportados | no disponible (la calibración incluye datos multilingües) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint ModelOpt HF con `hf_quant_config.json`); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados por capa en las 40 capas, atención híbrida que combina Gated DeltaNet (atención lineal) con QSA, hyper-connections y un cabezal MTP (multi-token prediction) para decodificación especulativa. La cuantización respeta esta estructura: los expertos enrutados pasan a NVFP4 W4A4 con bloques de 16 elementos y escalas de bloque en FP8; las proyecciones de atención lineal y QSA a FP8 W8A8 por tensor; la tabla de embeddings PLE de 20.500 millones de entradas a FP8 weight-only; y la KV cache a FP8 E4M3. Permanecen en BF16 los embeddings de tokens, el LM head, los expertos compartidos, las puertas del router, las hyper-connections, el indexador QSA, la torre de visión y el cabezal MTP.

La calibración se hizo con ModelOpt `hf_ptq.py` sobre 512 muestras de 2.048 tokens: 128 de Nemotron-SFT-SWE-v2, 128 de Nemotron-Competitive-Programming-v1, 96 de Nemotron-SFT-Multilingual-v1, 64 de Nemotron-Math-v2 y 96 de Magpie-Pro-MT-300K. Las escalas estáticas de los pesos NVFP4 se obtuvieron por búsqueda MSE con barrido de escalas FP8, y las escalas de activación por calibración de máximos. Para exportar la tabla PLE de 20.500 millones de entradas fue necesario un parche que convierte los pesos FP8 en trozos de filas sobre CPU, evitando una asignación de 76 GiB en GPU con salida byte-idéntica.

## Capacidades

- Generación de texto y razonamiento con modo thinking (soporte de `--reasoning-parser qwen4` en vLLM).
- Generación de código y matemáticas, con calibración específica en trazas de agentes de software y programación competitiva.
- Capacidades multimodales de entrada image-text-to-text heredadas del modelo base (torre de visión intacta en BF16).
- Tool calling y function calling (`--tool-call-parser qwen4`).
- Razonamiento multi-paso y flujos de agente.
- Decodificación especulativa MTP con `num_speculative_tokens: 3`, operativa porque el cabezal MTP se conserva en BF16.
- Capacidades multilingües (la calibración incluye 96 muestras multilingües; el listado exacto de idiomas no está disponible).

## Casos de uso

- Agentes de ingeniería de software: la calibración con trazas de Nemotron-SFT-SWE-v2 lo hace adecuado para tareas de edición de repositorios, parcheo de código y resolución de issues en pipelines de CI/CD con tool calling.
- Asistente de programación competitiva: el sesgo de calibración hacia Nemotron-Competitive-Programming-v1 favorece la generación de algoritmos y soluciones en Python y C++.
- Servicio de razonamiento matemático: GSM8K al 97,5% en vLLM con decoding greedy lo sitúa como opción para tutoría o verificación de cálculos paso a paso.
- Atención al cliente con contexto largo: la ventana de 32.768 tokens configurada permite conversaciones multi-turno y documentos extensos en un solo prompt.
- Procesamiento de documentos con imagen: la torre de visión en BF16 permite extracción de información de capturas, diagramas y formularios junto con texto.
- Despliegue de bajo coste en Blackwell: los 45,6 GB permiten servir el modelo en una sola GPU de 96 GB (RTX PRO 6000) con margen para KV cache FP8 y decodificación especulativa, reduciendo el coste por token frente al BF16.
- Automatización de revisión de código en producción: integración vía vLLM con tool calling y parsers específicos de Qwen4 para conectar con linters, tests y sistemas de tickets.

## Benchmarks y rendimiento

| Métrica | BF16 | NVFP4 (esta versión) |
|---|---|---|
| Wikitext-2 test PPL (llama.cpp) | 7,2988 ± 0,137 | 7,3496 ± 0,137 (+0,7%) |
| Code PPL, Python + C++ (llama.cpp) | 3,1448 ± 0,057 | 3,1911 ± 0,058 (+1,5%) |
| Code KLD media vs BF16 | — | 0,0940 |
| Code KLD mediana | — | 0,0102 |
| Mismo top-1 token que BF16 (código) | — | 91,2% |
| GSM8K-200, vLLM, thinking off | — | 97,5% (195/200) |
| GSM8K-200, GGUF mismo checkpoint, llama-server | — | 97,0% (194/200) |
| GSM8K-200, BF16 GGUF, llama-server | 98,0% (196/200) | — |

Rendimiento con decodificación especulativa MTP (GSM8K-200, 32 peticiones concurrentes, vLLM):

| Métrica | Sin MTP | Con MTP (3 tokens) |
|---|---|---|
| Precisión GSM8K-200 | 97,5% | 98,5% (197/200) |
| Throughput de salida | 1.628 tok/s | 2.498 tok/s (1,53×) |
| Longitud media de aceptación | — | 2,90 tokens por paso (63,4% de aceptación; por posición 0,94 / 0,65 / 0,31) |

No se han publicado resultados de benchmarks completos (MMLU, HumanEval u otros) en la información disponible; el autor indica explícitamente que estas son comprobaciones pequeñas, no una suite completa.

## Requisitos de hardware

- VRAM estimada: 45,6 GB de pesos más KV cache FP8 y overhead; con `--gpu-memory-utilization 0.90` en una GPU de 96 GB queda margen amplio para 32.768 tokens de contexto.
- GPU recomendadas: NVIDIA Blackwell SM100/SM120 (RTX PRO 6000 de 96 GB es la plataforma de referencia probada). NVFP4 requiere arquitectura Blackwell; no funciona en Ampere, Ada ni Hopper para las capas NVFP4.
- Consumer GPU: no cabe en GPUs de consumo actuales de 24 GB; requiere al menos una Blackwell de centro de datos o workstation con 96 GB para el checkpoint completo.
- Opciones de despliegue: vLLM (build con soporte Qwen4, commit `ce124f7` de la PR #71659, CUDA 13.2); llama.cpp/llama-server mediante el GGUF del mismo checkpoint.
- Latencia y throughput: 2.498 tok/s de salida con MTP y 32 peticiones concurrentes en RTX PRO 6000; 1.628 tok/s sin MTP.
- Nota operativa: el primer arranque compila kernels de FlashInfer por JIT y puede tardar más de 10 minutos; los arranques posteriores usan la caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 56,8 B totales / 3 B activos | 32.768 en config de ejemplo | NVFP4 + FP8 mixta, calibrada en código | Apache 2.0 | HF (beanscrack) |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8 B totales / 3 B activos | no disponible | BF16 | Apache 2.0 | HF (Qwen) |
| Otras builds NVFP4 públicas del mismo modelo base | 56,8 B totales / 3 B activos | no disponible | NVFP4 con calibración en chat general | Apache 2.0 | HF (comunidad) |
| GGUF NVFP4 del mismo checkpoint (beanscrack) | 56,8 B totales / 3 B activos | no disponible | GGUF para llama.cpp | Apache 2.0 | HF (beanscrack) |

No se dispone de datos de benchmarks comparativos frente a otras cuantizaciones del mismo modelo ni frente a modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Cuantización comunitaria no oficial: no está hecha ni respaldada por Qwen ni por NVIDIA; para capacidades, uso previsto y limitaciones debe consultarse la model card del modelo base.
- Requiere GPU Blackwell (SM100/SM120); no es desplegable en hardware anterior.
- El soporte de Qwen4 en vLLM es reciente y se probó sobre un build concreto (commit `ce124f7`); conviene fijar la versión en producción.
- La calibración sesgada a código puede degradar ligeramente el rendimiento en dominios generales o de chat conversacional frente a cuantizaciones calibradas con datos generales.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo ni de seguridad para esta cuantización.
- Los benchmarks publicados son comprobaciones reducidas (GSM8K-200, perplejidad en wikitext y código), no una evaluación completa; no deben extrapolarse a todas las tareas.
- El listado de idiomas soportados no está disponible; la calibración multilingüe es limitada (96 muestras).
- El primer arranque en vLLM implica compilación JIT de FlashInfer de más de 10 minutos, lo que afecta a despliegues efímeros o autoescalado.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del mismo checkpoint: https://huggingface.co/beanscrack/Qwen4-35B-A3B-NVFP4-GGUF
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- PR de soporte Qwen4 en vLLM: https://github.com/vllm-project/vllm/pull/71659
- Dataset Nemotron-SFT-SWE-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-SWE-v2
- Dataset Nemotron-Competitive-Programming-v1: https://huggingface.co/datasets/nvidia/Nemotron-Competitive-Programming-v1
- Dataset Nemotron-SFT-Multilingual-v1: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Multilingual-v1
- Dataset Nemotron-Math-v2: https://huggingface.co/datasets/nvidia/Nemotron-Math-v2
- Dataset Magpie-Pro-MT-300K-v0.1: https://huggingface.co/datasets/Magpie-Align/Magpie-Pro-MT-300K-v0.1
