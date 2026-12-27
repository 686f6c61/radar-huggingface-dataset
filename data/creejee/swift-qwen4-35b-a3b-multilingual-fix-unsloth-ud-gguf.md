# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix es una familia de cuantizaciones GGUF dinámicas de Unsloth (UD) construida sobre el modelo base ukisai/Swift-Qwen4-35B-A3B, una variante de arquitectura MoE (Mixture of Experts) de Qwen4 con 35B de parámetros totales y 3B activos por token. El autor, CreeJee, ha fusionado en una sola pasada, en FP32 desde BF16 puro y directamente a Q8_0, dos LoRA correctoras: Baguvics Qwen4-35B-A3B-langleak-fix (scale 1.0, 190 módulos del tronco) y LPFchan Multilingual-Fix v3.2 (rank 37, scale 0.80, aplicada en lm_head), con el objetivo de corregir fugas de idioma (language leak) y mejorar el comportamiento multilingüe.

El resultado es un paquete GGUF listo para llama.cpp, LM Studio, Ollama y Unsloth, con seis niveles de cuantización (desde UD-IQ4_XS de 30,21 GiB hasta UD-Q8_K_XL de 56,90 GiB), un proyector de visión mmproj-BF16 de 0,84 GiB y drafters de decodificación especulativa MTP/DFlash2 incluidos. La relevancia actual reside en que permite ejecutar un MoE de 35B con expertos destilados y eficientes en tokens en GPUs de consumo (16-32 GB) mediante PLE (Per-Layer Embedding) en RAM del host, manteniendo una fidelidad de fusión medida (coseno de pesos medio 0,999977 en los 130 tensores del tronco).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo Qwen4/Qwen4exp, con MTP (Multi-Token Prediction) y proyector de visión |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según la nomenclatura A3B del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL; PLE en IQ4_NL, Q5_1 o Q8_0; GSQ-RCO-IQ2_S, Q2_K_XL, GSQ-RCO-IQ3_XXS, IQ3_S (mencionados en la guía de hardware) |
| Idiomas soportados | no disponibles (tags indican korean y multilingual-fix) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4 (tag qwen4exp) con 35B de parámetros totales y 3B activos, expertos destilados eficientes en tokens según la model card, e incluye un bloque MTP (blk.40, fechado el 7 de diciembre, etiqueta 1207) para decodificación especulativa. El pipeline declarado es image-text-to-text, con un proyector de visión mmproj-BF16.gguf de 0,84 GiB. La arquitectura incorpora proyecciones de atención/GDN (Gated Delta Network) en el tronco y un Per-Layer Embedding (PLE) separado en el shard 2, que puede residir en RAM del host en lugar de VRAM.

El proceso de construcción es un merge single-pass en FP32 desde BF16 puro: se tomaron los 190 módulos modificados del tronco (130 tensores GGUF) y lm_head.weight desde ukisai/Swift-Qwen4-35B-A3B, se fusionaron los deltas LoRA de Baguvics v1.0 (scale 1.0) y LPFchan v3.2 (rank 37, scale 0.80), se transformaron al layout GGUF qwen4exp (PERM32 / gdn_index) y se cuantizaron una sola vez a Q8_0. La fidelidad medida reporta coseno de pesos medio 0,999977 (mínimo 0,999943) en los 130 tensores del tronco, ratio de proyección medio 1,000207, y coseno de filas activas de output.weight de 0,999490. Se incluyen drafters DFlash2 bajo MTP/ (dflash-Qwen4-35B-A3B-Q8_0.gguf de 431 MB y Q4_K_M de 240 MB). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso (tags conversational y mtp).
- Capacidades de visión: pipeline image-text-to-text con proyector mmproj-BF16.
- Capacidades multilingües reforzadas mediante la LoRA Multilingual-Fix v3.2 (aplicada en lm_head) y la corrección de language leak de Baguvics.
- Soporte de coreano (tag korean).
- Decodificación especulativa mediante drafters MTP/DFlash2 incluidos.
- Compatible con endpoints (tag endpoints_compatible).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multilingüe: el modelo puede gestionar conversaciones multi-turno en varios idiomas gracias a las correcciones de language leak y multilingual-fix, evitando que el modelo derive a otro idioma a mitad de la respuesta.
- Asistentes con visión en producción: al incluir el proyector mmproj-BF16, puede procesar imágenes y texto (OCR, descripción de capturas, análisis de documentos escaneados) en un único pipeline image-text-to-text.
- Despliegue en estaciones de trabajo con GPU de consumo: las variantes UD-Q4_K_XL (33,87 GiB totales, con PLE en RAM) caben en GPUs de 24 GB manteniendo el PLE en memoria del host, lo que permite servir el modelo localmente sin infraestructura de datacenter.
- Generación de código asistida en local: el MoE de 3B activos ofrece latencia baja por token y el tag de coding se menciona en la guía de hardware para IQ3_S en GPUs de 16 GB; adecuado para autocompletado y revisión de código en IDE.
- Servidores de inferencia eficientes con decodificación especulativa: los drafters DFlash2 incluidos permiten acelerar la generación mediante speculative decoding en llama.cpp, útil para reducir latencia en aplicaciones interactivas.
- Investigación sobre corrección de sesgos lingüísticos: el repositorio publica informes de fidelidad (verification/fidelity_report.json) y auditorías de tensores, lo que lo convierte en un caso de estudio reproducible para evaluar merges de LoRA en modelos MoE.
- Prototipado rápido con Ollama/LM Studio: la matriz de cuantizaciones (desde IQ4_XS de 30,21 GiB hasta Q8_K_XL de 56,90 GiB) permite elegir el equilibrio precisión/VRAM según el hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card sí publica métricas de fidelidad del merge, que no son benchmarks de tarea sino de calidad de la cuantización:

| Ámbito | Métrica | Valor |
|---|---|---|
| 130 tensores del tronco GGUF | Coseno de pesos (vs objetivo FP32) | medio 0,999977 / mínimo 0,999943 |
| 130 tensores del tronco GGUF | Ratio de proyección direccional | medio 1,000207 / mínimo 0,985433 |
| Capas muestreadas (blk.0, 3, 20, 39) | Coseno de subespacio de entrada LoRA | mínimo 0,970685 |
| output.weight (248.320 x 2.048) | Coseno de pesos / ratio de proyección | 0,999984 / 0,999999 |
| output.weight filas activas (223.789) | Coseno de delta por fila | medio 0,999490 |

## Requisitos de hardware

- VRAM estimada para inferencia (según la guía de la model card):
  - 8-12 GB GPU + 32 GB RAM: GSQ-RCO-IQ2_S o Q2_K_XL, huella de 13,2-14,1 GiB más 10,7 GiB de PLE IQ4_NL en RAM.
  - 16 GB GPU (RTX 4060 Ti, 4080, 5070 Ti): GSQ-RCO-IQ3_XXS o IQ3_S, 15,1-16,0 GiB más 10,7 GiB de PLE.
  - 20-24 GB GPU (RTX 3090, 4090, 5090 laptop): UD-IQ4_XS o UD-Q4_K_XL, 19,5-23,1 GiB más 10,7 GiB de PLE.
  - 32 GB GPU (RTX 5090): UD-Q5_K_XL (25,9 GiB más 14,3 GiB PLE Q5_1) o UD-Q4_K_XL con PLE Q8_0 (23,1 + 20,3 GiB).
  - 48 GB+ GPU o 64-128 GB+ de memoria unificada / EPYC: UD-Q6_K_XL o UD-Q8_K_XL (28,4-36,6 GiB más 20,3 GiB de PLE Q8_0).
- Tamaños totales por variante (excluyendo visión): UD-IQ4_XS 30,21 GiB; UD-Q4_K_M 32,77 GiB; UD-Q4_K_XL 33,87 GiB; UD-Q5_K_XL 40,23 GiB; UD-Q6_K_XL 48,63 GiB; UD-Q8_K_XL 56,90 GiB; mmproj-BF16 0,84 GiB.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama y Unsloth (mencionados en tags y guía de inicio rápido); la model card incluye una sección Quick Start para estos entornos.
- Latencia y throughput: no disponibles. La model card sí indica que los drafters DFlash2 (Q8_0 de 431 MB y Q4_K_M de 240 MB) están pensados para decodificación especulativa, lo que reduce latencia, pero sin cifras publicadas.
- Truco para sistemas con 64 GB+ RAM: el shard 2 con PLE Q8_0 (20,27 GiB) puede combinarse con cualquier shard 1 de 4 o 5 bits renombrando el archivo -00002-of-00002.gguf junto al shard 1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix (este) | 35B-A3B (56,4B en metadatos Hub) | no disponible | Apache 2.0 | GGUF en Hugging Face, 23.041 descargas | Merge de dos LoRA correctoras, visión, MTP, matriz UD |
| ukisai/Swift-Qwen4-35B-A3B | 35B-A3B | no disponible | no disponible | Hugging Face (base) | Modelo base sin correcciones de idioma |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA (no modelo completo) | no disponible | no disponible | Hugging Face | Corrección de language leak, aplicada en este merge |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA r=37 (no modelo completo) | no disponible | no disponible | Hugging Face | Mejora multilingüe sobre lm_head, aplicada en este merge |

No se dispone de datos de benchmarks que permitan comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) no están publicados en la información disponible; no hay evidencia cuantitativa de rendimiento frente a otros modelos.
- La longitud de contexto no está documentada en la información proporcionada.
- El repositorio ocupa 244,5 GB por la matriz completa de cuantizaciones; es necesario descargar solo la variante deseada.
- El PLE (Per-Layer Embedding) reside en el shard 2 y, en configuraciones de poca VRAM, debe permanecer en RAM del host, lo que exige 32 GB+ de RAM para las variantes de 4 bits y 64 GB+ para las de 6-8 bits.
- La fusión de LoRA se realizó en FP32 y se cuantizó a Q8_0; aunque la fidelidad medida es alta (coseno mínimo 0,999943), cualquier cuantización adicional a 4-5 bits introduce pérdida no cuantificada en la model card.
- La licencia Apache 2.0 aplica a este repositorio, pero las licencias de los modelos base y LoRA (ukisai, Baguvics, LPFchan) aparecen como no disponibles; conviene verificarlas antes de uso comercial.
- El modelo es un merge de terceros sobre un base experimental (tag qwen4exp); no hay garantía de soporte upstream en llama.cpp ni en Ollama más allá de lo indicado en la model card.
- Riesgo de alucinación y sesgos: no hay documentación específica en la información proporcionada; al ser una variante de Qwen4 con correcciones de idioma, los sesgos heredados del base no están evaluados.
- La model card está parcialmente truncada en la información disponible (la guía de hardware se corta en la fila de 48 GB+ y no se muestran secciones posteriores como licencia o citación).

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Informe de fidelidad: verification/fidelity_report.json (dentro del repositorio)
- Auditorías de tensores: verification/ (dentro del repositorio)
