# Atlas3D/JEV-27B-VL-NVFP4

## Resumen

Atlas3D/JEV-27B-VL-NVFP4 es una cuantización NVFP4 (W4A4) del modelo multimodal autotrust/JEV-27B-VL (también conocido como AutoTrust-Decider-Pro-Vision-27B), derivado a su vez de Qwen/Qwen3.8-27B. Lo publica Atlas3D bajo licencia Apache-2.0 con el objetivo de reducir el consumo de VRAM en GPUs NVIDIA Blackwell mediante núcleos tensoriales FP4 nativos, sirviéndolo a través de vLLM.

La cuantización afecta únicamente a 256 capas Linear del modelo de lenguaje (192 de MLP y 64 de atención completa), mientras que la torre visual, las 48 capas de atención lineal, los embeddings, el lm_head, el módulo MTP y el adaptador de decisión (adapter_vllm) permanecen en BF16. El checkpoint ocupa 28,55 GB (26,59 GiB) en siete shards más model_mtp.safetensors, o 29,00 GB incluyendo el adaptador.

Es relevante porque demuestra una ruta de despliegue de un modelo de 27B con visión en una sola RTX PRO 6000 Blackwell con 37,6 GB de VRAM en uso (frente a 42,6 GB en FP8 y unos 78 GB en BF16), a costa de una pérdida medible de precisión: el 90,5% de coincidencia en la opción principal frente al modelo de precisión completa, según la propia model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención lineal y atención completa (base Qwen3.8-27B), más torre visual y módulo MTP |
| Parámetros totales | No disponible (el recuento del repositorio no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (W4A4, nvfp4-pack-quantized, group size 16, escalas float8_e4m3fn, compressed-tensors); resto de componentes en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards + model_mtp.safetensors + adapter_vllm/adapter_model.safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido derivado de Qwen3.8-27B que combina 48 capas de atención lineal con 64 capas de atención completa, e incorpora una torre visual para entrada image-text-to-text, un módulo MTP (multi-token prediction) y un adaptador LoRA de decisión (jev-decision) que implementa un modo "System 1" de decisión entre opciones. La cuantización se realizó con llm-compressor 0.14.0 y compressed-tensors 0.19.0 sobre exactamente 256 módulos Linear del modelo de lenguaje, dejando intactos en BF16 la visión, la atención lineal, embeddings, lm_head, MTP y el adaptador.

El proceso de cuantización usó 384 muestras de calibración de 2.048 tokens (seed 7, calibration_sha256 39d7c10f65a481e51d380433221c04c4c1f1443a8989a4675ce30672c84a7133), aunque el dataset de calibración no está archivado ni identificado en el repositorio. El stack fijado en quantization_run.json es vllm 0.30.1rc1.dev557+gf7999d2e4, transformers 5.17.0, torch 2.14.0. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) mediante la torre visual en BF16.
- Toma de decisiones entre opciones múltiples (hasta 16 opciones) mediante el adaptador jev-decision en modo System 1.
- Generación de texto libre en modo System 2 (no evaluada en esta cuantización).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el snapshot incluido serve_decide.py omite las funciones adaptativas "thinking" y tournament/permute del modelo original.
- Capacidades multilingües: no disponible.
- Modo de decisión con calibración de temperaturas (calibration.json, fit_rows 10954), copiado sin reajustar a los logits NVFP4.
- Predicción multi-token (MTP) conservada en BF16.

## Casos de uso

- Evaluación de despliegue en Blackwell: probar el footprint de VRAM de un 27B multimodal en una sola RTX PRO 6000 (37,6 GB en uso) antes de decidir entre NVFP4, FP8 o BF16.
- Sistemas de decisión de baja latencia: el modo System 1 con el adaptador jev-decision procesa ticks de 24 decisiones con 1130 ms de mediana, adecuado para pipelines de clasificación o selección entre opciones donde un 9,5% de discrepancia sea tolerable.
- Clasificación multimodal con opciones cerradas: entrada de imagen y texto con selección entre hasta 16 etiquetas, siempre que no se requiera máxima precisión.
- Prototipado de pipelines vLLM con cuantización compressed-tensors: validar integración de kernels FP4 de FlashInfer y el formato nvfp4-pack-quantized en un entorno de desarrollo.
- Investigación sobre degradación por cuantización: comparar logits y probabilidades de opción frente a FP8 (97,1% de coincidencia) y GGUF Q8_0 (99,0%) usando el mismo adaptador.
- Servicio de inferencia con requisitos estrictos de memoria: escenarios donde 5 GB menos de VRAM respecto a FP8 permiten co-localizar otros procesos en la misma GPU Blackwell.
- No es adecuado para decisiones sensibles a la precisión, generación libre System 2, entradas de imagen no verificadas ni hardware no Blackwell.

## Benchmarks y rendimiento

| Métrica | NVFP4 (este modelo) | FP8 | GGUF Q8_0 | BF16 (referencia) |
|---|---|---|---|---|
| Coincidencia en opción principal (test de decisión) | 90,5% (266/294) | 97,1% (299/308) | 99,0% | 100% (base) |
| Desplazamiento máximo de probabilidad de opción | 0,164 | No disponible | No disponible | 0 |
| VRAM en uso (RTX PRO 6000 Blackwell) | 37,6 GB | 42,6 GB | No disponible | ~78 GB |
| Latencia p50 (tick de 24 decisiones) | 1130 ms | No disponible | No disponible | No disponible |

Advertencia: según la model card, las columnas de comparación no comparten un split archivado, y los benchmarks upstream del modelo base (ERQA, RewardBench) no se midieron en esta cuantización. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- GPU obligatoria: NVIDIA Blackwell con núcleos tensoriales FP4 (medido en RTX PRO 6000 Blackwell); no compatible con GPUs no Blackwell.
- VRAM en uso medida: 37,6 GB en RTX PRO 6000 (frente a 42,6 GB en FP8 y ~78 GB en BF16).
- Almacenamiento: 28,55 GB (26,59 GiB) sin adaptador; 29,00 GB (27,01 GiB) con adapter_vllm.
- Toolkit CUDA requerido en el host con CUDA_HOME definido, porque FlashInfer compila sus kernels FP4 en el primer uso.
- Despliegue: vLLM 0.30.1rc1.dev557+gf7999d2e4 con --quantization compressed-tensors y el adaptador jev-decision obligatorio (serve_decide.py termina si falta); añadir --trust-request-chat-template para entradas de imagen.
- No cabe en GPUs de consumo (RTX 4090, etc.) por requisito de FP4 Blackwell y por el tamaño del checkpoint.
- Latencia medida: 1130 ms p50 para un tick de 24 decisiones; latencias de cola y throughput no archivados.
- No se han probado otras SKUs Blackwell ni configuraciones multi-GPU.

## Comparativa con modelos similares

| Modelo | Cuantización | Coincidencia en decisión | VRAM (RTX PRO 6000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas3D/JEV-27B-VL-NVFP4 | NVFP4 W4A4 | 90,5% (266/294) | 37,6 GB | Apache-2.0 | Hugging Face (vLLM) |
| Atlas3D/JEV-27B-VL-FP8 | FP8 | 97,1% (299/308) | 42,6 GB | Apache-2.0 | Hugging Face |
| Atlas3D/JEV-27B-VL-GGUF (Q8_0) | GGUF Q8_0 | 99,0% | No disponible | Apache-2.0 | Hugging Face |
| autotrust/JEV-27B-VL (BF16) | BF16 | Referencia | ~78 GB | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Precisión reducida: el 90,5% de coincidencia en la opción principal implica un 9,5% de discrepancia frente al modelo de precisión completa; la model card desaconseja su uso en decisiones sensibles a la precisión y recomienda FP8 o GGUF Q8_0.
- Incompatibilidad con hardware no Blackwell: requiere núcleos tensoriales FP4; otras SKUs Blackwell y multi-GPU no están probadas.
- El tamaño no es una cuarta parte del BF16 porque visión, 48 capas de atención lineal, embeddings, lm_head, MTP y adaptador permanecen en BF16.
- El script serve_decide.py incluido es un snapshot solo System 1 que omite las funciones adaptativas "thinking" y tournament/permute del modelo original.
- calibration.json se copió sin reajustar a los logits NVFP4; ECE/KL posteriores a la cuantización no están medidos.
- El dataset de calibración no está archivado ni nombrado; el harness de evaluación, los 294 estados de decisión y las banderas exactas de servicio no están archivados.
- No se midieron entradas de imagen/multimodales, noul, score, opciones de más de 16 etiquetas, generación libre System 2 ni benchmarks upstream.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- La licencia Apache-2.0 permite uso comercial, pero las limitaciones de precisión y compatibilidad deben tenerse en cuenta en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/JEV-27B-VL-NVFP4
- Modelo base: https://huggingface.co/autotrust/JEV-27B-VL
- Alternativa FP8: https://huggingface.co/Atlas3D/JEV-27B-VL-FP8
- Alternativa GGUF: https://huggingface.co/Atlas3D/JEV-27B-VL-GGUF
