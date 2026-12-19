# kryat/DeepSeek-V4.1-Flash-1214-REAP-256E-EXL3-2.9bpw

## Resumen

`kryat/DeepSeek-V4.1-Flash-1214-REAP-256E-EXL3-2.9bpw` es una derivación podada y cuantizada del modelo multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214` de DeepSeek AI, publicada por el usuario kryat. Concretamente, parte de la cuantización EXL3 v3 a 2,9 bits por peso (bpw) de MIA AI Lab (`Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw`) y le aplica una poda de expertos enrutados mediante el algoritmo REAP (Router-weighted Expert Activation Pruning, arXiv:2510.13999) de Cerebras Research, reduciendo los expertos enrutados por capa de 384 a 256 (un 33,3 % menos).

El objetivo es hacer viable el despliegue completo del modelo en un servidor de 192 GiB de VRAM (por ejemplo, 4× RTX A6000 de 48 GB o 2× RTX PRO 6000 de 96 GB) manteniendo intactas la torre de visión en BF16, la caché KV FP16 de contexto largo, el drafter MTP DSpark de decodificación especulativa y las tablas Engram externas en FP8. Los pesos centrales pasan de 199 GiB a 136,88 GiB, repartidos en 41 shards safetensors.

Es relevante porque demuestra una técnica de compresión agresiva (poda de expertos MoE combinada con cuantización de baja precisión) que preserva capacidades multimodales mediante una selección de expertos ponderada por modalidad (texto y visión), algo poco habitual en modelos MoE de gran tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (atención MLA densa, expertos enrutados y compartidos, torre de visión de 32 capas, drafter MTP DSpark de 3 capas) |
| Parámetros totales | 73.397.635.410 (según metadatos del Hub) |
| Parámetros activos | 6 expertos enrutados + 1 compartido por token (no se indica el número de parámetros activos) |
| Longitud de contexto | No disponible (la calibración usó max_len = 2048; se menciona soporte de caché KV FP16 de contexto largo) |
| Tipos de cuantización | EXL3 v3 a 2,9 bpw (cuerpo MoE), 5,0 bpw (atención MLA y expertos compartidos), 6,0 bpw (indexadores dispersos y lm_head), 4,0 bpw (drafter MTP); torre de visión y aligner en BF16 sin cuantizar |
| Idiomas soportados | Inglés y chino (metadatos); la model card lista también japonés |
| Licencia | MIT |
| Formato de pesos | Safetensors (41 shards, 131.017 tensores), librería exllamav3 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de DeepSeek con atención MLA (Multi-head Latent Attention) densa y capas MoE con expertos enrutados y compartidos. La variante REAP reduce los expertos enrutados de 384 a 256 por capa en las 40 capas MoE, manteniendo sin cambios los 6 expertos activos por token más el compartido. La poda se realizó directamente en el espacio EXL3 (sin recuantizar), perfilando la saliencia de cada experto (`|g| · ||f_e(x)||_2`) dentro de ExLlamaV3 con `EXL3_MOE_FUSED_DET=1` en pasadas separadas de texto y visión.

La calibración de texto usó 512 muestras (165.195.138 asignaciones de expertos) procedentes de datasets de Nemotron (agéntico, SWE, matemáticas, ciencia, instrucciones, multilingüe) y de `0xSero/glm47-reap-calibration-v3`. La calibración de visión usó 511 muestras de `HuggingFaceM4/FineVision` (73.802.922 asignaciones), con tareas de GUI, DocVQA, ChartQA, COCOQA y DoclingMatix. La puntuación combinó saliencia normalizada por capa de texto y visión con `vision_weight = 0.5`, protegiendo además los 16 expertos de visión de mayor saliencia por capa.

Según las métricas medidas, se retuvo un 88,58 % de saliencia REAP en texto (rango 79,78 %–98,61 %) y un 88,44 % en visión (72,54 %–100,00 %), con una masa de enrutamiento retenida del 71,22 % en texto y del 70,06 % en visión. El solapamiento medio texto/visión de los top-256 expertos por capa fue de 200,05/256.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada imagen-texto, pipeline `image-text-to-text`).
- Comprensión de imágenes: OCR, documentos (DocVQA), gráficos (ChartQA), interfaces gráficas (groundui) y preguntas sobre imágenes (COCOQA).
- Razonamiento STEM (matemáticas y ciencia) y tareas agénticas de ingeniería de software (SWE, terminal).
- Soporte multilingüe limitado a inglés y chino (y japonés según la model card).
- Decodificación especulativa mediante drafter MTP DSpark de 3 capas y 128 expertos, preservado sin cambios.
- Capacidad de contexto largo con caché KV en FP16 (longitud exacta no disponible).
- No se documenta explícitamente soporte de tool calling ni de modo thinking en la información disponible.

## Casos de uso

- Procesamiento de documentos escaneados: el modelo puede extraer texto y responder preguntas sobre documentos (DocVQA, DoclingMatix) gracias a la torre de visión BF16 intacta y a los expertos de visión protegidos durante la poda.
- Automatización de interfaces gráficas: la calibración con groundui preserva los expertos especializados en comprensión de UI, lo que permite construir agentes que interpretan capturas de pantalla y ejecutan acciones.
- Análisis de gráficos y dashboards: la calibración con ChartQA mantiene capacidad de responder preguntas sobre gráficos de barras, líneas o tablas.
- Asistencia en ingeniería de software: los datasets de calibración incluyen SWE y terminal_agent, por lo que el modelo conserva competencia en tareas de código y agentes de terminal.
- Razonamiento matemático y científico: la calibración con Nemotron-SFT-Math-v4 y Science-v2 mantiene los expertos de razonamiento STEM.
- Despliegue en clústeres de VRAM moderada: al ocupar 136,88 GiB de pesos centrales, permite servir un modelo MoE multimodal de gran tamaño en 2× RTX PRO 6000 o 4× RTX A6000 con caché KV FP16 de contexto largo.
- Atención al cliente multilingüe (inglés/chino): conversaciones multi-turno con contexto largo, aunque la longitud exacta de contexto no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de la poda (saliencia REAP retenida del 88,58 % en texto y 88,44 % en visión; masa de enrutamiento retenida del 71,22 % y 70,06 % respectivamente), no resultados de evaluación estándar como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: 136,88 GiB de pesos centrales en EXL3, más las tablas Engram externas en FP8 (189,13 GiB en los shards 47 y 48 del modelo original, que pueden residir en RAM o NVMe rápido), más caché KV FP16 para contexto largo. El autor indica despliegues completos en 192 GiB de VRAM.
- GPU recomendadas: 4× RTX A6000 de 48 GB o 2× RTX PRO 6000 de 96 GB (configuraciones citadas explícitamente por el autor).
- No cabe en una GPU de consumo individual; requiere múltiples GPU de 48 GB o más.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (librería exllamav3). No se mencionan vLLM, llama.cpp ni Ollama para este formato EXL3.
- Latencia y throughput: no disponibles. Se menciona decodificación especulativa con el drafter MTP DSpark, que debería reducir la latencia de generación, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Expertos enrutados/layer | Tamaño de pesos | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| kryat/DeepSeek-V4.1-Flash-1214-REAP-256E-EXL3-2.9bpw | 256 | 136,88 GiB | EXL3 2,9 bpw | MIT | safetensors (EXL3) |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | 384 | 199 GiB | EXL3 2,9 bpw | No disponible | safetensors (EXL3) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 384 | No disponible (FP8 Engram de 189,13 GiB externos) | Original | No disponible | safetensors |

No se dispone de datos de benchmarks para comparar el rendimiento entre estas variantes; la única diferencia cuantificada es el tamaño de pesos y el número de expertos, junto con las métricas de fidelidad de poda.

## Limitaciones y advertencias

- La poda elimina un 33,3 % de los expertos enrutados; aunque se retiene ~88 % de saliencia, puede haber degradación en tareas no representadas en los datasets de calibración.
- Requiere descargar y enlazar manualmente los shards 47 y 48 del modelo original (189,13 GiB de tablas Engram FP8); sin ellos el modelo no funciona. Esto añade una dependencia externa y un coste de almacenamiento considerable.
- La licencia MIT se aplica a este repositorio derivado, pero la licencia del modelo base DeepSeek-V4.1-Flash-1214 no está documentada en la información disponible; conviene verificarla antes de uso comercial.
- Idiomas limitados a inglés y chino (japonés según la model card); no hay soporte documentado para español u otros idiomas.
- La longitud exacta de contexto no está documentada.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se reportan evaluaciones de fiabilidad.
- Solo es utilizable con la pila ExLlamaV3/TabbyAPI; no hay soporte documentado para otros motores de inferencia.
- El repositorio tiene pocas descargas (90) y likes (3), por lo que el soporte de la comunidad es reducido.

## Enlaces

- Hugging Face: https://huggingface.co/kryat/DeepSeek-V4.1-Flash-1214-REAP-256E-EXL3-2.9bpw
- Modelo base cuantizado: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de receta de DeepSeek: https://github.com/deepseek-ai/deepseek-recipe
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Algoritmo REAP (Cerebras Research): https://github.com/CerebrasResearch/reap
- Paper REAP: https://arxiv.org/abs/2510.13999
- Guía de despliegue de MIA AI Lab: https://mia-ai.net/models/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
