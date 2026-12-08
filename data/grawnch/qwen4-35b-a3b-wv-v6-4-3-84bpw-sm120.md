# Grawnch/Qwen4-35B-A3B-WV-v6.4-3.84bpw-SM120

## Resumen

Qwen4-35B-A3B-WV-v6.4-3.84bpw-SM120 es una cuantización vectorial de alta fidelidad del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el esquema propietario Weave (WV-v6.5). El modelo base es un transformer MoE con 56,82 mil millones de parámetros totales (de los cuales 20,5B corresponden a una tabla de embeddings N-gram por capa, PLE), una torre de visión de 27 bloques y una capa nativa de multi-token prediction (MTP). La cuantización reduce el peso activo residente en GPU a 18,55 GiB, lo que permite ejecutarlo íntegramente en GPUs de consumo con 24 GB o más de VRAM.

El objetivo del autor es ofrecer una alternativa de cuantización que preserve la fidelidad del modelo original (medida como divergencia KL frente a los logits puros en BF16) manteniendo todos los pesos activos en VRAM, derivando la tabla PLE de 20,27 GiB a SSD mediante O_DIRECT o a RAM del host con UVA. La nomenclatura "SM120" hace referencia a la arquitectura de GPU objetivo (probablemente Blackwell de consumo), y el sufijo 3.84bpw indica una media de 3,84 bits por peso en los expertos enrutados.

Es relevante porque demuestra que un MoE multimodal de casi 57B parámetros puede servirse en hardware de consumo con pérdida de calidad acotada (KLD combinada de 0,05069 frente al profesor BF16 en la variante Ultra), algo que hasta hace poco requería múltiples aceleradores profesionales. La licencia Apache 2.0 del modelo base facilita su uso comercial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4) con torre de visión ViT de 27 bloques, capa nativa MTP y tabla PLE N-gram por capa |
| Parametros totales | 56,82B (incluye 20,5B de tabla PLE, 27 bloques de visión y 1 capa MTP) |
| Parametros activos | 32,21B en el MoE enrutado (40 capas × 256 expertos); no disponible el total activo por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weave WV-v6.5: WV6_4B38 (4,375b) en down_proj, 4B38/VQ4096 en gate_up, SWZ8_G32 (8,5 bpw) en núcleo denso, visión y embeddings, ple_q8_0 (8,5 bpw) o ple_q4_0 en PLE, BF16 en routers/norms/mHC/indexers |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repack del autor, requiere runtime wv-serve) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos por capa, combinado con componentes densos: 30 capas GDN (gated delta network) y 10 capas QSA, más un módulo SharedExp y lm_head. Incorpora además una torre de visión de 27 bloques ViT con merger, una tabla de embeddings N-gram por capa (PLE) de 20,5B parámetros y una capa nativa de multi-token prediction. La cuantización Weave aplica un pipeline PTQ multi-etapa con geometría ortogonal exacta (FWHT-2048 y FWHT-512, permutación de canales Pure-Act-Snake, Hessianos Dual-Gram), GPTQ con distancia de Mahalanobis, asignación Knapsack de tiers por ganancia marginal y SVD Rank-8 rotado en dominio sobre down_proj. Posteriormente se ejecuta una co-destilación global end-to-end de una época (524K tokens sin fuga) contra logits Top-128 del profesor BF16, con LoRA Rank-32 en QSA/GDN y Rank-64 en lm_head, manteniendo congelados mHC, RMSNorm y PLE.

El resultado declarado es una KLD de validación ciega de 0,05187 (frente a 0,05365 antes del ajuste STE) y una perplejidad del estudiante de 8,0916 frente a 8,2908 del profesor puro BF16, con una tasa de acuerdo Top-1 del 90,57%. El autor reporta además una comprobación multimodal VQA con 100 tokens visuales que produce logits finitos y respuestas coherentes.

## Capacidades

- Generación de texto y razonamiento multi-turno sobre el modelo base Qwen4-35B-A3B.
- Procesamiento multimodal: la torre de visión de 27 bloques ViT se conserva a 8,5 bpw con coseno E2E de 0,99965 frente a BF16.
- Razonamiento matemático y generación de código, evaluados en los dominios GSM8K/MATH-500 y HumanEval/MBPP del informe de cuantización.
- Decodificación multi-token prediction (MTP) nativa de una capa, cuantizada a WV6_4B38 con codebooks VQ4096.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local de un MoE multimodal de ~57B en una GPU de consumo de 24 GB: los 18,55 GiB de pesos activos caben en VRAM con margen para KV-cache, permitiendo servir el modelo en estaciones de trabajo con una RTX 4090 o similar.
- Investigación en cuantización extrema: la ficha del autor ofrece métricas de KLD, perplejidad y acuerdo Top-1 frente a BF16, útiles como referencia para comparar esquemas de cuantización vectorial en MoE.
- Evaluación de fidelidad de cuantizaciones: el pipeline de validación ciega en cuatro dominios (WikiText-2, C4, matemáticas, código) sirve para reproducir metodologías de evaluación de cuantizaciones.
- Servicio de inferencia multimodal con presupuesto de VRAM ajustado: la torre de visión se mantiene residente en GPU mientras la tabla PLE se transmite desde SSD, habilitando VQA en hardware de consumo.
- Prototipado de asistentes con contexto largo: el modelo base soporta ventanas largas (longitud exacta no disponible) y el margen de VRAM tras los pesos permite caché KV extensa.
- Benchmarking de hardware SM120: el sufijo SM120 sugiere que la cuantización está optimizada para GPUs Blackwell de consumo, útil para validar rendimiento de nuevos aceleradores.

## Benchmarks y rendimiento

Evaluación ciega en cuatro dominios (49.120 tokens puntuados) frente a logits puros BF16 del profesor:

| Modelo / cuantización | VRAM | KLD combinada | Top-1 | WT2 KLD | C4 KLD | Math KLD | Code KLD |
|---|---:|---:|---:|---:|---:|---:|---:|
| RadixArk NVFP4 (FP8 PLE) | 25,32 GiB | 0,07762 | 90,24% | — | — | — | — |
| UD-Q3_K_XL (IQ4_NL / Q8_0) | 18,87 GiB | 0,05116 / 0,04952 | 91,54% / 91,77% | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| WV-v6.5-Ultra (PLE-Q8_0) | 18,49 GiB | 0,05069 | 91,95% | 0,0674 | 0,0424 | 0,0505 | 0,0339 |
| UD-IQ2_S (IQ4_NL / Q8_0) | 13,90 GiB | 0,11390 / 0,11346 | 87,94% / 87,77% | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| WV-v6.5-16GB (PLE-Q4_0 / Q8_0) | 13,96 GiB | 0,10353 / 0,10210 | 88,67% / 88,48% | 0,1395 | 0,0903 | 0,0949 | 0,0668 / 0,0630 |
| UD-IQ2_XXS (IQ4_NL / Q8_0) | 11,90 GiB | 0,16706 / 0,16606 | 84,94% / 85,02% | 0,2208 | 0,1536 | 0,1343 | 0,1193 |
| WV-v6.5-12GB (PLE-Q4_0 / Q8_0) | 11,70 GiB | 0,17299 / 0,17217 | 85,14% / 85,26% | 0,2335 | 0,1572 | 0,1405 | 0,1160 |

Validación ciega interna (All_Val_32768, 16 × 2048 tokens disjuntos):

| Etapa | KLD | PPL estudiante | PPL profesor BF16 | ΔPPL | Acuerdo Top-1 |
|---|---:|---:|---:|---:|---:|
| WV-v6.5 PTQ (antes de STE) | 0,05365 | 8,3069 | 8,2908 | +0,0161 | 90,55% |
| Post Arm B3 v3-STE (repack final) | 0,05187 | 8,0916 | 8,2908 | −0,1992 | 90,57% |

## Requisitos de hardware

- VRAM para pesos: 18,55 GiB en la configuración completa (24 GB+ / TokenWing); 13,96 GiB en variante 16GB; 11,70 GiB en variante 12GB.
- Tabla PLE: 20,27 GiB en SSD (O_DIRECT) con caché LRU de hasta 1 GiB en RAM, o ~20,3 GiB de RAM UVA del host con q8_0, o ~10,1 GiB con q4_0.
- GPU recomendadas: cualquier GPU con 24 GB o más de VRAM; el sufijo SM120 apunta a arquitecturas Blackwell de consumo. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo de 24 GB (RTX 4090 y similares) según el autor.
- Despliegue: runtime propietario wv-serve v1.5.11 o superior; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: la tabla PLE en SSD introduce una sobrecarga de <1–3% en TPS según el autor; en HDD se advierten paradas de ~40–80 ms/token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM | KLD | Licencia |
|---|---|---|---|---|---|
| WV-v6.5-Ultra (esta familia) | 56,82B totales | no disponible | 18,49 GiB | 0,05069 | Apache 2.0 |
| UD-Q3_K_XL | 56,82B totales | no disponible | 18,87 GiB | 0,04952–0,05116 | Apache 2.0 |
| RadixArk NVFP4 | 56,82B totales | no disponible | 25,32 GiB | 0,07762 | Apache 2.0 |
| UD-IQ2_S | 56,82B totales | no disponible | 13,90 GiB | 0,11346–0,11390 | Apache 2.0 |

Todas las alternativas cuantizan el mismo modelo base Qwen4-35B-A3B. La variante WV-v6.5-Ultra logra la mejor KLD combinada y el mejor KLD en código de la tabla, con un tamaño intermedio entre UD-Q3_K_XL y las variantes de 2 bits. La variante 16GB de WV supera a UD-IQ2_S en KLD y Top-1 con un consumo de VRAM similar (13,96 frente a 13,90 GiB).

## Limitaciones y advertencias

- Requiere el runtime propietario wv-serve; no es un safetensors estándar cargable con transformers, vLLM o llama.cpp.
- La tabla PLE de 20,27 GiB debe residir en SSD o en RAM del host; en hosts con poca RAM o HDD se producen paradas de decenas de milisegundos por token.
- La fidelidad se mide frente a logits BF16, no frente a evaluaciones de tareas estándar (MMLU, HumanEval numérico); no se publican resultados de benchmarks de capacidad.
- El ajuste STE reduce la perplejidad del estudiante por debajo del profesor BF16 (−0,1992), lo que puede indicar un sesgo de destilación y no una mejora real de capacidad.
- No se documentan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas del modelo base en la información disponible.
- El modelo base es Apache 2.0, pero el formato de pesos y el runtime wv-serve son del autor de la cuantización; verificar términos de uso comercial del runtime.
- Solo 114 descargas y 0 likes en el momento de la consulta; ecosistema y soporte comunitario muy limitados.
- El nombre del repositorio indica 3.84bpw mientras que la model card describe la variante a 3.96bpw; posible inconsistencia de versionado.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-3.84bpw-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
