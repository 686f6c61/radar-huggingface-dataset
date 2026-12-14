# johannn05/edgethink-gemma4-e4b-h3-qat-4

## Resumen

EdgeThink H3-QAT-4 es una versión cuantizada y reentrenada de google/gemma-4-E4B-it, un modelo multimodal image-text-to-text de la familia Gemma 4. Lo desarrolla el usuario johannn05 en el contexto de la competición White Circle Halo (pista ft-gemma) y aplica una receta de cuantización mixta INT3/INT4 sobre el decodificador, junto con embeddings por capa (PLE) en INT4. El resultado comprime el checkpoint BF16 original de 15,993 GB hasta 5,914 GB, manteniendo el modelo servible de forma nativa en vLLM 0.32.0 con compressed-tensors 0.17.0 y sin kernels CUDA personalizados.

El problema que aborda es el despliegue de un modelo multimodal de aproximadamente 16 GB en GPUs de consumo de 12 GB, como una RTX 5070, sin recurrir a offloading a CPU. La propuesta combina quantización aware training (QAT) en cuatro etapas con calibración ponderada por activaciones y un proceso de recuperación tras la cuantización, de modo que la pérdida de precisión sea menor que la de una cuantización post-entrenamiento convencional.

La relevancia actual reside en que demuestra un flujo completo de compresión agresiva (INT3 en proyecciones gate/up, INT4 en atención y down_proj, INT4 por canal en PLE) con recuperación de calidad medible en matemáticas, MMLU-Pro, IFEval y BFCL v3. El modelo base es Gemma 4 E4B, de arquitectura transformer multimodal con capacidades de texto e imagen, aunque esta ficha se centra en la variante cuantizada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivado de google/gemma-4-E4B-it |
| Parámetros totales | no disponible (el recuento del hub está sin verificar; no se infiere del tamaño de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 8K verificado en serving (2K/4K/8K); contexto nativo del modelo base no disponible |
| Tipos de cuantización | Mixta INT3/INT4: 84 gate_proj/up_proj en INT3 afín fijo (g=32, HummingLinearKernel); 174 lineales de atención + down_proj en INT4 simétrico (g=64, MarlinLinearKernel); PLE en INT4 por canal (g=128, CompressedTensorsEmbeddingWNA16Int) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM 0.32.0 |
| Tamaño serializado | 5.914.469.108 B (5,91 GB) frente a 15,993 GB en BF16 |
| Huella en GPU | 4,52 GiB de parámetros de texto; 4,73 GiB cargado solo texto (RTX 5070); 5,97 GiB multimodal cargado (RTX PRO 6000) |
| Revisión evaluada (congelada) | eaad65b60fe31dfd12a1c01374808e6a6cc85571 |
| Modelo base y revisión | google/gemma-4-E4B-it@4ecc2ba63bcac23ba4a767fc87025b1450f84c9c |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 E4B, un transformer multimodal con torre de visión y proyecciones de atención y MLP estándar. La receta de compresión se aplica sobre 258 lineales del decodificador: 84 matrices gate_proj y up_proj se cuantizan a INT3 afín con grupo de 32 y kernel HummingLinearKernel, mientras que 174 lineales de atención y down_proj se cuantizan a INT4 simétrico con grupo de 64 y kernel MarlinLinearKernel. Los embeddings por capa (PLE) se exportan en INT4 por canal con grupo de 128, reduciendo de 5,25 GiB en BF16 a 1,35 GiB.

El entrenamiento se estructura en cuatro etapas sobre 4.612 ejemplos de entrenamiento y 172 ejemplos de calibración (seed=42, lr=2.5e-6, batch efectivo 8, schedule coseno, 18 pasos de warmup, max_length=9216). La etapa 1 realiza 350 pasos de QAT simétrico W4 (g=64) en todas las lineales del decodificador sobre una H200. La etapa 2 aplica calibración INT3 afín ponderada por activaciones en las 84 matrices gate/up sobre una RTX PRO 6000. La etapa 3 ejecuta 250 pasos de recuperación QAT híbrida con escalas y puntos cero INT3 congelados y lineales de atención/down en W4 simétrico vivo sobre una H200. La etapa 4 empaqueta el bitstream INT3 denso, el empaquetado Marlin INT4 y exporta los PLE INT4 por canal. La innovación destacable es la combinación de cuantización mixta por tipo de capa con recuperación QAT y un formato compatible con compressed-tensors que evita kernels personalizados.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text), heredadas del modelo base Gemma 4 E4B.
- Razonamiento matemático con modo thinking habilitado (enable_thinking=True) y decodificación con temperatura 1.0, top_p 0.95 y top_k 64.
- Soporte de tool calling y function calling, evaluado con BFCL v3 single-turn (300 ejemplos, primer intento).
- Seguimiento de instrucciones, evaluado con IFEval (327 ejemplos).
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión, vídeo y audio: el modelo base es multimodal, pero en el serving verificado en RTX 5070 se limita a texto (--limit-mm-per-prompt con image:0, video:0, audio:0); el modo multimodal cargado ocupa 5,97 GiB en RTX PRO 6000.
- No se documentan capacidades de agente multi-paso más allá de lo cubierto por BFCL v3.

## Casos de uso

- Despliegue en GPU de consumo para asistentes de texto: con 4,52 GiB de parámetros de texto y 4,73 GiB cargados en una RTX 5070 de 12 GB, el modelo puede servir conversaciones multi-turno con contexto de 2K a 8K sin offloading a CPU, lo que lo hace adecuado para prototipos locales y estaciones de trabajo.
- Razonamiento matemático asistido: el modo thinking y los resultados en MATH-500 (80,60% en grading tolerante a formato) permiten usarlo en tutorización o verificación de problemas, con la cautela de que AIME cae al 27,04% frente al 39,63% del BF16.
- Automatización de atención al cliente con contexto medio: la ventana de 8K verificada y el throughput de 131,6 tok/s a concurrencia 1 (436,5 tok/s a concurrencia 4) permiten gestionar conversaciones con historial sin latencias prohibitivas en una sola GPU.
- Integración en pipelines con tool calling: el 90,00% en BFCL v3 single-turn lo hace apto para agentes que invocan APIs o funciones en flujos de automatización, con la salvedad de que solo se ha evaluado single-turn.
- Evaluación comparativa de cuantización: sirve como referencia reproducible para estudiar el impacto de INT3/INT4 mixto frente a W4 QAT de Google, con comandos de reproducción y revisiones congeladas.
- Serving de bajo coste en la nube: el checkpoint de 5,91 GB y la compatibilidad con vLLM 0.32.0 permiten instancias más pequeñas que las necesarias para el BF16 de 15,99 GB, reduciendo coste por hora en despliegues de inferencia.
- Investigación en compresión de modelos: la receta de cuatro etapas y los scripts de reproducción permiten replicar el flujo QAT con calibración ponderada por activaciones en otros modelos de la familia Gemma.

## Benchmarks y rendimiento

Resultados publicados en la model card. Matemáticas: MATH-500 (500) + AIME 2024–2026 (90) con 3 seeds (0, 1, 2), temp=1.0, top_p=0.95, top_k=64, max_tokens=6144, enable_thinking=True, en 1x RTX PRO 6000.

| Benchmark | Stock BF16 | Google W4 QAT | H3-QAT-4 |
|---|---:|---:|---:|
| Tamaño del checkpoint | 15,99 GB | 11,51 GB | 5,91 GB |
| Inventario de parámetros de texto en GPU | 13,90 GiB | 9,83 GiB | 4,52 GiB |
| Overall-590 estricto | 61,13% | 46,67% | 70,45% (+9,32 pp) |
| Overall-590 relajado congelado | 68,31% | 69,83% | 72,15% (+3,84 pp) |
| Overall-590 tolerante a formato | 76,44% | 71,86% | 72,43% (-4,01 pp) |
| MATH-500 tolerante a formato | 83,07% | 78,47% | 80,60% |
| AIME 2024–2026 tolerante a formato | 39,63% | 35,19% | 27,04% |
| MMLU-Pro-700 (K=1) | 68,29% | 65,43% | 61,71% (-6,58 pp) |
| IFEval (327) | 78,90% | 79,82% | 79,51% |
| BFCL v3 single-turn (300, primer intento) | 84,00% | 85,67% | 90,00% |

En precisión 4 bits emparejada (Trained W4-4 frente a Untrained Stock W4-4), el post-entrenamiento recupera +3,07 pp en MATH-500 (78,80% → 81,87%) con grading tolerante a formato y +21,73 pp en estricto. Rendimiento de serving en RTX 5070 12 GB: 131,6 tok/s a concurrencia 1 y 436,5 tok/s a concurrencia 4 con contexto de 8K y 3,0 GiB de caché KV. Google W4 QAT sufre OOM en 2K emparejado y Stock BF16 sufre OOM en ambos casos.

## Requisitos de hardware

- VRAM estimada: 4,73 GiB cargado en modo solo texto (RTX 5070 12 GB); 5,97 GiB en modo multimodal cargado (RTX PRO 6000); 3,0 GiB adicionales de caché KV para contexto de 8K con concurrencia 4.
- GPU recomendadas: RTX 5070 12 GB (solo texto), RTX PRO 6000 (multimodal), B200; el entrenamiento se realizó en H200 y RTX PRO 6000.
- Cabe en GPU de consumo: sí, en RTX 5070 12 GB en modo texto con los parámetros de serving indicados (--max-model-len 2048, --max-num-batched-tokens 1024, --max-num-seqs 4, --kv-cache-memory-bytes 2684354560).
- Opciones de despliegue: vLLM 0.32.0 con compressed-tensors 0.17.0, imagen verificada public.ecr.aws/whitecircle/halo:vllm-0.32.0-1.3.0. GGUF, llama.cpp y runtimes móviles quedan fuera del alcance declarado por el autor.
- Latencia y throughput: 131,6 tok/s a concurrencia 1 y 436,5 tok/s a concurrencia 4 con contexto de 8K en RTX 5070 12 GB, con CUDA graphs compilados y sin offloading a CPU.
- Variables de entorno relevantes: PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True y VLLM_ENABLE_CUDA_COMPATIBILITY=0.

## Comparativa con modelos similares

| Modelo | Tamaño checkpoint | Precisión | Overall-590 estricto | MMLU-Pro-700 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| H3-QAT-4 (este) | 5,91 GB | INT3/INT4 mixta | 70,45% | 61,71% | apache-2.0 | Hugging Face |
| Google W4 QAT (gemma-4-E4B-it) | 11,51 GB | W4 QAT | 46,67% | 65,43% | no disponible | Hugging Face |
| Stock BF16 (gemma-4-E4B-it) | 15,99 GB | BF16 | 61,13% | 68,29% | no disponible | Hugging Face |

La comparativa se limita a las tres variantes documentadas en la model card. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Pérdida medible frente al BF16 en MMLU-Pro-700 (-6,58 pp) y en AIME 2024–2026 (-12,59 pp), por lo que no es adecuado para tareas de razonamiento matemático de alta dificultad sin validación adicional.
- El grading estricto favorece a este modelo (70,45% frente a 61,13% del BF16), pero en grading tolerante a formato el BF16 sigue siendo superior (76,44% frente a 72,43%); conviene interpretar los resultados según el criterio de evaluación.
- El serving verificado en RTX 5070 es solo texto; las capacidades de imagen, vídeo y audio requieren el modo multimodal cargado (5,97 GiB) en GPUs de mayor capacidad.
- El autor declara que GGUF, llama.cpp y runtimes móviles están fuera de alcance, por lo que no hay garantía de funcionamiento fuera de vLLM 0.32.0 con compressed-tensors 0.17.0.
- Las revisiones posteriores a eaad65b60fe31dfd12a1c01374808e6a6cc85571 son solo de metadatos (README.md); usar otra revisión puede alterar el comportamiento.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas en la información proporcionada.
- La licencia es apache-2.0, pero se desconoce si impone restricciones adicionales derivadas del modelo base Gemma 4; conviene verificar los términos del modelo base antes de uso comercial.
- El recuento de parámetros del hub está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/johannn05/edgethink-gemma4-e4b-h3-qat-4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Research writeup: https://huggingface.co/spaces/johannn05/where-the-bits-go
- Repositorio de código: https://github.com/johannn05/halo/tree/final-submission
- Dataset de entrenamiento: https://huggingface.co/datasets/johannn05/edgethink-gemma4-e4b-datasets/tree/b2af0a98947e03bc8df7c3d016f6dd23163c15e7
- README de reproducibilidad: https://github.com/johannn05/halo/blob/final-submission/README.md
- Script de evaluación: https://github.com/johannn05/halo/blob/final-submission/scripts/edgethink/reproduce_eval.py
- Orquestador de reentrenamiento: https://github.com/johannn05/halo/blob/final-submission/scripts/edgethink/retrain_h3.sh
- Checklist de reproducibilidad: https://github.com/johannn05/halo/blob/final-submission/docs/REPRODUCIBILITY_CHECKLIST.md
