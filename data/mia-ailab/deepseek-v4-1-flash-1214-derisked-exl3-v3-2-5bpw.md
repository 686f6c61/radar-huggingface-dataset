# Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.5bpw

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.5bpw es una cuantización EXL3 (`mul1`, 2,5 bits por peso de media) del modelo multimodal DeepSeek-V4.1-Flash-1214-DERISKED en FP8, publicada por Mia-AiLab. El modelo base es un transformer MoE (mixture of experts) de arquitectura DeepSeek V4.1 con atención MLA y decodificación especulativa mediante DSpark MTP. La cuantización reduce el peso de los pesos principales a unos 172 GiB en 41 shards, pensada para ejecutarse en 2× RTX PRO 6000 Blackwell (192 GB de VRAM) con contexto de hasta 1M tokens.

El modelo resuelve el problema de desplegar un MoE multimodal de gran tamaño (91.905.110.354 parámetros totales) en hardware de estación de trabajo, manteniendo una fidelidad alta frente a los pesos originales: KL de 0,01488 nats y 96,37 % de acuerdo Top-1 en una evaluación de 123 conversaciones retenidas (128.774 tokens puntuados). Es relevante porque combina cuantización agresiva (2,5 bpw) con visión en BF16 sin cuantizar y tablas Engram externas en SSD, un compromiso poco habitual para modelos de esta escala.

La ficha describe la cuantización publicada; los datos de arquitectura y entrenamiento del modelo base original (DeepSeek-V4.1-Flash-1214) no están disponibles en la información proporcionada y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA (multi-head latent attention), DSpark MTP (multi-token prediction) y torre de visión |
| Parametros totales | 91.905.110.354 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens (según la model card; evaluado hasta 4K en las pruebas de fidelidad) |
| Tipos de cuantizacion | EXL3 `mul1` uniforme: 2,5 bpw en expertos MoE enrutados, 5,0 bpw en atención MLA y expertos compartidos, 6,0 bpw en indexadores dispersos y `lm_head`, 3,0 bpw en el drafter DSpark MTP, 16,0 bpw (BF16 sin cuantizar) en la torre de visión |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, librería exllamav3); 41 shards principales (~172 GiB) más 2 shards Engram externos (47 y 48) |
| Tamaño del repositorio | 184,0 GB |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 |

## Arquitectura y entrenamiento

La información disponible corresponde a la cuantización, no al entrenamiento del modelo base. El modelo es un transformer MoE con atención MLA (multi-head latent attention) y 40 capas de expertos enrutados, según la receta de bits de la model card. Incluye un drafter DSpark MTP de 3 capas para decodificación especulativa (cuantizado a 3,0 bpw, 5,06 GiB), una torre de visión de 32 bloques más aligner en BF16 (0,90 GiB) y tablas Engram (embeddings FP8 sin cuantizar, ~189 GiB) que se mantienen externas en SSD y se cargan por `mmap` mediante `EXL3_ENGRAM_DIR` o enlaces simbólicos.

La cuantización se generó con ExLlamaV3 v1.7.1 usando calibración coherente de 4K (`cal_v3.1`) y bitrate fraccional uniforme `mul1` de 2,5 bpw. Los expertos MoE enrutados se cuantizan a 2,5 bpw (sin ningún bloque a 2,0 bpw), mientras que las capas sensibles (atención MLA, expertos compartidos, indexadores dispersos, `lm_head`) se mantienen a 5,0–6,0 bpw para preservar la fidelidad. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento y matemáticas (evaluado en el dominio de matemáticas con 25.883 tokens puntuados).
- Generación y edición de código, incluyendo coding agéntico.
- Llamada a herramientas (tool calling) simple y paralela, con capacidad de abstención de herramientas (tool abstention).
- Razonamiento multi-paso con herramientas (multi-step tools).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) mediante torre de visión en BF16.
- Decodificación especulativa con DSpark MTP para acelerar la inferencia.
- Contexto largo de hasta 1M tokens (con fidelidad evaluada hasta 4K en las pruebas publicadas).

## Casos de uso

- Asistente de código en producción: el modelo soporta generación, edición y coding agéntico con tool calling paralelo, lo que permite integrarlo en pipelines de CI/CD para revisión de parches, generación de tests y refactorización automatizada con contexto de repositorio largo.
- Atención al cliente multilingüe (inglés y chino): gestiona conversaciones multi-turno con contexto largo (hasta 1M tokens) y puede invocar herramientas para consultar pedidos o bases de conocimiento.
- Agentes autónomos multi-paso: la capacidad de multi-step tools y tool abstention permite construir agentes que deciden cuándo llamar a herramientas y cuándo responder directamente, reduciendo llamadas innecesarias.
- Análisis de documentos e imágenes: el pipeline image-text-to-text permite extraer información de capturas, diagramas o documentos escaneados combinados con texto.
- Razonamiento matemático y técnico: adecuado para resolución de problemas con pasos intermedios, gracias a su rendimiento en el dominio de matemáticas y su contexto extendido.
- Despliegue en estación de trabajo con 2× RTX PRO 6000 Blackwell: la cuantización a 2,5 bpw (172 GiB) está dimensionada específicamente para este hardware, permitiendo servir un MoE de ~92B parámetros en local con contexto de 1M.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas KL y Top-1 por dominio que sirven como referencia para decidir entre la variante de 2,5 bpw y la de 2,9 bpw según el presupuesto de VRAM.

## Benchmarks y rendimiento

Los datos publicados son de fidelidad de la cuantización frente a los pesos FP8 originales (evaluación teacher-forced sobre 123 conversaciones retenidas, 128.774 tokens puntuados, `max_len=4096`, `stride=4`), no benchmarks estándar como MMLU o HumanEval.

| Metrica | EXL3 2.5 bpw (INT8) | EXL3 2.5 bpw (FP16) |
|---|---:|---:|
| KL global vs fuente (nats) | 0,01488 | 0,01472 |
| Acuerdo Top-1 global | 96,37 % | 96,41 % |
| PPL cuantizada (fuente: 2,3278) | 2,3199 (−0,34 %) | 2,3207 (−0,31 %) |
| KL en contexto largo (pos 2049–4096) | 0,00988 (96,59 % Top-1) | 0,00969 (96,62 % Top-1) |
| Tamaño de pesos principales | 172 GiB (41 shards, 2,53 bpw medio) | 172 GiB |

Resultados por dominio (selección, INT8):

| Dominio | Tokens puntuados | KL | Top-1 |
|---|---:|---:|---:|
| Generación de código | 22.724 | 0,00510 | 97,53 % |
| Matemáticas | 25.883 | 0,00637 | 97,56 % |
| Tool calls paralelos | 6.797 | 0,00916 | 98,60 % |
| Edición de código | 2.703 | 0,01875 | 98,67 % |
| Coding agéntico | 5.602 | 0,01971 | 98,25 % |
| Abstención de herramientas | 18.475 | 0,02096 | 94,71 % |
| Chat multi-turno | 8.960 | 0,02947 | 94,42 % |

Comparativa de la serie: la variante de 2,9 bpw (199 GiB, 2× DGX Spark) obtiene 0,01042 KL y 97,12 % Top-1; la de 2,5 bpw (este repositorio) obtiene 0,01488 KL y 96,37 % Top-1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~172 GiB para los pesos principales (41 shards) más ~0,90 GiB de torre de visión en BF16 y ~5,06 GiB del drafter DSpark MTP a 3,0 bpw; las tablas Engram (~189 GiB FP8) se mantienen externas en SSD y se mapean con `mmap`, por lo que no ocupan VRAM completa pero sí requieren almacenamiento SSD rápido.
- GPU objetivo: 2× RTX PRO 6000 Blackwell (192 GB de VRAM), configuración para la que está dimensionada la cuantización.
- Consumer GPU: no cabe en GPUs de consumo individuales (RTX 4090, 24 GB) por el tamaño de los pesos; requeriría un sistema multi-GPU de gama alta o la variante más agresiva no disponible.
- Opciones de despliegue: ExLlamaV3 (librería `exllamav3`, versión de referencia v1.7.1) con kernels INT8 o FP16; requiere configurar `EXL3_ENGRAM_DIR` / `engram_table_dir` o enlaces simbólicos apuntando a los shards 47 y 48 del modelo base en SSD. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento (fidelidad) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.5bpw (este) | ~91,9 B | Hasta 1M | KL 0,01488 / Top-1 96,37 % vs fuente | MIT | Hugging Face (Mia-AiLab) |
| DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw | ~91,9 B | Hasta 1M | KL 0,01042 / Top-1 97,12 % vs fuente | MIT | Hugging Face (Mia-AiLab) |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | ~91,9 B | no disponible | Referencia FP8 (fuente de la cuantización) | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | ~91,9 B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce deriva respecto a los pesos FP8 originales: KL global de 0,01488 nats y 96,37 % de acuerdo Top-1, con mayor degradación en chat multi-turno (KL 0,02947) y abstención de herramientas (KL 0,02096).
- Requiere mantener externas las tablas Engram (shards 47 y 48, ~189 GiB FP8) en SSD y configurar el runtime; sin ellas el modelo no funciona correctamente.
- Solo soporta inglés y chino según los metadatos; no hay evidencia de rendimiento en otros idiomas.
- El contexto de 1M tokens está anunciado, pero las evaluaciones de fidelidad publicadas solo cubren hasta 4K tokens; el comportamiento más allá de ese rango no está verificado en la información disponible.
- Riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones específicas de alucinación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT declarada en los metadatos del repositorio; conviene verificar las condiciones de la licencia del modelo base original antes de uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (creada el 2026-12-15) sin validación comunitaria extensa.
- El despliegue está atado a ExLlamaV3 y a hardware Blackwell de gama alta; no hay soporte documentado para otros runtimes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.5bpw
- Modelo base FP8: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante 2,9 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
