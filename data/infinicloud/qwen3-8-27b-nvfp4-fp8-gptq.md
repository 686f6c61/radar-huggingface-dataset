# InfiniCloud/Qwen3.8-27B-NVFP4-FP8-GPTQ

## Resumen

Qwen3.8-27B-NVFP4-FP8-GPTQ es una cuantización mixta NVFP4/FP8 del modelo Qwen/Qwen3.8-27B, publicada por InfiniCloud. El checkpoint se distribuye en formato safetensors con `compressed-tensors` y está pensado para servirse con vLLM; de hecho, la model card indica explícitamente `inference: false` y que la validación se hizo con vLLM 0.32.0. El objetivo del autor era disponer de un checkpoint pre-cuantizado y probado para reducir el consumo de memoria frente a las versiones BF16 y FP8 oficiales.

La cuantización es selectiva: las MLP y las capas intermedias Gated DeltaNet usan NVFP4 (W4A4 con escalas FP8 E4M3 por bloque de 16 y escala global FP32), la self-attention y las capas Gated DeltaNet de los extremos usan FP8 E4M3 dinámico, y `lm_head`, embeddings, torre de visión, cabeza MTP, normas y parámetros recurrentes de Gated DeltaNet permanecen en BF16. Los pesos serializados ocupan 20,333 GiB (19,542 GiB del modelo más 0,791 GiB de la cabeza MTP), y la carga en GPU medida con vLLM fue de 19,79 GiB (20,66 GiB con MTP), frente a 28,42 GiB del checkpoint FP8 oficial y 51,01 GiB del BF16.

El modelo base tiene 64 capas y combina self-attention con Gated DeltaNet, lo que lo sitúa en la familia de arquitecturas híbridas de Qwen. El checkpoint es relevante para despliegues en GPUs Blackwell (RTX PRO 6000), donde los kernels NVFP4 están soportados, y para equipos que necesitan reducir huella de memoria sin recurrir a cuantizaciones de menor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 16 capas de self-attention + Gated DeltaNet en el resto (64 capas totales) |
| Parametros totales | 27B (según el nombre del modelo base; recuento no verificado en la información proporcionada) |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, escala FP8 E4M3 por bloque de 16 + escala global FP32), FP8 E4M3 dinámico (per output channel / per token), BF16 en capas retenidas |
| Idiomas soportados | no disponible (la model card menciona evaluación en japonés, pero no lista idiomas oficiales) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (librería vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B emplea una arquitectura híbrida de 64 capas: 16 capas de self-attention convencional y el resto con Gated DeltaNet, un mecanismo de atención lineal recurrente. Esta combinación reduce el coste de atención en contextos largos manteniendo capacidad expresiva. El checkpoint incluye además una torre de visión (pipeline `image-text-to-text`) y una cabeza MTP (multi-token prediction) para decodificación especulativa.

La cuantización se realizó con GPTQ post-entrenamiento usando `llm-compressor` 0.14.0.1, sin destilación (QAD). La calibración empleó 512 muestras de UltraChat (`HuggingFaceH4/ultrachat_200k`) de hasta 2048 tokens, solo texto y con thinking desactivado. La asignación de bits sigue las proyecciones principales de `nvidia/Qwen3.8-27B-NVFP4-QAD`, salvo que `lm_head` se mantiene en BF16. Los módulos que vLLM fusiona en una sola capa (`in_proj_qkv` con `in_proj_z`, `gate_proj` con `up_proj`) comparten una escala global. Las 161 normas RMSNorm difieren de la fuente en como máximo 0,0078125 por la conversión de `1 + weight` a BF16 durante la calibración; los otros 638 tensores retenidos son idénticos a la fuente.

## Capacidades

- Generación de texto conversacional en formato chat, con plantilla de chat verificada igual a la del modelo fuente.
- Razonamiento y matemáticas: la model card reporta evaluación en MGSM japonés (250 preguntas, 0-shot, thinking desactivado).
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`), aunque la torre de visión permanece en BF16 y solo se validó una petición de una imagen.
- Decodificación especulativa mediante cabeza MTP (multi-token prediction), con tasa de aceptación del 90,1% en la prueba reportada.
- Modo thinking: la model card menciona "thinking disabled" en la evaluación, lo que implica que el modelo base soporta un modo de razonamiento extendido, aunque no se validó en este checkpoint.
- Tool calling / function calling: no validado en este checkpoint según la model card.
- Capacidades multilingües: no disponibles formalmente; la evaluación reportada es en japonés.
- Entrada de vídeo: no validada.

## Casos de uso

- Servicio de inferencia con vLLM en GPUs Blackwell: el checkpoint está pre-cuantizado y validado con vLLM 0.32.0, cargando en 19,79 GiB de VRAM, lo que permite desplegar un modelo de 27B en una RTX PRO 6000 Blackwell Max-Q de 96 GB con margen amplio para KV cache y espacio de trabajo.
- Reducción de huella de memoria frente a FP8 oficial: con 19,79 GiB de carga frente a 28,42 GiB del checkpoint FP8, es adecuado para entornos donde la VRAM es limitada y se necesita mantener un modelo de 27B con precisión mixta.
- Decodificación especulativa con MTP: la cabeza MTP incluida permite activar `--speculative-config '{"method":"mtp","num_speculative_tokens":1}'` y alcanzar 641-773 tok/s en 16 peticiones paralelas, útil en servicios de chat de alto throughput.
- Evaluación de razonamiento matemático multilingüe: la model card reporta MGSM japonés con 212-221 aciertos de 250, lo que lo hace apto para tareas de aritmética en japonés con thinking desactivado.
- Procesamiento de imagen-texto en pipelines conversacionales: al mantener la torre de visión en BF16, conserva capacidad multimodal de entrada, aunque solo se validó una petición de una imagen.
- Investigación en cuantización mixta NVFP4/FP8: el checkpoint incluye scripts de reproducción, manifiesto de cuantización y verificación numérica, lo que lo convierte en referencia para estudiar asignación de bits por capa en arquitecturas híbridas attention + Gated DeltaNet.

## Benchmarks y rendimiento

La model card reporta una única evaluación: MGSM japonés, 250 preguntas, 0-shot, thinking desactivado, temperatura 0, máximo 1.024 tokens generados, 16 peticiones paralelas. La última línea "答え: number" se puntúa; las respuestas cortadas a 1.024 tokens cuentan como incorrectas.

| Run | Checkpoint | KV cache | MTP | MGSM correcto / 250 | Output tok/s, 16 paralelas |
|---|---|---|---|---|---|
| — | BF16 source | BF16 | off | 214 | no medido |
| A | Qwen/Qwen3.8-27B-FP8 | BF16 | off | 213, 212 | 477,2; 510,5 |
| B | este checkpoint | BF16 | off | 213, 213, 221 | 525,5; 536,9 |
| C | este checkpoint | FP8 | off | 212, 213 | 518,2; 480,4 |
| D | este checkpoint | FP8 | 1 token | 211, 212 | 773,7; 641,0 |

El propio autor advierte que la misma condición varía entre 212 y 221 de una ejecución a otra, por lo que este número de preguntas no permite ordenar las filas. No se observa degradación clara frente a BF16 ni frente al checkpoint FP8 oficial, pero un único benchmark aritmético no establece equivalencia general de calidad. El prompt y la puntuación son propios del autor y no son comparables con lm-eval ni con resultados publicados. Los tok/s provienen de respuestas MGSM completas y no separan prefill de decode. En el run D la tasa de aceptación de MTP fue del 90,1% (35.550 de 39.459 tokens borrador).

## Requisitos de hardware

- VRAM de carga en GPU medida con vLLM: 19,79 GiB sin MTP; 20,66 GiB con MTP. Los pesos serializados ocupan 20,333 GiB (19,542 GiB del modelo + 0,791 GiB de la cabeza MTP). La KV cache y el espacio de trabajo en runtime requieren memoria adicional.
- GPU validada: una RTX PRO 6000 Blackwell Max-Q de 96 GB. Los kernels NVFP4 no se comprobaron fuera de Blackwell.
- Comparación de carga en GPU bajo las mismas condiciones: 19,79 GiB (este checkpoint), 28,42 GiB (FP8 oficial), 51,01 GiB (BF16).
- Cabe en GPU consumer: no disponible; no se validó en GPUs fuera de Blackwell.
- Opciones de despliegue: vLLM 0.32.0 con `compressed-tensors` 0.17.0, Transformers 5.16.1, PyTorch 2.13.0, CUDA 13.0, driver 580.178.04. La carga ordinaria con Transformers no se validó. No hay mención a llama.cpp, Ollama ni TGI.
- Throughput estimado: 480-537 tok/s en 16 peticiones paralelas sin MTP; 641-774 tok/s con MTP de 1 token. Latencia y separación prefill/decode no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Carga en GPU (mismas condiciones) |
|---|---|---|---|---|---|
| InfiniCloud/Qwen3.8-27B-NVFP4-FP8-GPTQ | 27B | no disponible | NVFP4 + FP8 + BF16 | apache-2.0 | 19,79 GiB (20,66 con MTP) |
| Qwen/Qwen3.8-27B-FP8 | 27B | no disponible | FP8 (bloque 128x128) | no disponible en la información | 28,42 GiB |
| Qwen/Qwen3.8-27B (BF16) | 27B | no disponible | BF16 | no disponible en la información | 51,01 GiB |
| nvidia/Qwen3.8-27B-NVFP4-QAD | 27B | no disponible | NVFP4 con QAD | no disponible en la información | no disponible |

## Limitaciones y advertencias

- No se validó la carga ordinaria con Transformers, solo con vLLM 0.32.0.
- No se validaron entrada de vídeo, function calling, contextos largos, razonamiento japonés de formato largo, RAG ni rendimiento separado de prefill/decode.
- Los kernels NVFP4 no se comprobaron fuera de Blackwell; el uso en GPUs no Blackwell no está garantizado.
- El error de de-cuantización NVFP4 no se midió; solo se midió el error de de-cuantización FP8 (relativo, media 3,33%, máximo 4,03%, incluyendo redondeo GPTQ).
- La precisión del estado recurrente de Gated DeltaNet la decide vLLM; este checkpoint no la afecta.
- Las 161 normas RMSNorm difieren de la fuente en hasta 0,0078125 por la conversión a BF16 durante la calibración.
- La evaluación MGSM tiene varianza de 212 a 221 sobre 250 preguntas y no permite ordenar checkpoints; no es comparable con lm-eval.
- Los patrones objetivo de `config.json` se reescribieron tras el guardado para coincidir con los nombres de capa de vLLM (pesos sin cambios).
- El pipeline declarado es `image-text-to-text`, pero solo se validó una petición de una imagen.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia apache-2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.8-27B tiene su propia licencia no detallada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/InfiniCloud/Qwen3.8-27B-NVFP4-FP8-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Referencia de asignación de bits: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4-QAD
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Metodología de evaluación: evaluation/methodology.md (en el repositorio del modelo)
- Resultados de smoke test: evaluation/smoke.json (en el repositorio del modelo)
- Verificación numérica: verification.json (en el repositorio del modelo)
- Manifiesto de cuantización: quantization-manifest.json (en el repositorio del modelo)
- Instrucciones de reproducción: reproduce/README.md (en el repositorio del modelo)
