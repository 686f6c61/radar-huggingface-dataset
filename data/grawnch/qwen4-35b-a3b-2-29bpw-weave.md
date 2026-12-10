# Grawnch/Qwen4-35B-A3B-2.29bpw-Weave

## Resumen

Qwen4-35B-A3B-2.29bpw-Weave es una cuantización vectorial de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo la licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de un artefacto de compresión que aplica el códec propietario Weave (WV-v6.5) sobre los pesos originales del modelo base de Qwen, con el objetivo de reducir el espacio en disco y VRAM hasta hacerlo caber íntegramente en una GPU de consumo de 12 GB.

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 56,82 mil millones de parámetros totales, de los cuales 32,21 mil millones corresponden a la parte MoE enrutada (40 capas × 256 expertos). Incluye además una torre de visión de 27 bloques ViT, una tabla de embeddings N-gram por capa (PLE) de 20,5 mil millones de parámetros y una capa nativa de predicción multi-token (MTP). La cuantización resultante ocupa 47,2 GB en el repositorio y emplea un esquema mixto de precisión que combina cuantización vectorial (VQ), cuantización de producto y pesos de 8,5 bits para componentes sensibles.

La relevancia de esta ficha radica en que demuestra una técnica de compresión agresiva (2,29 bits por peso en promedio para el MoE enrutado) manteniendo una fidelidad medible frente al profesor en BF16 puro, con una divergencia KL de 0,184 y un acuerdo top-1 del 82,41 % en validación ciega. Está pensada para desarrolladores que necesitan ejecutar un MoE multimodal de gran tamaño en hardware de consumo, aceptando un compromiso controlado en calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (MoE enrutado + núcleo denso GDN/QSA + torre de visión ViT + MTP) |
| Parámetros totales | 56,82 B (incluye 20,5 B de tabla PLE, 32,21 B de MoE enrutado y 0,51 B de embed_tokens) |
| Parámetros activos | No disponible (el modelo base es A3B, pero la model card no detalla el número exacto de parámetros activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | VQ8_4COSET, VQ8, VQ4096, WV6_4B38, SWZ8_G32, ple_q4_0, ple_q8_0 (esquema mixto propietario Weave WV-v6.5) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (según tags) y safetensors (según la model card) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 256 expertos enrutados por capa, complementado por un núcleo denso que combina capas GDN (30 capas) y QSA (10 capas), más una torre de visión de 27 bloques ViT con merger, una tabla de embeddings N-gram por capa (PLE) de 20,5 mil millones de parámetros y una capa nativa de predicción multi-token (MTP). La cuantización Weave WV-v6.5 aplica un esquema por tramos: las capas L00–L11 usan VQ8_4COSET al 100 %; las capas L12–L23 combinan VQ8 con VQ4096 de 16 horas; L24–L31 con VQ4096 de 48 horas; y L32–L39 con VQ4096 de 80 horas, logrando un promedio de 2,292 bits por peso en el MoE enrutado. El núcleo denso usa WV6_4B38 (4,375 bpw) y SWZ8_G32 (8,5 bpw), mientras que la torre de visión y la MTP emplean SWZ8_G32. La tabla PLE se cuantiza a ple_q4_0 (4,5 bpw) con coseno de 0,9960 respecto al original.

El proceso de cuantización incluye técnicas como transformadas FWHT-2048 y FWHT-512, permutación de canales Pure-Act-Snake, GPTQ con Mahalanobis, SVD Rank-8 en dominio rotado sobre down_proj, y una etapa de co-destilación global E2E (Arm B3 v3-STE) sobre 524 000 tokens sin fuga de datos contra logits del profesor en BF16 puro. La validación ciega reporta una KLD de 0,18384 y un acuerdo top-1 del 82,41 % tras la etapa de destilación, con una brecha de repack de 0,00e+00 entre la verificación en memoria y la recarga desde disco. No se detalla la composición del dataset de entrenamiento original del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Capacidades multimodales de visión: la torre ViT de 27 bloques se conserva a 8,5 bpw con coseno E2E de 0,99965, lo que permite entrada de imágenes y respuestas visuales coherentes (verificado en smoke test con 100 tokens visuales).
- Razonamiento matemático y de código: la evaluación ciega incluye dominios GSM8K, MATH-500, HumanEval y MBPP, lo que indica soporte para estas tareas.
- Predicción multi-token (MTP) nativa de una capa, que puede habilitar decodificación especulativa.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card; se hereda del modelo base si este lo soporta, pero no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente; dependen del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal en GPU de consumo de 12 GB: la cuantización deja los pesos activos en 11,78 GiB de VRAM, permitiendo ejecutar el modelo completo en una RTX 3060 de 12 GB, RTX 4070 o RTX 5070, con la tabla PLE en SSD o RAM del host.
- Asistente multimodal con entrada de imágenes en estaciones de trabajo modestas: la torre de visión se mantiene a 8,5 bpw, por lo que tareas de descripción de imágenes, VQA y extracción de información visual pueden ejecutarse sin GPU de datacenter.
- Generación de código en pipelines de CI/CD: el modelo conserva capacidades de HumanEval y MBPP según la evaluación ciega, y puede integrarse en herramientas de revisión o autocompletado si el servidor wv-serve expone una API compatible con endpoints.
- Razonamiento matemático asistido: los dominios GSM8K y MATH-500 están incluidos en la validación, lo que permite usar el modelo para resolución de problemas paso a paso en entornos educativos o de investigación.
- Servicio conversacional de bajo coste: con 11,78 GiB de pesos en VRAM y PLE en SSD mediante O_DIRECT, se puede ofrecer un endpoint conversacional con sobrecarga de TPS inferior al 1–3 % respecto a tener la tabla en RAM.
- Prototipado e investigación en cuantización: el repositorio incluye métricas detalladas de KLD, acuerdo top-1 y comparativas con otras cuantizaciones (UD-IQ2_S, NVFP4), lo que lo convierte en un banco de pruebas para estudiar el impacto de la compresión vectorial en MoE multimodales.
- Evaluación de modelos en hardware con RAM limitada: la opción de mantener la tabla PLE en disco con una caché LRU de menos de 1 GiB permite ejecutar el modelo en hosts con poca RAM, a costa de latencia adicional.

## Benchmarks y rendimiento

| Modelo / cuantización | VRAM | KLD combinada ↓ | Top-1 ↑ | WT2 KLD | C4 KLD | Math KLD | Code KLD |
|---|---:|---:|---:|---:|---:|---:|---:|
| RadixArk NVFP4 (FP8 PLE) | 25,32 GiB | 0,07762 | 90,24 % | — | — | — | — |
| UD-Q3_K_XL (IQ4_NL / Q8_0) | 18,87 GiB | 0,05116 / 0,04952 | 91,54 % / 91,77 % | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| WV-v6.5-Ultra (PLE-Q8_0) | 18,49 GiB | 0,05069 | 91,95 % | 0,0674 | 0,0424 | 0,0505 | 0,0339 |
| UD-IQ2_S (IQ4_NL / Q8_0) | 13,90 GiB | 0,11390 / 0,11346 | 87,94 % / 87,77 % | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| WV-v6.5-16GB (PLE-Q4_0 / Q8_0) | 13,96 GiB | 0,10353 / 0,10210 | 88,67 % / 88,48 % | 0,1395 | 0,0903 | 0,0949 | 0,0668 / 0,0630 |
| UD-IQ2_XXS (IQ4_NL / Q8_0) | 11,90 GiB | 0,16706 / 0,16606 | 84,94 % / 85,02 % | 0,2208 | 0,1536 | 0,1343 | 0,1193 |
| WV-v6.5-12GB (PLE-Q4_0 / Q8_0) | 11,70 GiB | 0,17299 / 0,17217 | 85,14 % / 85,26 % | 0,2335 | 0,1572 | 0,1405 | 0,1160 / 0,1134 |

Validación ciega del proceso de cuantización (All_Val_32768, 16 × 2048 tokens disjuntos WT2-Test + C4-Val):

| Etapa | KLD validación ciega | PPL estudiante | PPL profesor BF16 | ΔPPL | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|
| WV-v6.5 PTQ (BEFORE_ARM_B3) | 0,21373 | 8,6466 | 8,2908 | +0,3558 | 80,99 % |
| Post Full-40L Arm B3 v3-STE (AFTER_MERGED_REPACKED) | 0,18384 | 8,1156 | 8,2908 | −0,1751 | 82,41 % |

## Requisitos de hardware

- VRAM estimada para inferencia: 11,78 GiB de pesos activos en GPU, más espacio para KV-cache. La versión de 12 GB está diseñada para caber en 12 GB de VRAM con margen para contexto largo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 5070 12 GB, RTX 4090 24 GB (con holgura para contexto y PLE en RAM), A100 40/80 GB y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos de 12 GB o más. La tabla PLE (10,73 GiB) se mantiene en SSD o RAM del host, no en VRAM.
- Opciones de despliegue: el autor menciona `wv-serve` (v1.5.11+) como servidor específico con soporte para PLE en UVA RAM o SSD con O_DIRECT. No se confirma soporte en vLLM, llama.cpp, Ollama o TGI en la información proporcionada, aunque el formato GGUF sugiere compatibilidad potencial con llama.cpp no verificada.
- Latencia y throughput: la model card indica una sobrecarga de TPS del 1–3 % al mantener la PLE en SSD frente a RAM, y penalizaciones de 40–80 ms/token en discos HDD si la tabla no se precarga. No se proporcionan cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM | KLD combinada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WV-v6.5-12GB (esta ficha) | 56,82 B totales (32,21 B MoE) | No disponible | 11,70 GiB | 0,17299 | Apache 2.0 | Hugging Face |
| UD-IQ2_XXS | 56,82 B totales | No disponible | 11,90 GiB | 0,16706 | Apache 2.0 (heredada) | Hugging Face |
| UD-IQ2_S | 56,82 B totales | No disponible | 13,90 GiB | 0,11390 | Apache 2.0 (heredada) | Hugging Face |
| WV-v6.5-16GB | 56,82 B totales | No disponible | 13,96 GiB | 0,10353 | Apache 2.0 | Hugging Face |
| WV-v6.5-Ultra | 56,82 B totales | No disponible | 18,49 GiB | 0,05069 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantización a 2,29 bpw introduce una degradación medible: KLD de 0,173 y acuerdo top-1 del 85,14 % frente al profesor BF16, lo que implica pérdida de fidelidad en tareas de razonamiento y código en comparación con cuantizaciones de mayor precisión.
- La tabla PLE de 20,5 B de parámetros se mantiene fuera de la VRAM; si se almacena en HDD en lugar de SSD/NVMe, la latencia puede aumentar entre 40 y 80 ms por token.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni riesgos específicos de alucinación del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales no reflejadas en esta ficha; se recomienda verificar la licencia del modelo original.
- El soporte de tool calling, agentes y modo thinking no está confirmado en la model card; depende de las capacidades del modelo base y no se puede garantizar en esta cuantización.
- El despliegue requiere `wv-serve` v1.5.11+ para gestionar la PLE fuera de VRAM; otros runners no están verificados y podrían no soportar el esquema de cuantización Weave.
- La evaluación se limita a cuatro dominios (WikiText-2, C4, matemáticas y código) y no cubre tareas multimodales exhaustivas ni evaluación humana.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.29bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
