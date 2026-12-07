# Grawnch/Qwen4-35B-A3B-WV-v6.4-16GB-SM120

## Resumen

Qwen4-35B-A3B-WV-v6.4-16GB-SM120 es una cuantización vectorial de alta fidelidad del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el esquema propietario Weave (WV-v6.5). El objetivo declarado es comprimir un modelo MoE de gran tamaño (56,82 mil millones de parámetros totales, de los cuales 20,5 mil millones corresponden a una tabla de embeddings N-gram por capa y 32,21 mil millones al bloque MoE enrutado) hasta que sus pesos activos ocupen 14,04 GiB, de modo que quepan íntegramente en la VRAM de una GPU de consumo de 16 GB.

La propuesta técnica va más allá de una cuantización escalar convencional: combina cuantización vectorial desacoplada (GU/DN) con codebooks VQ4096, SVD de rango 8 sobre `down_proj`, GPTQ tipo Mahalanobis y una fase de co-destilación end-to-end con STE sobre logits del profesor en BF16 puro. La tabla PLE de 20,5 mil millones de parámetros se mantiene fuera de la VRAM, en SSD o RAM del host mediante mmap, lo que permite que el modelo activo quepa en 16 GB sin sacrificar la tabla completa.

El modelo base Qwen4-35B-A3B es un MoE multimodal con vision tower de 27 bloques, capas GDN y QSA, y una capa MTP nativa para decodificación especulativa. Esta ficha describe la variante cuantizada publicada en Hugging Face, que hereda la licencia Apache 2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer híbrido GDN + QSA) con vision tower ViT de 27 bloques y capa MTP nativa; cuantización vectorial Weave WV-v6.5 |
| Parametros totales | 56,82 mil millones (incluye 20,5 B de tabla PLE N-gram, 32,21 B de MoE enrutado, vision tower y MTP) |
| Parametros activos | 32,21 B en el bloque MoE enrutado (40 capas × 256 expertos, top-32) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | VQ4096/VQ8 (GU), VQ4096 (DN), WV6_4B38 (4,375 bpw), SWZ8_G32 (8,5 bpw), ple_q4_0 (4,5 bpw), ple_q8_0 (8,5 bpw, opcional), BF16 para routers/norms/mHC |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 49,3 GB); etiqueta gguf en metadatos de Hugging Face |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas y 256 expertos enrutados por capa, seleccionando top-32 por token, combinada con capas densas GDN (Gated DeltaNet) y QSA (atención con query-sparse attention según la nomenclatura del autor), además de un bloque de embeddings compartidos y un vision tower de 27 bloques ViT con merger. Incluye una capa MTP (multi-token prediction) nativa de una sola capa que permite decodificación especulativa. La tabla PLE (Per-Layer Embedding) N-gram de 20,5 mil millones de parámetros actúa como memoria de embeddings asociativa por capa.

La cuantización Weave WV-v6.5 aplica varias técnicas combinadas: transformadas ortogonales exactas FWHT-2048 y FWHT-512 con permutación de canales SplitMix32 y Pure-Act-Snake, GPTQ con métrica de Mahalanobis, SVD de rango 8 en dominio rotado sobre `down_proj`, y una fase final de co-destilación end-to-end de una época (524.000 tokens sin fuga) contra logits top-128 del profesor en BF16 puro, con STE sobre codebooks int8 globales y LoRA de rango 32 en proyecciones QSA/GDN y rango 64 en `lm_head`. Según el autor, la destilación reduce el KLD de 0,11848 a 0,10781 y mejora la perplejidad del estudiante de 8,3803 a 8,0243 frente a 8,2908 del profesor BF16.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático y resolución de problemas (evaluado en GSM8K, MATH-500 y AIME 2025 según la model card).
- Generación de código (evaluado en HumanEval y MBPP).
- Capacidades multimodales de visión: el vision tower se conserva a 8,5 bpw con coseno end-to-end de 0,99965 frente al original.
- Decodificación especulativa mediante la capa MTP nativa.
- Modo conversacional (etiqueta `conversational` en Hugging Face).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en estación de trabajo con GPU de 16 GB: el modelo activo ocupa 14,04 GiB de VRAM, por lo que puede ejecutarse en una RTX 4080, 4090 o similar manteniendo la tabla PLE en SSD o RAM del host, lo que permite disponer de un MoE de 56 B en hardware de consumo.
- Asistente de código en local: al conservar el bloque MoE a 2,883 bpw con SVD de rango 8 y mantener el `lm_head` a 8,5 bpw, es viable para autocompletado y generación de funciones en entornos sin conexión, con la ventaja de privacidad de datos.
- Procesamiento de documentos con componente visual: el vision tower a 8,5 bpw permite tareas de VQA y descripción de imágenes integradas en pipelines de extracción de información, según el smoke check reportado por el autor.
- Razonamiento matemático asistido: útil en entornos educativos o de investigación que requieran resolución de problemas paso a paso sin depender de APIs externas, dado el rendimiento reportado en GSM8K y MATH-500.
- Servicio de inferencia con `wv-serve` v1.5.10: el runtime del autor soporta streaming de PLE desde RAM UVA fijada o desde SSD con O_DIRECT, lo que facilita el despliegue como servicio local con latencia controlada.
- Experimentación en investigación sobre cuantización vectorial: el modelo sirve como referencia reproducible de la técnica Weave WV-v6.5, con métricas de KLD y acuerdos top-1 publicadas frente al profesor BF16.
- Prototipado de agentes conversacionales con contexto largo: la VRAM liberada al mantener la PLE fuera de la GPU deja espacio para KV-cache extensa, lo que permite conversaciones multi-turno con historial amplio.

## Benchmarks y rendimiento

Evaluación ciega del autor contra logits BF16 puros de Qwen4-35B-A3B sobre 49.120 tokens en cuatro dominios (WikiText-2 Test, C4-Val, GSM8K/MATH-500, HumanEval/MBPP):

| Modelo / cuantización | VRAM | KLD combinado | Top-1 | KLD WT2 | KLD C4 | KLD Math | KLD Code |
|---|---:|---:|---:|---:|---:|---:|---:|
| RadixArk NVFP4 (FP8 PLE) | 25,32 GiB | 0,07762 | 90,24% | — | — | — | — |
| UD-Q3_K_XL | 18,87 GiB | 0,05116 / 0,04952 | 91,54% / 91,77% | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| WV-v6.5-Ultra (PLE-Q8_0) | 18,49 GiB | 0,05069 | 91,95% | 0,0674 | 0,0424 | 0,0505 | 0,0339 |
| UD-IQ2_S | 13,90 GiB | 0,11390 / 0,11346 | 87,94% / 87,77% | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| WV-v6.5-16GB (PLE-Q4_0 / Q8_0) | 13,96 GiB | 0,10353 / 0,10210 | 88,67% / 88,48% | 0,1395 | 0,0903 | 0,0949 | 0,0668 / 0,0630 |
| UD-IQ2_XXS | 11,90 GiB | 0,16706 / 0,16606 | 84,94% / 85,02% | 0,2208 | 0,1536 | 0,1343 | 0,1193 |
| WV-v6.5-12GB (PLE-Q4_0 / Q8_0) | 11,70 GiB | 0,17299 / 0,17217 | 85,14% / 85,26% | 0,2335 | 0,1572 | 0,1405 | 0,1160 / 0,1134 |

Validación ciega adicional del autor (16 × 2048 tokens en WT2-Test y C4-Val):

| Etapa | KLD | PPL estudiante | PPL profesor BF16 | ΔPPL | Top-1 |
|---|---:|---:|---:|---:|---:|
| WV-v6.5 PTQ (antes de armado) | 0,11848 | 8,3803 | 8,2908 | +0,0895 | 86,09% |
| Post Arm B3 v3-STE (tras repack) | 0,10781 | 8,0243 | 8,2908 | −0,2665 | 86,61% |

La model card menciona una evaluación verificada en AIME 2025 (30 problemas) pero no incluye los resultados numéricos en el fragmento disponible.

## Requisitos de hardware

- VRAM de pesos activos: 14,04 GiB (100% de los pesos activos residentes en GPU).
- VRAM total recomendada: 16 GB o superior para dejar margen a KV-cache y contexto largo.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 5080, RTX 5090, A100, H100. La etiqueta `sm120` apunta a arquitecturas Blackwell (RTX 50xx, B200) como objetivo de compilación del runtime.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más.
- La tabla PLE (10,73 GiB con `ple_q4_0`) no ocupa VRAM: se sirve desde SSD con O_DIRECT o desde RAM del host vía UVA fijada.
- Host con poca RAM: mantener la PLE estrictamente en disco. Host con `avail_ram_gib >= 24` puede precargar `ple_q4_0`; con `>= 36` puede precargar `ple_q8_0` para evitar stalls de 40-80 ms/token en HDD.
- Opciones de despliegue: runtime propio `wv-serve` v1.5.10. Soporte en vLLM, llama.cpp, Ollama o TGI: no disponible.
- Throughput: el autor reporta una sobrecarga de 1-3% en TPS al mantener la PLE en SSD frente a RAM.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD combinado | VRAM | Licencia |
|---|---|---|---|---|---|
| WV-v6.5-16GB (este modelo) | 56,82 B totales / 32,21 B activos | no disponible | 0,10210-0,10353 | 13,96 GiB | Apache 2.0 |
| WV-v6.5-Ultra (mismo autor) | 56,82 B / 32,21 B activos | no disponible | 0,05069 | 18,49 GiB | Apache 2.0 |
| UD-Q3_K_XL (Unsloth) | 56,82 B / 32,21 B activos | no disponible | 0,04952-0,05116 | 18,87 GiB | Apache 2.0 |
| UD-IQ2_S (Unsloth) | 56,82 B / 32,21 B activos | no disponible | 0,11346-0,11390 | 13,90 GiB | Apache 2.0 |
| RadixArk NVFP4 | 56,82 B / 32,21 B activos | no disponible | 0,07762 | 25,32 GiB | no disponible |

## Limitaciones y advertencias

- La model card está redactada por el autor de la cuantización, no por el equipo de Qwen; las métricas de KLD y PPL proceden de la validación del propio autor y no han sido replicadas de forma independiente.
- El modelo base Qwen4-35B-A3B no está verificado como modelo oficial publicado por Alibaba en la información disponible; conviene confirmar la procedencia antes de usarlo en producción.
- El repositorio tiene 49,3 GB, pero solo 14,04 GiB son pesos activos en VRAM; el resto (tabla PLE, embeddings) debe residir en disco o RAM, lo que añade latencia y complejidad operativa.
- Requiere el runtime específico `wv-serve` v1.5.10; no hay evidencia de compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- La etiqueta `gguf` aparece en los metadatos de Hugging Face, pero el formato real de pesos es safetensors; puede haber inconsistencias en herramientas que confíen en la etiqueta.
- Riesgo de alucinación inherente a un modelo de lenguaje; la cuantización agresiva del bloque MoE (2,883 bpw) puede amplificarlo en dominios fuera de los evaluados.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano ni en otros idiomas distintos del inglés sin evaluación propia.
- Sesgos conocidos: no documentados por el autor; el modelo base hereda los sesgos de su dataset de entrenamiento original.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías del autor y la dependencia de un runtime propietario deben considerarse en despliegues críticos.
- El rendimiento depende de la colocación de la PLE: en HDD sin precarga se reportan stalls de 40-80 ms/token.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-WV-v6.4-16GB-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog, repositorio o demo del esquema Weave WV-v6.5: no disponible
- Documentación del runtime `wv-serve`: no disponible
