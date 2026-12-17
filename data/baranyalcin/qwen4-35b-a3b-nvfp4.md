# baranyalcin/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización post-entrenamiento en formato NVFP4 del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario baranyalcin. El modelo conserva la arquitectura original (MoE con atención dispersa, capas de atención lineal Gated DeltaNet, encoder de visión y capa de predicción multi-token) y únicamente modifica el formato numérico de una parte de los pesos: los expertos enrutados, los expertos compartidos y las proyecciones de atención de las 10 capas de atención dispersa pasan a 4 bits (E2M1 con escalas FP8 por bloque de 16 valores y una escala FP32 por tensor). El resto de componentes —tabla de embeddings n-gram de 20,5B parámetros, atención lineal, token embeddings, `lm_head`, encoder de visión, hyper-connections, routers y capa MTP— permanece en BF16.

El resultado ocupa 66,8 GB en disco frente a los 113,7 GB del base en BF16 y los 60,2 GB de la versión FP8 oficial. La motivación principal es ejecutar el modelo de forma nativa en GPUs Blackwell (SM120) con kernels FP4 de vLLM, manteniendo una perplejidad en WikiText-2 de 7,8207 frente a 7,5451 de la FP8 oficial (+3,65 %). Es relevante ahora porque demuestra que es viable cuantizar a 4 bits un MoE de gran tamaño con embeddings n-gram masivos sin degradar gravemente la calidad, aunque la evaluación publicada es todavía muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer híbrido con atención dispersa (10 capas), Gated DeltaNet linear attention (30 capas), hyper-connections, embeddings n-gram por capa, visión y capa MTP |
| Parámetros totales | No disponible de forma verificada (el repo indica 35B en el nombre y 20,5B solo en la tabla de embeddings n-gram; el recuento no está verificado) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (4 bits E2M1, escala FP8 E4M3 por bloque de 16 y escala FP32 por tensor; ~4,5 bits por valor); resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `compressed-tensors` (`nvfp4-pack-quantized`), safetensors; incluye `model_mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas que combina 10 capas de atención dispersa con 30 capas de atención lineal Gated DeltaNet, más hyper-connections, una tabla de embeddings n-gram por capa de 20,5B parámetros (61 % del checkpoint), un encoder de visión de 27 bloques (0,45B) y una capa de predicción multi-token (MTP, 0,86B). Esta cuantización no realizó entrenamiento, fine-tuning, poda ni destilación: solo cambió el formato numérico de 30.880 módulos (30.720 proyecciones de expertos enrutados, 120 de expertos compartidos y 40 de atención) a NVFP4, dejando 624 módulos en la lista de ignorados.

El proceso se hizo con llm-compressor 0.15.0 y compressed-tensors 0.20.1 sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB) con 190 GB de RAM. La calibración usó las primeras 256 filas de `HuggingFaceH4/ultrachat_200k` (split `train_sft`, semilla 42, truncado a 4096 tokens, 309.690 tokens en total) con `moe_calibrate_all_experts=True`, de modo que los 256 expertos ven todos los tokens de calibración. Se instaló llm-compressor con `--no-deps` porque declaraba `transformers<=5.21.0` mientras que `qwen4_moe` llega en transformers 5.26.0; el autor advierte que es una combinación no soportada. La capa MTP se copió sin cambios desde el checkpoint original (31 tensores) porque llm-compressor no la instancia.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), aunque el encoder de visión se mantiene en BF16 y el autor indica que la entrada de imagen no se probó.
- Atención lineal Gated DeltaNet en 30 de las 40 capas, orientada a eficiencia en contextos largos.
- Predicción multi-token (capa MTP) presente en el checkpoint, si bien no se verificó que la decodificación especulativa funcione con ella.
- Soporte multilingüe: no disponible (los idiomas no están declarados en la ficha).
- Tool calling y uso en agentes: no disponible en la información proporcionada.
- Modo de razonamiento con etiquetas think: el chat encoder del modelo base las incluye por defecto según la descripción de la calibración.

## Casos de uso

- Inferencia de alta eficiencia en GPUs Blackwell: el checkpoint está pensado para ejecutarse nativamente con kernels FP4 de vLLM en SM120 (RTX PRO 6000 Blackwell y similares), reduciendo el peso en GPU a unos 22,6 GiB de pesos según la medición del autor, con la tabla de embeddings n-gram en memoria de CPU.
- Servicio de chat multimodal en producción: al mantener el pipeline `image-text-to-text` y el encoder de visión en BF16, puede desplegarse para consultas que combinen imagen y texto, aunque conviene validar la calidad de imagen antes de exponerlo.
- Despliegue con presupuesto de VRAM ajustado: frente a los 113,7 GB del base en BF16 y los 60,2 GB de la FP8 oficial, los 66,8 GB en disco y los ~22,6 GiB en GPU permiten servir el modelo en una única GPU de 96 GB con margen para KV cache.
- Evaluación comparativa de cuantizaciones: útil como referencia para investigadores que quieran medir el impacto de NVFP4 frente a FP8 en un MoE con embeddings n-gram, usando la perplejidad de WikiText-2 como métrica base.
- Prototipado de decodificación especulativa: la capa MTP se conserva en BF16, por lo que es un candidato para experimentar con speculative decoding, siempre que se valide su funcionamiento.
- Investigación sobre cuantización de MoE: el repositorio de GitHub incluye scripts, notebook y mediciones crudas, lo que facilita reproducir o adaptar la receta a otros modelos Qwen4.

## Benchmarks y rendimiento

| Métrica | Qwen4-35B-A3B-NVFP4 | Qwen4-35B-A3B FP8 oficial |
|---|---|---|
| WikiText-2 perplexity | 7,8207 | 7,5451 |
| Diferencia relativa | +3,65 % | referencia |
| Tamaño en disco | 66,8 GB | 60,2 GB |
| Tamaño base BF16 | — | 113,7 GB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor señala explícitamente que la evaluación se limita a la perplejidad de WikiText-2 y que la entrada de imagen no se probó.

## Requisitos de hardware

- VRAM estimada: unos 22,6 GiB de pesos en GPU según la medición del autor, con la tabla de embeddings n-gram (20,5B parámetros, 61 % del archivo) residente en memoria de CPU. El checkpoint completo ocupa 66,8 GB en disco.
- GPU recomendadas: NVIDIA Blackwell (SM120), probado en RTX PRO 6000 Blackwell Server Edition de 96 GB. Requiere una versión nightly de vLLM con kernels FP4.
- GPU de consumo: no hay datos de ejecución en GPUs consumer; los kernels NVFP4 nativos son específicos de Blackwell, por lo que no se garantiza funcionamiento en RTX 4090 u otras arquitecturas.
- Opciones de despliegue: vLLM (nightly, con soporte NVFP4); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de carga: el tokenizer y el chat encoder requieren `trust_remote_code=True`; esos archivos Python se copian sin cambios del repositorio base.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 | No verificado (nombre indica 35B; 20,5B en embeddings n-gram) | No disponible | NVFP4 + BF16 | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen4-35B-A3B (base BF16) | No verificado | No disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B FP8 oficial | No verificado | No disponible | FP8 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparativa se limita a formato, tamaño y licencia.

## Limitaciones y advertencias

- Evaluación muy limitada: solo se publica perplejidad en WikiText-2; no hay resultados de razonamiento, código, matemáticas ni visión.
- La entrada de imagen no se probó, pese a que el pipeline declarado es `image-text-to-text`.
- La decodificación especulativa con la capa MTP no se verificó.
- Combinación de software no soportada: llm-compressor 0.15.0 instalado con `--no-deps` sobre transformers 5.26.0; puede fallar en otros entornos.
- Los módulos router, hyper-connections, PLE, indexer de atención dispersa y `lm_head` se dejaron en BF16 por precaución, sin comparar contra la alternativa cuantizada.
- El checkpoint depende de kernels NVFP4 de Blackwell; no hay garantía de portabilidad a GPUs anteriores.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio base.
- Licencia Apache-2.0, igual que el modelo base; sin restricciones comerciales adicionales conocidas.
- Sesgos y riesgo de alucinación: no disponibles en la información proporcionada; heredados del modelo base.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/baranyalcin/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio GitHub del pipeline: https://github.com/baranylcn/qwen4-35b-a3b-nvfp4
- Receta de cuantización: https://github.com/baranylcn/qwen4-35b-a3b-nvfp4/blob/main/scripts/recipe.py
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
