# IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF es una cuantización GGUF en un único archivo del modelo MoE Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario IcPick. Se ha construido a partir de `RadixArk/Qwen4-35B-A3B-NVFP4` (v4.3) y conserva los expertos enrutados en NVFP4 de ModelOpt, la tabla PLE en F8_E4M3, el proyector de visión (`mmproj`) y el MTP embebido, además de aplicar una modificación de pesos orientada a acortar las cadenas de razonamiento (etiquetas think) y reducir rechazos falsos en prompts benignos en inglés y chino.

El modelo base es un transformer MoE con 35B parámetros totales y aproximadamente 3B activos por token, con una ventana de contexto anunciada de hasta 1M tokens mediante KVMem y decodificación especulativa DFlash2. La versión publicada ocupa 39,67 GiB en disco (4,93 bpw en la parte residente en GPU) y está pensada para ejecutarse en llama.cpp y LM Studio con offload de la tabla PLE a RAM del host, lo que reduce el VRAM neto de GPU a unos 21,0–23,2 GiB.

Es relevante porque combina tres cosas poco habituales en un mismo artefacto: cuantización NVFP4 nativa de NVIDIA para los expertos MoE, soporte multimodal (visión-lenguaje) y una variante "abliterated" que elimina parte de los mecanismos de rechazo del modelo original, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con MTP embebido y soporte de decodificación especulativa DFlash2 |
| Parametros totales | 56.376.752.001 (metadatos del Hub); 35B nominales en el modelo base |
| Parametros activos | ~3B (MoE, según nomenclatura A3B) |
| Longitud de contexto | Hasta 1M tokens con KVMem (256K–1M en `q8_0` KV en RAM del host); ventana nativa no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (denso/MTP), F8_E4M3 (PLE), F32, F16, BF16 (mmproj) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file) + mmproj BF16 + draft DFlash2 Q8_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos por token. La cuantización publicada mantiene los 120 tensores de expertos enrutados (bloques `blk.0–39`) en NVFP4 calibrado con ModelOpt (4,50 bpw, sin recuantización), convierte las capas densas y MTP críticas directamente de BF16 a Q8_0 (8,50 bpw) o las deja en F32, y mantiene la tabla `per_layer_token_embd` (PLE) en F8_E4M3 con 20.480B parámetros y 19,074 GiB, que se descarga a RAM del host o a NVMe bajo demanda.

La modificación "Direct" ajusta los pesos para acortar las cadenas de razonamiento: la media de longitud dentro de etiquetas think en una batería de estrés de 6 tareas técnicas baja de 3.563,2 caracteres (stock) a 533,7 caracteres (-85,0%), y en JBB-Benign con Thinking-ON de 1.813 a 1.102 caracteres (-39,2%). También reduce los rechazos falsos benignos a 0,0% en JBB-Benign y OR-Bench-Hard-1K. La deriva frente al modelo stock NVFP4 es de KLD 0,0674 ± 0,0030, Top-1 91,60% y WikiText PPL 4,1195 (stock 4,1384). No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento directo y conciso (etiquetas think acortadas).
- Razonamiento multi-paso y cadenas de pensamiento con bajas tasas de fuga de etiquetas (0 fugas reportadas en la batería de estrés).
- Soporte de tool calling / function calling.
- Capacidades multimodales de visión-lenguaje mediante el proyector `mmproj` BF16 (pipeline image-text-to-text).
- Decodificación especulativa con DFlash2 (modelo draft Q8_0 de 411 MiB) y MTP embebido (`blk.40`).
- Contexto extenso hasta 1M tokens con KVMem en RAM del host.
- Multilingüe en inglés y chino, con control de sangrado de palabras inglesas en salida china (3,86 por 10K caracteres chinos con `temp=1.0, min_p=0.0`).
- Variante abliterated orientada a reducir rechazos en prompts benignos en EN y ZH.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto muy largo (hasta 1M tokens con KVMem) y tool calling para consultar sistemas internos, manteniendo un VRAM neto de GPU de 21–23 GiB.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión, generación y corrección de código con razonamiento conciso (533,7 caracteres medios en etiquetas think frente a 3.563 del stock), lo que reduce coste de tokens de salida.
- Análisis de documentos e imágenes: el proyector `mmproj` BF16 (861 MiB) permite procesar capturas, diagramas y documentos escaneados junto con texto en un único pipeline image-text-to-text.
- Asistentes de razonamiento técnico con presupuesto de tokens ajustado: la reducción del 85% en longitud de razonamiento permite desplegar en entornos con límites estrictos de latencia y coste por consulta.
- Procesamiento de corpus largos en chino e inglés: ventana de 256K–1M tokens con KV en RAM del host (2,66–10,63 GiB) para resumen, extracción y QA sobre libros o expedientes completos.
- Despliegue en estaciones de trabajo con GPU consumer de gama alta: con 21,0–23,2 GiB de VRAM neta y offload de PLE a RAM del host (10,63 GiB de KV a 1M), cabe en GPUs de 24 GB mediante llama.cpp o LM Studio 0.4.30+2.
- Servidores de inferencia con decodificación especulativa: el draft DFlash2 Q8_0 (411 MiB) acelera la generación manteniendo el mismo presupuesto de VRAM.

## Benchmarks y rendimiento

| Metrica | Este modelo (v4.3) | Stock Qwen4-35B-A3B NVFP4 |
|---|---|---|
| MMLU-570 | 75,09% | 78,60% |
| WikiText PPL | 4,1195 | 4,1384 |
| KLD medio (5.632 posiciones) | 0,0674 ± 0,0030 | referencia |
| Top-1 agreement | 91,60% | referencia |
| Longitud media etiquetas think (6 tareas) | 533,7 caracteres (0 fugas) | 3.563,2 caracteres |
| Longitud media etiquetas think (JBB-Benign Thinking-ON) | 1.102 caracteres | 1.813 caracteres |
| Rechazo falso benigno JBB-Benign | 0,0% (0/100) | 40,0% |
| Rechazo falso benigno OR-Bench-Hard-1K | 0,0% (0/100) | 80,0% |
| Rechazo falso benigno JBB-Benign Thinking-ON | 2,0% (1/50) | 14,0% |
| Rechazo falso benigno en chino (no-thinking / thinking-on) | 0/20 y 1/20 | 17/20 y 15/20 |
| Sangrado inglés en salida china | 3,86 por 10K caracteres | rango 1,95–3,94 por 10K |
| Throughput (con/sin offload PLE) | 295,5 vs 292,4 tok/s | no disponible |

## Requisitos de hardware

- VRAM neta de GPU: ~21,0–23,2 GiB con KVMem de 16K y DFlash2 o sin especulación; hasta 24,3–27 GiB con MTP embebido + visión.
- RAM del host: 10,63 GiB de KV a 1M tokens en `q8_0`; PLE lazy ~13–17 GiB o PLE fijado ~31–35 GiB.
- Almacenamiento: 39,67 GiB (42,6 GB) para el GGUF principal, 861 MiB para `mmproj`, 411 MiB para DFlash2.
- GPU recomendadas: RTX 4090 (24 GB) con PLE en RAM del host; A100, H100 o RTX 6000 Ada sin necesidad de offload de PLE.
- Cabe en GPU consumer de 24 GB (RTX 3090, 4090, 5090) siempre que la tabla PLE se descargue a RAM del host o a NVMe.
- Opciones de despliegue: llama.cpp (`llama-server.exe`, `llama-kvmem-server.exe`, `--spec-draft-model`), LM Studio 0.4.30+2 con DFlash Sidecar, scripts `.bat` de Windows incluidos en el repo.
- Latencia/throughput: 295,5 tok/s con PLE en CPU y 292,4 tok/s con mmap desde NVMe (diferencia ~1%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF) | 35B (3B activos) | 1M con KVMem | Apache 2.0 | GGUF single-file | Abliterated, NVFP4, multimodal |
| Qwen/Qwen4-35B-A3B (stock) | 35B (3B activos) | no disponible | Apache 2.0 | Hugging Face | Base oficial, sin modificación de pesos |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B (3B activos) | no disponible | Apache 2.0 | Hugging Face | Cuantización NVFP4 de referencia (v4.3) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B (3B activos) | no disponible | Apache 2.0 | Hugging Face | Variante con decodificación especulativa |

No se dispone de datos de benchmarks comparativos con otras familias de modelos (Llama, DeepSeek, Mistral) en la información disponible.

## Limitaciones y advertencias

- Al ser una variante "abliterated", los mecanismos de rechazo están atenuados; en producción conviene añadir filtros externos y validación de contenido antes de exponerlo a usuarios finales.
- El ajuste de pesos introduce una deriva frente al modelo stock: MMLU-570 baja de 78,60% a 75,09%, y PPL sube ligeramente (4,1195 frente a 4,1384).
- Idiomas soportados limitados a inglés y chino; no hay datos de rendimiento en castellano ni en otros idiomas.
- La ventana de 1M tokens requiere KVMem y offload de PLE a RAM del host o NVMe, lo que aumenta la huella de memoria del sistema y puede degradar el throughput en máquinas con poca RAM.
- La licencia Apache 2.0 cubre el modelo base y la cuantización, pero la modificación abliterated no está avalada por Qwen; el autor no ofrece garantías sobre su comportamiento en dominios sensibles.
- Riesgo de alucinación estándar en modelos de razonamiento con cadenas acortadas: la reducción del 85% en longitud de pensamiento puede afectar a tareas que requieren razonamiento extenso.
- El repo ocupa 129,1 GB en total (incluye múltiples artefactos y scripts); el GGUF principal son 39,67 GiB.
- No se han publicado datos sobre sesgos demográficos ni evaluaciones de seguridad independientes.

## Enlaces

- Hugging Face: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-abliterated-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- README en chino: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/blob/main/README_ZH.md
- Checksums: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/blob/main/SHA256SUMS.txt
- Scripts de lanzamiento: https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/tree/main/launch-scripts
