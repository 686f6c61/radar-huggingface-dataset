# Grawnch/Qwen4-35B-A3B-WV-v6.4-12GB-SM120

## Resumen

Grawnch/Qwen4-35B-A3B-WV-v6.4-12GB-SM120 es una cuantización vectorial de alta fidelidad (codec WV-v6.4) del modelo multimodal Qwen/Qwen4-35B-A3B, un transformer MoE con torre de visión y módulo de predicción multi-token (MTP). El autor, Grawnch, publica esta variante con el objetivo explícito de que los pesos activos queden residentes al 100% en una GPU de consumo con 12 GB de VRAM (11,31 GiB de pesos), delegando la tabla de embeddings N-gram PLE (20,5B parámetros) a SSD o RAM mediante mmap. La licencia es Apache 2.0, heredada del modelo base.

El modelo base declara 56,82B parámetros totales, de los cuales 32,21B corresponden al MoE enrutado (40 capas × 256 expertos), 20,5B a la tabla PLE, 0,51B a embed_tokens y el resto a núcleo denso, torre de visión (27 bloques ViT) y una capa MTP nativa. La cuantización aplica distintos códecs por componente: VQ-4096 y VQ8_4COSET en las primeras capas del MoE (2,52 bpw), VQ8_4COSET y WhH 8×5 en el resto (2,00 bpw), SWZ8_G32 (8,5 bpw) en el núcleo denso y la torre de visión, y ple_q4_0 (4,5 bpw) en la tabla PLE.

La relevancia de esta ficha radica en que demuestra una ruta de despliegue de un MoE multimodal de más de 50B parámetros totales en hardware de consumo, con validación ciega documentada (KLD 0,22405 frente al profesor BF16, PPL 8,2674 frente a 8,2476, acuerdo top-1 del 80,46%). El repositorio ocupa 37 GB e incluye pesos repackeados en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con torre de vision (27 bloques ViT) y capa MTP nativa; nucleo denso con GDN (30 capas) y QSA (10 capas) |
| Parametros totales | 56,82B (incluye 20,5B de tabla PLE N-gram, 32,21B de MoE enrutado, 0,51B de embed_tokens) |
| Parametros activos | no disponible (el modelo base es A3B; la model card no desglosa activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WV-v6.4: VQ-4096 (3,3125b), VQ8_4COSET (2,25b), WhH 8×5 VQ8_4C32 (1,75b), SWZ8_G32 (8,5b), ple_q4_0 (4,5b), BF16 sin perdida en embed_tokens y componentes criticos; media MoE 2,08 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repackeados en disco) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas y 256 expertos enrutados (32,21B parámetros), acompañado de un núcleo denso compuesto por 30 capas GDN y 10 capas QSA, más SharedExp y lm_head. Incluye una torre de visión de 27 bloques ViT con merger, una capa MTP nativa para decodificación multi-token y una tabla PLE N-gram de 20,5B parámetros para embeddings a nivel de capa. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset del modelo base.

La cuantización WV-v6.4 combina varias técnicas: transformadas ortogonales exactas (FWHT-2048 y FWHT-512), permutación de canales Pure-Act-Snake, Hessianos Dual-Gram RMT MP-DG-Flat, GPTQ con métrica de Mahalanobis, esquema BM-SDP, códecs WhH 8×5 sub-2-bit, MBCD2 sin sincronización y una SVD Rank-8 en FP16 sobre down_proj en dominio rotado. Sobre esa base se aplica una co-destilación global E2E de una sola etapa (Arm B3 v3-STE) sobre las 40 capas, con STE para codebooks int8 y LUT4, LoRA Rank-32 en todas las proyecciones QSA/GDN y LoRA Rank-64 en lm_head, entrenada durante 1,00 época (524K tokens sin fuga) contra logits top-128 del profesor BF16, manteniendo congelados mHC, RMSNorm y PLE. El resultado reportado es una brecha de repack de 0,00e+00 entre STE en memoria y recarga desde disco.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un MoE de propósito general; la cuantización preserva el comportamiento del profesor BF16 con un acuerdo top-1 del 80,46%.
- Procesamiento multimodal: torre de visión de 27 bloques ViT con merger, verificada mediante smoke check de VQA (100 tokens visuales, logits finitos, respuestas coherentes).
- Decodificación multi-token: capa MTP nativa incluida en la cuantización (0,19 GiB), útil para decodificación especulativa.
- Capacidades de código y matemáticas: no documentadas explícitamente en la model card; dependen del modelo base.
- Tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingües: no documentadas; el campo de idiomas no está disponible.
- Modo thinking: no documentado.

## Casos de uso

- Despliegue de un MoE de más de 50B parámetros en una GPU de consumo de 12 GB: el diseño deja 11,31 GiB de pesos en VRAM y mueve la tabla PLE a SSD con mmap, lo que permite ejecutar el modelo completo en una RTX 3060 de 12 GB, RTX 4070 o RTX 5070.
- Inferencia multimodal en estación de trabajo: la torre de visión cuantizada a 8,5 bpw (0,56 GiB) permite tareas de VQA y descripción de imágenes en el mismo equipo que ejecuta el LLM, sin GPU adicional.
- Servicio de generación de texto con latencia controlada: el uso de O_DIRECT sobre NVMe con un anillo LRU de menos de 1 GiB en RAM introduce una sobrecarga de TPS del 1-3%, adecuada para endpoints de chat donde el coste de GPU es el factor limitante.
- Prototipado e investigación en cuantización: la model card documenta con detalle el pipeline (VQ, GPTQ, STE, LoRA de destilación), lo que sirve como referencia reproducible para estudiar cuantización sub-2-bit en MoE.
- Evaluación de decodificación especulativa: la capa MTP nativa cuantizada a 2,00 bpw permite experimentar con decodificación multi-token en hardware modesto.
- Despliegue en hosts con poca RAM: la política de colocación mantiene la tabla PLE estrictamente en disco (nunca se fija completa en RAM), lo que habilita servidores con 16-24 GB de RAM y NVMe.
- Pruebas de regresión de fidelidad: los datos de validación ciega (KLD 0,22405, ΔPPL +0,0198) permiten comparar contra el profesor BF16 en pipelines de evaluación de cuantizaciones.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización frente al profesor BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K).

| Metrica | WV-v6.4 PTQ (antes de Arm B3) | Post Arm B3 v3-STE | Profesor BF16 |
|---|---|---|---|
| Blind-Val KLD (All_Val_32768) | 0,25564 | 0,22405 | 0 (referencia) |
| Student PPL | 8,7602 | 8,2674 | 8,2476 |
| ΔPPL | +0,5126 | +0,0198 | — |
| Acuerdo top-1 | 79,42% | 80,46% | 100% |
| Brecha de repack (STE vs disco) | — | 0,00e+00 | — |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM para pesos: 11,31 GiB en GPU (MoE 7,79 GiB, núcleo denso ~2,35 GiB, torre de visión 0,56 GiB, MTP 0,19 GiB).
- VRAM adicional para KV-cache: la model card indica "margen generoso" sin cifra concreta; con 12 GB quedan aproximadamente 0,7 GiB libres más el espacio que reserve el runtime.
- GPU objetivo: arquitectura SM120 (Blackwell, p. ej. RTX 5070 / 5070 Ti), según el sufijo del nombre; RTX 3060 12 GB y RTX 4070 de 12 GB son candidatas por capacidad de VRAM, pero la compatibilidad SM120 debe verificarse.
- Almacenamiento: tabla PLE de 10,73 GiB en SSD/NVMe (por defecto vía O_DIRECT) y embed_tokens de 0,95 GiB en CPU-pinned.
- RAM: política automática; con HDD y RAM disponible ≥ 36 GiB (ple_q8_0) o ≥ 24 GiB (ple_q4_0) se precarga PLE en RAM para evitar paradas de 40-80 ms/token.
- Despliegue: no se especifican frameworks (vLLM, llama.cpp, TGI); el formato safetensors repackeado sugiere un runtime propio del autor.
- Latencia y throughput: la model card estima una sobrecarga de 1-3% en TPS por la colocación de PLE en SSD; no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | VRAM de pesos | Notas |
|---|---|---|---|---|---|
| Grawnch/Qwen4-35B-A3B-WV-v6.4-12GB-SM120 | 56,82B (32,21B MoE + 20,5B PLE) | no disponible | Apache 2.0 | 11,31 GiB | Cuantización WV-v6.4, validación KLD 0,22405 |
| Qwen/Qwen4-35B-A3B (base) | 56,82B | no disponible | Apache 2.0 | no disponible (BF16) | Profesor de referencia, PPL 8,2476 |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | 56,82B | no disponible | Apache 2.0 | no disponible | No se dispone de datos en la información proporcionada |

No se dispone de información sobre alternativas comparables de otros autores en la documentación consultada.

## Limitaciones y advertencias

- La model card no documenta sesgos del modelo base ni del proceso de cuantización.
- Riesgo de alucinación inherente al modelo base; la cuantización agresiva (2,00-2,52 bpw en el MoE) puede amplificarlo, con un acuerdo top-1 del 80,46% frente al profesor.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de validación externa.
- La longitud de contexto no está especificada; el margen de VRAM para KV-cache en 12 GB es limitado.
- Idiomas soportados no documentados.
- La compatibilidad está orientada a SM120; en GPUs de arquitecturas anteriores el runtime puede no funcionar.
- El rendimiento depende críticamente del almacenamiento: con HDD y poca RAM se producen paradas de 40-80 ms/token.
- El formato safetensors repackeado y los códecs propietarios WV-v6.4 implican dependencia del runtime del autor; no se garantiza compatibilidad con vLLM, llama.cpp u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen4-35B-A3B mantenga esa misma licencia y sus condiciones.
- El pipeline no está declarado en Hugging Face, lo que dificulta la integración automática con herramientas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-12GB-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo del autor: no disponible en la información proporcionada.
