# Grawnch/Qwen4-35B-A3B-WV-v6.4-12GB-SM120

## Resumen

Qwen4-35B-A3B-WV-v6.4-12GB-SM120 es una cuantización vectorial de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el esquema de compresión propietario Weave (WV-v6.5). El objetivo del artefacto no es otro que hacer viable la inferencia de un modelo MoE multimodal de gran tamaño en una GPU de consumo con 12 GB de VRAM, manteniendo los pesos activos residentes en GPU y delegando la tabla de embeddings N-gram (PLE) a SSD o RAM del host mediante mmap.

El modelo base declarado tiene 56,82 mil millones de parámetros totales, de los cuales 32,21 mil millones corresponden a la parte enrutada del MoE (40 capas × 256 expertos) y 20,5 mil millones a una tabla Per-Layer Embedding N-gram. Incorpora además una torre de visión de 27 bloques ViT y una capa MTP nativa. La cuantización reduce los pesos activos en GPU a 11,78 GiB, con una tasa media de 2,292 bits por peso en la parte MoE enrutada.

Es relevante ahora porque demuestra que técnicas de cuantización vectorial con codebooks ortogonales y destilación end-to-end permiten acercarse a la calidad del BF16 original en un presupuesto de VRAM muy ajustado, algo que las cuantizaciones escalares tipo GGUF IQ2 no consiguen con la misma fidelidad. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal con torre de vision ViT (27 bloques), capa MTP nativa y tabla PLE N-gram; cuantizacion vectorial Weave WV-v6.5 |
| Parametros totales | 56,82B (32,21B MoE enrutado + 20,5B tabla PLE + torre de vision + capa MTP) |
| Parametros activos | 3B (segun el sufijo A3B del modelo base; no se detalla en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | VQ8_4COSET, VQ8 GU, VQ4096 DN, WV6_4B38 (4,375 bpw), SWZ8_G32 (8,5 bpw), ple_q4_0 (4,5 bpw) y ple_q8_0 (upgrade); media MoE 2,292 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tag) y safetensors repacked (repo de 47,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos enrutados por capa, complementado con un núcleo denso compuesto por capas GDN (30), QSA (10), SharedExp y lm_head. A esto se añade una torre de visión de 27 bloques ViT con merger, una tabla PLE de 20,5B parámetros distribuida en 128 shards y una capa MTP nativa para decodificación especulativa. La cuantización Weave WV-v6.5 aplica codecs diferenciados por componente: VQ8_4COSET en las capas 0-11 del MoE, VQ8 con codebooks de 4096 entradas y distintas dimensiones (16h, 48h, 80h) en las capas 12-39, y SWZ8_G32 en el núcleo denso, torre de visión y MTP.

El proceso de cuantización incluye una fase PTQ cerrada con reweighting de kernel estacionario de Mercer, GPTQ con métrica de Mahalanobis, asignación de tiers por knapsack de ganancia marginal y SVD Rank-8 en down_proj. Posteriormente se aplica una co-destilación global end-to-end de una época (524K tokens sin fuga) contra logits del profesor BF16 puro, con LoRA Rank-32 en proyecciones QSA/GDN y Rank-64 en lm_head, manteniendo mHC, RMSNorm y PLE congelados. La verificación de repack muestra una brecha de KLD de 0,00e+00 entre la versión en memoria y la recargada desde disco.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático y resolución de problemas (evaluado en AIME 2025 y GSM8K/MATH-500).
- Generación de código (evaluado en HumanEval y MBPP).
- Capacidades multimodales de visión: la torre ViT procesa imágenes y el modelo responde a consultas visuales (VQA verificado en smoke test).
- Decodificación especulativa mediante capa MTP nativa.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el tag endpoints_compatible sugiere compatibilidad con APIs de inferencia estándar.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue local en GPU de consumo de 12 GB: el modelo permite ejecutar un MoE de 56,82B parámetros totales en una RTX 4070 Ti, RTX 4080 o similar, con los pesos activos residentes en VRAM y la tabla PLE en SSD, habilitando asistentes locales sin depender de la nube.
- Asistencia conversacional con contexto largo: la ventana de contexto no está documentada, pero el diseño con KV-cache holgado y PLE en host sugiere uso en diálogos multi-turno con historial extenso, aunque conviene validar la longitud efectiva antes de producción.
- Análisis de documentos e imágenes: la torre de visión de 27 bloques permite procesar capturas, diagramas o documentos escaneados y generar descripciones o respuestas en lenguaje natural, útil en herramientas de accesibilidad o extracción de información.
- Generación de código en entornos con recursos limitados: los resultados de KLD en Code (0,1160 con PLE-Q4_0) indican que el modelo conserva capacidad de generación de código, adecuado para autocompletado o revisión en IDE local.
- Razonamiento matemático asistido: con KLD de 0,1405 en Math, puede emplearse en tutores o asistentes de resolución de problemas, aunque con mayor degradación que en otras tareas.
- Investigación en cuantización: el artefacto sirve como referencia reproducible para estudiar el impacto de la cuantización vectorial en modelos MoE multimodales, dado que el autor publica métricas detalladas de KLD y acuerdos Top-1.
- Prototipado de agentes multimodales: la combinación de visión, MTP y compatibilidad con endpoints permite construir prototipos de agentes que alternan texto e imagen en una sola GPU.

## Benchmarks y rendimiento

| Modelo / cuantizacion | VRAM | KLD combinado | Top-1 | WT2 KLD | C4 KLD | Math KLD | Code KLD |
|---|---:|---:|---:|---:|---:|---:|---:|
| RadixArk NVFP4 (FP8 PLE) | 25,32 GiB | 0,07762 | 90,24% | — | — | — | — |
| UD-Q3_K_XL (IQ4_NL / Q8_0) | 18,87 GiB | 0,05116 / 0,04952 | 91,54% / 91,77% | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| WV-v6.5-Ultra (PLE-Q8_0) | 18,49 GiB | 0,05069 | 91,95% | 0,0674 | 0,0424 | 0,0505 | 0,0339 |
| UD-IQ2_S (IQ4_NL / Q8_0) | 13,90 GiB | 0,11390 / 0,11346 | 87,94% / 87,77% | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| WV-v6.5-16GB (PLE-Q4_0 / Q8_0) | 13,96 GiB | 0,10353 / 0,10210 | 88,67% / 88,48% | 0,1395 | 0,0903 | 0,0949 | 0,0668 / 0,0630 |
| UD-IQ2_XXS (IQ4_NL / Q8_0) | 11,90 GiB | 0,16706 / 0,16606 | 84,94% / 85,02% | 0,2208 | 0,1536 | 0,1343 | 0,1193 |
| WV-v6.5-12GB (PLE-Q4_0 / Q8_0) | 11,70 GiB | 0,17299 / 0,17217 | 85,14% / 85,26% | 0,2335 | 0,1572 | 0,1405 | 0,1160 / 0,1134 |

La validación ciega del proceso de cuantización reporta, antes y después de la co-destilación Arm B3 v3-STE: KLD 0,21373 → 0,18384, PPL del estudiante 8,6466 → 8,1156 frente a 8,2908 del profesor BF16, y acuerdo Top-1 80,99% → 82,41%. La evaluación AIME 2025 se menciona en la model card pero su contenido está truncado en la información disponible.

## Requisitos de hardware

- VRAM estimada: 11,78 GiB de pesos activos en GPU (11,70 GiB en la configuración de 12 GB con PLE-Q4_0), más KV-cache; el autor indica que cabe en 12 GB con margen.
- RAM del host: la tabla PLE q4_0 ocupa aproximadamente 10,7 GiB en UVA; en hosts con poca RAM se recomienda mantenerla en SSD con caché LRU de hasta 1 GiB.
- Almacenamiento: SSD o NVMe recomendado para la tabla PLE; en HDD se producen pausas de búsqueda de 40-80 ms por token salvo que se precargue en RAM (>= 24 GiB para q4_0, >= 36 GiB para q8_0).
- GPU recomendadas: cualquier GPU con 12 GB o más de VRAM (RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100); el tag SM120 sugiere optimización para arquitecturas recientes.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más.
- Opciones de despliegue: wv-serve v1.5.10 (runtime propio del autor), con compatibilidad de endpoints; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor menciona una sobrecarga de TPS del 1-3% por el streaming de PLE desde SSD.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM | KLD combinado | Top-1 | Licencia |
|---|---|---:|---:|---:|---|
| WV-v6.5-12GB (este) | 56,82B totales | 11,70 GiB | 0,17299 | 85,14% | Apache 2.0 |
| UD-IQ2_XXS | 56,82B totales | 11,90 GiB | 0,16706 | 84,94% | Apache 2.0 |
| UD-IQ2_S | 56,82B totales | 13,90 GiB | 0,11390 | 87,94% | Apache 2.0 |
| WV-v6.5-16GB | 56,82B totales | 13,96 GiB | 0,10353 | 88,67% | Apache 2.0 |
| WV-v6.5-Ultra | 56,82B totales | 18,49 GiB | 0,05069 | 91,95% | Apache 2.0 |

Frente a UD-IQ2_XXS, la variante de 12 GB ofrece mayor acuerdo Top-1 (85,14% frente a 84,94%) con 0,2 GiB menos de VRAM. Frente a UD-IQ2_S, este modelo usa 2,2 GiB menos de VRAM pero con peor KLD (0,173 frente a 0,114). Las variantes de 16 GB y Ultra del mismo autor mejoran la fidelidad a costa de más VRAM.

## Limitaciones y advertencias

- La cuantización a 2,292 bpw en el MoE introduce degradación medible: KLD combinado de 0,173 y acuerdo Top-1 del 85,14% frente a BF16, con mayor pérdida en Math (KLD 0,1405) que en Code (0,1160).
- El modelo base Qwen4-35B-A3B no está verificado como existente en fuentes públicas; la ficha se basa exclusivamente en la model card del autor.
- La tabla PLE depende de SSD o RAM del host: en discos lentos o hosts con poca memoria la latencia puede degradarse significativamente (40-80 ms por token en HDD).
- El runtime recomendado es wv-serve, propietario del autor; no se confirma compatibilidad con ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto, lo que impide evaluar su idoneidad en escenarios multilingües o de contexto largo.
- Riesgo de alucinación inherente al modelo base; la cuantización agresiva puede amplificarlo en tareas de razonamiento matemático.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de desplegar en producción.
- El tag SM120 sugiere optimización para una arquitectura concreta; el rendimiento en GPUs anteriores puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-12GB-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del autor: no disponible
- Paper o blog técnico: no disponible
- Demo: no disponible
