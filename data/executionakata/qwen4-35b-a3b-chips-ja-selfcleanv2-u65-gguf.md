# executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF

## Resumen

Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF es una derivación japonesa del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario executionakata (v0.6.0) el 26 de diciembre de 2026. Parte del checkpoint abliterado CHiPS de Kujirachan, al que se ha fusionado una LoRA japonesa propia (Self Clean v2, escala 0.65, licencia Apache-2.0), y se ha reconstruido la condición de salida japonés mediante una sonda Paired Loop-Invariant con AUROC 0.999979 que anula las filas 53.510 de `output.weight`. El resultado se distribuye en 5 cuantizaciones GGUF con dos perfiles diferenciados: Coding y Novel.

El objetivo del proyecto es corregir la degradación del japonés y evitarla fuga de otros idiomas (coreano, chino simplificado y fragmentos en inglés) que caracterizaba al modelo CHiPS original. Según el autor, la perplejidad en japonés novelístico baja de 37,479 a 29,119 con UD-Q8_K_XL, sin refusals y con cero fugas JIS/hangul/inglés en tres pruebas de escritura creativa, incluidas dos de tono oscuro. Se trata de un modelo de investigación sin censura (abliterated) orientado a escritura creativa y desarrollo de código, ejecutable en llama.cpp o LM Studio.

El repositorio ocupa 294,4 GB y contiene únicamente el primer fragmento (shard) de cada cuantización en dos perfiles, por lo que es necesario emparejarlo con una tabla n-gram/PLE independiente (40,96 GB en BF16) o con el segundo fragmento de las distribuciones Unsloth/Kujirachan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención y módulos GDN/SSM (8 capas afectadas por la ablación en los bloques 18 y 29, `ssm_out`) |
| Parámetros totales | 35B (35.000 millones, por nomenclatura del modelo base) |
| Parámetros activos | 3B (A3B, por nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 5 cuantizaciones GGUF de la familia UD (Unsloth Dynamic): UD-Q8_K_XL, UD-Q6_K_XL, UD-Q5_K_XL, UD-Q4_K_XL y UD-Q4_K_M, cada una en perfil Coding y perfil Novel |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (primer fragmento por cuantización; requiere segundo shard o tabla n-gram PLE externa) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de 35B parámetros totales y 3B activos, con capas de atención convencional combinadas con módulos GDN/SSM. La variante CHiPS (de Kujirachan) aplica una ablación de censura de rango 1 estricto sobre únicamente 8 proyecciones de salida de atención/GDN, con `rel_l2 > 0.60` en las capas `blk.18` y `blk.29`, dejando intactos todos los expertos MoE.

Sobre esa base se fusiona la LoRA japonesa Self Clean v2 con factor de escala 0,65 (cifra que da nombre al sufijo u65). Por último, se aplica una reconstrucción condicionada de `output.weight` basada en una sonda Paired Loop-Invariant diseñada específicamente para CHiPS+u65 (`probe/probe_v060_chips_u65_loop_inv.npz`, AUROC 0.999979 en nivel lp1), que anula 53.510 filas del vector de salida para eliminar fugas de idiomas no deseados. No se dispone de datos sobre el número de tokens de entrenamiento ni de procesos de RLHF o DPO.

## Capacidades

- Generación de texto en japonés e inglés con foco en escritura creativa (perfil Novel) y generación de código (perfil Coding).
- Razonamiento con modo de thinking (etiquetas think), sujeto a un presupuesto de tokens recomendado para evitar pensamientos excesivos.
- Soporte de agentes y tareas multi-paso en el área de código y herramientas, medido con un benchmark de perplejidad en conjunto `agent`.
- Capacidades multilingües limitadas a ja y en, con supresión explícita de fugas hacia coreano y chino simplificado.
- Sin censura (abliterated): no presentó negativas (refusal=0) en las pruebas de escritura creativa oscura reportadas.
- Compatible con llama.cpp, LM Studio y el runtime Strata.

## Casos de uso

- Escritura de novela japonesa: el perfil Novel y la reconstrucción de la cabeza de salida reducen la perplejidad de 37,479 a 29,119, adecuado para generar escenas largas en japonés sin derivas a otros idiomas ni rechazos.
- Diálogo creativo sin restricciones temáticas: en las pruebas del autor, dos de tres prompts de escritura oscura se completaron sin negativa ni fugas, lo que es útil en proyectos de narrativa de tono duro que otros modelos rechazan.
- Generación de código en japonés: el perfil Coding logra una perplejidad de 1,941 en el subconjunto `code` (mejor que la versión Stock, 2,018), aplicable a tareas donde los comentarios o la documentación están en japonés.
- Benchmarking de métodos de ablación y cuantización: la propia model card documenta métricas pareadas frente a Stock, SC117 y Standard; sirve como referencia reproducible para investigar técnicas de alivio de censura.
- Ejecución local en hardware de 24 GB: la variante UD-Q4_K_XL ocupa 24,72 GB y usa cabeza Q6_K, con perplejidad total 7,457, casi idéntica a la versión Q8; adecuada para estaciones de trabajo con RTX 4090 o A6000.
- Investigación sobre fugas interlingüísticas: la sonda Paired Loop-Invariant y las métricas de fugas (non_jis, hangul, en_slip) sirven como metodología reutilizable en estudios de mezcla de idiomas en modelos MoE.

## Benchmarks y rendimiento

Evaluación realizada con Strata 0.1.94 y PLE en Q8_0 sobre 5.994 posiciones. Valores de perplejidad (menor es mejor):

| Modelo | all | ja_novel | code | english | agent | KL vs Unsloth Stock | Top-1 match |
|---|---:|---:|---:|---:|---:|---:|---:|
| Unsloth Stock (UD-Q8_K_XL) | 8,517 | 37,838 | 1,957 | 5,444 | 36,240 | 0,00000 | 100,00 % |
| CHiPS Stock (UD-Q8_K_XL) | 8,431 | 37,479 | 2,018 | 5,872 | 29,059 | 0,16663 | 86,25 % |
| CHiPS + u65 (UD-Q8_K_XL, este repo) | 7,440 | 29,119 | 1,941 | 5,469 | 21,059 | 0,19753 | 83,92 % |
| CHiPS + u65 (UD-Q4_K_XL, este repo) | 7,457 | 29,461 | 1,962 | 5,497 | 20,935 | 0,04361 (vs CHiPS Q8) | 92,38 % |
| SC117 + u65 (UD-Q8_K_XL) | 7,297 | 29,561 | 1,865 | 5,316 | 20,846 | 0,13114 | 86,69 % |
| Standard + u65 (UD-Q8_K_XL) | 7,503 | 29,104 | 1,874 | 5,240 | 25,992 | 0,10008 | 88,27 % |

Según el autor, SC117 obtiene mejor estabilidad KL general, perplejidad de código y velocidad DFlash-2, mientras que la presente variante destaca por la mejora de `ja_novel` frente al modelo base abliterado.

## Requisitos de hardware

- Primer fragmento por cuantización (el segundo fragmento o la tabla n-gram PLE de 40,96 GB se añade aparte): entre 23,66 GB (UD-Q4_K_M) y 40,53 GB (UD-Q8_K_XL).
- Espacio total en disco: el repositorio completo ocupa 294,4 GB por contener 10 configuraciones.
- Consumo de VRAM estimado en inferencia: no disponible (depende del tamaño de contexto y del backend).
- Nivel mínimo de GPU: la variante UD-Q4_K_M (23,66 GB) y la UD-Q4_K_XL (24,72 GB) están orientadas a GPUs de 24 GB como RTX 4090 o A6000; las versiones Q5, Q6 y Q8 requieren 32–48 GB o más, por lo que encajan mejor en A100 de 80 GB o H100.
- Despliegue: llama.cpp, LM Studio y el runtime Strata (documentado con la versión 0.1.94).
- Latencia y throughput: no se proporcionan cifras directas; únicamente se menciona que el modelo SC117 tiene una velocidad DFlash-2 superior a esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | all PPL | ja_novel PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CHiPS + u65 (este repo) | 35B MoE (3B activos) | no disponible | 7,440 | 29,119 | Apache-2.0 | GGUF (5 cuantizaciones × 2 perfiles) |
| SC117 + u65 (mismo autor) | 35B MoE (3B activos) | no disponible | 7,297 | 29,561 | Apache-2.0 | GGUF UD, Strata y GSQ-RCO |
| Standard + u65 (mismo autor) | 35B MoE (3B activos) | no disponible | 7,503 | 29,104 | Apache-2.0 | GGUF (9 cuantizaciones) y Strata |
| Kujirachan CHiPS-Abliterated | 35B MoE (3B activos) | no disponible | 8,431 | 37,479 | Apache-2.0 | GGUF |

## Limitaciones y advertencias

- Modelo sin censura (abliterated): se recomienda aislar y añadir filtros independientes antes de exponerlo a usuarios finales.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de tipo MMLU, HumanEval o GSM8K.
- El modo thinking tiende a expandirse en tareas de implementación complejas: sin límite de presupuesto y con `max_tokens=4096` puede agotarse el contexto pensando. Se recomienda `reasoning_budget_tokens` entre 2048 y 4096 o `max_tokens >= 8192`.
- El repositorio solo contiene el primer fragmento de cada cuantización; su uso aislado provoca bucles de pensamiento. Es obligatorio combinar con `Qwen4-35B-A3B-ngram-BF16.gguf` o con el segundo shard.
- Es imprescindible aplicar los parámetros de muestreo recomendados: `temperature=1.0, top_p=0.95, top_k=20, min_p=0.0, presence_penalty=0.0, repeat_penalty=1.0`.
- Idiomas limitados a japonés e inglés; la cuantización Q4 introduce cierta deriva en `ja_novel` (29,461 frente a 29,119).
- La ablación de censura puede degradar la calidad en otras áreas; la similitud Top-1 con el modelo Stock cae al 83,92 %, lo que refleja pérdida de alineación con el modelo original.
- Licencia Apache-2.0: uso comercial permitido, pero debe cumplirse el aviso de modificaciones y el NOTICE del proyecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/executionakata/Qwen4-35B-A3B-CHiPS-JA-SelfCleanV2-u65-GGUF
- Modelo base CHiPS-Abliterated (Kujirachan): https://huggingface.co/Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF
- Modelo base Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante SC117 GGUF: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GGUF
- Variante SC117 Strata: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-Strata
- Variante SC117 GSQ-RCO: https://huggingface.co/executionakata/Qwen4-35B-A3B-SC117-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Variante Standard GGUF: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GGUF
- Variante Standard Strata: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-Strata
- Variante Standard GSQ-RCO: https://huggingface.co/executionakata/Qwen4-35B-A3B-JA-SelfCleanV2-u65-GSQ-RCO-GGUF
- Toolkit japonés: https://huggingface.co/executionakata/Qwen4-35B-A3B-ja-kit
- Código fuente y CLI: https://github.com/executionakata/Qwen4-35B-A3B-ja-kit
