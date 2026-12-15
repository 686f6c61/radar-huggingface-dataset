# akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF

## Resumen

Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF es un conjunto de cuantizaciones GGUF del modelo Swift-Qwen4-35B-A3B-LiberShift, un modelo de lenguaje de tipo mixture-of-experts (MoE) derivado de Qwen4-35B-A3B. El autor, akumaburn, parte del post-entrenamiento de UkisAI (ukisai/Swift-Qwen4-35B-A3B) y aplica una edición de rechazos (abliterated) para eliminar la alineación de seguridad, además de refinar cada cuantización con la técnica MACaQ-R.

La relevancia de este repositorio reside en el proceso de cuantización: MACaQ-R reoptimiza los códigos de peso dentro de cada bloque frente a activaciones de calibración para acercar las salidas del modelo cuantizado a las del modelo BF16. Según la model card, esto reduce aproximadamente a la mitad el coste en perplejidad de la cuantización (por ejemplo, Q4_K_M pasa de +1,6% a +0,7% respecto a BF16). Todos los archivos mantienen los tipos de tensor y escalas de bloque estándar de llama.cpp, por lo que funcionan en builds estándar con soporte de Qwen4.

El modelo base tiene 56.376.690.560 parámetros totales según los metadatos del Hub, con una tabla de embeddings n-gram (PLE) de 20,5B parámetros que se mantiene en memoria de host. El repositorio incluye además el cabezal de borrador MTP para decodificación especulativa y un proyector de visión separado, lo que habilita el pipeline image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture-of-experts) con capas DeltaNet; modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); incluye tabla n-gram (PLE) de 20,5B |
| Parametros activos | no disponible (la denominación 35B-A3B sugiere ~3B activos, sin confirmar en la información proporcionada) |
| Longitud de contexto | 32.768 tokens (configuración de referencia en la model card) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, IQ3_M, Q3_K_S, IQ3_XXS, Q2_K, IQ2_M (todos con refinamiento MACaQ-R salvo Q8_0 y BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (etiqueta research-only en los tags de la model card) |
| Formato de pesos | GGUF (llama.cpp); proyector de visión F16 en GGUF separado; tabla engram Q8_0 |

## Arquitectura y entrenamiento

El modelo es un transformer MoE derivado de Qwen4-35B-A3B, con capas DeltaNet que mantienen un estado de tamaño fijo, lo que reduce el coste de memoria asociado al contexto. Incorpora una tabla de embeddings n-gram (PLE, "engram") de 20,5B parámetros que actúa como búsqueda de entrada y que llama.cpp mantiene en memoria de host mediante memory mapping, no en la GPU. También incluye un cabezal MTP (multi-token prediction) para decodificación especulativa automática con la opción `--spec-type draft-mtp`.

El entrenamiento original corresponde a UkisAI (Swift-Qwen4-35B-A3B), un post-entrenamiento orientado a eficiencia de razonamiento; akumaburn aplica posteriormente una edición de rechazos para eliminar la alineación de seguridad. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La innovación técnica destacada del repositorio es MACaQ-R, una extensión de MACaQ que aplica refinamiento a cuantizaciones Q3_K, Q2_K y formatos IQ3/IQ2, reeligiendo los códigos de peso dentro de cada bloque contra activaciones de calibración. Según la model card, los KL y la perplejidad se midieron con `llama-perplexity --kl-divergence` sobre WikiText-2 test (80 × 512 tokens) frente al BF16 GGUF del propio modelo (perplejidad BF16 de 7,161).

## Capacidades

- Generación de texto conversacional y razonamiento, con modo de razonamiento eficiente heredado del post-entrenamiento de UkisAI.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector de visión F16 separado (`mmproj-…-F16.gguf`).
- Decodificación especulativa automática mediante el cabezal MTP incluido en cada archivo GGUF (`--spec-type draft-mtp`).
- Soporte de contexto largo de hasta 32K tokens con coste de memoria reducido gracias a las capas DeltaNet de estado fijo.
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo está diseñado como artefacto de investigación con la alineación eliminada deliberadamente, por lo que es adecuado para estudiar comportamientos de modelos sin moderación en entornos controlados, no para despliegue en producción.
- Evaluación de técnicas de cuantización: los archivos permiten comparar KL y perplejidad frente a BF16 en distintos niveles de bits (de Q8_0 a IQ2_M), lo que resulta útil para investigar el impacto de MACaQ-R en la fidelidad de la cuantización.
- Inferencia local en GPU de consumo: las variantes Q4_K_S (35,2 GB, ~22,5 GiB de VRAM a 32K) y Q4_K_M (36,6 GB, 23,7 GiB) caben en tarjetas de 24 GB, lo que permite ejecutar un MoE de 56B parámetros totales en hardware de consumo con llama.cpp.
- Despliegue con contexto largo en tarjetas de 16-20 GB: IQ2_M (24,5 GB, 14,9 GiB de VRAM) y Q3_K_M (29,5 GB, 19,5 GiB) permiten mantener 32K de contexto en GPUs de gama media-alta, con la penalización de perplejidad documentada (+17,5% e +3,2% respectivamente).
- Procesamiento de documentos con imagen y texto: el proyector de visión F16 (0,90 GB) habilita tareas de comprensión de imagen combinada con texto, aunque el modelo no está pensado para producción por su condición de research-only.
- Benchmarking de decodificación especulativa: el cabezal MTP incluido permite medir ganancias de throughput con `--spec-type draft-mtp` frente a decodificación estándar en llama.cpp.
- Estudio de arquitecturas MoE con estado fijo: las capas DeltaNet y la tabla n-gram en memoria de host ofrecen un caso práctico para analizar el equilibrio entre VRAM y RAM de host en inferencia de modelos MoE.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí proporciona métricas de fidelidad de cuantización frente al BF16 del propio modelo (perplejidad BF16: 7,161; KL 0):

| Archivo | Tipo | Tamano | VRAM 32K | KL vs BF16 | KL sin refinar | Perplejidad vs BF16 | Sin refinar |
|---|---|---|---|---|---|---|---|
| Q8_0 | Q8_0 (plain) | 60,3 GB | ~38 GiB | 0,0221 | — | +0,3% | — |
| MACaQ-R-Q6_K | Q6_K + MACaQ-R | 51,7 GB | ~31 GiB | 0,0295 | 0,0309 | +0,3% | +0,4% |
| MACaQ-R-Q5_K_M | Q5_K_M + MACaQ-R | 41,5 GB | ~27 GiB | 0,0414 | 0,0462 | +0,7% | +1,0% |
| MACaQ-R-Q4_K_M | Q4_K_M + MACaQ-R | 36,6 GB | 23,7 GiB | 0,0762 | 0,0873 | +0,7% | +1,6% |
| MACaQ-R-Q4_K_S | Q4_K_S + MACaQ-R | 35,2 GB | ~22,5 GiB | 0,0845 | 0,0955 | +0,8% | +1,6% |
| MACaQ-R-Q3_K_M | Q3_K_M + MACaQ-R | 29,5 GB | 19,5 GiB | 0,1542 | 0,1821 | +3,2% | +6,1% |
| MACaQ-R-IQ3_M | IQ3_M + MACaQ-R | 28,1 GB | 18,3 GiB | 0,1624 | 0,1854 | +4,5% | +4,6% |
| MACaQ-R-Q3_K_S | Q3_K_S + MACaQ-R | 27,8 GB | 18,0 GiB | 0,2167 | 0,2665 | +5,9% | +9,4% |
| MACaQ-R-IQ3_XXS | IQ3_XXS + MACaQ-R | 26,4 GB | 16,7 GiB | 0,2490 | 0,2895 | +8,1% | +9,9% |
| MACaQ-R-Q2_K | Q2_K + MACaQ-R | 25,6 GB | 16,0 GiB | 0,3559 | 0,4402 | +12,5% | +20,2% |
| MACaQ-R-IQ2_M | IQ2_M + MACaQ-R | 24,5 GB | 14,9 GiB | 0,3992 | 0,4577 | +17,5% | +20,2% |
| BF16 | BF16 (teacher) | 112,8 GB | ~70 GiB | 0 | — | 7,161 | — |

Medición con `llama-perplexity --kl-divergence` sobre WikiText-2 test, 80 × 512 tokens. Según la model card, la receta estándar de llama.cpp sin overrides obtiene 0,0972 en Q4_K_M y 0,1066 en Q4_K_S, por lo que MACaQ-R más los overrides reducen el KL de Q4 en torno a un 21%. A 3 bits, MACaQ-R Q3_K_M supera a IQ3_M en ambas métricas por 1,4 GB adicionales, y MACaQ-R Q2_K supera a IQ2_M por 1,1 GB adicionales.

## Requisitos de hardware

- VRAM estimada a 32K de contexto (con mmproj y MTP activos): desde 14,9 GiB (IQ2_M) hasta ~70 GiB (BF16); Q4_K_M requiere 23,7 GiB y Q3_K_M 19,5 GiB. Las cifras sin `~` se midieron con `nvidia-smi` en una GPU con `-ngl 99 -c 32768 -fa on`; las marcadas con `~` son tensores residentes en GPU más el overhead medido.
- Memoria de host adicional: la tabla n-gram de 20,5B parámetros (11,5-22 GB de cada archivo) se mantiene en RAM de host mediante memory mapping, no en la GPU.
- GPU recomendadas: tarjeta de 16 GB para IQ2_M (o Q2_K sin mmproj o con contexto más corto); tarjeta de 20 GB para Q3_K_M, IQ3_M o Q3_K_S; tarjeta de 24 GB para Q4_K_S o Q4_K_M a 32K con el mmproj. Para BF16 se necesitan ~70 GiB, lo que exige GPUs de datacenter (A100 80GB, H100).
- Cabe en GPU de consumo: sí, en tarjetas de 16, 20 y 24 GB según la cuantización elegida.
- Opciones de despliegue: llama.cpp estándar (cualquier build con soporte de Qwen4), sin runtime especial; el repositorio está etiquetado como endpoints_compatible. No se mencionan vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: no disponible; la model card solo indica que el cabezal MTP permite decodificación especulativa automática, sin cifras de rendimiento.

## Comparativa con modelos similares

La información disponible no incluye comparativas con modelos externos. La única comparación interna es entre cuantizaciones del mismo modelo (MACaQ-R frente a cuantizaciones sin refinar de llama.cpp) y entre formatos a igualdad de bits:

| Comparacion | Diferencia de tamano | Resultado |
|---|---|---|
| MACaQ-R Q3_K_M vs IQ3_M | +1,4 GB | Q3_K_M mejor en KL (0,1542 vs 0,1624) y perplejidad (+3,2% vs +4,5%) |
| MACaQ-R Q2_K vs IQ2_M | +1,1 GB | Q2_K mejor en KL (0,3559 vs 0,3992) y perplejidad (+12,5% vs +17,5%) |
| MACaQ-R Q4_K_M vs receta estándar llama.cpp | mismo tipo | KL 0,0762 vs 0,0972 (~21% de reducción) |

Comparativa con alternativas de la misma categoría (otros MoE de ~35B o cuantizaciones GGUF de modelos similares): no disponible.

## Limitaciones y advertencias

- La alineación de seguridad se ha eliminado deliberadamente: el modelo intentará cumplir solicitudes dañinas, peligrosas, ilegales o poco éticas que el modelo base rechaza, sin moderación de contenido. La model card lo declara artefacto de investigación, solo para fines de investigación, sin garantía y sin responsabilidad aceptada por el autor.
- La licencia figura como apache-2.0, pero los tags incluyen research-only; existe una restricción explícita de uso comercial o de producción que debe verificarse antes de cualquier despliegue.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo carece de moderación y de alineación, lo que agrava el impacto de posibles salidas incorrectas.
- Idiomas soportados: no disponible; no se puede garantizar el rendimiento multilingüe.
- Las cuantizaciones de baja precisión (Q2_K, IQ2_M) presentan penalizaciones de perplejidad del +12,5% y +17,5% respectivamente, lo que puede degradar la calidad en tareas sensibles.
- El tamaño del repositorio es de 523,0 GB, lo que exige espacio de almacenamiento considerable si se descargan todos los archivos.
- La tabla n-gram requiere RAM de host adicional (11,5-22 GB según el archivo), un requisito que debe tenerse en cuenta en entornos con memoria limitada.
- El modelo base es un post-entrenamiento de terceros (UkisAI) sobre Qwen4-35B-A3B; la información sobre datos de entrenamiento, sesgos y evaluación de seguridad del modelo original no está disponible en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF
- Modelo base BF16: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo original de UkisAI: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- Infografía de KL y perplejidad: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift-MACaQ-GGUF/resolve/main/infographic.png
