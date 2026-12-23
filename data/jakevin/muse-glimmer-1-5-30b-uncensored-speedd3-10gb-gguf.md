# Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-10GB-GGUF

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-10GB-GGUF es una cuantización GGUF de precisión mixta (receta Speed-D3) del modelo multimodal de 30B de Meta, Muse-Glimmer-1.5-30B, en su variante "uncensored" obtenida mediante ablación de la dirección de rechazo (rank-1 refusal-direction ablation). La publica el usuario Jakevin y está pensada para ejecutarse directamente con `llama.cpp` y `llama-server`, incluyendo el proyector multimodal BF16 (`mmproj`) necesario para tareas de imagen-texto.

El modelo base es un transformer denso de 27,85B parámetros con 52 capas, atención mixta (3:1 entre sliding attention con ventana de 2048 y RoPE, y full attention NoPE), GQA 32Q/2KV y vocabulario de 202.048 tokens. La cuantización Speed-D3 reduce el peso a 9,8 GB (9,127 GiB) mediante asignación por componentes (104 unidades de bloque más embed y head), fijando tensores críticos en precisiones altas (attn_k/attn_v en q8_0, normas en f32). Es relevante porque permite ejecutar un modelo multimodal de ~28B en GPUs de consumo de 12-16 GB con degradación controlada respecto a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas, atención híbrida sliding/full, GQA 32Q/2KV, head_dim=128, hidden=6656, ffn=19968, vocab=202048, final_logit_softcapping=20.0) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (ventana de sliding attention de 2048 tokens; contexto máximo no especificado) |
| Tipos de cuantizacion | GGUF Speed-D3 mixta: iq2_xxs, iq2_xs, iq2_s, q2_k, iq3_xxs, iq3_s, iq4_xs; embed=q3_k, head=q4_k; attn_k/attn_v en q8_0; normas en f32; proyector multimodal BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal GGUF BF16 |

## Arquitectura y entrenamiento
El modelo base Muse-Glimmer-1.5-30B es un transformer denso de 27,85B parámetros con 52 capas. Combina atención deslizante con ventana de 2048 tokens y RoPE (en proporción 3:1) con capas de atención completa sin codificación posicional (NoPE). Emplea GQA con 32 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 128, hidden de 6656 y FFN de 19968, con gated attention output, RMSNorms centradas y softcapping del logit final a 20.0. El vocabulario alcanza 202.048 tokens.

La variante "uncensored" se obtiene mediante una ablación rank-1 de la dirección de rechazo, ya fusionada en los pesos (no se distribuye como adaptador LoRA separado). La cuantización Speed-D3 se ha generado directamente desde BF16 con una receta de 731 reglas ancladas y un imatrix multidominio (9.577 chunks de AtomicChat más 40 chunks de chino y 40 de código, disjuntos del conjunto de evaluación). No se han publicado datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento conversacional en inglés y chino.
- Procesamiento multimodal imagen-texto mediante el proyector `mmproj` incluido (pipeline `image-text-to-text`).
- Cuantización "abliterated/uncensored": menor tendencia a rechazar peticiones, útil para investigación sobre alineamiento y evaluación de seguridad.
- Compatible con endpoints (tag `endpoints_compatible`) y despliegue directo con `llama-server -hf`.
- Soporte de decodificación especulativa (tags `speculative-decoding`, `dflash`, `dflash2`).
- Receta de cuantización reproducible mediante archivo `.types` de 731 reglas.

## Casos de uso
- Inferencia local de un modelo multimodal de ~28B en equipos con 12-16 GB de VRAM: la cuantización Speed-D3-10GB permite cargar el modelo y el proyector BF16 en GPUs de consumo como RTX 4070 Ti o 4080, con calidad degradada pero controlada (ΔPPL EN +1,05).
- Investigación sobre alineamiento y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin filtros de rechazo, comparando respuestas frente a la versión alineada.
- Despliegue en servidor con `llama.cpp` y `llama-server -hf`: el repositorio incluye GGUF, mmproj y receta, permitiendo arranque directo sin pasos adicionales de conversión.
- Aplicaciones de visión por computador de bajo coste: descripción de imágenes, OCR ligero o VQA en inglés y chino, aprovechando el proyector multimodal BF16 incluido.
- Prototipado rápido de asistentes conversacionales bilingües (en/zh) con contexto de 2048 tokens en sliding attention, adecuado para diálogos multi-turno moderados.
- Evaluación de cuantizaciones: el repositorio publica métricas ΔPPL, KLD y Top-1 frente a BF16 y a baselines Uniform-IQ2_M, útil como referencia para comparar técnicas de cuantización mixta.
- Generación de código y chino técnico: el imatrix incluye 40 chunks de código y 40 de chino, mejorando la fidelidad en esos dominios respecto a cuantizaciones uniformes.

## Benchmarks y rendimiento
Evaluación con `llama.cpp` commit `d01252f` en Apple M4 Pro 64 GB (`-ngl 30` para la referencia BF16). Conjuntos held-out disjuntos de calibración: EN WikiText-2 líneas 1-120 (BF16 PPL = 7,4212); ZH held-out (BF16 PPL = 6,3598).

| Modelo | Tamano (GB) | EN ΔPPL | EN KLD | EN Top-1 | ZH ΔPPL | ZH KLD | ZH Top-1 | pp512 (tok/s) | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SpeedD3-20GB | 19,499 | +0,0153 | 0,00501 | 97,06% | +0,0139 | 0,00589 | 97,22% | 97,35 | 9,58 |
| SpeedD3-16GB (v3) | 15,199 | +0,0931 | 0,02312 | 93,69% | +0,1231 | 0,03151 | 92,63% | 101,15 | 11,35 |
| Uniform-IQ4_XS (baseline) | 15,218 | +0,1481 | 0,02285 | 94,20% | +0,1587 | 0,02987 | 93,22% | 105,99 | 12,90 |
| SpeedD3-12GB (v2) | 12,500 | +0,3328 | 0,06221 | 90,55% | +0,4054 | 0,08328 | 88,51% | 105,07 | 12,56 |
| Uniform-IQ3_S (baseline) | 12,524 | +0,3356 | 0,07218 | 89,55% | +0,4214 | 0,09169 | 87,96% | 104,06 | 11,46 |
| **SpeedD3-10GB (este repo)** | 9,800 | +1,0541 | 0,17249 | 83,90% | +1,1807 | 0,23348 | 80,75% | 105,56 | 13,08 |
| Uniform-IQ2_M (baseline) | 9,845 | +1,3802 | 0,22294 | 82,82% | +1,4316 | 0,29285 | 79,18% | 104,86 | 12,43 |

Frente al baseline iso-byte Uniform-IQ2_M, SpeedD3-10GB mejora un 22,6% en KLD EN, un 20,3% en KLD ZH, +1,08/+1,57 pp en Top-1 y +5,2% en velocidad de decodificación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~9,8 GB para el modelo GGUF más ~3,85 GB para el proyector multimodal BF16 (total ~13,65 GB de descarga); con cuantizaciones más agresivas del mmproj podría reducirse el pico.
- GPU recomendadas: RTX 4080/4090 (16-24 GB) para cargar modelo y mmproj completos; RTX 4070 Ti (12 GB) requiere descargar capas o cuantizar el proyector; A100/H100 sobran para este tamaño.
- Cabe en GPU de consumo: sí, en GPUs de 16 GB o superiores con el mmproj BF16; en 12 GB solo con offloading parcial.
- Opciones de despliegue: `llama.cpp`, `llama-server -hf`, `llama-cli`; compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: en Apple M4 Pro 64 GB con `-ngl 30`, 105,56 tok/s en prefill (`pp512`) y 13,08 tok/s en decodificación (`tg128`); en GPU dedicada el throughput será sustancialmente mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SpeedD3-10GB (este repo) | 27,85B | No disponible (sliding 2048) | Apache 2.0 | GGUF en HF | Cuantización mixta, multimodal, uncensored |
| SpeedD3-16GB (v3) | 27,85B | No disponible | Apache 2.0 | GGUF en HF | Mejor fidelidad (ΔPPL EN +0,09), requiere ~15 GB |
| SpeedD3-20GB | 27,85B | No disponible | Apache 2.0 | GGUF en HF | Casi paridad BF16 (ΔPPL EN +0,015), ~19,5 GB |
| Uniform-IQ2_M baseline | 27,85B | No disponible | Apache 2.0 | GGUF en HF | Mismo tamaño que este repo, peor KLD y Top-1 |
| AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF | 27,85B | No disponible | Apache 2.0 | GGUF en HF | Fuente original del adaptador uncensored |

## Limitaciones y advertencias
- La variante "uncensored/abliterated" reduce los filtros de rechazo: no es adecuada para despliegues en producción orientados al público sin capas adicionales de moderación.
- Riesgo de alucinación inherente a modelos de ~28B; no se han publicado evaluaciones de factualidad.
- Contexto limitado: la sliding attention usa ventana de 2048 tokens; el contexto máximo efectivo no está documentado.
- Solo inglés y chino; otros idiomas pueden degradarse notablemente.
- La cuantización a 10 GB implica pérdida significativa de calidad frente a BF16 (ΔPPL EN +1,05, Top-1 83,90%); para tareas sensibles a precisión se recomienda la versión de 16 o 20 GB.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base de Meta conviene verificar los términos del modelo original.
- El proyector multimodal BF16 añade ~3,85 GB adicionales al despliegue; no es opcional si se necesita visión.
- No se han publicado datos sobre sesgos del modelo base ni sobre el proceso de entrenamiento.

## Enlaces
- Repositorio HF: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-10GB-GGUF
- Colección Speed-D3: https://huggingface.co/collections/Jakevin/muse-glimmer-15-30b-speed-d3-uncensored-6b26d3839e589e882f5e86e1
- SpeedD3-20GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-20GB-GGUF
- SpeedD3-16GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-16GB-GGUF
- SpeedD3-12GB: https://huggingface.co/Jakevin/Muse-Glimmer-1.5-30B-Uncensored-SpeedD3-12GB-GGUF
- Adaptador uncensored original: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; no se proporciona URL directa)
