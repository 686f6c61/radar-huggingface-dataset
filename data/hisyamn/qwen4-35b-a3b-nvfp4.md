# HisyamN/Qwen4-35B-A3B-NVFP4

## Resumen

HisyamN/Qwen4-35B-A3B-NVFP4 es un checkpoint cuantizado de posentrenamiento (PTQ) del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollado por el usuario HisyamN y publicado bajo licencia Apache 2.0. Se trata de una cuantizacion de precision mixta que combina NVFP4, MXFP8 y FP8 sobre los pesos del modelo base, calibrada directamente desde la version oficial en BF16 para ejecutarse en vLLM estandar con el cargador `modelopt_mixed` sobre hardware NVIDIA Blackwell (DGX Spark GB10/SM121, RTX 50-series, B200).

El objetivo del checkpoint es reducir la huella de memoria del modelo base manteniendo la fidelidad numerica: ocupa 41,27 GiB en disco en 9 shards de safetensors y unos 45,1 GiB de memoria residente total, lo que permite desplegar el modelo en un unico DGX Spark de 128 GB con una cache KV de mas de 3 millones de tokens. Frente a releases NVFP4 anteriores, esta version cuantiza tambien los 40 bloques `mlp.shared_expert` y la capa de borrador de Multi-Token Prediction (`mtp.layers.0`), que en versiones previas permanecian en BF16.

La relevancia actual del checkpoint radica en que permite ejecutar un modelo MoE multimodal de gran tamano en hardware Blackwell de consumo y de estacion de trabajo, con ganancias de rendimiento medibles (hasta 16x en algunos escenarios de codigo y prefill) y sin degradacion funcional apreciable respecto a checkpoints NVFP4 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion hibrida: 30 capas Gated DeltaNet (atencion lineal) + 10 capas Full QSA Attention, mas capa MTP de borrador |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | A3B, aproximadamente 3B activos (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 262K tokens (contexto completo referenciado en la model card) |
| Tipos de cuantizacion | NVFP4 W4A4 (grupo 16) en expertos MoE enrutados; MXFP8 (grupo 32) en atencion, shared experts y MTP; FP8 E4M3 en tabla PLE/Engram; BF16 sin perdida en vision encoder, lm_head, embed_tokens, routers, hyper-connections e indexers |
| Idiomas soportados | Ingles, malayo (Bahasa Melayu), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9 shards, 41,27 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, combinada con una atencion hibrida: 30 capas de Gated DeltaNet (atencion lineal) y 10 capas de Full QSA Attention. Incluye ademas una capa de Multi-Token Prediction (`mtp.layers.0`) para decodificacion especulativa, una tabla PLE/Engram de 128 shards y un codificador de vision (`model.visual.*`) para entrada imagen-texto. Los routers, las hyper-connections y los indexers de atencion se mantienen en BF16.

Este checkpoint concreto no ha sido entrenado desde cero: es una cuantizacion PTQ por capas generada con un script personalizado en PyTorch/CUDA que escribe tensores y esquemas de configuracion compatibles con ModelOpt sin importar `nvidia-modelopt` en tiempo de ejecucion. La calibracion se realizo sobre 524.288 tokens (512 secuencias de 1024 tokens) con una composicion de 35% Wikipedia en ingles y FineWeb-Edu, 25% codigo, 20% Bahasa Melayu y 20% datos OOD (GSM8K, UltraChat, JSON, LaTeX, logs y Unicode). Los expertos enrutados usan escalas de activacion por capa con maximo unificado (`input_scale`), y la atencion y los shared experts usan MXFP8 con grupo 32. La tabla PLE/Engram se cuantiza a FP8 E4M3 con escala global BF16, reduciendo su tamano de 38,2 GiB a 19,1 GiB con un MAE relativo del 2,24% y 31,6 dB de SNR respecto al BF16 original.

## Capacidades

- Generacion de texto y razonamiento en ingles, malayo y otros idiomas multilingues.
- Procesamiento multimodal imagen-texto (`pipeline_tag: image-text-to-text`), con codificador de vision en BF16 sin cuantizar.
- Generacion de codigo, con rendimiento medido de 86-87,9 tok/s de mediana y hasta 91,3 tok/s de pico en generacion de codigo.
- Razonamiento matematico y tareas de varios pasos, evaluado en la calibracion con GSM8K.
- Decodificacion especulativa mediante la capa MTP cuantizada en MXFP8/NVFP4.
- Atencion de contexto largo: el checkpoint habilita 3.125.421 tokens de cache KV en un DGX Spark de 128 GB, equivalente a 11,92 veces el contexto completo de 262K.
- Compatibilidad con vLLM estandar (`--quantization modelopt_mixed`) sin kernels personalizados ni parches.
- No se menciona soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Despliegue en hardware Blackwell de estacion de trabajo: el checkpoint esta optimizado para DGX Spark GB10/SM121, RTX 50-series y B200, permitiendo ejecutar un MoE de 35B con 3B activos en un unico equipo de 128 GB con memoria host libre (~29 GiB).
- Generacion de codigo en produccion: con 86-91 tok/s en generacion de codigo y soporte de vLLM OpenAI-compatible, puede integrarse en pipelines de autocompletado, revision de codigo o generacion de tests mediante la API de vLLM.
- Atencion al cliente multimodal: el pipeline image-text-to-text y el contexto de 262K tokens permiten gestionar conversaciones multi-turno con imagenes adjuntas y historial extenso.
- Analisis de documentos con imagenes: el codificador de vision en BF16 sin cuantizar permite extraer informacion de capturas, formularios o graficos dentro de flujos de extraccion estructurada.
- Procesamiento de texto en malayo e ingles: el checkpoint fue calibrado con un 20% de Bahasa Melayu y mantiene perplejidad dentro del +0,19%-1,00% respecto a la referencia en ese idioma, lo que lo hace adecuado para despliegues en mercados malayohablantes.
- Servicio de inferencia de alto rendimiento con multiples streams: con 407-415 tok/s agregados a 16 streams y hasta 7.031 tok/s en prefill en frio, es viable para servir cargas concurrentes en un solo nodo.
- Investigacion en cuantizacion: el checkpoint sirve como referencia reproducible de PTQ de precision mixta con esquemas ModelOpt y metricas de perplejidad publicadas por idioma.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card se midieron en 1x NVIDIA DGX Spark (GB10/SM121, 128 GB unificados):

| Metrica | Valor |
|---|---|
| Throughput agregado a 16 streams | 407-415 tok/s |
| Generacion de codigo (mediana) | 86-87,9 tok/s |
| Generacion de codigo (pico) | 90,4-91,3 tok/s |
| Prefill en frio | hasta 7.031 tok/s |
| Prefill a 52K de contexto | 6.832-6.882 tok/s |
| Perplejidad en codigo (held-out) | 1,7820 (identica a la referencia) |
| Perplejidad en Bahasa Melayu | 11,2186-11,3087 vs 11,1968 de referencia (+0,19%-1,00%) |
| Perplejidad en ingles | 5,0924-5,0967 vs 5,0475 de referencia (+0,89%-0,97%) |
| Cache KV habilitada en DGX Spark | 3.125.421 tokens (11,92x el contexto de 262K) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las unicas metricas de calidad son las de perplejidad comparadas con el checkpoint de referencia `local-inference-lab/Qwen4-35B-A3B-NVFP4`.

## Requisitos de hardware

- Memoria en disco: 41,27 GiB en 9 shards de safetensors.
- Memoria residente total estimada: ~45,1 GiB, segun la model card.
- GPU recomendadas: NVIDIA Blackwell, incluyendo DGX Spark GB10/SM121, RTX 50-series y B200. Los kernels utilizados (FlashInfer CUTLASS MoE NVFP4 y MXFP8) requieren arquitectura SM121 o superior.
- Cabe en GPU de consumo: si, en RTX 50-series con suficiente VRAM (la model card no detalla el minimo exacto por modelo de GPU).
- Opciones de despliegue: vLLM estandar con `--quantization modelopt_mixed` sobre la imagen `vllm/vllm-openai:qwen4-arm64-cu132`; la model card no menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 86-91 tok/s en generacion de codigo, 407-415 tok/s agregados a 16 streams y hasta 7.031 tok/s en prefill en frio, medidos en un DGX Spark.
- En un DGX Spark de 128 GB con `--gpu-memory-utilization 0.72` quedan ~29 GiB de RAM host libres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HisyamN/Qwen4-35B-A3B-NVFP4 | 35B totales / ~3B activos | 262K | NVFP4 + MXFP8 + FP8 mixta | Apache 2.0 | Hugging Face, vLLM |
| local-inference-lab/Qwen4-35B-A3B-NVFP4 | 35B totales / ~3B activos | 262K | NVFP4 con shared experts y MTP en BF16 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 262K | BF16 | Apache 2.0 | Hugging Face |

Frente al checkpoint de `local-inference-lab`, esta version cuantiza los 40 bloques `mlp.shared_expert` y la capa MTP, reduce la huella en disco y mejora el throughput de 3x a 16x en los escenarios medidos, con perplejidad equivalente en codigo y ligeramente superior en ingles y malayo. Frente al modelo base en BF16, ofrece una reduccion sustancial de memoria a costa de una degradacion de perplejidad inferior al 1% en los idiomas evaluados.

## Limitaciones y advertencias

- Sesgo linguistico: como el modelo base, las respuestas informales en malayo pueden incluir ocasionalmente caracteres chinos (5 de 120 respuestas sin filtro en la version v2, frente a 10 de 120 en la referencia). Para despliegues solo en malayo o ingles se recomienda activar `BLOCK_CJK=1` en la receta de DGX Spark.
- Dependencia de hardware: los kernels NVFP4 y MXFP8 requieren NVIDIA Blackwell (SM121 o superior); no es ejecutable en GPUs Ampere o Hopper sin fallback a BF16.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los componentes derivados deben conservar los avisos de licencia correspondientes.
- Caveat de produccion: el checkpoint fue generado con un script PTQ personalizado que no importa `nvidia-modelopt` en tiempo de ejecucion; el campo `modelopt` en `hf_quant_config.json` se mantiene solo por compatibilidad con el cargador de vLLM, lo que puede afectar a herramientas que esperen metadatos generados por ModelOpt.
- El recuento de parametros del nombre del modelo no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se documenta soporte de tool calling ni de modo de razonamiento extendido, por lo que los flujos de agentes deben validarse empiricamente antes de llevarlos a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HisyamN/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint de referencia: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Receta de despliegue en DGX Spark: https://github.com/LowKey88/Qwen4-35B-A3B-NVFP4-DGX-Spark
