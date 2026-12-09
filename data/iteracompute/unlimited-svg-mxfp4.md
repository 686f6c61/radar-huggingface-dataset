# IteraCompute/Unlimited-SVG-MXFP4

## Resumen

Unlimited-SVG-MXFP4 es una cuantización en formato OCP MXFP4 del modelo baidu/Unlimited-SVG, un modelo multimodal de tipo MoE especializado en la generación de gráficos vectoriales SVG a partir de imágenes de entrada. Lo desarrolla IteraCompute, un proyecto independiente que publica builds cuantizados verificables de modelos abiertos. El modelo base lo crea Baidu y resuelve la conversión imagen-a-SVG con ventanas de contexto largas, suficiente para generar documentos SVG de más de 10.000 tokens de forma coherente.

La relevancia de esta build concreta está en el ahorro de memoria: reduce los pesos de 6,21 GiB en BF16 a 2,87 GiB, un 53,9% menos, manteniendo en BF16 nativo el codificador visual DeepEncoder (CLIP-L-14 y SAM-ViT-B), las capas de self-attention, los expertos compartidos y los routers. Esto permite ejecutar un modelo MoE multimodal en GPUs de consumo de 4 a 12 GB (RTX 3060, 3090, 4070, 4090, 5070, 5080, 5090) y en servidores Ampere, Hopper y AMD ROCm mediante el kernel Marlin W4A16 de vLLM.

El checkpoint tiene 3.336.106.240 parámetros totales y aproximadamente 0,5B parámetros activos por token, con soporte de contexto de hasta 32.768 tokens en la configuración de servicio recomendada. La licencia es MIT y los idiomas declarados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (deepseek_vl_v2 / deepseek_ocr) con DeepEncoder (CLIP-L-14 + SAM-ViT-B + proyector MLP) |
| Parámetros totales | 3.336.106.240 |
| Parámetros activos | ~0,5B por token |
| Longitud de contexto | 32.768 tokens (configuración de servicio recomendada) |
| Tipos de cuantización | MXFP4 (OCP microscaling, bloques de 32 elementos, escalas E8M0), W4A16, compressed-tensors; existe build NVFP4 alternativa |
| Idiomas soportados | inglés, chino |
| Licencia | MIT |
| Formato de pesos | safetensors (1 shard), librería vLLM con custom_code |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura deepseek_vl_v2 / deepseek_ocr: un codificador visual DeepEncoder compuesto por CLIP-L-14 y SAM-ViT-B con un proyector MLP, conectado a un decoder de lenguaje con mezcla de expertos. El decoder tiene una capa MLP densa inicial (layer 0) y 11 capas MoE, cada una con 64 expertos enrutados y 3 proyecciones por experto, además de expertos compartidos y routers por capa. El procesador de imagen opera a resolución global de 2048×2048 con `CROP_MODE = False`.

Esta build cuantizada no reentrena el modelo: parte del commit fijado `b639846504cd82058351bd2db65da17c4a848b6c` de baidu/Unlimited-SVG y aplica cuantización post-entrenamiento. Se cuantizan 2.115 matrices FFN y de expertos enrutados (1,21 GiB) con búsqueda de escala E8M0 por bloque de 32 elementos, evaluando tres candidatos de exponente (`floor(log2(amax/6)) + {-1, 0, +1}`) para minimizar el error cuadrático de reconstrucción. El resto de tensores (1,65 GiB) se conserva en BF16 byte a byte. Los detalles de entrenamiento del modelo base original no están disponibles en la información proporcionada.

## Capacidades

- Generación de SVG a partir de imágenes: conversión imagen-a-SVG con generación de documentos largos de más de 10.000 tokens.
- Procesamiento de imagen a resolución alta: entrada a 2048×2048 mediante DeepEncoder.
- Generación de texto multimodal: pipeline image-text-to-text.
- Razonamiento de horizonte largo: ventana de 32K tokens para mantener coherencia en salidas SVG extensas.
- Capacidades multilingües limitadas a inglés y chino.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso

- Vectorización automática de logotipos e iconos: el modelo recibe una imagen raster y genera el SVG correspondiente, adecuado para pipelines de diseño que necesitan activos vectoriales editables a partir de material existente.
- Conversión de bocetos y wireframes a gráficos vectoriales: con entrada a 2048×2048 y contexto de 32K tokens, puede producir SVG completos de diagramas y maquetas sin truncar la salida.
- Generación de ilustraciones vectoriales para documentación técnica: útil en flujos que requieren SVG ligeros y escalables en lugar de imágenes raster.
- Automatización de activos para web: integración en pipelines de build que convierten imágenes de marca en SVG optimizados, aprovechando el bajo uso de VRAM para ejecutarse en GPUs de consumo.
- Procesamiento por lotes en estaciones de trabajo modestas: con 2,87 GiB de pesos, cabe en GPUs de 4-8 GB (RTX 3060, 4070) y permite desplegar el servicio en hardware asequible.
- Servicio de inferencia en producción con vLLM: el checkpoint está empaquetado para vLLM con kernels Marlin W4A16, lo que facilita el despliegue en servidores A100, L40S, H100 y AMD ROCm.
- Investigación en cuantización: sirve como referencia reproducible para estudiar el impacto de MXFP4 frente a NVFP4 en modelos MoE multimodales, con scripts y sumas SHA256 publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de calidad publicados son métricas de fidelidad de cuantización:

| Métrica | Valor |
|---|---|
| SQNR medio de expertos MoE (MXFP4) | 18,981 dB |
| SQNR medio de expertos MoE (NVFP4, referencia del autor) | ~20,5 dB |
| Tamaño de pesos BF16 (base) | 6,21 GiB |
| Tamaño de pesos MXFP4 (esta build) | 2,87 GiB |
| Reducción de memoria de pesos | 53,9% |

## Requisitos de hardware

- VRAM estimada: 2,87 GiB solo de pesos; con caché KV de 32K tokens se recomienda un margen adicional, por lo que el autor indica GPUs de 4 GB en adelante.
- GPUs de consumo compatibles: RTX 3060 (4-6 GB), RTX 3090, RTX 4070, RTX 4090, RTX 5070, RTX 5080, RTX 5090.
- GPUs de servidor: A100, L40S, H100 mediante vLLM Marlin W4A16; también AMD Instinct con ROCm.
- Despliegue: vLLM con `--trust-remote-code`, `--max-model-len 32768`, `--max-num-seqs 1`, `--gpu-memory-utilization 0.85` y variables de entorno `VLLM_USE_V2_MODEL_RUNNER=0` y `TRITON_ALLOW_NON_CONSTEXPR_GLOBALS=1`.
- Otras opciones de despliegue (llama.cpp, Ollama, TGI): no disponible en la información proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG-MXFP4 (esta build) | 3,34B totales, ~0,5B activos | 32.768 | MXFP4 W4A16, safetensors | MIT | Hugging Face |
| Unlimited-SVG-NVFP4 (IteraCompute) | 3,34B totales, ~0,5B activos | 32.768 | NVFP4, safetensors | MIT | Hugging Face |
| baidu/Unlimited-SVG (BF16) | 3,34B totales, ~0,5B activos | no disponible | BF16, safetensors | MIT | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de tareas con modelos de otras familias.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el soporte de castellano no está declarado.
- Riesgo de alucinación en la generación de SVG: la salida puede contener elementos mal formados o incompletos en imágenes complejas, por lo que conviene validar el SVG generado.
- La cuantización MXFP4 introduce pérdida de fidelidad (18,981 dB SQNR) frente a BF16; la build NVFP4 del mismo autor reporta mayor SQNR en Blackwell.
- Requiere `--trust-remote-code` y código personalizado, lo que implica ejecutar código del repositorio en el entorno de inferencia.
- Configuración de servicio restrictiva: `--max-num-seqs 1` y sin caché de prefijos, lo que limita el throughput en cargas concurrentes.
- No hay información sobre sesgos del modelo base ni sobre restricciones adicionales de uso comercial más allá de la licencia MIT.
- Los datos de rendimiento y latencia no están publicados; es necesario medirlos en el hardware objetivo antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Unlimited-SVG-MXFP4
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- Build NVFP4 del mismo autor: https://huggingface.co/IteraCompute/Unlimited-SVG-NVFP4
- Toolkit de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Web del autor: https://iteracompute.com/
