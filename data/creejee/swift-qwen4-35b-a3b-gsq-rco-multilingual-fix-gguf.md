# CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF es una distribucion cuantizada en formato GGUF de un modelo Qwen4 de arquitectura Mixture-of-Experts con 35B de parametros totales y 3B activos (segun la nomenclatura A3B del autor), publicada por el usuario CreeJee sobre el modelo base ukisai/Swift-Qwen4-35B-A3B. El modelo combina dos merges de LoRA: el langleak-fix de Baguvics (aplicado sobre 190 modulos del tronco con escala 1.0) y el Multilingual-Fix v3.2 de LPFchan (rango 37, escala 0.80, sobre lm_head), con el objetivo de corregir problemas de fuga de idioma y mejorar el comportamiento multilingue.

La ficha tecnica del autor describe un pipeline de merge en una sola pasada desde BF16 puro hacia FP32, cuantizado directamente a Q8_0 para los tensores modificados, lo que elimina la deriva por doble cuantizacion en 2 y 3 bits. Se ofrecen cuatro variantes de cuantizacion (IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S) con un shard 2 de embeddings por capa (PLE) en IQ4_NL, ademas de un shard PLE opcional en Q8_0 para equipos con 64 GB o mas de RAM. El modelo es multimodal (pipeline image-text-to-text), incluye un draft block MTP para decodificacion especulativa y se distribuye bajo licencia Apache 2.0.

Su relevancia actual radica en que permite ejecutar un modelo MoE de 35B con vision y contexto multilingue en GPU de consumo (8-12 GB de VRAM) mediante cuantizaciones extremas calibradas, manteniendo la fidelidad numerica del merge verificada con metricas de coseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) tipo transformer con modulos GDN/attention y bloque MTP (draft block `blk.40`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); nomenclatura comercial 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S (tronco y expertos); IQ4_NL y Q8_0 (shard PLE); Q8_0 (tensores modificados del tronco y lm_head); BF16 (mmproj de vision); Q8_0 y Q4_K_M (drafters DFlash2) |
| Idiomas soportados | no disponible (el autor menciona "multilingual-fix" y tag "korean", sin lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, sharded en 2 ficheros por variante (`-00001-of-00002` y `-00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4exp con capas de atencion y modulos GDN (gated delta network), organizados como Mixture-of-Experts. El autor indica que los tensores modificados corresponden a 190 modulos del tronco (proyecciones de atencion y GDN) que se mapean a 130 tensores GGUF, mas `output.weight` (131 tensores Q8_0 en total). Se preserva tambien el bloque MTP (`blk.40`) del checkpoint del 7 de diciembre (1207) para decodificacion especulativa, y se incluyen drafters DFlash2 (`dflash-Qwen4-35B-A3B-Q8_0.gguf` de 431 MB y `dflash-Qwen4-35B-A3B-Q4_K_M.gguf` de 240 MB).

El proceso de merge se realizo en una sola pasada: los tensores se obtuvieron en BF16 puro desde el modelo base, se aplicaron los deltas de las LoRA en FP32 (Baguvics langleak-fix v1.0 con escala 1.0 sobre 190 modulos del tronco; LPFchan Multilingual-Fix v3.2 con rango 37 y escala 0.80 sobre lm_head), se mapearon al layout GGUF `qwen4exp` (PERM32 / gdn_index) y se cuantizaron directamente a Q8_0. La fidelidad del merge se verifico con coseno de pesos (media 0.999977, minimo 0.999943 en los 130 tensores del tronco), ratio de proyeccion direccional (media 1.000207) y coseno de subespacio de entrada de LoRA (minimo 0.970685 en capas muestreadas). No se dispone de informacion sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento general.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text, con `mmproj-Qwen4-35B-A3B-BF16.gguf`).
- Soporte multilingue mejorado mediante el merge Multilingual-Fix v3.2; el autor menciona el tag "korean" pero no detalla la lista de idiomas.
- Decodificacion especulativa mediante bloque MTP (`blk.40`) y drafters DFlash2 incluidos.
- Compatibilidad con tool calling y function calling: no disponible explicitamente en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente en la informacion proporcionada.
- Modo thinking: no disponible explicitamente en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada en varios idiomas: el modelo puede gestionar conversaciones multi-turno y, gracias al merge Multilingual-Fix, mantener coherencia de idioma sin fugas hacia el ingles en respuestas largas.
- Asistentes de vision por computador en local: al incluir el `mmproj` BF16, permite describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en equipos con GPU de consumo.
- Generacion de codigo asistida en entornos de desarrollo: la arquitectura MoE con 3B activos ofrece un equilibrio entre calidad y velocidad, adecuado para autocompletado y refactorizacion en IDE con LM Studio u Ollama.
- Despliegue en estaciones de trabajo con 8-12 GB de VRAM: las variantes IQ2_S y Q2_K_XL (13,2-14,1 GiB de shard 1) permiten ejecutar el modelo manteniendo el shard PLE en RAM del host, algo inviable con cuantizaciones estandar de 35B.
- Servidores con 64 GB o mas de RAM: el shard PLE opcional en Q8_0 (20,27 GiB) mejora la calidad de los embeddings por capa sin tocar el tronco, adecuado para entornos de investigacion que priorizan fidelidad numerica.
- Traduccion y generacion multilingue de contenidos: el merge de LPFchan sobre `lm_head` corrige sesgos de idioma en la cabeza de salida, util para pipelines de localizacion.
- Evaluacion comparativa de cuantizaciones GSQ-RCO: el repositorio ofrece cuatro niveles (2,75 a 3,50 bpw) con hashes SHA-256 verificables, util para estudios de trade-off calidad/memoria en modelos MoE.

## Benchmarks y rendimiento

La model card incluye una imagen de benchmarks upstream (`assets/plots/Qwen4-35B-A3B-benchmarks_bars.png`) procedente de ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF, pero no se proporcionan los valores numericos en texto.

| Benchmark | Swift-Qwen4-35B-A3B-GSQ-RCO | Modelos comparables |
|---|---|---|
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |

No se han publicado resultados de benchmarks en texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 13,2 y 16,0 GiB para el shard 1 segun variante (IQ2_S a IQ3_S), mas 10,73 GiB del shard PLE IQ4_NL (o 20,27 GiB en Q8_0), mas 0,84 GiB del mmproj de vision.
- GPU recomendadas: no disponible explicitamente; el autor cita escenarios de 8-12 GB de GPU con 32 GB de RAM del host para las variantes IQ2_S y Q2_K_XL.
- Cabe en GPU de consumo: si, en tarjetas de 8-12 GB si se mantiene el shard PLE en RAM del host; en tarjetas de 24 GB (RTX 3090/4090) caben shard 1 y PLE IQ4_NL simultaneamente.
- Opciones de despliegue: llama.cpp, Unsloth, LM Studio, Ollama, Strata (v0.2.29+), Basalt.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF | 56,4B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (GGUF) | Merge con langleak-fix y Multilingual-Fix, vision y MTP |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | no disponible | Hugging Face | Modelo base del merge, sin cuantizacion GSQ-RCO |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | Hugging Face | Cuantizaciones GSQ-RCO upstream sin los merges de correccion |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | no disponible | no disponible | no disponible | Hugging Face | LoRA de correccion de fuga de idioma, no es un modelo completo |

## Limitaciones y advertencias

- Las cuantizaciones de 2 y 3 bits (IQ2_S, Q2_K_XL, IQ3_XXS) introducen perdida de calidad frente a BF16, aunque el autor afirma haber reducido la deriva mediante cuantizacion directa desde FP32.
- El shard PLE en IQ4_NL (10,73 GiB) debe cargarse en RAM del host si la VRAM es limitada, lo que incrementa los requisitos de memoria del sistema.
- No se dispone de lista de idiomas soportados ni de evaluaciones cuantitativas del efecto del merge Multilingual-Fix.
- El modelo hereda los sesgos y riesgos de alucinacion del Qwen4 base; no se documentan mitigaciones especificas.
- La licencia Apache 2.0 permite uso comercial, pero los drafters DFlash2 incluidos tienen sus propios ficheros `DFLASH_LICENSE` y `DFLASH_NOTICE` que deben revisarse por separado.
- El pipeline es image-text-to-text, por lo que el despliegue en herramientas que no soporten `mmproj` limitara las capacidades a texto.
- El repositorio pesa 97,6 GB en total, lo que exige planificar el almacenamiento antes de descargar todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-GSQ-RCO-Multilingual-Fix-GGUF
- Modelo base Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base GSQ-RCO GGUF: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
