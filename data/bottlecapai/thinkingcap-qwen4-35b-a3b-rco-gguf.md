# bottlecapai/ThinkingCap-Qwen4-35B-A3B-RCO-GGUF

## Resumen

ThinkingCap-Qwen4-35B-A3B-RCO-GGUF es un conjunto de cuantizaciones GGUF de precisión mixta (entre 2,75 y 4,5 bits por peso) del modelo ThinkingCap-Qwen4-35B-A3B, un finetune de BottleCap AI sobre el modelo base Qwen4-35B-A3B del equipo Qwen (2026). El modelo está pensado para inferencia local con llama.cpp y para reducir el coste de los modos de razonamiento extenso: según la model card, el finetune recorta la salida en un 29 % de media en tokens manteniendo una precisión media del 76,7 % frente al 77,9 % del modelo base (ambas medidas en bf16).

Estas cuantizaciones emplean la asignación de tipos por tensor publicada por ISTA-DASLab para su build GSQ-RCO del modelo base, mientras que los pesos y el redondeo provienen del pipeline de cuantización calibrada propio de BottleCap AI. La arquitectura es MoE (mezcla de expertos) con aproximadamente 35 000 millones de parámetros totales y unos 3 000 millones activos por token, y el pipeline declarado en el Hub es image-text-to-text, lo que indica soporte multimodal de entrada de imagen y texto. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts); tag `qwen4_moe` |
| Parámetros totales | 35B (nombre del modelo); 20 480 458 752 en los metadatos de pesos del Hub |
| Parámetros activos | ~3B (según la nomenclatura A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF de precisión mixta, 2,75 a 4,5 bits por peso; builds RCO-Q4_K_S (4,50 bpw), RCO-Q3_K_XL (4,00 bpw) y builds K con tensores `Q2_0` (`Q3_K_XXS`, `Q3_K`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tabla de n-gramas y embeddings en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos. ThinkingCap es un finetune de BottleCap AI orientado a eficiencia de tokens ("efficient-thinking", "token-efficient"): reduce el número de tokens generados en un 29 % de media con una pérdida de precisión media de 1,2 puntos (76,7 % frente a 77,9 % en bf16), según la model card. Incluye una cabeza MTP (multi-token prediction, `blk.40`) actualizada por Qwen el 2026-12-07, que en estas builds se cuantiza con los tipos del layout.

Las cuantizaciones de este repositorio combinan dos fuentes: la asignación de tipos por tensor de ISTA-DASLab (búsqueda RCO sobre el modelo base, publicada en `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF`) y el redondeo calibrado propio de BottleCap AI sobre los pesos de ThinkingCap. Los embeddings de tokens y la tabla de n-gramas permanecen en BF16. Las builds se generaron con llama.cpp `0a06981` (`b13005`); las builds K con tensores `Q2_0` requieren un binario de llama.cpp que soporte ese tipo. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" eficiente en tokens (el finetune recorta la salida un 29 % de media).
- Entrada multimodal imagen-texto según el pipeline declarado (`image-text-to-text`).
- Razonamiento multi-paso y agentes, con decodificación especulativa mediante la cabeza MTP incluida en las builds.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Codigo y matemáticas: no disponible de forma explícita.

## Casos de uso

- Inferencia local en estación de trabajo con GPU de consumo: las builds de 4,5 bpw ocupan 19,4 GB de pesos en GPU (sin tabla de n-gramas ni embeddings), lo que permite ejecutar el modelo en GPUs de 24 GB con llama.cpp y contexto moderado.
- Despliegue en servidores con poca VRAM: las builds de 2,75 a 4,0 bpw reducen el peso en GPU por debajo de los 17,3 GB, útiles para entornos con GPUs de 16-24 GB o con offload parcial a CPU.
- Agentes de razonamiento con presupuesto de tokens ajustado: el recorte del 29 % en tokens de salida reduce coste y latencia en pipelines de agentes multi-paso donde el modo thinking domina la generación.
- Asistentes sobre documentos e imágenes: el pipeline image-text-to-text permite tareas de extracción y descripción de imágenes combinadas con razonamiento textual.
- Evaluación de cuantizaciones en I+D: al disponer de builds en distintos bpw (2,75-4,5) con la misma asignación de tipos, sirve para estudiar la degradación de precisión por nivel de cuantización.
- Prototipado con llama.cpp en CI o entornos sin GPU: las builds GGUF permiten ejecución en CPU con llama.cpp, útil para tests de integración y demos reproducibles.

## Benchmarks y rendimiento

| Métrica | ThinkingCap-Qwen4-35B-A3B | Qwen4-35B-A3B (base) |
|---|---|---|
| Tokens de salida (media) | -29 % | referencia |
| Precisión media (bf16) | 76,7 % | 77,9 % |

No se han publicado resultados de benchmarks por tarea (MMLU, HumanEval, GSM8K, etc.) ni mediciones de las cuantizaciones GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada: 19,4 GB de pesos en GPU para RCO-Q4_K_S (4,50 bpw) y 17,3 GB para RCO-Q3_K_XL (4,00 bpw), sin contar tabla de n-gramas ni embeddings de tokens (en BF16); el total con tabla de n-gramas es de 61,9 GB para RCO-Q4_K_S.
- GPU recomendadas: A100/H100 para despliegues grandes; RTX 4090 (24 GB) para las builds de 4,5 bpw con contexto moderado; GPUs de 16 GB solo con builds de menor bpw u offload.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con las builds de 4,0-4,5 bpw; en GPUs de 16 GB con las builds de 2,75-3,5 bpw.
- Despliegue: llama.cpp (build `b13005` o posterior; las builds K con tensores `Q2_0` requieren soporte de ese tipo); vLLM, TGI y Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-RCO-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF |
| ThinkingCap-Qwen4-35B-A3B (bf16) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (bf16) |
| ThinkingCap-Qwen4-35B-A3B-FP8 / NVFP4 | 35B totales / ~3B activos | no disponible | Apache 2.0 | FP8 / NVFP4 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | no disponible | no disponible | GGUF |

## Limitaciones y advertencias

- La precisión media cae 1,2 puntos respecto al modelo base (76,7 % frente a 77,9 % en bf16), y la degradación adicional de las cuantizaciones de 2,75-4,5 bpw no está medida en la información disponible.
- Las builds K con tensores `Q2_0` (`Q3_K_XXS`, `Q3_K`) requieren un binario de llama.cpp que soporte ese tipo; con versiones anteriores fallarán.
- La tabla de n-gramas y los embeddings de tokens en BF16 elevan el tamaño total del repo (172,6 GB) muy por encima de los pesos en GPU; hay que planificar el almacenamiento y la carga.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-RCO-GGUF
- Modelo base ThinkingCap: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B
- Build FP8: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-FP8
- Build NVFP4: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-NVFP4
- Build GGUF: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-GGUF
- Build MLX 4-bit: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-MLX-8bit
- Build Basalt: https://huggingface.co/bottlecapai/ThinkingCap-Qwen4-35B-A3B-Basalt
- Layout RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Qwen4-35B-A3B (modelo base de Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Web de BottleCap AI: https://www.bottlecapai.com/
