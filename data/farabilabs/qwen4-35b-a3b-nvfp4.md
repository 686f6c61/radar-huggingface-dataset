# FarabiLabs/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion en NVFP4 del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen, publicada por FarabiLabs mediante NVIDIA ModelOpt 0.48.0. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 256 expertos enrutados por capa en 40 capas, disenado para tareas de imagen-texto-a-texto (image-text-to-text) y con capacidad de razonamiento explicito mediante modo thinking.

La relevancia de esta version radica en la reduccion de huella de memoria: los pesos en disco pasan de 113,6 GB en BF16 y 60,2 GB en FP8 oficial a 46,9 GB, y la memoria de GPU requerida en vLLM baja a 24,8 GiB frente a los 37,4 GiB del FP8 oficial. Esto permite desplegar un modelo de gran capacidad en GPUs Blackwell de gama profesional con margen para cache KV.

La cuantizacion aplica NVFP4 (W4A4) a los expertos enrutados y FP8 E4M3 a la tabla de embeddings n-gram de aproximadamente 20.000 millones de parametros, manteniendo en BF16 atencion, expertos compartidos, routers, embeddings de tokens, LM head, cabeza MTP y codificador de vision. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion Gated DeltaNet y QSA, cabeza MTP y codificador de vision |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica A3B, aproximadamente 3.000 millones activos, sin confirmacion en la informacion) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio recomendada (max-model-len) |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos enrutados; FP8 E4M3 en tabla n-gram; BF16 en atencion, expertos compartidos, routers, embeddings, LM head, MTP y vision |
| Idiomas soportados | no disponible (calibracion solo en ingles; se reportan resultados en arabe) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con config.json y hf_quant_config.json de cuantizacion) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados en cada una de las 40 capas, combinando capas de atencion Gated DeltaNet y QSA. Incluye una cabeza MTP (multi-token prediction) que se usa para decodificacion especulativa en vLLM, y un codificador de vision que lo habilita para entrada image-text-to-text. La revision del modelo base es `c93e56b88723044caa5fb44d752795e41f7a0cc8`, que incorpora la actualizacion MTP de Qwen del 7 de diciembre de 2026.

Esta version cuantizada no reentrena el modelo: aplica cuantizacion post-entrenamiento con NVIDIA ModelOpt 0.48.0. Los expertos enrutados usan NVFP4 con pesos y activaciones en 4 bits, con un bloque de 16 valores compartiendo una escala FP8 E4M3 y una escala global FP32 por tensor. La tabla de embeddings n-gram (unos 20.000 millones de parametros) se cuantiza a FP8 E4M3 con una escala por tensor. La calibracion uso 512 muestras de 2.048 tokens del dataset nvidia/Nemotron-Post-Training-Dataset-v1 con la plantilla de chat aplicada, exclusivamente en ingles.

## Capacidades

- Generacion de texto y razonamiento con modo thinking explicito (etiquetas think gestionadas por el parser `qwen4`).
- Razonamiento matematico: resultados de 97,0 % en GSM8K en la evaluacion del autor.
- Conocimiento general y multidisciplinar: 82,5 % en MMLU-Pro.
- Capacidad multilingue parcial, con resultados medidos en arabe (77,5 % en ArabicMMLU), aunque con degradacion frente al FP8.
- Tool calling y function calling mediante `--tool-call-parser qwen4` y `--enable-auto-tool-choice` en vLLM.
- Entrada multimodal imagen-texto (codificador de vision incluido en BF16), aunque el autor no ha probado entrada de imagen ni video.
- Decodificacion especulativa con MTP (3 tokens especulativos) para acelerar la generacion.
- Soporte de agentes y razonamiento multi-paso a traves del modo thinking y el parser de razonamiento.

## Casos de uso

- Razonamiento matematico en produccion: el modelo mantiene precision cercana al FP8 en GSM8K (97,0 % frente a 96,5 %), por lo que es apto para resolucion de problemas aritmeticos y verificacion de calculos en pipelines automatizados.
- Asistente de conocimiento general con contexto largo: con 32.768 tokens de ventana puede gestionar documentos extensos y conversaciones multi-turno en tareas de MMLU-Pro, donde alcanza 82,5 %.
- Despliegue en GPU Blackwell de gama profesional: al requerir 24,8 GiB para pesos en vLLM, cabe en una unica GB10 con margen para cache KV de 29,7 GiB, lo que habilita inferencia local de un MoE de 56.800 millones de parametros.
- Atencion al cliente multilingue con cautela: soporta arabe con 77,5 % en ArabicMMLU, adecuado para consultas generales pero con degradacion documentada frente al FP8.
- Agentes con tool calling: la configuracion de vLLM con parser de tool calls y razonamiento permite construir agentes que invocan funciones externas y encadenan pasos.
- Prototipado de aplicaciones multimodales: el codificador de vision esta incluido en BF16, por lo que sirve para experimentar con entrada de imagen aunque el autor no haya validado ese flujo.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir el impacto de NVFP4 frente a FP8 en precision, especialmente en idiomas distintos del ingles.

## Benchmarks y rendimiento

Evaluacion del autor con decodificacion greedy, thinking activado, hasta 16.384 tokens nuevos, semilla 20261208. Muestras: 200 preguntas GSM8K, 280 MMLU-Pro (20 por categoria) y 200 ArabicMMLU zero-shot.

| Precision (%) | Qwen FP8 | Este modelo | RadixArk NVFP4 |
|---|---|---|---|
| GSM8K (200) | 96,5 | 97,0 | 96,5 |
| MMLU-Pro (280) | 85,0 | 82,5 | 81,4 |
| GSM8K + MMLU-Pro (480) | 89,8 | 88,5 | 87,7 |
| ArabicMMLU (200) | 83,5 | 77,5 | 80,0 |

El autor indica que cada cifra tiene un intervalo de confianza del 95 % de aproximadamente ±3 a ±6 puntos. Las comparaciones pareadas no muestran diferencia significativa frente a FP8 en ingles y matematicas (13 aciertos exclusivos de FP8 frente a 7 de este modelo, p = 0,26) ni frente a RadixArk NVFP4 en ningun conjunto. La caida en arabe si es significativa frente a FP8 (16 frente a 4, p = 0,012). No se han publicado mediciones de velocidad.

## Requisitos de hardware

- VRAM para pesos en vLLM: 24,8 GiB (frente a 37,4 GiB del FP8 oficial y 113,6 GB en BF16 en disco).
- Pesos en disco: 46,9 GB.
- GPU probada: una NVIDIA GB10 (SM121). Los kernels NVFP4 requieren GPU NVIDIA Blackwell; el autor solo ha validado en GB10.
- Cache KV en la configuracion probada: 29,7 GiB con `--gpu-memory-utilization 0.75` y `--kv-cache-dtype fp8`.
- Runtime: exclusivamente vLLM, imagen `vllm/vllm-openai:qwen4` (commit `f247de72b`) o posterior. No probado en Transformers, SGLang ni llama.cpp.
- Latencia y throughput: no medidos por el autor; la model card no hace afirmaciones de velocidad.
- Decodificacion especulativa MTP con 3 tokens recomendada para acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Pesos en disco | Memoria GPU en vLLM | GSM8K + MMLU-Pro |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 56.823 M | no disponible | Apache-2.0 | 113,6 GB | no medido | no disponible |
| Qwen4-35B-A3B-FP8 (oficial) | 56.823 M | no disponible | Apache-2.0 | 60,2 GB | 37,4 GiB | 89,8 % |
| Este modelo (NVFP4) | 56.823 M | 32.768 | Apache-2.0 | 46,9 GB | 24,8 GiB | 88,5 % |
| RadixArk NVFP4 | 56.823 M | no disponible | no disponible | no disponible | no disponible | 87,7 % |

## Limitaciones y advertencias

- Degradacion significativa en arabe frente al FP8 (77,5 % frente a 83,5 %, p = 0,012), atribuida a que la calibracion fue exclusivamente en ingles.
- Riesgo de repeticion infinita: 6 de las respuestas de ArabicMMLU agotaron los 16.384 tokens, una de ellas en bucle visible. Se recomienda usar el muestreo recomendado por Qwen en lugar de decodificacion greedy, con `presence_penalty` entre 0 y 2.
- No validado con entrada de imagen ni video, pese a incluir el codificador de vision en BF16.
- Solo probado en vLLM; sin validacion en Transformers, SGLang u otros runtimes.
- Sin mediciones de velocidad ni throughput publicadas.
- Los kernels NVFP4 solo funcionan en GPU NVIDIA Blackwell; probado unicamente en GB10.
- Muestras de evaluacion pequenas (200-480 preguntas) con intervalos de confianza amplios; las diferencias frente a FP8 en ingles no son significativas.
- Riesgo de alucinacion inherente al modelo base; no cuantificado en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero se incluye el archivo LICENSE de Qwen y conviene revisar las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FarabiLabs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version NVFP4 alternativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Dataset de calibracion: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v1
