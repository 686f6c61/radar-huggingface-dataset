# Jugan1996/Qwen3.5-27B-WarpBit-T2.5

## Resumen

Qwen3.5-27B-WarpBit-T2.5 es una versión cuantizada a 2,5 bits del modelo Qwen/Qwen3.5-27B, publicada por el usuario Jugan1996 bajo el runtime WarpBit de Lishu-Technologies. El objetivo es claro: hacer que un modelo de 27 000 millones de parámetros quepa y funcione a velocidades útiles en una única GPU de consumo de 12 GB, concretamente una RTX 3060, sin necesidad de hardware de clase servidor. El checkpoint ocupa 10,2 GB en el repositorio y deja unos 8,28 GiB de pesos residentes en VRAM (9,08 GiB si se activa la capa MTP opcional).

La técnica combina una trellis de bitshift Irwin-Hall de 256 estados con L=13 y cuantización Block-LDLQ para las 64 capas del decodificador (2,625 bits por peso), manteniendo `embed_tokens` y `lm_head` en 4,125 bits con mapeo zero-copy en RAM del host. Además, incluye decodificación especulativa nativa mediante la capa MTP oficial de Qwen3.5, que permite verificar 1+k tokens por lectura de pesos y eleva el throughput hasta 42,03 tok/s en pico.

Su relevancia radica en que demuestra que la cuantización extrema sub-3 bits, combinada con decodificación especulativa, puede superar el techo de ancho de banda de memoria de una RTX 3060 (34,5 tok/s en copia cruda `cudaMemcpy`) y, según el autor, igualar o superar en perplejidad y precisión Top-1 a un Qwen3.5-9B sin cuantizar en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con 64 capas, cuantizacion trellis heterogenea |
| Parametros totales | 27,3B (1,27B embed + 24,35B decoder + 1,27B lm_head + <0,05B norms) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en modo baseline; 832 tokens con MTP activo (segun configuracion de ejemplo) |
| Tipos de cuantizacion | 2,5-bit trellis (256 estados, L=13) + Block-LDLQ en decoder; 4,125-bit H4-G128-GPTQ en lm_head; FP16/FP32 en norms; capa MTP en FP16 |
| Idiomas soportados | en, zh (segun model card) |
| Licencia | Apache-2.0 (pesos); runtime WarpBit bajo AGPL-3.0 o licencia comercial |
| Formato de pesos | safetensors (checkpoint para vLLM/WarpBit) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B es un transformer decoder-only de 64 capas con 27 000 millones de parámetros. La versión WarpBit-T2.5 no reentrena el modelo, sino que aplica un esquema de compresión heterogéneo: las 64 capas del decodificador se almacenan en una trellis de bitshift Irwin-Hall de 256 estados (L=13) con Block-LDLQ, resultando en 2,625 bits por peso y 7,44 GiB de VRAM. Los `embed_tokens` (1,27B) se mantienen en 4,125 bits en RAM del host mapeada de forma zero-copy (`cudaHostAllocMapped`), por lo que no consumen VRAM. El `lm_head` (1,27B) usa WarpBit H4-G128-GPTQ a 4,125 bits y ocupa 0,61 GiB. Norms, Conv1d y Rotary quedan en FP16/FP32 (~0,23 GiB).

La innovación principal es la doble vía de ejecución en los kernels CUDA: un 62,5 % del trabajo va por LSU (load-store unit) y un 37,5 % por ALU INT32, alcanzando 243–258 GB/s de ancho de banda efectivo. Adicionalmente, se incluye la capa MTP nativa de Qwen3.5 (`mtp_fp16.safetensors`, 810 MiB) que comparte sin coste los `embed_tokens` zero-copy y el `lm_head` H4 del modelo objetivo, permitiendo decodificación especulativa con verificación de 1+k tokens por lectura de pesos. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento general en inglés y chino, heredadas del modelo base Qwen3.5-27B.
- Razonamiento matemático: el autor reporta 40,53–42,03 tok/s en tareas de razonamiento matemático con MTP k=3 y k=4.
- Generación de código Python: 39,74–40,18 tok/s en benchmarks de código del autor.
- Decodificación especulativa nativa mediante capa MTP, con configurable `num_speculative_tokens` (k=2, 3 o 4).
- Inferencia de baja latencia en GPU de consumo gracias a la compresión 2,5-bit.
- Soporte multilingüe limitado a en y zh según la model card.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking explícito.

## Casos de uso

- Despliegue de un LLM de 27B en estaciones de trabajo con una sola RTX 3060 de 12 GB: el checkpoint de 8,28 GiB deja margen para KV cache (+2,48 GiB) y permite servir el modelo en local sin GPUs de 80 GB. Adecuado para prototipado y demos en hardware de consumo.
- Generación de código en local para desarrolladores: con 39,74 tok/s en Python (MTP k=3), el modelo es viable para autocompletado y generación de fragmentos en editores o pipelines de CI/CD en máquinas sin GPU profesional.
- Razonamiento matemático asistido: los 40,53–42,03 tok/s en tareas de matemáticas con MTP lo hacen utilizable en herramientas de resolución paso a paso y verificación de cálculos en entornos educativos o de investigación.
- Procesamiento de documentación técnica en chino e inglés: la ventana de 4096 tokens en modo baseline permite resumir y extraer información de artículos, informes y documentación bilingüe.
- Investigación en cuantización extrema: el checkpoint sirve como referencia reproducible para estudiar el impacto de 2,5 bits en perplejidad y precisión Top-1 frente a BF16 y GGUF Q4_K_M.
- Servicio de inferencia con vLLM en WSL2/Linux: la integración con vLLM 0.34.0 y CUDA Graph permite montar un endpoint OpenAI-compatible en una workstation con una sola GPU de 12 GB.
- Evaluación de decodificación especulativa MTP: útil para comparar configuraciones k=0 a k=4 y medir speedups reales en hardware consumer.

## Benchmarks y rendimiento

Datos reportados por el autor en una RTX 3060 de 12 GB con vLLM 0.34.0 y CUDA Graph completo, panel congelado de 8192 tokens:

| Modelo y formato | VRAM residente | Cabe en 12 GB | Decode B=1 | Tech NLL (↓) | Tech Top-1 (↑) |
|---|---|---|---|---|---|
| Qwen3.5-27B BF16 sin cuantizar | 50,10 GiB | No (requiere 80 GB) | — | 1,3775 | 67,48 % |
| Qwen3.5-27B-WarpBit-T2.5 baseline | 8,28 GiB | Sí (+2,48 GiB KV) | 24,51 tok/s | 1,4987 | 65,11 % |
| Qwen3.5-27B-WarpBit-T2.5 + MTP nativo | 9,08 GiB | Sí | 38,78 med / 42,03 pico | 1,4987 | 65,11 % |
| Qwen3.5-9B BF16 sin cuantizar | 19,31 GiB | No | — | 1,5563 | 64,58 % |
| Qwen3.5-9B GGUF Q4_K_M | 5,78 GB | Sí | — | 1,5740 | 64,36 % |

Desglose de MTP por tarea (vLLM 0.34.0 + CUDA Graph):

| Modo | Pesos GPU | Chino técnico | Código Python | Ciencia en inglés | Razonamiento matemático | Mediana 4 tareas | Speedup |
|---|---|---|---|---|---|---|---|
| Baseline (k=0) | 8,35 GiB | 24,30 tok/s | 24,47 tok/s | 24,20 tok/s | 24,53 tok/s | 24,39 tok/s | 1,00× |
| MTP k=2 | 9,08 GiB | 32,51 tok/s | 35,10 tok/s | 32,54 tok/s | 32,39 tok/s | 32,52 tok/s | 1,33× |
| MTP k=3 | 9,08 GiB | 35,24 tok/s | 39,74 tok/s | 34,16 tok/s | 40,53 tok/s | 37,49 tok/s | 1,54× |
| MTP k=4 | 9,08 GiB | 37,39 tok/s | 40,18 tok/s | 30,93 tok/s | 42,03 tok/s | 38,78 tok/s | 1,59× (pico 1,71×) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son métricas internas del autor (NLL y Top-1 sobre panel propio, y throughput).

## Requisitos de hardware

- VRAM estimada: 8,28 GiB de pesos en baseline; 9,08 GiB con MTP activo; más KV cache (aproximadamente +2,48 GiB en la configuración reportada).
- GPU mínima: NVIDIA con 12 GB de VRAM y compute capability sm_80, sm_86, sm_89 o sm_90 (RTX 3060 12 GB verificada por el autor; compatible con A100, H100, RTX 4090 por arquitectura).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 3080 12 GB, RTX 4070/4080/4090 y similares con al menos 12 GB.
- Sistema operativo: Linux o WSL2; requiere CUDA Toolkit con `nvcc`, PyTorch ≥ 2.3 y vLLM ≥ 0.34.
- Opciones de despliegue: vLLM a través del wrapper `warpbit serve` (runtime propietario WarpBit con kernels CUDA compilados). No se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Throughput: 24,5 tok/s baseline y 37,5–42,0 tok/s con MTP en RTX 3060 12 GB; no se dispone de cifras para otras GPU.
- Compilación: requiere `pip install --no-build-isolation -e .` y `warpbit build` para compilar los kernels CUDA.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-27B-WarpBit-T2.5 | 27,3B (2,5-bit) | 4096 (832 con MTP) | 8,28–9,08 GiB | Apache-2.0 (runtime AGPL-3.0/comercial) | Hugging Face y ModelScope |
| Qwen3.5-27B BF16 | 27B | no disponible | 50,10 GiB | Apache-2.0 (modelo base) | Hugging Face |
| Qwen3.5-9B BF16 | 9B | no disponible | 19,31 GiB | Apache-2.0 (modelo base) | Hugging Face |
| Qwen3.5-9B GGUF Q4_K_M | 9B (4-bit) | no disponible | 5,78 GB | Apache-2.0 (modelo base) | Hugging Face |

Frente al 27B en BF16, la versión WarpBit reduce la VRAM en un 83 % a costa de 0,1212 puntos de NLL y 2,37 puntos de Top-1. Frente al 9B en BF16, WarpBit-T2.5 obtiene mejor NLL (1,4987 frente a 1,5563) y mejor Top-1 (65,11 % frente a 64,58 %) ocupando menos de la mitad de VRAM. Frente al 9B en GGUF Q4_K_M, la diferencia es aún mayor en precisión (NLL 1,4987 frente a 1,5740). No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,5 bits introduce una pérdida medible de precisión: NLL sube de 1,3775 a 1,4987 y Top-1 baja de 67,48 % a 65,11 % respecto al BF16.
- El contexto útil se reduce drásticamente con MTP activo: la configuración de ejemplo limita `--max-model-len` a 832 tokens, frente a 4096 en baseline. Para contextos largos hay que renunciar al speedup de MTP.
- Solo se documentan idiomas en y zh; el rendimiento en castellano u otros idiomas no está verificado.
- El runtime WarpBit está licenciado bajo AGPL-3.0, lo que impone obligaciones de copyleft para uso en red; el uso comercial propietario requiere una licencia comercial separada de Lishu-Technologies. Los pesos en sí son Apache-2.0, pero dependen del runtime para ejecutarse.
- Requiere compilar kernels CUDA propios y está limitado a Linux/WSL2 con GPUs NVIDIA sm_80 o superior; no hay soporte documentado para macOS, AMD ni CPU.
- El checkpoint tiene solo 85 descargas y 0 likes en el momento de la consulta, con fecha de creación en diciembre de 2026; es un artefacto reciente y poco validado por la comunidad.
- Los benchmarks son internos del autor (panel propio de 8192 tokens, NLL y Top-1 técnicos) y no han sido replicados de forma independiente; no hay resultados en MMLU, HumanEval ni GSM8K.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- No se documentan sesgos específicos del modelo base en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3.5-27B-WarpBit-T2.5
- ModelScope: https://modelscope.cn/models/jugan96/Qwen3.5-27B-WarpBit-T2.5
- Repositorio WarpBit (GitHub): https://github.com/Lishu-Technologies/WarpBit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
