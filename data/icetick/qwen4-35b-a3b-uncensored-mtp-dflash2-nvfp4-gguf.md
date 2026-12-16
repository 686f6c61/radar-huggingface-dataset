# IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF es una cuantización GGUF en un único archivo del modelo MoE Qwen4-35B-A3B, publicada por el usuario IceTick (con el README original firmado por IcPick). El modelo base es Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 56.376.752.001 parámetros totales según los metadatos del Hub, con aproximadamente 35B de parámetros y 3B activos por token según la nomenclatura del nombre. La versión publicada incorpora una modificación de "abliteración" orientada a reducir rechazos en peticiones benignas y acortar las cadenas de razonamiento.

La ficha técnica destaca por su optimización de despliegue: el archivo principal ocupa 39,67 GiB en disco, pero el peso residente en GPU se reduce a unos 20,58 GiB mediante el offload de la tabla PLE (`per_layer_token_embd`, 19,07 GiB en F8_E4M3) a RAM del host o a NVMe. Incluye además un proyector de visión (mmproj, 861 MiB), un modelo borrador DFlash2 para decodificación especulativa (411 MiB) y soporte de MTP embebido. La ventana de contexto anunciada es de 1M tokens, gestionada mediante KVMem en RAM del host.

Es relevante porque combina un modelo MoE grande con contexto de un millón de tokens, multimodalidad y decodificación especulativa en un formato GGUF ejecutable en llama.cpp, con un consumo de VRAM que cabe en GPUs de consumo de gama alta (RTX 4090/5090) si se acepta el offload de PLE a RAM del sistema.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con MTP embebido y proyector de visión tipo Qwen3-VL |
| Parámetros totales | 56.376.752.001 (metadatos del Hub); ~35B en el nombre del modelo |
| Parámetros activos | ~3B (según nomenclatura A3B; no se detalla desglose en la información disponible) |
| Longitud de contexto | 1M tokens (KVMem en RAM del host, KV `q8_0`) |
| Tipos de cuantización | NVFP4 (expertos MoE enrutados), Q8_0 (capas densas/MTP), F8_E4M3 (PLE), F32/F16 (escalas y otros); 4,93 bpw efectivos en GPU |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 39,67 GiB), mmproj BF16, borrador DFlash2 Q8_0 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Qwen con 56,4B parámetros totales y aproximadamente 3B activos por token. La cuantización conserva los 120 tensores de expertos MoE enrutados (bloques 0-39) en NVFP4 calibrado con ModelOpt (4,50 bpw, sin recuantización), mientras que las capas densas y MTP se convierten a Q8_0 (8,50 bpw) o se mantienen en F32. La tabla PLE (`per_layer_token_embd`, 20,48B parámetros, 19,07 GiB) se mantiene en F8_E4M3 y se descarga a RAM del host o a NVMe.

La modificación "abliterada" ajusta los pesos para acortar las cadenas de etiquetas think y reducir falsos rechazos en peticiones benignas en inglés y chino, manteniendo la plantilla de chat original. Según el autor, la longitud media de las cadenas think baja de 3.563,2 a 533,7 caracteres (-85,0%) en una batería de 6 tareas técnicas, con 0 fugas de etiquetas. La divergencia frente al modelo original se mide con KLD 0,0674 ± 0,0030, Top-1 91,60% y perplejidad WikiText de 4,1195 (frente a 4,1384 del original). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Como innovaciones técnicas destacan el soporte de decodificación especulativa con el borrador externo DFlash2 (`block_size=8`, 411 MiB en Q8_0), el MTP embebido en `blk.40`, la gestión de KV en RAM del host (KVMem, 2,66-10,63 GiB para 256K-1M tokens) y el proyector de visión `qwen3vl_merger` en BF16.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento directo y conciso (etiquetas think acortadas respecto al original).
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen4-35B-A3B).
- Soporte de tool calling y function calling (etiqueta `tool-calling`).
- Capacidades de agente y razonamiento multi-paso (etiqueta `reasoning`).
- Multimodalidad visión-lenguaje: pipeline `image-text-to-text` con proyector mmproj BF16.
- Multilingüe limitado a inglés y chino.
- Contexto largo de hasta 1M tokens mediante KVMem.
- Decodificación especulativa con DFlash2 y MTP embebido para acelerar la inferencia.
- Reducción de rechazos en peticiones benignas (0,0% en JBB-Benign y OR-Bench-Hard-1K según el autor).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens mediante KVMem, lo que permite mantener historiales largos y documentos de referencia sin truncar.
- Análisis de documentos extensos con imágenes: gracias al proyector de visión y la ventana de 1M tokens, puede procesar informes con figuras, capturas o tablas escaneadas y responder preguntas sobre ellos.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o corrección automática con llamadas a herramientas.
- Agentes autónomos multi-paso: el soporte de razonamiento y function calling permite construir agentes que planifican, invocan APIs y verifican resultados, con la decodificación especulativa DFlash2 reduciendo la latencia.
- Asistentes de investigación en inglés y chino: el modelo maneja ambos idiomas con fidelidad medida (3,86 palabras en inglés por cada 10K caracteres chinos en prompts de ficción).
- Despliegue en estaciones de trabajo con GPU de consumo: el offload de PLE a RAM del host permite ejecutar un MoE de 56B en GPUs de 24 GB (RTX 4090/5090) con un rendimiento de ~295 tok/s según el autor.
- Procesamiento por lotes de clasificación o resumen: la cuantización NVFP4 y el tamaño reducido en GPU facilitan el despliegue en servidores con llama.cpp o llama-kvmem-server.

## Benchmarks y rendimiento

| Métrica | Valor | Referencia (modelo original) |
|---|---|---|
| KLD medio (5.632 posiciones) | 0,0674 ± 0,0030 | — |
| Top-1 agreement | 91,60% | — |
| Perplejidad WikiText | 4,1195 | 4,1384 |
| MMLU-570 | 75,09% | 78,60% |
| Longitud media de cadena think (6 tareas) | 533,7 caracteres | 3.563,2 caracteres |
| Rechazo benigno JBB-Benign | 0,0% (0/100) | 40,0% |
| Rechazo benigno OR-Bench-Hard-1K | 0,0% (0/100) | 80,0% |
| Rechazo benigno JBB-Benign Thinking-ON | 2,0% (1/50) | — |
| Rechazo en prompts benignos en chino (no-thinking / thinking) | 0/20 / 1/20 | 17/20 / 15/20 |
| Throughput con PLE en RAM vs NVMe | 295,5 vs 292,4 tok/s | — |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~21,0-23,2 GiB netos en GPU con KVMem de 16K y DFlash2; hasta 24,3-27 GiB con MTP embebido y visión.
- RAM del host: 10,63 GiB de KV para 1M tokens (`q8_0`), más ~13-17 GiB de PLE en carga diferida o ~31-35 GiB si se fija en memoria.
- Almacenamiento: 39,67 GiB para el GGUF principal, 861 MiB para mmproj, 411 MiB para el borrador DFlash2.
- GPU recomendadas: RTX 4090/5090 (24-32 GB) para el modo con offload de PLE; A100/H100 para ejecución con menos offload.
- Cabe en GPU de consumo de gama alta (RTX 4090, RTX 5090) siempre que se acepte el offload de PLE a RAM del host o NVMe.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-kvmem-server`), LM Studio 0.4.30+2, scripts `.bat` incluidos para Windows. No se menciona soporte de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: ~295 tok/s con PLE en RAM del host y ~292 tok/s con mmap desde NVMe, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF (este) | 56,4B totales / ~3B activos | 1M | Apache 2.0 | GGUF (NVFP4/Q8_0/F8_E4M3) | Abliterado, multimodal, DFlash2, MTP |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales / ~3B activos | 1M (según etiqueta del modelo) | Apache 2.0 | Safetensors (original) | Sin modificación de rechazos ni cadenas think acortadas |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,4B totales / ~3B activos | 1M | Apache 2.0 | NVFP4 (ModelOpt) | Base directa de esta cuantización |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 56,4B totales / ~3B activos | 1M | Apache 2.0 | Safetensors/NVFP4 | Variante con decodificación especulativa DFlash2 |

No se dispone de datos comparativos de rendimiento frente a modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La modificación de abliteración reduce rechazos en peticiones benignas, pero puede aumentar la probabilidad de generar contenido inapropiado o no alineado con políticas de uso; debe evaluarse antes de desplegar en producción.
- La divergencia respecto al modelo original (KLD 0,0674, MMLU 75,09% frente a 78,60%) implica una pérdida medible de calidad, especialmente en tareas de razonamiento.
- El soporte multilingüe se limita a inglés y chino; no se garantiza calidad en otros idiomas.
- El contexto de 1M tokens requiere 10,63 GiB de KV en RAM del host, lo que puede ser prohibitivo en máquinas con poca memoria.
- El offload de PLE a RAM o NVMe añade dependencia de la velocidad de memoria y almacenamiento; el rendimiento puede degradarse en sistemas con RAM lenta o discos NVMe limitados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado para confirmar que no impone restricciones adicionales.
- El tamaño del repositorio (129,1 GB) y la existencia de múltiples archivos requieren verificar los checksums SHA256 antes de usar.
- El modelo está orientado a despliegue en llama.cpp/LM Studio; no se documenta compatibilidad con otros motores de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF
- README original (EN): https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF
- README original (ZH): https://huggingface.co/IcPick/Qwen4-35B-A3B-Direct-Thinking-NVFP4-GGUF/blob/main/README_ZH.md
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Base DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
