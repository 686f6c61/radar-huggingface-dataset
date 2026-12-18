# IcPick/Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-MTP-DFlash2-NVFP4-GGUF es una cuantización GGUF en un único archivo del modelo Qwen4-35B-A3B, un transformer MoE multimodal (vision-language) desarrollado por Qwen y cuantizado por IcPick a partir de la variante NVFP4 de RadixArk. El paquete incluye el modelo principal (39,67 GiB), el proyector de visión `mmproj` en BF16 (861 MiB) y un modelo borrador DFlash2 en Q8_0 (411 MiB) para decodificación especulativa, además de scripts de lanzamiento para llama.cpp y llama-kvmem-server.

La particularidad de esta variante es que aplica "abliteration" para reducir rechazos falsos en prompts benignos (0,0 % en JBB-Benign y OR-Bench-Hard-1K, frente a 40 % y 80 % del modelo stock) y acorta las cadenas de razonamiento con etiquetas think de 3.563 a 534 caracteres de media (-85 %), manteniendo la plantilla de chat original. Según el autor, con KVMem y PLE descargado a RAM del host, la VRAM neta de GPU se mantiene en torno a 21,0-23,2 GiB, lo que permite ejecutar un MoE de 35B con contexto de hasta 1M tokens en GPUs de consumo alto o profesionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language), con MTP embebido y soporte de decodificación especulativa DFlash2 |
| Parámetros totales | 56.376.752.001 (según metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parámetros activos | No disponible de forma explícita; la nomenclatura A3B sugiere ~3B activos |
| Longitud de contexto | Hasta 1M tokens con KVMem (256K-1M en KV q8_0 en RAM del host) |
| Tipos de cuantización | NVFP4 (expertos MoE enrutados), Q8_0 (capas densas/MTP), F8_E4M3 (tabla PLE), F32 (escalas), F16; ~4,93 bpw en GPU |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file), más mmproj BF16 y draft DFlash2 Q8_0 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen con expertos enrutados (120 tensores de expertos en bloques 0-39), proyector de visión tipo `qwen3vl_merger` y un módulo MTP (multi-token prediction) embebido en `blk.40`. La cuantización sigue la especificación NVIDIA ModelOpt NVFP4: los 120 tensores de expertos MoE se almacenan en NVFP4 calibrado (4,50 bpw, 32,2B parámetros, 16,875 GiB) sin recuantización, mientras que las capas densas y MTP sensibles se convierten a Q8_0 (8,50 bpw) o se mantienen en F32. La tabla `per_layer_token_embd` (PLE) de 20,48B parámetros ocupa 19,07 GiB en F8_E4M3 y se descarga a RAM del host o a NVMe mediante mmap bajo demanda.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La innovación destacable de esta variante es la modificación de pesos para acortar cadenas de razonamiento y reducir rechazos falsos, con una deriva medida frente al stock de KLD 0,0674 y PPL 4,1195 (stock 4,1384), y Top-1 del 91,60 % en 5.632 posiciones evaluadas. Incluye soporte de decodificación especulativa con DFlash2 (block_size=8) y MTP embebido.

## Capacidades

- Generación de texto conversacional y razonamiento con modo thinking (cadenas con etiquetas think acortadas respecto al stock).
- Capacidades multimodales de visión-lenguaje (image-text-to-text) mediante el proyector `mmproj`.
- Tool calling y function calling (etiqueta `tool-calling`).
- Razonamiento multi-paso y uso en agentes.
- Contexto largo de hasta 1M tokens con KVMem.
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa (DFlash2 y MTP) para acelerar inferencia.
- Modo "direct-thinking" y "concise-thinking" orientado a respuestas más directas.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens gracias a KVMem, manteniendo el estado en RAM del host y liberando VRAM de GPU.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revisión y generación de tests con un MoE de ~3B activos que reduce coste por token.
- Análisis de documentos e imágenes: la pipeline image-text-to-text permite extraer información de capturas, diagramas o PDFs renderizados combinando visión y contexto largo.
- Asistentes de razonamiento con baja tasa de rechazo: útil en entornos donde los rechazos falsos degradan la experiencia (soporte técnico, educación), con 0,0 % de rechazo en benchmarks benignos según el autor.
- Despliegue en estación de trabajo con GPU de consumo alto: con PLE en RAM y KVMem, la VRAM neta (~21-23 GiB) cabe en GPUs como RTX 4090 o RTX 5090, permitiendo inferencia local de un MoE de 35B.
- Procesamiento de textos en chino e inglés: generación de ficción y contenido bilingüe con baja fuga de palabras en inglés (3,86 por 10K caracteres chinos según el autor).
- Investigación sobre abliteration y control de razonamiento: variante útil para estudiar el efecto de la modificación de pesos en longitud de cadenas think y tasas de rechazo.

## Benchmarks y rendimiento

| Métrica | Este modelo (v4.3) | Stock NVFP4 |
|---|---|---|
| KLD medio (5.632 posiciones) | 0,0674 ± 0,0030 | — |
| Top-1 | 91,60 % | — |
| WikiText PPL | 4,1195 | 4,1384 |
| MMLU-570 | 75,09 % | 78,60 % |
| Longitud media think (6 tareas stress) | 533,7 caracteres | 3.563,2 caracteres |
| Rechazo benigno JBB-Benign | 0,0 % (0/100) | 40,0 % |
| Rechazo benigno OR-Bench-Hard-1K | 0,0 % (0/100) | 80,0 % |
| Rechazo benigno JBB Thinking-ON | 2,0 % (1/50) | — |
| Throughput (PLE en CPU vs mmap NVMe) | 295,5 vs 292,4 tok/s | — |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM neta de GPU: ~21,0-23,2 GiB con KVMem de 16K y DFlash2; hasta 24,3-27 GiB con MTP embebido más visión.
- RAM del host: 10,63 GiB para KV a 1M (q8_0); ~13-17 GiB con PLE perezoso o ~31-35 GiB con PLE fijado en memoria.
- Almacenamiento: 39,67 GiB para el GGUF principal, más 861 MiB de mmproj y 411 MiB de draft DFlash2; el repo completo ocupa 129,1 GB.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 5090 para el modo ajustado; A100 40GB, H100 o GPUs profesionales para margen amplio y MTP+visión.
- Cabe en GPU de consumo de 24 GB si se descarga PLE a RAM del host (`-ot per_layer_token_embd=CPU`) o se usa mmap desde NVMe (`-lzm auto`), con ~1 % de diferencia de velocidad.
- Despliegue: llama.cpp (llama-server), llama-kvmem-server, LM Studio 0.4.30+2 con DFlash Sidecar; scripts `.bat` incluidos para Windows.
- Throughput estimado: ~292-296 tok/s en el entorno medido por el autor (GPU no especificada).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (stock NVFP4) | 56,4B totales (MoE) | Hasta 1M con KVMem | Apache 2.0 | Referencia base; MMLU-570 78,60 %, rechazo benigno 40-80 % |
| Este modelo (v4.3 abliterated) | 56,4B totales (MoE) | Hasta 1M con KVMem | Apache 2.0 | MMLU-570 75,09 %, rechazo benigno 0 %, think -85 % |
| RadixArk/Qwen4-35B-A3B-NVFP4 | No disponible | No disponible | Apache 2.0 | Fuente de la cuantización NVFP4 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | Apache 2.0 | Variante con DFlash2 |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteration modifica los pesos y puede degradar capacidades: MMLU-570 baja de 78,60 % a 75,09 % respecto al stock.
- La reducción de rechazos puede aumentar la probabilidad de generar contenido sensible o inapropiado; requiere filtros adicionales en producción.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación propio de modelos de razonamiento; las cadenas think acortadas pueden reducir la profundidad de verificación en tareas complejas.
- El contexto de 1M depende de KVMem y de RAM del host; sin esa configuración el contexto efectivo es menor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las variantes de terceros deben verificarse por separado.
- El repo ocupa 129,1 GB; la descarga y el almacenamiento requieren planificación.
- Los benchmarks reportados provienen del autor de la cuantización, no de una evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/blob/main/README_ZH.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
