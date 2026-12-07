# cleyesode/Qwen3.8-Flash-Next-RAZOR-65B-A6B-NVFP4-PLE-MTP-FP8

## Resumen
Qwen3.8-Flash-Next-RAZOR-65B-A6B-NVFP4-PLE-MTP-FP8 es una variante podada y cuantizada del modelo Qwen3.8-Flash-Next, publicada por el usuario cleyesode sobre el trabajo previo de Nickyang. Se trata de un modelo de mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text) en el que se ha aplicado una poda del 50% de los expertos mediante la metodología RAZOR, reduciendo el total de 512 a 256 expertos enrutados. Sobre esa base, cleyesode aplica cuantización NVFP4 a los expertos enrutados, FP8 a la tabla PLE y al módulo MTP, orientada a su despliegue en GPUs Blackwell sm120.

El modelo conserva 88.112 millones de parámetros totales según los pesos en safetensors, con aproximadamente 6.000 millones de parámetros activos por token (denominación A6B). Su interés principal radica en que permite servir un modelo de gran tamaño y contexto largo (hasta 200.000 tokens) en hardware de consumo relativamente modesto: la model card documenta un despliegue funcional en 4 GPUs RTX 5060 Ti de 16 GB con tensor parallelism y expert parallelism, con un consumo de VRAM de aproximadamente 61 GiB y 72 GiB de memoria de CPU.

La relevancia actual del modelo es doble: por un lado, demuestra que las técnicas de poda de expertos (RAZOR) combinadas con cuantización agresiva NVFP4 permiten reducir drásticamente los requisitos de memoria sin una pérdida aparentemente catastrófica de capacidades; por otro, ejemplifica el ecosistema de variantes comunitarias que surgen alrededor de los modelos Qwen y que se sirven con ramas recientes de vLLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer con GatedDeltaNet, QSA indexer, hyper-connections, PLE y MTP; multimodal image-text-to-text |
| Parámetros totales | 88.112.611.219 (según safetensors) |
| Parámetros activos | ~6B (denominación A6B) |
| Longitud de contexto | 200.000 tokens (configuración de servicio documentada) |
| Tipos de cuantización | NVFP4 W4A4 para expertos enrutados (grupo 16, escalas de bloque FP8, escalas globales FP32); BF16 para experto compartido, router, atención, QSA indexer, GatedDeltaNet, hyper-connections, embeddings, lm_head y visión; FP8 E4M3 para tabla PLE; FP8_block para MTP; KV cache sin cuantizar (aunque el ejemplo de servicio usa `--kv-cache-dtype fp8`) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `license: other` en la model card) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.8-Flash-Next, un MoE multimodal que incorpora componentes poco habituales: GatedDeltaNet (atención con estado recurrente lineal), un QSA indexer para atención dispersa, hyper-connections entre capas, una tabla PLE (probablemente n-gram o positional lookup embedding) y un módulo MTP (multi-token prediction) para decodificación especulativa. La variante RAZOR de Nickyang reduce el número de expertos enrutados de 512 a 256 (poda del 50%) mediante una metodología de poda de expertos que, según la model card, preserva de forma notable las capacidades previas a la poda y cuantización.

Sobre esa base, cleyesode aplica un flujo de cuantización personalizado con NVIDIA/Model-Optimizer (workflow `qwen4exp`): los expertos enrutados pasan a NVFP4 W4A4, mientras que el resto de componentes críticos se mantienen en BF16 para preservar precisión. La calibración se realizó sobre muestras curadas del dataset Nickyang/RazorCal, con una composición dominada por código (~24,1%), matemáticas (~17,3%), STEM en chino (~13,9%), seguimiento de instrucciones (~13,5%), conocimiento del mundo (~12,7%), tool calling (~10,5%) y ciencia (~8,0%). No se dispone de información sobre el número de tokens de entrenamiento original ni sobre si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 200.000 tokens.
- Procesamiento multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Generación de código y resolución de problemas algorítmicos, reforzada por la composición del dataset de calibración.
- Razonamiento matemático de nivel competitivo (problemas estilo AIME, cálculo, geometría).
- Tool calling y function calling: la configuración de vLLM incluye `--enable-auto-tool-choice` y `--tool-call-parser qwen3_xml`.
- Soporte de agentes y flujos multi-paso, con parser de razonamiento `qwen3` (etiquetas think).
- Capacidades multilingües, incluyendo STEM en chino según la calibración.
- Decodificación especulativa mediante MTP (multi-token prediction) con una tasa de aceptación documentada de en torno al 67-73%.
- Seguimiento estricto de instrucciones con restricciones de formato.

## Casos de uso
- Atención al cliente automatizada: con 200.000 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historiales extensos y documentación de producto adjunta sin truncar, manteniendo coherencia gracias a su ventana amplia.
- Generación de código en producción: el soporte de tool calling y el parser `qwen3_xml` permiten integrarlo en pipelines de CI/CD para revisión de parches, resolución de issues de GitHub y generación de tests, aprovechando su calibración en código (~24% del dataset).
- Análisis de documentos técnicos multimodales: al ser image-text-to-text, puede procesar capturas, diagramas y tablas junto con texto para extraer información estructurada en flujos de auditoría o extracción de datos.
- Asistente de investigación matemática: útil para derivaciones, verificación de demostraciones y resolución de problemas de competición, con capacidad de razonamiento extendido vía etiquetas think.
- Agentes autónomos con APIs externas: los ejemplos de calibración incluyen flujos agénticos multi-turno con APIs de clima, bolsa y comercio electrónico, lo que lo hace adecuado para orquestación de tareas con herramientas.
- Despliegue en laboratorios con hardware de consumo: la configuración documentada en 4 RTX 5060 Ti de 16 GB permite servir el modelo en entornos sin GPUs de datacenter, habilitando prototipado e investigación académica con presupuesto limitado.
- Procesamiento de corpus largos en lote: la combinación de chunked prefill, prefix caching y contexto de 200k permite analizar contratos, informes o repositorios completos en una sola pasada.

## Benchmarks y rendimiento
La model card indica que los benchmarks están "in-progress" y no publica resultados de MMLU, HumanEval, GSM8K ni similares. Los únicos datos de rendimiento disponibles son métricas de servicio (compute-only) con MTP habilitado:

| Tokens de entrada | Tokens de salida | TTFT (ms) | Prefill (tok/s) | TPOT (ms) | Decode (tok/s) | Latencia E2E (s) | Aceptación draft | Longitud media aceptada |
|---|---|---|---|---|---|---|---|---|
| 1.006 | 512 | 342 | 2.946 | 11,0 | 91,1 | 6,0 | 67,0% | 1,67 |
| 8.170 | 512 | 1.997 | 4.091 | 11,0 | 91,2 | 7,6 | 69,1% | 1,69 |
| 32.734 | 512 | 8.019 | 4.082 | 10,6 | 94,6 | 13,7 | 73,3% | 1,73 |
| 65.552 | 512 | 16.280 | 4.026 | 10,8 | 92,2 | 21,9 | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~61 GiB según la model card (configuración NVFP4 con PLE aislada y modelo shardeado).
- Memoria de CPU: ~72 GiB (necesaria por el offloading de la tabla PLE y el engram config).
- GPU recomendadas: el autor documenta funcionamiento en 4 x RTX 5060 Ti de 16 GB (Blackwell sm120) con tensor parallel 4 y expert parallel. La cuantización NVFP4 está orientada específicamente a GPUs Blackwell sm120; en arquitecturas anteriores (Ampere, Hopper) el soporte NVFP4 puede no estar disponible o requerir conversión.
- Cabe en GPU de consumo: sí, en un conjunto de 4 GPUs consumer Blackwell de 16 GB; no cabe en una única GPU consumer.
- Opciones de despliegue: vLLM en una rama reciente (configuración de ejemplo con `VLLM_USE_V2_MODEL_RUNNER=1`, expert parallel, prefix caching, chunked prefill, speculative decoding MTP y KV cache fp8). No se mencionan llama.cpp, Ollama ni TGI como opciones soportadas.
- Latencia y throughput: con 4 x RTX 5060 Ti, decode de ~91-95 tok/s y prefill de ~2.900-4.100 tok/s según longitud de entrada; TTFT de 342 ms para 1k tokens de entrada y 16,3 s para 65k tokens. MTP con FP8_block aporta ~1,4x de aceleración con ~70% de aceptación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| cleyesode/Qwen3.8-Flash-Next-RAZOR-65B-A6B-NVFP4-PLE-MTP-FP8 (este) | 88,1B totales, ~6B activos | 200k | NVFP4 + FP8 PLE/MTP | qwen-community-1.0 | Poda 50% de expertos, MTP en FP8 |
| cleyesode/Qwen3.8-Flash-Next-RAZOR-65B-A6B-NVFP4 | ~65B (denominación) | no disponible | NVFP4 + FP8 PLE, MTP BF16 | qwen-community-1.0 | Misma poda, mayor precisión en MTP |
| cleyesode/Qwen3.8-Flash-Next-RAZOR-96B-A6B-NVFP4 | ~96B (denominación) | no disponible | NVFP4 + FP8 PLE, MTP BF16 | qwen-community-1.0 | Poda 25% de expertos, menor pérdida |
| Nickyang/Qwen3.8-Flash-Next-RAZOR-65B-A6B-E256of512 | ~65B (denominación) | no disponible | sin cuantizar (base) | qwen-community-1.0 | Modelo base podado sin cuantización |

No se dispone de datos de benchmarks comparativos de calidad entre estas variantes en la información proporcionada.

## Limitaciones y advertencias
- La poda del 50% de expertos y la cuantización NVFP4 W4A4 pueden degradar la calidad respecto al modelo original; la model card afirma una retención "muy impresionante" pero no aporta benchmarks que lo cuantifiquen.
- Riesgo de alucinación inherente a los modelos generativos, potencialmente incrementado por la cuantización agresiva de los expertos.
- Idiomas soportados no documentados; la calibración incluye STEM en chino, pero no hay evaluación multilingüe publicada.
- La licencia qwen-community-1.0 impone condiciones específicas de uso comercial que deben revisarse antes de desplegar en producción; la model card la etiqueta como `license: other`.
- La cuantización NVFP4 está orientada a GPUs Blackwell sm120; el despliegue en otras arquitecturas puede no ser viable sin reconversión.
- Requiere una rama reciente de vLLM y variables de entorno específicas (`VLLM_USE_V2_MODEL_RUNNER`, `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB`, `PYTORCH_CUDA_ALLOC_CONF`) para funcionar correctamente; no es un modelo plug-and-play en stacks estándar.
- El consumo de CPU (~72 GiB) es elevado y puede ser un cuello de botella en servidores con memoria limitada.
- No hay informe de sesgos publicado; se desconoce el comportamiento en dominios sensibles.
- El número de descargas (56) y likes (2) es bajo, lo que sugiere poca validación comunitaria independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cleyesode/Qwen3.8-Flash-Next-RAZOR-65B-A6B-NVFP4-PLE-MTP-FP8
- Modelo base (poda RAZOR): https://huggingface.co/Nickyang/Qwen3.8-Flash-Next-RAZOR-65B-A6B-E256of512
- Variante 96B (poda 25%): https://huggingface.co/cleyesode/Qwen3.8-Flash-Next-RAZOR-96B-A6B-NVFP4
- Variante 65B con MTP en BF16: https://huggingface.co/cleyesode/Qwen3.8-Flash-Next-RAZOR-65B-A6B-NVFP4
- Dataset de calibración: https://huggingface.co/datasets/Nickyang/RazorCal
- Informe de verificación post-cuantización: https://huggingface.co/cleyesode/Qwen3.8-Flash-Next-RAZOR-65B-A6B-NVFP4-PLE-MTP-FP8/verification_report.txt
- Paper RAZOR (referencia arXiv en tags): arxiv:2609.30465
