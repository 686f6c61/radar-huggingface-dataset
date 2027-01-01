# Firworks/Muse-Glimmer-1.5-30B-W8A16

## Resumen

Muse-Glimmer-1.5-30B-W8A16 es una cuantización de precisión mixta del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por Firworks. El objetivo es ofrecer una versión prácticamente sin pérdida del modelo base: se cuantifica a INT8 simétrico con `group_size=128` únicamente el decodificador de texto (416 capas lineales), manteniendo las activaciones en BF16, mientras que el codificador de visión, los embeddings, el `lm_head` y las RMSNorms permanecen en BF16 completo.

El modelo resuelve el problema de desplegar un modelo de 30B multimodal en hardware más modesto: reduce el tamaño de los pesos de 59,55 GB (BF16) a 34,78 GB, un 41,6 % menos, con una degradación de perplejidad de solo +0,05 % en WikiText-2 y una tasa de acuerdo top-1 del 98,74 % respecto al BF16. Está pensado para inferencia en vLLM con el kernel Marlin, y se ha verificado en vLLM 0.36.0 y Transformers 5.27.1.

La relevancia inmediata es que permite ejecutar el modelo base en una única GPU de 48 GB o 80 GB (29,2 GiB de pesos de texto en vLLM) con fidelidad cercana a BF16, lo que facilita su uso en entornos de investigación y producción que no disponen de dos GPUs para el modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de 52 capas + codificador de visión ViT de 50 capas) |
| Parámetros totales | no disponible (el recuento no está verificado; el tag indica 30B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se evaluó con ventanas de 4K en los benchmarks) |
| Tipos de cuantización | W8A16: INT8 simétrico, `group_size=128`, escalas BF16, formato `compressed-tensors` `pack-quantized`, compatible con Marlin; activaciones en BF16 |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 shards, 2.268 tensores, 34,78 GB) |

## Arquitectura y entrenamiento

El modelo base `Muse-Glimmer-1.5-30B` es un modelo multimodal de tipo transformer: un decodificador de texto de 52 capas con atención con `self_attn.gate_proj` y MLP, más un codificador de percepción compuesto por `vision_tower` (ViT de 50 capas), `vision_adapter` y `vision_projection`. La cuantización actúa solo sobre las 416 capas lineales del decodificador de texto (q/k/v/o_proj, gate_proj y gate/up/down_proj del MLP), que se almacenan como INT8 empaquetado en INT32 con escalas BF16 por grupo de 128 elementos.

El proceso de cuantización se realizó en una NVIDIA A100-SXM4-80GB. Se recogió la importancia de activación por canal ($\mathbb{E}[x^2]$) capa por capa sobre 262.144 tokens (128 × 2.048) de una mezcla de calibración multidisciplinar disjunta: 30 % de trayectorias de razonamiento y código del propio modelo BF16, 25 % de `Magicoder-OSS-Instruct-75K`, 20 % de `NuminaMath-CoT` (excluyendo GSM8K), 15 % de `ultrachat_200k` y 10 % de `fineweb-edu`. Cada grupo de 128 valores optimiza su escala de recorte mediante MSE ponderado por activación (`imatrix_mse`). No se menciona RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Comprensión de imagen y texto (pipeline `image-text-to-text`), con codificador de visión ViT de 50 capas en BF16.
- Generación de código y matemáticas (evaluado en GSM8K y MBPP en la tabla de cuantización).
- Conversación multi-turno (etiquetado como `conversational`).
- Capacidad de contexto largo, evaluada con ventanas de 4K tokens.
- Compatible con vLLM (kernel Marlin nativo) y Transformers.
- Capacidades de tool calling, agentes o thinking mode: no disponible en la información proporcionada.

## Casos de uso

- **Atención al cliente automatizada**: el modelo gestiona conversaciones multi-turno en inglés; su precisión prácticamente idéntica al BF16 (98,74 % de acuerdo top-1 en WikiText-2) permite desplegarlo en producción sin degradación perceptible.
- **Generación de código en producción**: al mantener las activaciones en BF16 y conservar el `lm_head` y los embeddings en BF16, no penaliza la fidelidad de los logits; puede integrarse en pipelines de revisión de código o autocompletado.
- **Asistentes con entrada de imagen**: el pipeline `image-text-to-text` permite análisis de capturas, documentación técnica ilustrada o descripción de imágenes, con el codificador de visión intacto en BF16.
- **Investigación sobre cuantización**: los datos de la model card (KL, top-1, PPL por dominio) sirven como referencia para comparar esquemas W8A16 frente a FP8 y W4W8.
- **Despliegue en una sola GPU de 48 GB**: los 29,2 GiB de pesos de texto en vLLM caben en una L40S o A6000 de 48 GB, lo que abarata el servicio frente a la versión BF16.
- **Resolución de problemas matemáticos**: cobertura de GSM8K y NuminaMath-CoT en el proceso de calibración, con retención del 96,88 % (31/32) en la suite de matemáticas y Python verificada.
- **Evaluación de long-context**: la retención del 99,55 % de top-1 en ventanas de 4K permite usar el modelo en tareas de recuperación y síntesis sobre documentos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son métricas de fidelidad de la cuantización:

| Variante | Tamaño texto | WikiText-2 PPL / KL / Top-1 | Code+Math PPL / KL / Top-1 | Long-Ctx 4K PPL / KL / Top-1 |
|---|---:|---|---|---|
| Base BF16 | 59,55 GB | 8,5886 / 0,00000 / 100,00 % | 2,8530 / 0,00000 / 100,00 % | 1,8271 / 0,00000 / 100,00 % |
| W8A16 INT8 g128 (este modelo) | 30,94 GB | 8,5926 / 0,00102 / 98,74 % | 2,8532 / 0,00052 / 99,17 % | 1,8272 / 0,00039 / 99,55 % |
| FP8_BLOCK (FP8-GPTQ W8A8) | 30,55 GB | 8,6360 / 0,00612 / 96,68 % | 2,8558 / 0,00208 / 98,53 % | 1,8279 / 0,00137 / 99,06 % |
| FP8_BLOCK (imatrix_mse RTN W8A8) | 30,55 GB | 8,6270 / 0,00650 / 96,59 % | 2,8584 / 0,00274 / 98,31 % | 1,8285 / 0,00184 / 98,82 % |
| W4W8-Mixed-GPTQ | 23,05 GB | 8,6941 / 0,02015 / 94,23 % | 2,8560 / 0,00503 / 97,81 % | 1,8323 / 0,00266 / 98,69 % |

Verificación en vivo: vLLM 0.36.0 con 29,2 GiB de VRAM, 31/32 problemas de la suite de matemáticas y Python, 462,6 tok/s y 0 bucles o truncamientos. Transformers 5.27.1 verificado en visión y QA multimodal.

## Requisitos de hardware

- VRAM estimada: 29,2 GiB de pesos de texto en vLLM; el repositorio completo ocupa 34,78 GB (incluye 3,84 GB del codificador de visión y 5,38 GB de embeddings y `lm_head`).
- GPU recomendadas: cualquier GPU Ampere en adelante con soporte Marlin: RTX 3090, A100, RTX 4090, L40S, H100, H200, RTX 5090, B200.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) solo si se prescinde del codificador de visión y se ajusta el contexto; en RTX 4090 (24 GB) igualmente ajustado. Para uso multimodal completo se recomienda una GPU de 48 GB o más.
- Opciones de despliegue: vLLM 0.36.0 (kernel Marlin nativo), Transformers 5.27.1. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 462,6 tok/s en la verificación de vLLM (hardware no detallado en la información disponible).

## Comparativa con modelos similares

| Modelo | Tamaño texto | Cuantización | Licencia | Disponibilidad |
|---|---:|---|---|---|
| Muse-Glimmer-1.5-30B (BF16) | 59,55 GB | BF16 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-W8A16 (este) | 30,94 GB | INT8 g128, act BF16 | Apache 2.0 | Hugging Face |
| Variante FP8_BLOCK W8A8 | 30,55 GB | FP8, act FP8 | no disponible | citada en la model card |
| Variante W4W8-Mixed-GPTQ | 23,05 GB | W4W8 mixta g32 | no disponible | citada en la model card |

No se dispone de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de seguridad específicas para esta cuantización.
- La licencia Apache 2.0 permite uso comercial, pero se remite a la model card del modelo base para detalles de seguridad y licencia.
- La cuantización solo afecta al decodificador de texto; no se ha verificado el impacto en tareas de visión más allá de la prueba de QA multimodal.
- Requiere vLLM con soporte Marlin o Transformers 5.27.1; no se garantiza compatibilidad con otras herramientas.
- El recuento de parámetros no está verificado; no se deben inferir tamaños de peso ni VRAM a partir del nombre del modelo.
- La longitud de contexto máxima no está documentada; los benchmarks solo cubren ventanas de hasta 4K tokens.

## Enlaces

- Hugging Face: https://huggingface.co/Firworks/Muse-Glimmer-1.5-30B-W8A16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
