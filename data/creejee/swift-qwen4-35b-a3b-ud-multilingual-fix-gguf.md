# CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF

## Resumen
Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF es una colección de cuantizaciones GGUF dinámicas de Unsloth (Unsloth Dynamic, UD) construida por CreeJee a partir de ukisai/Swift-Qwen4-35B-A3B-GGUF, un modelo de arquitectura MoE derivado de la familia Qwen4 (etiquetada como qwen4exp) con 35B parámetros totales y aproximadamente 3B activos por token. El autor fusiona dos LoRA adicionales sobre el modelo base: Baguvics langleak-fix (para mitigar fugas de idioma) y LPFchan Multilingual-Fix v3.2 (rank 37, scale 0.80, sobre lm_head), en una pasada única en FP32 desde BF16 puro y cuantizando el resultado a Q8_0.

La relevancia de esta ficha radica en que ofrece una matriz completa de cuantizaciones (UD-IQ4_XS hasta UD-Q8_K_XL) con dos shards por variante (tronco/expertos y Per-Layer Embeddings) más un proyector de visión mmproj-BF16, lo que permite desplegar el modelo en GPUs de consumo (16-24 GB) manteniendo parte de los embeddings en RAM del host. El repositorio ocupa 216,6 GB e incluye verificaciones de fidelidad de la fusión LoRA con métricas de coseno de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer derivada de Qwen4 (qwen4exp), con Per-Layer Embeddings (PLE), MTP (`blk.40`) y proyector de visión |
| Parametros totales | 56.376.690.560 (metadatos del Hub, ~56,4B); la nomenclatura del modelo indica 35B-A3B |
| Parametros activos | ~3B (según nomenclatura A3B; no se detalla en la model card) |
| Longitud de contexto | No disponible explícitamente; el ejemplo de llama-server usa `-c 65536` |
| Tipos de cuantizacion | UD-IQ4_XS, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_XL, UD-Q6_K_XL, UD-Q8_K_XL; PLE en IQ4_NL, Q5_1 o Q8_0; también se mencionan GSQ-RCO-IQ2_S, Q2_K_XL, GSQ-RCO-IQ3_XXS e IQ3_S |
| Idiomas soportados | No disponibles en metadatos; la model card hace hincapié en correcciones multilingües y coreano (`korean` como tag) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards `00001-of-00002` y `00002-of-00002`, más `mmproj-BF16.gguf` para visión) |

Tamaños por variante (excluyendo visión):

| Variante | Shard 1 (tronco + expertos + MTP) | Shard 2 (PLE) | Total |
|---|---:|---:|---:|
| UD-IQ4_XS | 19,49 GiB | IQ4_NL 10,73 GiB | 30,21 GiB |
| UD-Q4_K_M | 22,04 GiB | IQ4_NL 10,73 GiB | 32,77 GiB |
| UD-Q4_K_XL | 23,14 GiB | IQ4_NL 10,73 GiB | 33,87 GiB |
| UD-Q5_K_XL | 25,93 GiB | Q5_1 14,31 GiB | 40,23 GiB |
| UD-Q6_K_XL | 28,36 GiB | Q8_0 20,27 GiB | 48,63 GiB |
| UD-Q8_K_XL | 36,63 GiB | Q8_0 20,27 GiB | 56,90 GiB |
| mmproj-BF16 | — | — | 0,84 GiB |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura MoE derivada de Qwen4 (denominada qwen4exp en los tags), con mezcla de expertos, Per-Layer Embeddings (PLE) y un módulo MTP (`blk.40`, etiquetado como `1207` MTP) para decodificación especulativa o predicción multi-token. Los tags mencionan atención con GDN (`gdn_index`) y permutaciones `PERM32`, lo que sugiere proyecciones de atención/GDN modificadas respecto al modelo original. La variante base Swift-Qwen4-35B-A3B proviene de ukisai y se describe como "token-efficient distilled MoE experts".

El proceso de construcción de esta ficha GGUF parte de `ukisai/Swift-Qwen4-35B-A3B` en BF16 puro: se fusionan en FP32 los deltas LoRA de Baguvics langleak-fix (scale 1.0, 190 módulos del tronco) y LPFchan Multilingual-Fix v3.2 (rank 37, scale 0.80, sobre `lm_head`), se transforman al layout GGUF de qwen4exp y se cuantizan una sola vez a Q8_0. Los 130 tensores del tronco y `output.weight` se verifican con coseno medio de 0,999977 (mínimo 0,999943) frente al objetivo FP32, y `output.weight` con coseno 0,999984. No se documentan en la información disponible el número de tokens de entrenamiento ni el uso de RLHF/DPO.

## Capacidades
- Generación de texto conversacional multi-turno.
- Razonamiento y matemáticas (implícito en la familia Qwen4; no se detallan benchmarks).
- Generación de código (mencionado en la guía de tiers: "maximiza coding & reasoning").
- Capacidades de visión: el repositorio incluye `mmproj-BF16.gguf` y el pipeline es `image-text-to-text`.
- Soporte multilingüe reforzado mediante los LoRA de corrección (Multilingual-Fix y langleak-fix), con énfasis en coreano.
- Decodificación especulativa / MTP mediante `blk.40`.
- Compatible con tool calling y function calling a través de llama.cpp, LM Studio, Ollama y Unsloth (el modelo base Qwen4 lo soporta; no se documenta explícitamente en esta ficha).
- Modo agente y razonamiento multi-paso (inferido de la familia Qwen4; no verificado en la model card).

## Casos de uso
- Asistente de código en local sobre GPU de 24 GB: usar `UD-Q4_K_XL` con PLE en RAM permite ejecutar un MoE de ~35B activando ~3B parámetros, ofreciendo buen equilibrio de calidad y velocidad para autocompletado y refactorización en editores como VS Code vía llama.cpp o LM Studio.
- Atención al cliente multilingüe: los LoRA de corrección lingüística reducen fugas de idioma y mejoran coherencia en coreano y otras lenguas, adecuado para chatbots multi-turno con contexto largo (el ejemplo usa 65536 tokens).
- Procesamiento de documentos con imágenes: el proyector `mmproj-BF16.gguf` habilita OCR y VQA en pipelines `image-text-to-text` sin salir de llama.cpp.
- Despliegue en estaciones de trabajo con 32 GB VRAM (RTX 5090): `UD-Q5_K_XL` con PLE en `Q5_1` o `UD-Q4_K_XL` con PLE en `Q8_0` mantiene alta precisión en expertos para tareas de razonamiento y análisis.
- Servidores con 64-128 GB de RAM y GPU de 48 GB+: `UD-Q6_K_XL` o `UD-Q8_K_XL` para cargas de producción donde la fidelidad frente a BF16 es crítica (coseno >0,9999 en el tronco).
- Inferencia en GPUs de 16 GB (RTX 4060 Ti, 4080): variantes IQ3_XXS o IQ3_S con PLE `IQ4_NL` en RAM para prototipado y pruebas de calidad antes de escalar.
- Generación asistida por agentes: el módulo MTP `blk.40` permite decodificación especulativa, útil en pipelines agénticos con muchas llamadas cortas a herramientas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la fusión LoRA (coseno de pesos y ratios de proyección), no evaluaciones de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware
- VRAM estimada (según la guía del autor):
  - 8-12 GB GPU + 32 GB RAM: `GSQ-RCO-IQ2_S` o `Q2_K_XL`, ~13,2-14,1 GiB + 10,7 GiB de PLE en RAM.
  - 16 GB GPU (RTX 4060 Ti, 4080, 5070 Ti): `GSQ-RCO-IQ3_XXS` o `IQ3_S`, ~15,1-16,0 GiB + 10,7 GiB PLE.
  - 20-24 GB GPU (RTX 3090, 4090, 5090 laptop): `UD-IQ4_XS` o `UD-Q4_K_XL`, ~19,5-23,1 GiB + 10,7 GiB PLE.
  - 32 GB GPU (RTX 5090): `UD-Q5_K_XL` (25,9 GiB + 14,3 GiB) o `UD-Q4_K_XL` + PLE `Q8_0` (23,1 + 20,3 GiB).
  - 48 GB+ GPU o 64-128 GB RAM unificada / EPYC: `UD-Q6_K_XL` o `UD-Q8_K_XL`, 28,4-36,6 GiB + 20,3 GiB PLE.
- GPU recomendadas: RTX 4060 Ti/4080/5070 Ti (16 GB), RTX 3090/4090/5090 laptop (24 GB), RTX 5090 (32 GB), A100/H100 para las variantes de 6 y 8 bits.
- Cabe en GPU de consumo: sí, desde 8-12 GB con cuantizaciones IQ2/IQ3 y PLE en RAM.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama y Unsloth; el ejemplo de arranque usa `-ngl 99 -c 65536 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --temp 0.7 --top-p 0.8 --top-k 20 --min-p 0.0 --presence-penalty 1.5`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-UD-Multilingual-Fix (este) | ~56,4B totales / ~3B activos (según nomenclatura) | No disponible (ejemplo a 65536) | Apache 2.0 | GGUF (shards + mmproj) | Incluye correcciones multilingües y langleak-fix; visión; MTP |
| ukisai/Swift-Qwen4-35B-A3B | ~35B-A3B | No disponible | No disponible | Safetensors/GGUF | Modelo base sin los LoRA de corrección |
| Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA | LoRA sobre 35B-A3B | No disponible | No disponible | LoRA | Solo corrige fugas de idioma |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA sobre 35B-A3B | No disponible | No disponible | LoRA | Corrección multilingüe (rank 37) |

No se dispone de comparativas cuantitativas frente a otras familias (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias
- Sesgos: no documentados en la model card; al derivar de Qwen4 hereda los sesgos del modelo base.
- Riesgo de alucinación: no evaluado; el autor no publica benchmarks de veracidad.
- Contexto: la longitud máxima no está documentada explícitamente; el ejemplo usa 65536 tokens pero no se garantiza como máximo soportado.
- Idiomas: los metadatos no listan idiomas; la corrección multilingüe está orientada a mitigar fugas, pero no hay evaluación por idioma.
- Licencia: Apache 2.0 permite uso comercial, pero los LoRA fusionados (Baguvics, LPFchan) y el modelo base (ukisai) deben verificarse individualmente por si imponen restricciones adicionales.
- Producción: el requisito de mantener el shard 2 (PLE) en RAM del host implica que sistemas con poca RAM (menos de 32 GB) pueden sufrir swapping; las variantes Q6/Q8 requieren 64 GB+ de RAM para aprovechar el PLE en Q8_0.
- El repositorio ocupa 216,6 GB, lo que exige planificación de almacenamiento.
- La cuantización de expertos a IQ2/IQ3 puede degradar tareas de código y razonamiento; el autor recomienda IQ3_S como mínimo para coding bajo 16 GB.

## Enlaces
- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-UD-Multilingual-Fix-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- GGUF base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- LoRA langleak-fix: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA Multilingual-Fix: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Verificación de fidelidad: `./verification/fidelity_report.json` dentro del repositorio
