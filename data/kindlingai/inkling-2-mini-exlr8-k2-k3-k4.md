# kindlingai/inkling-2-mini-exlr8-k2-k3-k4

## Resumen

Inkling-2-Mini exlr8 (K2/K3/K4) es una cuantización del modelo multimodal thinkingmachines/Inkling-2-Mini publicada por kindlingai en el formato propietario exlr8 v2. El modelo base es un transformer con arquitectura MoE "looped": 24 capas físicas expandidas a 48 virtuales mediante la repetición del bloque central (`loop_core`, capas 6-17) tres veces, con 128 expertos enrutados por capa y routing top-8. Está diseñado para entrada image-text-to-text, con una ventana de contexto nativa de 1.048.576 tokens.

La cuantización almacena los expertos enrutados de las 24 capas físicas en tres anchuras trellis simultáneas (K2, K3 y K4) usando el codebook `pmcgx`, y la anchura de servicio se elige en tiempo de carga mediante `--variant`. Los pesos densos, de atención, router y vocabulario se mantienen en BF16 sin cuantizar. Se incluye un drafter especulativo DFlash de 279 MB para decodificación especulativa.

Su relevancia práctica radica en que permite servir un MoE multimodal de contexto millón en hardware consumer o de estación de trabajo: 1× DGX Spark (memoria unificada) o 1× RTX 5090 de 32 GB, con imágenes de dispositivo de entre 12,6 y 18,7 GB según la variante elegida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con arquitectura looped (24 capas físicas expandidas a 48 virtuales) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (top-8 de 128 expertos enrutados por capa) |
| Longitud de contexto | 1.048.576 tokens nativos; ventana deslizante de 1.024 tokens en capas locales y atención completa en capas globales 5, 11, 17 y 23 |
| Tipos de cuantización | Trellis K2/K3/K4 (2,00 / 2,25 / 2,50 / 3,00 / 3,25 / 4,00 bits por peso enrutado) con codebook `pmcgx` y redondeo obligatorio a FP8 E4M3; pesos densos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato exlr8 v2, librería `trellis`) |

## Arquitectura y entrenamiento

El modelo base `Inkling2LoopForConditionalGeneration` es un MoE con arquitectura looped: las capas 0-5 forman el `prelude`, las capas 6-17 constituyen el `loop_core` que se ejecuta en tres pasadas consecutivas, y las capas 18-23 forman la `coda`. Cada capa contiene 128 expertos enrutados con routing top-8, tamaño oculto 2.304, tamaño intermedio de experto 1.152 y 24 cabezas de consulta frente a 8 de clave-valor con `head_dim=128`. La atención alterna entre ventana deslizante local de 1.024 tokens y atención completa en las capas globales 5, 11, 17 y 23.

Esta publicación no entrena el modelo: es una cuantización. Los expertos enrutados se codifican en trellis K2/K3/K4 con el codebook `pmcgx` y escalas refinadas mediante KL de logits de extremo a extremo (sin bytes adicionales). Un requisito crítico de formato es que el loader debe redondear cada valor producido por el codebook trellis a FP8 E4M3 (redondeo al par más cercano, saturante) antes de aplicar los vectores laterales; el codificador solo buscó sobre valores ya redondeados a E4M3, por lo que un decodificador EXL3 estándar o cualquier decodificador que omita el redondeo lee pesos mediblemente peores de los mismos bytes. Se incluye un drafter especulativo DFlash de 279 MB que el motor `gr8` descubre automáticamente (`--mtp 7`, con paridad greedy exacta 8/8 verificada frente a `--mtp 0` en DGX Spark y RTX 5090).

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text (pipeline `image-text-to-text`).
- Razonamiento y matemáticas: la evaluación de 1.362 tareas reportada por el autor cubre coding, math y ciencia de nivel de posgrado (GPQA).
- Generación de código, con rendimiento medido en tok/s en modo Code.
- Modo thinking: las recetas reportan throughput con "Thinking-ON" (`C=6`, `C=4`).
- Decodificación especulativa mediante el drafter DFlash incluido.
- Atención con ventana deslizante y capas globales para contexto largo de hasta 1.048.576 tokens.
- Soporte de tensor parallel (`TP=1` en las recetas publicadas) y despliegue en memoria unificada (GB10) y GPU Blackwell.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal de contexto largo en estación de trabajo: con 1.048.576 tokens de contexto nativo y una imagen de dispositivo de 16,43 GB en `bit325`, el modelo puede mantener conversaciones multi-turno sobre documentos extensos con imágenes intercaladas en una única RTX 5090 de 32 GB o un DGX Spark.
- Generación de código en producción: la variante `bit225` alcanza 133,5 tok/s en modo Code sobre DGX Spark y 354,4 tok/s sobre RTX 5090, lo que permite integrarla en pipelines de completado de código o revisión de PRs con latencia interactiva.
- Razonamiento científico de posgrado: para tareas tipo GPQA la documentación recomienda explícitamente la variante `k4` (4 bits, imagen de 18,72 GB), que reduce el KL un 27,4 % frente a NVFP4 oficial y empata estadísticamente con W4A4 oficial en 1.362 tareas (93,54 %, McNemar exacto p=0,6655).
- Servicio multi-stream con caché KV amplia: en `bit325` sobre DGX Spark se reporta un pool KV de 1,18M tokens con 8 streams concurrentes (144K × 8); sobre RTX 5090, 262K tokens con 4 streams (64K × 4) o 303K en single-stream.
- Despliegue en hardware de memoria unificada: el formato está construido específicamente para NVIDIA GB10 (DGX Spark, ASUS GX10), lo que permite ejecutar un MoE multimodal de contexto millón sin GPU de datacenter.
- Evaluación comparativa de cuantizaciones: al exponer K2/K3/K4 seleccionables en tiempo de carga con `--variant`, el mismo repositorio sirve para medir el compromiso calidad/latencia/huella de memoria en un entorno de investigación.
- Procesamiento de imágenes y texto conversacional: el pipeline `image-text-to-text` y la etiqueta `conversational` lo sitúan para tareas de descripción, extracción y diálogo sobre imágenes dentro de un flujo de chat.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (evaluación de 1.362 tareas y métricas de KL):

| Variante | bpw enrutado | Imagen de dispositivo | KL medio | Notas de rendimiento |
|---|---:|---:|---:|---|
| `k4` | 4,00 | 18,72 GB | -27,4 % vs NVFP4 oficial | Empata con W4A4 oficial: 93,54 %, McNemar exacto p=0,6655 |
| `bit325` (por defecto) | 3,25 | 16,43 GB | no disponible | Casi idéntico a 4 bits en coding y math; diferencia en GPQA |
| `bit250` | 2,50 | 14,13 GB | 0,030018 | — |
| `qh225` | 2,25 | 13,4 GB | 0,031172 | Top-1 93,65 %, PPL 5,3853 |
| `bit225` | 2,25 | 13,37 GB | 0,041282 (-21,3 % vs `k2`) | 133,5 Code / 228,2 `C=6` tok/s en DGX Spark; 354,4 Code / 768,3 `C=4` / 528,1 `C=6` Thinking-ON tok/s en RTX 5090 |
| `k2` | 2,00 | 12,60 GB | no disponible | Huella mínima |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM / memoria de dispositivo estimada: 12,60 GB (`k2`), 13,37 GB (`bit225`), 13,4 GB (`qh225`), 14,13 GB (`bit250`), 16,43 GB (`bit325`), 18,72 GB (`k4`). Estas cifras incluyen los pesos densos en BF16 y el drafter DFlash; hay que añadir la caché KV.
- Capacidad de caché KV reportada: en `bit325` sobre 1× DGX Spark, pool de 1,18M tokens con 8 streams concurrentes (144K × 8); sobre 1× RTX 5090 (32 GB), pool de 262K tokens con 4 streams (64K × 4) o 303K en single-stream.
- GPU recomendadas: NVIDIA GB10 (DGX Spark, ASUS GX10) y NVIDIA RTX 5090 de 32 GB. Son los dos únicos objetivos validados en las recetas publicadas.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB, con todas las variantes publicadas.
- Opciones de despliegue: motor CUDA nativo de exlr8 `kindlingai/gr8` (rama `main`, commit `6b874803` o posterior, PR #615; kernel `g6m4_ink2`, `TP=1`), con prefill MXFP8 en Blackwell, atención rápida, selección de anchura en carga (`--variant`) y descubrimiento automático del drafter DFlash (`--mtp 7`). También se menciona carga del manifiesto consolidado `qh225` en `tesserax` mediante `--manifest qh225`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 133,5 tok/s (Code) y 228,2 tok/s (`C=6`) en 1× DGX Spark con `bit225`; 354,4 tok/s (Code), 768,3 tok/s (`C=4`) y 528,1 tok/s (`C=6`, Thinking-ON) en 1× RTX 5090 con `bit225`. No se reportan cifras para el resto de variantes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini exlr8 (esta ficha) | no disponible (MoE 128 expertos, top-8) | 1.048.576 tokens | 93,54 % en 1.362 tareas (`k4`); 0,041282 KL medio (`bit225`) | Apache 2.0 | Hugging Face, formato exlr8, motor `gr8` |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | 1.048.576 tokens | no disponible | no disponible | Hugging Face |
| kindlingai/glm-5.3-exlr8-k2-k3-k4 | no disponible | no disponible | no disponible | no disponible | Hugging Face, mismo formato exlr8 |
| kindlingai/Qwen3.8-Flash-Next-exlr8 | no disponible | no disponible | no disponible | no disponible | Hugging Face, mismo formato exlr8 |

La comparativa con alternativas de la misma categoría (MoE multimodal de contexto largo) no está disponible en la información proporcionada; los dos modelos exlr8 citados comparten formato y loader, pero no se aportan datos de parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- El formato exige redondeo a FP8 E4M3 (redondeo al par más cercano, saturante) de cada valor producido por el codebook trellis antes de aplicar los vectores laterales. Un decodificador EXL3 estándar o cualquier decodificador que omita ese redondeo lee pesos mediblemente peores de los mismos bytes.
- Todas las capas usan el codebook `pmcgx`; no hay compatibilidad declarada con otros codebooks.
- La variante por defecto `bit325` tiene un rendimiento casi idéntico a 4 bits en coding y math, pero presenta diferencias en ciencia de nivel de posgrado (GPQA); para ese caso se recomienda `k4`.
- El despliegue validado se limita al motor `kindlingai/gr8` (y carga del manifiesto `qh225` en `tesserax`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Las recetas publicadas asumen `TP=1` y hardware GB10 o RTX 5090 de 32 GB; el comportamiento en otras GPU no está documentado.
- El rendimiento reportado (KL, porcentajes de acierto, tok/s) proviene del autor del modelo y no de una evaluación independiente.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del modelo base `thinkingmachines/Inkling-2-Mini`, cuya licencia no figura en la información disponible.
- El repositorio ocupa 34,4 GB porque almacena las tres anchuras trellis (K2, K3 y K4) simultáneamente; la imagen de dispositivo en ejecución es menor, pero el almacenamiento necesario es mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/inkling-2-mini-exlr8-k2-k3-k4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Motor exlr8 `gr8`: https://github.com/kindlingai/gr8
- Especificación del formato exlr8 (FORMAT.md): https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Recetas de Inkling-2-Mini: https://github.com/kindlingai/recipes/tree/main/inkling-2-mini
- Receta standalone 1× DGX Spark: https://github.com/kindlingai/inkling-2-mini-exlr8-1x-spark
- Receta standalone 1× RTX 5090: https://github.com/kindlingai/inkling-2-mini-exlr8-rtx5090
- Modelo con formato compartido (GLM-5.3): https://huggingface.co/kindlingai/glm-5.3-exlr8-k2-k3-k4
- Modelo con formato compartido (Qwen3.8-Flash-Next): https://huggingface.co/kindlingai/Qwen3.8-Flash-Next-exlr8
