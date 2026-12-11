# jasonjimnz/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion de precision FP4 (NVFP4) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario jasonjimnz. El trabajo aplica cuantizacion post-entrenamiento (PTQ) mediante NVIDIA Model Optimizer (`nvidia-modelopt`) para reducir el peso en disco y en VRAM del modelo original, manteniendo compatibilidad nativa con vLLM sobre hardware NVIDIA Blackwell. El objetivo es hacer viable el despliegue de un modelo MoE multimodal de gran contexto en GPUs de memoria limitada, como la DGX Spark o la RTX PRO 6000.

El modelo base es un transformer hibrido con mezcla de expertos (MoE) y atencion mixta: 30 capas de atencion lineal Gated DeltaNet y 10 capas de Qwen Sparse Attention (QSA). Incluye ademas un encoder visual y un modulo de prediccion multi-token (MTP) que permite decodificacion especulativa. La cuantizacion conserva en BF16 los componentes sensibles (routers MoE, proyecciones Q/K/V de las capas QSA, encoder visual, embeddings y cabeza de salida) y comprime a NVFP4 el resto, incluida una tabla de embeddings por capa (PLE) de 20B parametros.

La relevancia de esta ficha radica en que demuestra un patron de despliegue de modelos MoE multimodales de ultima generacion en precision de 4 bits con contexto de hasta 1M tokens, algo que hasta hace poco requeria multiples GPUs. El repositorio ocupa 121,1 GB, aunque el autor indica que el peso efectivo en disco de la version v2 es de 33,18 GiB tras la compresion de la tabla PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 30 capas Gated DeltaNet (atencion lineal) + 10 capas Qwen Sparse Attention (QSA); encoder visual; modulo MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible (el nombre sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en la configuracion de vLLM documentada |
| Tipos de cuantizacion | NVFP4 (`modelopt_fp4`) con escalas E4M3 por bloque de 16 y escala global FP32; modulos sensibles en BF16; KV cache en NVFP4 o FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida con dos mecanismos de atencion combinados: 30 capas de Gated DeltaNet, un tipo de atencion lineal con estado recurrente de tamano fijo (~60 MiB por secuencia), y 10 capas de Qwen Sparse Attention con 2 cabezas KV y `head_dim = 256`. Esta combinacion reduce drasticamente el crecimiento del KV cache frente a un transformer denso clasico, lo que permite alcanzar contextos de 1M tokens con un consumo de memoria contenido. El modelo incluye tambien un encoder visual (pipeline `image-text-to-text`) y un modulo de prediccion multi-token (MTP) con 31 tensores draft que habilita decodificacion especulativa.

La cuantizacion se realizo mediante PTQ con `nvidia-modelopt`, usando un dataset de calibracion de 128 muestras de dialogo (`neuralmagic/calibration`) procesadas sin cache para emular el flujo real de inferencia. La tabla PLE (Per-Layer Embedding) de 160.003.584 x 128 se comprimio de 38,15 GiB a 10,72 GiB en formato NVFP4 con 128 shards, verificandose una similitud coseno de 0,9955 frente a BF16. Se mantuvieron en BF16 los routers y gates MoE, las proyecciones `q_proj`, `k_proj` y `v_proj` de las 10 capas QSA, las convoluciones y proyecciones de la atencion lineal, el encoder visual, el modulo MTP, los embeddings de tokens y la cabeza de salida.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline `image-text-to-text` indica soporte de entrada de imagenes junto a texto.
- Razonamiento multi-paso con modo de pensamiento: la configuracion de vLLM incluye `--reasoning-parser qwen4`, lo que sugiere soporte de etiquetas think para cadenas de razonamiento.
- Tool calling y function calling: el parser `qwen4` y `--enable-auto-tool-choice` confirman soporte nativo de llamadas a herramientas.
- Decodificacion especulativa mediante MTP con `num_speculative_tokens: 3`, incluida en BF16 en esta cuantizacion.
- Contexto largo de hasta 1M tokens con KV cache en NVFP4 o FP8.
- Capacidades de agente y razonamiento multi-paso, segun la configuracion de servidor documentada.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada con historial largo: el modelo puede mantener conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite incluir manuales, historial completo de tickets y base de conocimiento en una sola ventana sin truncar.
- Analisis de documentos extensos con imagenes: al ser multimodal, puede procesar informes, facturas o articulos cientificos con figuras y tablas, extrayendo informacion estructurada mediante tool calling.
- Generacion de codigo en pipelines de CI/CD: el soporte de function calling y el parser qwen4 permiten integrarlo en agentes que invocan herramientas de compilacion, tests o repositorios Git.
- Asistentes de investigacion sobre corpus masivos: con 1M de contexto y KV cache de ~5,94 KiB/token en NVFP4, es viable indexar articulos completos y hacer preguntas de sintesis sobre ellos.
- Despliegue en estaciones de trabajo con GPU Blackwell de 64-128 GB: la version NVFP4 cabe en una sola GPU (unos 33,2 GiB de pesos) con overhead de ~5-6 GiB, lo que permite servir el modelo en local sin offload a CPU.
- Agentes autonomos multi-paso: la decodificacion especulativa MTP acelera la generacion en tareas de razonamiento largo donde el modelo encadena varias llamadas a herramientas.
- Procesamiento de imagenes medicas o tecnicas con contexto normativo: combinando vision y ventana larga, se puede consultar documentacion regulatoria extensa junto a la imagen analizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: ~33,2 GiB con todos los pesos residentes en GPU y cero offload.
- Overhead de runtime y grafos CUDA: ~5-6 GiB adicionales.
- KV cache: ~5,94 KiB/token con NVFP4 + indexador FP8; ~10,31 KiB/token con FP8.
- VRAM total estimada: ~40 GiB a 262K tokens, ~42 GiB a 512K tokens y ~45 GiB a 1M tokens (con KV cache NVFP4 y una peticion).
- GPUs recomendadas: NVIDIA Blackwell, es decir, GB10 (DGX Spark / Asus Ascent GX10), RTX PRO 6000 (SM120), B200 (SM100) y GB200. El autor menciona GPUs de 64-128 GB para la tabla PLE.
- Cabe en GPU de consumo: no se confirma soporte en RTX 4090 u otras GPUs no Blackwell; la cuantizacion NVFP4 requiere arquitectura Blackwell.
- Opciones de despliegue: vLLM nightly (imprescindible para `Qwen4MoeForConditionalGeneration`, tokenizer y parsers `qwen4`, NVFP4 PLE y KV cache NVFP4 en SM11x-12x). Requiere `transformers >= 5.26.0`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Parametros de servidor recomendados: `--quantization modelopt_fp4`, `--kv-cache-dtype nvfp4`, `--max-model-len 1048576`, `--gpu-memory-utilization 0.45`, `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 56,8B totales (35B-A3B nominal) | 1M tokens | NVFP4 + BF16 selectivo | Apache-2.0 | Blackwell (GB10, B200, RTX PRO 6000) |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales | No disponible | BF16 original | Apache-2.0 | Ampere, Hopper, Blackwell |
| Alternativas equivalentes en FP4 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otras cuantizaciones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 es una tecnica con perdida: aunque el autor reporta una similitud coseno de 0,9955 en la tabla PLE, no se documentan evaluaciones de calidad downstream (MMLU, HumanEval, etc.) que confirmen la degradacion real.
- Requiere hardware NVIDIA Blackwell; no funciona en GPUs Ampere, Hopper ni en RTX 4090. Esto limita su adopcion en infraestructura existente.
- Depende de vLLM nightly y `transformers >= 5.26.0`, versiones en desarrollo que pueden cambiar sin aviso y romper la compatibilidad.
- El autor indica que `engram_config.cpu_offload` viene activado por defecto en vLLM; si no se desactiva, la tabla PLE de 10,72 GiB se descarga a CPU y se pierde el beneficio de latencia.
- El repositorio ocupa 121,1 GB en disco, muy por encima de los 33,18 GiB efectivos de la version v2, lo que puede confundir en el aprovisionamiento de almacenamiento.
- No se documentan sesgos conocidos, comportamiento multilingue ni tasas de alucinacion del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos, no mitigado de forma especifica en esta cuantizacion.
- La licencia Apache-2.0 permite uso comercial, pero se heredan los terminos del modelo base Qwen/Qwen4-35B-A3B; conviene revisar la model card original.
- El numero de descargas (112) y likes (1) es bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jasonjimnz/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NVIDIA Model Optimizer (nvidia-modelopt): https://github.com/NVIDIA/TensorRT-Model-Optimizer
- Dataset de calibracion: https://huggingface.co/datasets/neuralmagic/calibration
- vLLM: https://github.com/vllm-project/vllm
