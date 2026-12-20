# catplusplus/DeepSeek-V4.1-Flash-1214-AxiomQuant-256GB-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-AxiomQuant-256GB-GGUF es una cuantización GGUF de precisión mixta del checkpoint base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario catplusplus. El modelo base es un transformer MoE de 763,2B parámetros totales con atención MLA, expertos compartidos, routers y tablas N-gram "Engram", orientado a código, razonamiento y multimodalidad imagen-texto.

La aportación principal del repositorio es el pipeline de cuantización AxiomQuant, verificado formalmente con Lean 4 mediante un solver MCKP que asigna formatos por capa según sensibilidad empírica (140 sondas). El resultado son 186,53 GiB de pesos activos que, junto con la tabla Engram en BF16 transmitida de forma perezosa desde NVMe, permiten ejecutar el modelo completo en 256 GB de memoria unificada (MacBook Pro M4 Max + Jetson AGX Thor vía RPC).

Es relevante porque demuestra inferencia de un MoE de más de 700B parámetros en hardware de escritorio, con decodificación especulativa DSpark MTP sin pérdida en MXFP4 y un LoRA opcional de mitigación de rechazos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con MLA, mHC×4, expertos compartidos y tablas Engram N-gram |
| Parametros totales | 763,2B (modelo base) |
| Parametros activos | no disponible (k=6 de 384 expertos por capa en 40 capas) |
| Longitud de contexto | 256K (unified context) |
| Tipos de cuantizacion | GGUF mixto: Q8_0, Q5_K, MXFP4, IQ3_S, Q2_K, IQ2_S; BF16 sin pérdida para Engram y visión |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); repo de 602,4 GB |

## Arquitectura y entrenamiento

El modelo base combina atención MLA con un diseño MoE de 40 capas y 384 expertos enrutados por capa (k=6), más expertos compartidos, routers, embeddings y `lm_head` agrupados en la "spine" (8,30B parámetros). Incluye dos tablas Engram N-gram (capas 1 y 14, 768M × 256, 196,61B parámetros) que se transmiten de forma perezosa desde NVMe sin ocupar VRAM fija, y un codificador de visión nativo de 0,485B parámetros.

La cuantización AxiomQuant asigna formatos por capa mediante un solver MCKP verificado en Lean 4: la spine usa Q8_0/Q5_K (~8,7 GiB), los expertos enrutados combinan 6 expertos MXFP4 sin pérdida, 7 IQ3_S, 3 Q2_K y 24 IQ2_S (~177,8 GiB), conservando los 384/384 expertos. El drafter especulativo DSpark MTP de 3 capas (14,23B) usa spine Q8_0 y expertos MXFP4 nativos. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Generación y comprensión de código, con soporte de tool calling implícito en el pipeline de chat.
- Capacidades matemáticas y de verificación formal (tags `formal-verification`, `lean4`).
- Multimodal imagen-texto mediante el proyector de visión BF16 (`--mmproj`, 928 MiB), con OCR y razonamiento visual.
- Decodificación especulativa nativa sin pérdida con DSpark MTP (3 capas, MXFP4).
- LoRA opcional `DERISKED` (5,3 MiB, solo atención, `attn.wo_b` capas 14-39) para mitigar rechazos, desactivado por defecto.
- Modo de razonamiento con ajustes de muestreo anti-sobrepensamiento incluidos.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de código en local: el modelo puede generar y revisar código en un MacBook Pro M4 Max con 128 GB más un Jetson Thor, aprovechando el contexto de 256K para repositorios completos.
- Análisis de documentos largos con OCR: el proyector de visión BF16 permite extraer texto de imágenes y razonar sobre documentos extensos dentro del contexto unificado de 256K.
- Razonamiento matemático y verificación formal: los tags de Lean 4 y verificación formal indican uso en asistencia a demostraciones y comprobación de pipelines de cuantización.
- Atención al cliente multi-turno: conversaciones largas con contexto de 256K y tool calling para consultar sistemas externos.
- Investigación en cuantización: el repositorio incluye scripts de captura, QAT y benchmark en `extras/` para reproducir y adaptar la asignación de precisión por capa a otro hardware.
- Despliegue en clúster RPC doméstico: shards de llama.cpp servidos por RPC entre Mac y Jetson mediante Thunderbolt 5 y 10Gbase-T, útil para prototipos de inferencia distribuida.
- Evaluación de decodificación especulativa: el drafter DSpark MTP permite medir ganancias de throughput (+3,52% y 1,66 ms menos de latencia por paso en Blackwell según el autor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta métricas internas de cuantización:

| Metrica | Valor |
|---|---|
| Teacher KLD estrictamente held-out | 0,08100 (frente a 0,08952 en el build anterior) |
| Pesos activos | 186,53 GiB (5,79 GiB menos que el build 1017) |
| Prefill con `-b 2048 -ub 2048` | 162,7 tok/s a contexto 256K |
| Decodificacion especulativa DSpark MTP | 17,34 tok/s (+3,52%, 1,66 ms menos por paso en Blackwell) |

## Requisitos de hardware

- VRAM/RAM estimada: ~186,53 GiB de pesos activos más ~8,7 GiB de spine, ~7,4 GiB de drafter y ~0,9 GiB de proyector de visión; la tabla Engram (366,22 GiB en disco) se transmite desde NVMe sin ocupar memoria fija.
- Configuración de referencia del autor: MacBook Pro M4 Max de 128 GB (546 GB/s) más Jetson AGX Thor de 128 GB (273 GB/s), unidos por Thunderbolt 5.
- GPU dedicadas: no se especifican GPU de datacenter; el diseño apunta a memoria unificada y clúster RPC.
- Cabe en GPU de consumo: no en una sola; requiere 256 GB de memoria unificada o distribuida.
- Opciones de despliegue: llama.cpp con `--lazy-mode on`, `--mmproj`, RPC shards y `--lora-scaled` para el LoRA opcional.
- Latencia y throughput: 162,7 tok/s de prefill y 17,34 tok/s de decodificación con DSpark MTP según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 763,2B | 256K | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-BestQuant-256GB-GGUF (build 1017) | 763,2B | 256K | MIT | Hugging Face (catplusplus) |
| DeepSeek-V4.1-Flash-1214-AxiomQuant-256GB-GGUF | 763,2B | 256K | MIT | Hugging Face (catplusplus) |

No se dispone de datos de rendimiento comparativo con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado por la plataforma; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Los idiomas soportados no están documentados.
- El modelo requiere 256 GB de memoria unificada o un clúster RPC; no es viable en una GPU de consumo individual.
- La tabla Engram depende de almacenamiento NVMe rápido; sin él, el rendimiento se degrada.
- El LoRA `DERISKED` está desactivado por defecto y su efecto sobre rechazos no está cuantificado de forma independiente.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Las métricas de KLD, throughput y latencia son reportadas por el autor y no han sido verificadas de forma independiente.
- La licencia MIT del repositorio de cuantización no necesariamente cubre el checkpoint base; conviene revisar la licencia de `deepseek-ai/DeepSeek-V4.1-Flash-1214` antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/catplusplus/DeepSeek-V4.1-Flash-1214-AxiomQuant-256GB-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build anterior: https://huggingface.co/catplusplus/DeepSeek-V4.1-Flash-BestQuant-256GB-GGUF
- Repositorio relacionado (GLM-5.3): https://huggingface.co/catplusplus/GLM-5.3-Flash-AxiomQuant-128GB-GGUF
- Repositorio relacionado (Qwen 3.8): https://huggingface.co/catplusplus/Qwen3.8-Flash-Next-uncensored-NVFP4-mixed
- Repositorio relacionado (Inkling-2): https://huggingface.co/catplusplus/Inkling-2-Nano-160K-v2
