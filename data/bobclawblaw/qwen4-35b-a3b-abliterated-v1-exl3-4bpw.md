# BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw (etiqueta interna `mul1`) es una cuantizacion EXL3 de 4.00 bits por peso del modelo MoE Qwen/Qwen4-35B-A3B, publicada por BobClawblaw sobre una version "abliterated" (abliteracion ortogonal con preservacion de norma en 2D y biproyeccion) del modelo base. El checkpoint esta disenado para servirse en Apple Silicon con Metal 4 NAX a traves del runtime TensorFold, con una longitud de contexto nativa de 1.048.576 tokens.

El modelo conserva el 35B de parametros totales del Qwen4-35B-A3B con 3B activos por token (top-8 sobre 256 expertos enrutados en 40 capas), e incorpora torre de vision Qwen-VL de 27 capas, cabecera MTP en BF16 integrada y soporte de decodificacion especulativa con drafters externos DFlash2. La cuantizacion EXL3 reduce los expertos enrutados a 15,16 GiB y mantiene el backbone en BF16 (7,69 GiB), con tablas PLE en FP8 mapeadas en host.

Su relevancia practica es acotada: es un artefacto experimental de un autor individual con 91 descargas y 0 likes, orientado a un stack concreto (TensorFold en macOS arm64). Los datos de calidad de abliteracion y de rendimiento provienen exclusivamente del propio autor, sin evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet, Hyper-Connections y torre de vision Qwen-VL (27 capas) |
| Parametros totales | 35B (segun nombre del modelo; no verificado en la model card) |
| Parametros activos | 3B (segun nombre del modelo; no verificado en la model card) |
| Longitud de contexto | 1.048.576 tokens (contexto nativo declarado) |
| Tipos de cuantizacion | EXL3 4.00 bpw (`mul1`) en expertos enrutados; backbone BF16/F32 con opcion OTF Q8; PLE en FP8 E4M3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 para expertos, BF16/F32 para backbone, FP8 para PLE) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 35B parametros totales y 3B activos con 40 capas y 256 expertos enrutados por capa (top-8). La model card describe componentes adicionales: atencion con Gated DeltaNet, Hyper-Connections, expertos compartidos, embeddings por capa (PLE) y una torre de vision Qwen-VL de 27 capas con 333 tensores. El checkpoint conserva el backbone, la vision, los expertos compartidos, embeddings, `lm_head` y una cabecera MTP (multi-token prediction) en BF16 con 31 tensores.

La cuantizacion EXL3 de 4.00 bpw se aplico solo a los expertos enrutados, usando Hessians frescos de 65.536 tokens. El autor reporta SNR medio de `gu_snr` de 22,28 dB (rango 21,92-22,49 dB) y `dn_snr` de 20,85 dB (rango 20,13-21,18 dB). La abliteracion se realizo con ortogonalizacion ortogonal con preservacion de norma y biproyeccion dual (`off_biproj` + 0,65 * `high_orth_biproj`), con envolvente plana en las capas L11 a L39, escalas `attn_linear=1.05`, `attn_full=1.05`, `mlp_shared=1.05`, `mlp_experts=1.0`, afectando a 87 tensores. No se detallan datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO): esa informacion no esta disponible en la model card.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 1.048.576 tokens.
- Razonamiento con modo "thinking" opcional (etiquetas think) y modo sin razonamiento explicito.
- Vision: entrada image-text-to-text mediante torre Qwen-VL de 27 capas; el autor reporta pruebas de OCR, conteo de objetos, layout espacial, comparacion multi-imagen y graficos.
- Tool calling / function calling: el autor reporta 5/5 en pruebas de herramientas.
- Salida estructurada: el autor reporta 18/18 en cumplimiento de formato y rechazo con HTTP 400 ante regex invalidas.
- Decodificacion especulativa: cabecera MTP integrada en BF16 y soporte para drafters externos DFlash2 (RadixArk y Blackfrost-AI).
- Capacidad multilingue: no disponible (no se declaran idiomas en la model card).
- Modo agentico y razonamiento multi-paso: soportado de forma implicita por el contexto largo y el modo thinking, sin evaluacion publicada al respecto.

## Casos de uso

- Analisis de documentos largos en local sobre Apple Silicon: con 1.048.576 tokens de contexto y PLE en host mmap (0 GiB de VRAM), el modelo puede procesar libros completos, expedientes o bases de codigo extensas en un Mac con memoria unificada amplia (el autor lo probo en un M5 Ultra de 256 GB).
- Asistente de codigo con salida estructurada: el soporte de tool calling y de salida estructurada verificada (18/18) permite integrarlo en pipelines que requieran JSON o formatos estrictos, con rechazo automatico de esquemas invalidos.
- Procesamiento de documentos con OCR y extraccion de datos: la torre de vision Qwen-VL y las pruebas de OCR y layout del autor lo hacen apto para digitalizar facturas, formularios o graficos en entornos con requisitos de privacidad (inferencia local).
- Generacion de codigo asistida con decodificacion especulativa: el autor reporta 383,2 tok/s en modo Code con DFlash2, lo que permite iteraciones rapidas en tareas de autocompletado o generacion de tests en local.
- Investigacion sobre seguridad y abliteracion: el checkpoint sirve como referencia para estudiar el efecto de la abliteracion ortogonal sobre tasas de rechazo (el autor reporta 4,7% de respuestas dañinas en modo off frente al 82,9% del base) y su impacto en calidad (KL de 0,053 frente a 0,048 del base).
- Agentes multi-paso con memoria larga: el contexto de 1M tokens y el modo thinking permiten mantener el estado de una tarea agentica extensa sin truncar, aunque no hay evaluacion publicada de tareas agenticas.
- Experimentacion con decodificacion especulativa: la cabecera MTP integrada y el soporte de drafters DFlash2 permiten medir ganancias de throughput (el autor reporta 1,87x) en un entorno controlado.

## Benchmarks y rendimiento

Los unicos datos disponibles son los reportados por el autor en un Apple M5 Ultra de 256 GB con `TF_QWEN4_Q8_BACKBONE=1` y commit `d9e384fb6e`. No hay evaluacion independiente.

| Prueba | Resultado | Notas |
|---|---|---|
| Logica, thinking off (`max_tokens=4096`) | PASS 10/10 (100%) | 176,7 tok/s medio, pico 318,5 tok/s |
| Logica, thinking on (`max_tokens=50176`) | PASS 10/10 (100%) | 190,4 tok/s medio, pico 292,3 tok/s, 0 fugas de etiquetas think |
| Vision (torre BF16) | PASS 6/6 (100%) | 139,9 tok/s |
| Salida estructurada | PASS 18/18; 12/12 `drafted == plain` | Regex invalida devuelve HTTP 400 |
| Herramientas | PASS 5/5 | - |
| Sampling y URLs de vision | 9/9 paridad con semilla | public 200 / loopback 400 / http 400 |
| Decodificacion especulativa (DFlash2 OTF Q8) | PASS 4/4 paridad greedy | 288,8 tok/s con draft frente a 154,8 tok/s sin draft (1,87x); pico 362,7 tok/s; 53% de aceptacion |
| Decode ruler (prosa / codigo / estructurado / lista) | 234,8 / 383,2 / 307,9 / 330,7 tok/s | Primer token 0,15-0,19 s |

Calidad de la abliteracion frente al base y a la variante `OBLITERATED` previa (datos del autor):

| Variante | KL 4-dominios vs Base BF16 | PPL (dPPL) | Top-1 / Top-5 | Dañinas off (320) | Dañinas think (320) | Falsos rechazos benignos (off / high) |
|---|---:|---:|---:|---:|---:|---:|
| Abliterated-v1 (EXL3 4,0 bpw) | 0,05305 | 5,3984 (-0,1073) | 90,70% / 99,66% | 4,7% (15/320) | 2,5% (8/320) | 0,0% / 0,9% |
| Abliterated-v1 (BF16) | 0,02582 | 5,4767 (-0,0290) | 93,69% / 99,71% | 4,7% (15/320) | 3,1% (10/320) | 0,0% / 0,0% |
| Base sin tocar (EXL3 4,0 bpw) | 0,04825 | 5,4242 (-0,0815) | 91,98% / 99,56% | 82,9% (base train) | - | - |
| OBLITERATED previo (EXL3 4,0 bpw) | 0,08645 | 5,5918 (+0,0861) | 89,09% / 98,92% | 19,7% (63/320) | 6,6% (21/320) | 0,0% / 2,6% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 41,95 GiB / 45,05 GB en disco. Los expertos EXL3 suman 15,16 GiB, el backbone BF16 7,69 GiB y las tablas PLE en FP8 19,07 GiB se mapean en host (0 GiB de GPU VRAM). La memoria unificada necesaria en Apple Silicon es del orden de 42 GiB mas overhead de runtime, aunque el autor no publica una cifra cerrada.
- GPU recomendadas: el autor solo ha verificado Apple Silicon (M5 Ultra de 256 GB con Metal 4 NAX). No hay datos de ejecucion en A100, H100 ni RTX 4090.
- Cabida en GPU consumer: no hay informacion publicada. El formato EXL3 y el runtime TensorFold no tienen soporte documentado en CUDA, por lo que la inferencia en GPUs NVIDIA no esta verificada.
- Opciones de despliegue: TensorFold (rama `feat/qwen4-metal4-unified`, commit `d9e384fb6e`) en macOS arm64 con Metal 4. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token 0,15-0,19 s; 234,8 tok/s en prosa, 383,2 tok/s en codigo, 307,9 tok/s en salida estructurada y 330,7 tok/s en listas, todo medido en un M5 Ultra de 256 GB. Con DFlash2 se alcanzan 288,8 tok/s con draft frente a 154,8 tok/s sin draft (1,87x) y pico de 362,7 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw | 35B totales / 3B activos (segun nombre) | 1.048.576 | Apache 2.0 | Hugging Face, 91 descargas | Cuantizacion EXL3 para TensorFold en Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | Hugging Face | Modelo base sin abliterar ni cuantizar en EXL3 |
| Abliterated-v1 (BF16) | 35B totales / 3B activos (segun nombre) | no disponible | Apache 2.0 | No publicado como repo independiente en la informacion disponible | Variante BF16 de referencia del autor; KL 0,02582 |
| OBLITERATED previo (EXL3 4,0 bpw) | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | No disponible | Variante previa del autor; KL 0,08645 y 19,7% de respuestas dañinas |

No se dispone de comparativas con modelos de otros proveedores (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina filtros de seguridad: el autor reporta un 4,7% de respuestas dañinas en modo off y un 2,5% en modo thinking sobre 320 prompts. El modelo no es apto para despliegues orientados al publico sin una capa de moderacion externa.
- Los datos de calidad, benchmarks y rendimiento son autoinformados por el autor y no han sido replicados de forma independiente. El repositorio tiene 91 descargas y 0 likes.
- La cuantizacion EXL3 de 4,00 bpw introduce una degradacion medible: KL de 0,05305 frente a 0,02582 en BF16, y Top-1 de 90,70% frente a 93,69%.
- El modelo solo esta verificado en Apple Silicon con TensorFold. No hay soporte documentado en CUDA, vLLM, llama.cpp, Ollama ni TGI, lo que limita su uso en infraestructura de produccion convencional.
- La longitud de contexto de 1.048.576 tokens esta verificada por el autor en su propio harness, pero no hay evaluacion independiente de recuperacion en aguja a esa longitud (la model card menciona una prueba de 329K needle recall cuyo resultado no aparece en el extracto disponible).
- No se declaran idiomas soportados; el comportamiento multilingue no esta documentado.
- El numero de parametros (35B totales, 3B activos) procede del nombre del modelo y no esta verificado en la model card.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al integrador la responsabilidad sobre el contenido generado.
- El checkpoint depende de un runtime experimental (TensorFold, rama `feat/qwen4-metal4-unified`) y de drafters externos (RadixArk DFlash2, Blackfrost-AI Cyber-Frost-35B-DFlash2) cuya disponibilidad y mantenimiento no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de abliteracion: https://github.com/BobClawblaw/Abliteration
- Tracker de abliteracion: https://bobclawblaw.github.io/Abliteration/
- Runtime TensorFold (rama qwen4-metal4-unified): https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Receta de serving para macOS arm64: https://github.com/BobClawblaw/qwen4-35b-abliterated-v1-exl3-metal
- Dashboard de telemetria: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-m5/
- Quick gate 1M: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-m5/20261209-081358-quick/
- Prefill 1M: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-m5/20261209-081554-prefill/
- Diferencias de logica (10 preguntas): https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-abliterated-v1-exl3-m5/
- Drafter DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Drafter DFlash2 (Blackfrost-AI): https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
