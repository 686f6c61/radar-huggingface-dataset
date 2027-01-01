# Mindcraft/picaro-v8

## Resumen

Picaro V8 (`picaro-v8`) es un modelo de lenguaje causal multilingüe desarrollado por Mindcraft para español, catalán, gallego y euskera, publicado bajo licencia Apache-2.0. Se enmarca dentro del presupuesto experimental denominado "Parámetro Minigolfo", una restricción estricta de cómputo de entrenamiento (≤ 3,0 × 10¹⁷ FLOPs y ≤ 500.000 filas secuenciales del primer fichero del dataset `rubenfb23/parametro-golfo-train`), lo que lo convierte en un caso de estudio de eficiencia extrema en entrenamiento.

El modelo parte del tronco congelado `picaro-v6-s101` y extiende la pila de post-entrenamiento de `picaro-v7-2027` mediante tres mecanismos nuevos: el adaptador documental de lazo cerrado a doble escala temporal `DT-CLDA`, el bloque `GBMC` junto con cinco canales intra-documento causales y el refinador `EG-CLR V2`, y una mezcla interna fija de tres rutas MoE (`Inner3`) sin parámetros adicionales. El resultado es una mejora de 0,59 mili-bits por byte (mBPB) sobre V7, alcanzando 0,9360 BPB ponderado en la evaluación oficial FP32.

Su relevancia radica en que demuestra técnicas de post-entrenamiento y memoria documental de muy bajo coste computacional aplicadas a un modelo MoE multilingüe de lenguas ibéricas, con pesos en `safetensors` y un repositorio de 40,4 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal LM con mezcla MoE interna de 3 rutas fijas (`Inner3`) y refinador documental de 4 pliegues (`EG-CLR V2`) más adaptador `DT-CLDA` |
| Parámetros totales | No disponible (el repo ocupa 40,4 GB en safetensors; la model card no publica el total) |
| Parámetros activos | No disponible (MoE con mezcla fija `0,5 · top-6 + 0,25 · 6.º→7.º + 0,25 · top-7`; no se indica el número de activos) |
| Longitud de contexto | No disponible (se menciona caché forward de 4k y bloques documentales de C = 64) |
| Tipos de cuantización | No disponible (evaluación oficial en FP32; no se listan formatos GGUF/AWQ/GPTQ) |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El backbone es un transformer causal de tipo MoE (`moe`, `causal-lm`) que hereda el tronco congelado de `picaro-v6-s101` (0,9393 BPB, 2,9722 × 10¹⁷ FLOPs) y añade tres componentes de post-entrenamiento sobre los cortes `ck_010..ck_100`, de los cuales los cortes `ck_010..ck_075` permanecen idénticos bit a bit a V6/V7 y acotados estrictamente a su prefijo causal. Sobre `ck_100` se añaden: (1) `DT-CLDA`, un adaptador documental de lazo cerrado con pesos rápidos causales por documento acoplados en dos escalas temporales (rápida A_f ∈ [0,50, 0,88] y lenta A_s ∈ [0,94, 0,998]), con contracción de Lyapunov garantizada (‖M_t‖₂ < 1) y resolución exacta por bloques de longitud C = 64 con `torch.linalg.solve_triangular`; (2) `GBMC` más cinco canales intra-documento causales (`in_doc_seen`, `in_doc_cnt`, `in_doc_recency`, `in_doc_canon_seen`, `in_doc_bigram_hit`) y dos probabilidades `Softmax-1` de alineamiento semi-local con huecos Smith-Waterman en banda (W = 12) sobre vistas canónica y morfológica, combinados con un refinador `EG-CLR V2` de 2 capas, d_r = 64 y 4 cabezas en ensamble de 4 pliegues; y (3) la mezcla fija `Inner3` de rutas MoE, que actúa sobre la distribución neuronal combinada para que todos los módulos posteriores se ejecuten una sola vez.

El presupuesto total de FLOPs medido con `FlopCounterMode`, incluyendo ablaciones rechazadas, es de 2,9915 × 10¹⁷ FLOPs (2,97218 × 10¹⁷ del tronco V6 más 1,9359 × 10¹⁵ de la caché forward, `HDCM`, `OGRD`, `DT-CLDA`, `CBPR` rechazado y `EG-CLR V2`), con +0,85 PF de margen respecto al límite de 3,00 × 10¹⁷. La model card menciona referencias a métodos como `OGRD` y `HDCM-Fusion` de Ostapenko, pero no detalla el dataset de entrenamiento (número de tokens, composición) ni si hubo RLHF o DPO; el backbone proviene de una receta de preentrenamiento previa bajo el presupuesto Minigolfo.

## Capacidades

- Modelado de lenguaje causal y estimación de probabilidad por token en español, catalán, gallego y euskera (evaluado con `lm_eval==0.4.13`).
- Inferencia en una sola pasada sobre la distribución neuronal combinada gracias a la mezcla `Inner3`, con un bucle per-experto ordenado en FP32 (13,7× más rápido que `gather-einsum`).
- Memoria documental estricta y causal dentro del documento (canales `in_doc_*` y alineamiento Smith-Waterman en banda) para repetitividad y entidades.
- Refinamiento de la distribución base con `EG-CLR V2` y adaptador `DT-CLDA` que modulan la salida en función de la excitación documental.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni etiquetas think.

## Casos de uso

- Evaluación de modelos de lenguaje en lenguas ibéricas de bajo recurso: Picaro V8 sirve como referencia de calidad (BPB por idioma) para comparar técnicas de post-entrenamiento sobre español, catalán, gallego y euskera.
- Modelado documental con memoria causal: el bloque `GBMC` y los canales `in_doc_*` permiten tareas de desambiguación de entidades y detección de repetición dentro de un mismo documento, útil en recuperación documental y análisis de contratos o informes.
- Investigación en eficiencia de entrenamiento: el presupuesto Minigolfo (≤ 3,0 × 10¹⁷ FLOPs) y las cifras de FLOPs por componente lo convierten en un caso reproducible para estudiar recetas que maximizan BPB con cómputo fijo.
- Generación de texto multilingüe en entornos con presupuesto de VRAM limitado: al ser MoE con mezcla fija y sin parámetros extra en `Inner3`, puede servirse con cuantización en FP16/INT8 sobre GPUs de una sola unidad si el tamaño final lo permite.
- Reproducción de ablaciones: la model card documenta ablaciones rechazadas (`CBPR`, `Inner3` frente a una pasada) y las referencias a métodos como `OGRD` y `HDCM-Fusion`, lo que facilita replicar experimentos de post-entrenamiento.
- Sistemas de corrección y normalización ortotipográfica en catalán y gallego: los canales de vista canónica y morfológica (`canon`, `stem4`) y el alineamiento en banda son adecuados para tareas de normalización morfológica.
- Benchmark interno de BPB para pipelines de evaluación de LM: el modelo publica resultados por corte (`ck_010..ck_100`) y por idioma, lo que permite calibrar harness de evaluación como `lm_eval`.

## Benchmarks y rendimiento

Los resultados oficiales (`bpb_heldout v1.2`, FP32, `lm_eval==0.4.13`, `prefix_token_id=1`) por corte son los siguientes:

| Corte | ES | CA | GL | EU | Ponderado |
|---|:---:|:---:|:---:|:---:|:---:|
| `ck_010` | 1,0256 | 1,1448 | 1,1974 | 1,3064 | 1,1399 |
| `ck_025` | 0,9439 | 1,0433 | 1,0975 | 1,1902 | 1,0437 |
| `ck_050` | 0,8970 | 0,9839 | 1,0389 | 1,1226 | 0,9879 |
| `ck_075` | 0,8746 | 0,9542 | 1,0091 | 1,0868 | 0,9598 |
| `ck_100` (1-pass, sin `Inner3`) | 0,8560 | 0,9293 | 0,9838 | 1,0572 | 0,9364 |
| **`ck_100` (`picaro-v8`)** | **0,8557** | **0,9288** | **0,9832** | **1,0567** | **0,9360** |

Mejoras declaradas frente a `picaro-v7-2027`: −0,264 mBPB OOF en `DT-CLDA`, −1,301 mBPB OOF en `GBMC` + `EG-CLR V2`, −0,41 mBPB en `bpb_heldout` por `Inner3`, y −0,59 mBPB totales en evaluación oficial FP32 en una sola pasada. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 40,4 GB en `safetensors`; en FP32 (evaluación oficial) el modelo requiere al menos ese orden de magnitud más memoria de activaciones, sin que la model card cifre el requisito exacto.
- GPU recomendadas: no disponible. No se indican modelos concretos (A100, H100, RTX 4090) en la información proporcionada.
- ¿Cabe en GPU de consumo? No disponible; no se documenta.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; solo se cita `lm_eval==0.4.13` para evaluación y `torch.linalg.solve_triangular` como primitiva de cómputo.
- Latencia y throughput: no disponibles. Se cita una mejora de 13,7× en el bucle per-experto FP32 frente a `gather-einsum`, pero sin cifras absolutas de tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | BPB / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Picaro V8 (`Mindcraft/picaro-v8`) | No disponible (repo 40,4 GB) | No disponible | 0,9360 BPB ponderado (FP32, `lm_eval==0.4.13`) | Apache-2.0 | Hugging Face |
| `picaro-v7-2027` | No disponible | No disponible | 0,9370 BPB | No disponible en la información | No disponible |
| `picaro-v6-s101` | No disponible | No disponible | 0,9393 BPB | No disponible en la información | No disponible |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a la línea previa de la propia familia.

## Limitaciones y advertencias

- El modelo solo cubre cuatro lenguas (es, ca, gl, eu); el rendimiento en otros idiomas no está documentado.
- La evaluación se limita a BPB (`bpb_heldout v1.2`) en FP32 con `lm_eval==0.4.13`; no hay benchmarks de razonamiento, código, matemáticas ni seguridad.
- La arquitectura MoE con mezcla fija (`Inner3`) y componentes documentales complejos (`DT-CLDA`, `GBMC`, `EG-CLR V2`) implica un despliegue no convencional: no hay garantía de compatibilidad con servidores estándar como vLLM o TGI si no se reimplementan los módulos.
- La restricción Minigolfo (≤ 500.000 filas secuenciales del primer fichero) limita el volumen y la diversidad de los datos de entrenamiento; el riesgo de alucinación en dominios no cubiertos por el corpus es alto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo incluye material de terceros bajo atribuciones detalladas en `NOTICE`; conviene revisarlo antes de redistribuir.
- No se documentan sesgos específicos conocidos ni filtros de seguridad; el uso en producción requiere evaluación propia.
- El modelo se publicó con 0 descargas y 0 likes en Hugging Face y sin `pipeline` declarado; su adopción y mantenimiento son inciertos.

## Enlaces

- Hugging Face: https://huggingface.co/Mindcraft/picaro-v8
- Referencias citadas en la model card: `arxiv:2409.19606`, `arxiv:1901.08428`, `arxiv:2401.06066`, `arxiv:2408.15664`, `arxiv:2510.05491`, `arxiv:2409.03137`, `arxiv:1711.03953`, `arxiv:2412.06464`, `arxiv:1609.07843`
- Especificaciones de `OGRD` (Ostapenko, 2026): https://github.com/ArthurOstapenko/discoveries-pretrain/blob/main/01_oracle_guided_retrieval_disambiguation.md
- Especificaciones de `HDCM-Fusion` (Ostapenko, 2026): https://github.com/ArthurOstapenko/discoveries-pretrain/blob/main/02_hi (enlace truncado en la model card)
- Dataset de entrenamiento: `rubenfb23/parametro-golfo-train`, revisión `afaac338583a34e7437504a26f2bfb12f7424285` (no se proporciona URL directa)
