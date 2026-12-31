# mur3ai/DeepSeek-V4.1-Flash-1214-E8-CUDA

## Resumen

DeepSeek-V4.1-Flash-1214-E8-CUDA es una cuantización extrema del modelo MoE DeepSeek-V4.1-Flash-1214 (760B parámetros) publicada por el usuario mur3ai. El autor aplica compresión Block-FWHT combinada con cuantización sobre la retícula esférica de 8 dimensiones E8 a los pesos de los expertos MoE, manteniendo el backbone original (atención MLA, indexer, shared experts, hyper-connections, embeddings y LM head) en FP8/BF16 sin pérdida.

El modelo está diseñado para ejecutarse mediante el runtime CUDA NVRTC sin `nvcc` del repositorio `smurz/deepseek-v4.1-e8-cuda`, pensado para despliegues multi-GPU modestos. Según la model card, es capaz de correr un modelo de 760B parámetros sobre 8 × RTX A4000 de 16 GB sin NVLink a velocidades de 18-24 tok/s con decodificación especulativa.

Su relevancia radica en demostrar que un modelo de este tamaño puede ejecutarse en hardware profesional de gama media (80-128 GB de VRAM agregada) mediante cuantización de 2.1 bits y 1.56 bits por peso en los expertos, con dos pistas de compresión seleccionables y una calidad medida en WikiText-2 PPL de 6.16 (2-bit) y 9.33 (1.56-bit).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (según tags del repositorio, derivada de DeepSeek-V4.1-Flash) |
| Parametros totales | 760B (modelo base); parámetros activos no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la demo usa `--max-seq-len 1024`) |
| Tipos de cuantizacion | E8S 2.125 bpp (Track 1) y E8S-H8 Lloyd-Max 1.5625 bpp (Track 2); backbone en FP8/BF16/FP32; Engram a 1.0625 bits |
| Idiomas soportados | en, ru, zh, multilingüe |
| Licencia | MIT (modelo base también MIT) |
| Formato de pesos | Safetensors y ficheros binarios propios (`engram_L*.bin`, `moe_e8_*`) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 sigue un patrón MoE con atención MLA (multi-head latent attention) e indexer, shared experts, hyper-connections, embeddings y LM head. La cuantización de mur3ai no reentrena ni modifica esos componentes: los conserva en `backbone_parts/` en precisión original (10.25 GB, FP8/BF16/FP32). Sobre esa base, aplica transformada rápida Walsh-Hadamard por bloques (Block-FWHT) y cuantización en la retícula E8 sobre las matrices de los expertos de 40 capas MoE.

Además, el repo incorpora tablas de memoria Engram de 768M filas cuantizadas a 1.0625 bits sobre la esfera E8 (26.43 GB, en formato `mmap`), y una cabeza especulativa DSpark/MTP de 3 capas a 2 bits (3.61 GB) que permite decodificación especulativa. La pista de 2 bits usa cuantización E8S (`rel_err=0.295`); la pista de 1.56 bits usa E8S-H8 con cuantización de Lloyd-Max y un codebook de 256 entradas de 8 componentes.

No consta información sobre los datos de entrenamiento ni sobre el procedimiento de ajuste del modelo base (RLHF, DPO, etc.); la cuantización en sí se ha realizado sin reentrenamiento mencionado en la model card.

## Capacidades

- Generación de texto conversacional y completado en pipeline `text-generation`.
- Multilingüe según tags: inglés, ruso, chino y otros idiomas.
- Decodificación especulativa mediante cabeza MTP/DSpark de 3 capas con verificación `3/3` en CUDA Graphs.
- Soporte de `chat_template.jinja`, `tokenizer.json` y `encoding/encoding.py` para plantillas de conversación.
- Ejemplos proporcionados por el autor: explicación conceptual (retícula E8), generación de código (quicksort en Python con prompt en ruso), matemáticas paso a paso y recuperación factual (Viazovska 2016/2022).
- Tool calling, capacidades de agente, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Evaluación de modelos de 700B+ en infraestructura multi-GPU sin NVLink: la cuantización E8 permite distribuir el modelo en 8 × 16 GB con intercambio NUMA PCIe (Track 1) o todo en VRAM (Track 2), útil para laboratorios con estaciones de trabajo de gama profesional.
- Investigación sobre cuantización post-entrenamiento: las dos pistas publicadas (2.125 bpp y 1.5625 bpp) permiten comparar el impacto de Lloyd-Max frente a E8S puro sobre la misma base y con el mismo runtime, con métricas WikiText-2 PPL 6.16 vs 9.33.
- Despliegue experimental de chat multilingüe en entornos controlados: plantilla de chat disponible y soporte en, ru y zh, suficiente para pruebas de conversación en investigación.
- Generación de código y matemáticas asistida en demos técnicas: el autor reporta 19 tok/s en prompts de Python (quicksort) y 18.9 tok/s en problemas matemáticos en Track 1, con muestra de calidad (`acc 3.79/6` y `3.81/6`).
- Banco de pruebas para decodificación especulativa con MTP: la cabeza DSpark/MTP de 3 capas integrada en el repo permite medir speedups en entornos con CUDA Graphs y SHM BF16 AllReduce/NCCL.
- Evaluación de recuperación factual en modelos cuantizados a precisiones sub-2-bit: el benchmark de Viazovska 2016/2022 sirve para monitorizar el olvido de hechos tras la cuantización.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 8 × RTX A4000 16 GB (greedy, `temp=0`, CUDA Graphs + SHM BF16 AllReduce):

| Prompt | Track 1 (2-bit, PPL 6.16) | Track 2 (1.56-bit, PPL 9.33) |
|---|---:|---:|
| Explicación E8 Lattice (EN) | 9.37 tok/s (acc 2.13/6) | 11.60 tok/s (acc 2.05/6) |
| Quicksort en Python (RU) | 19.17 tok/s (acc 3.79/6) | 23.84 tok/s (acc 4.08/6) |
| Problema de matemáticas paso a paso (Moscú) | 18.90 tok/s (acc 3.81/6) | 23.39 tok/s (acc 4.05/6) |
| Recuperación factual Viazovska 2016/2022 | 18.07 tok/s (acc 3.60/6) | 20.77 tok/s (acc 3.55/6) |

Métricas de la model card para las dos pistas:

| Métrica | Track 1 | Track 2 |
|---|---:|---:|
| Cuantización MoE | E8S 2.125 bpp (`rel_err=0.295`) | E8S-H8 Lloyd-Max 1.5625 bpp (`rel_err=0.408`) |
| Descarga total | 184.68 GB | 146.46 GB |
| VRAM en GPU0 | 15.56 GB (28/40 capas en VRAM + 12 PCIe) | 16.19 GB (40/40 capas en VRAM) |
| WikiText-2 PPL (4088 tok) | 6.1568 | 9.3288 |
| Velocidad reportada | 9.4-19.2 tok/s | 11.6-23.8 tok/s |
| Arranque | 49.3 s | 25.0 s |

Además, el PPL de WikiText-2 se cita en la cabecera del README como 6.16 y 9.33 respectivamente. No hay resultados MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM agregada mínima: 8 × 16 GB (~128 GB) en GPUs CUDA; Track 1 usa 28/40 capas en VRAM y el resto por PCIe NUMA, Track 2 usa 40/40 en VRAM.
- GPU recomendadas según la model card: 8 × RTX A4000 16 GB. No se mencionan A100, H100 ni otras GPU; el requisito explícito es disponer de 8 × 16 GB o más con CUDA.
- Cabe en consumer GPU: no; ninguna GPU consumer individual dispone de la VRAM necesaria para un modelo de 146-185 GB descargados.
- Opciones de despliegue: únicamente el runtime NVRTC CUDA `smurz/deepseek-v4.1-e8-cuda` (zero-`nvcc`), lanzado con `torchrun --nproc_per_node=8 run_ds_e8.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9.4-19.2 tok/s (Track 1) y 11.6-23.8 tok/s (Track 2) según prompt; arranque 49.3 s y 25.0 s respectivamente.
- Recomendación del autor de calentar en RAM host los ficheros `mmap` de Engram (26.1 GB).

## Comparativa con modelos similares

No se dispone de alternativas cuantizadas comparables documentadas en la información proporcionada. El propio repo publica dos pistas que sirven de comparación interna:

| Aspecto | Track 1 (2-bit) | Track 2 (1.56-bit) |
|---|---|---|
| Cuantización MoE | E8S 2.125 bpp | E8S-H8 Lloyd-Max 1.5625 bpp |
| Descarga | 184.68 GB | 146.46 GB |
| PPL WikiText-2 | 6.16 | 9.33 |
| Velocidad (rango) | 9.4-19.2 tok/s | 11.6-23.8 tok/s |
| VRAM capas MoE en GPU | 28/40 | 40/40 |

Frente al modelo base sin cuantizar (DeepSeek-V4.1-Flash-1214, 760B), la ventaja es ejecutable en 128 GB agregados de VRAM, pero no se dispone de sus cifras de calidad o rendimiento para una comparación numérica directa.

## Limitaciones y advertencias

- Repositorio sin descargas ni "likes" en el momento de la consulta; es un artefacto de autor individual (`mur3ai`), no una publicación oficial de DeepSeek.
- Pérdida de calidad medible: la cuantización 1.56-bit degrada la PPL de WikiText-2 de 6.16 a 9.33 (empeora más de un 50 %), con impacto esperable en tareas de recuperación factual y generación precisa.
- La cuantización 2-bit usa intercambio PCIe no-NVLink (12 de 40 capas fuera de VRAM), lo que introduce latencia variable y puede degradar el throughput en función de la topología NUMA.
- Solo se recomienda su ejecución con el runtime propietario del autor; no hay integración establecida con vLLM, llama.cpp, Ollama ni TGI.
- La ventana de contexto efectiva no se especifica; la demo usa `--max-seq-len 1024`, lo que impide validar comportamientos de contexto largo.
- Los benchmarks publicados son de autorreporte, con `acc x/6` sobre cuatro prompts, no con suites estándar (MMLU, HumanEval, GSM8K); la muestra es muy pequeña.
- Riesgo de alucinación incrementado en cuantizaciones sub-2-bit; los tests de Viazovska muestran precisión de 3.55-3.60 sobre 6.
- Licencia MIT heredada del modelo base, sin restricciones comerciales declaradas, pero la cuantización añade dependencias de código propias del runtime del autor.
- Se necesita descomprimir/clonar el repo completo (290.8 GB) o realizar descargas selectivas; errores de exclusión pueden dejar ficheros incoherentes.
- No hay información disponible sobre sesgos, cobertura de idiomas real (tags solo en/ru/zh/multilingual) ni sobre seguridad en generación de código.

## Enlaces

- Hugging Face: https://huggingface.co/mur3ai/DeepSeek-V4.1-Flash-1214-E8-CUDA
- Modelo base en Hugging Face: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime CUDA (NVRTC, zero-`nvcc`): https://github.com/smurz/deepseek-v4.1-e8-cuda
