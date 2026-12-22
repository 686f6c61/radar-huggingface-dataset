# Aitherium/AitherCore-8B-Hadamard-PTQ2_A32

## Resumen

AitherCore Anima 8B (`AitherCore-8B-Hadamard-PTQ2_A32`) es un checkpoint denso de 8B parámetros derivado de `mistralai/Ministral-3-8B-Instruct-2512-BF16`, desarrollado por Aitherium. Su rasgo diferencial es la compresión extrema: aplica una transformación Walsh-Hadamard `H_128` seguida de cuantización post-entrenamiento `TYPE_PTQ2_A32` a 2,50 bits por peso sobre las 238 proyecciones densas del modelo, reduciendo el peso en BF16 (17,0 GB) a un GGUF de 2,99 GiB (3.207.180.096 bytes), un 82,4 % menos.

El modelo está pensado para ejecutarse sin PyTorch en el runtime C/CUDA propio `awzeal-core`, con soporte de FlashAttention-2, chunks de `T=256` y hot-swapping de LoRAs FP16 pre-Hadamard sin recuantizar la base. Mantiene la arquitectura de 34 capas con GQA, contexto de 256K y el tokenizador Tekken de 131K tokens del modelo base.

Su relevancia práctica es que permite servir un modelo de 8B con calidad utilizable en GPUs de portátil de 6-8 GB, con métricas de rendimiento publicadas por el autor (764,5 tok/s de prefill y 51,9 tok/s de decodificación a `batch=1` en una RTX 5070 Laptop de 12 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA, 34 capas, derivado de Mistral 3 / Ministral 3 |
| Parametros totales | 8B (modelo base); recuento del checkpoint GGUF sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K (heredada del base Ministral-3-8B-Instruct-2512) |
| Tipos de cuantizacion | `TYPE_PTQ2_A32` (2,50 bpw) con rotación Walsh-Hadamard `H_128`; variante `Mixed` con atención en `Q8_0` y FFN en `PTQ2_A32`; embeddings y head en `Q6_K`; normas en `F32` |
| Idiomas soportados | No disponible |
| Licencia | `orrl-1.0` (licencia propia de Aitherium; el base upstream es Apache-2.0) |
| Formato de pesos | GGUF (309 tensores; 3.207.180.096 bytes / 2,9869 GiB) |

## Arquitectura y entrenamiento

El modelo es una compresión post-entrenamiento (PTQ) de `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer denso de 34 capas con atención por grupos (GQA) y 256K de contexto. Aitherium no reentrena el modelo: parte de los pesos BF16 limpios y aplica una rotación Walsh-Hadamard `H_128` sobre las 238 proyecciones densas (`34L × 7`) antes de cuantizar a `TYPE_PTQ2_A32` (2,50 bits por peso). Los embeddings y la cabeza de salida se mantienen en `Q6_K` y las normas en `F32`, para un total de 309 tensores.

La innovación técnica destacable es el esquema de LoRA FP16 pre-Hadamard: los adaptadores se entrenan y aplican en el espacio previo a la rotación, de modo que se pueden intercambiar en caliente sin recuantizar la base. El runtime `awzeal-core` (C/CUDA, sin PyTorch) implementa Mistral 3 nativo, multi-slot LoRA FP16 con `__half2`, FlashAttention-2 con tiles en SRAM, chunks de `T=256` y prefill de LoRA con TensorCores. El autor indica que la compresión local en una RTX 5070 tarda 74,85 s y no tiene coste de cómputo en la nube.

## Capacidades

- Generación de texto conversacional en inglés y multilingüe (idiomas exactos no disponibles en la información).
- Razonamiento y matemáticas: el autor reporta 1/6 en sondas de matemáticas y 3/6 en sondas de código para la variante `PTQ2` (5/6 y 1/6 para la variante `Mixed`).
- Generación de código: soportada, con calidad degradada respecto al base BF16 por la cuantización agresiva.
- Contexto largo: hasta 256K tokens, aunque las métricas publicadas se miden a `ctx=4096`.
- Tool calling / function calling: no se documenta explícitamente en la información disponible; al heredar el comportamiento del base Ministral-3-Instruct, es esperable, pero no está verificado.
- Agentes y razonamiento multi-paso: el autor lo posiciona como "daily-driver" para routing y agentes en GPU de portátil.
- Hot-swapping de LoRAs FP16 en el runtime `awzeal-core`.
- No se documentan capacidades de visión, audio ni modo "thinking".

## Casos de uso

- Asistente de código en portátil: con 2,99 GiB de pesos y 3,63 GiB de VRAM a `ctx=4096`, cabe en GPUs de 6-8 GB y permite autocompletado y generación de código en local sin conexión, a 51,9 tok/s de decodificación.
- Routing y clasificación de intenciones en pipelines de agentes: el modelo se usa como "daily-driver" para decidir a qué herramienta o modelo mayor derivar cada petición, aprovechando su bajo coste de VRAM y su prefill de 764,5 tok/s.
- Procesamiento de documentos largos: el contexto de 256K permite resumir o extraer información de contratos, informes o logs extensos, aunque el rendimiento real a contextos muy largos no está medido en la información disponible.
- Despliegue en edge y entornos sin PyTorch: el runtime `awzeal-core` en C/CUDA permite integrar el modelo en dispositivos con recursos limitados donde no se quiere arrastrar el stack de PyTorch.
- Base para LoRA específicos de dominio: el esquema de LoRA FP16 pre-Hadamard permite entrenar adaptadores (por ejemplo, para atención al cliente o terminología jurídica) e intercambiarlos en caliente sin recuantizar el modelo.
- Evaluación comparativa de cuantización: la variante `Mixed` (3,98 GiB, 0,6397 en AitherBench de 225 ítems) frente a `PTQ2` (2,99 GiB, 0,4899) sirve para medir el compromiso tamaño-calidad antes de elegir variante en producción.
- Chat conversacional de bajo coste en estaciones de trabajo: 51-52 tok/s de decodificación y 334,85 ms de TTFT a `pp256` son suficientes para interacción en tiempo real.

## Benchmarks y rendimiento

Datos publicados por el autor (AitherBench de 225 ítems y sondas de código/matemáticas; no son benchmarks estándar como MMLU o HumanEval):

| Variante | Tamano GGUF | Decode (`batch=1`) | AitherBench (225 items) | Sondas codigo / matematicas |
|---|---|---|---|---|
| `8B-PTQ2` (este checkpoint) | 2,99 GiB | 58,35 tok/s | 0,4899 | 3/6 · 1/6 |
| `8B-Mixed` (recomendada por el autor) | 3,98 GiB | 46,45 tok/s | 0,6397 | 5/6 · 1/6 |

Rendimiento del sistema en RTX 5070 Laptop 12 GiB (`awzeal-core#16`, `batch=1`):

| Metrica | Valor |
|---|---|
| VRAM a `ctx=4096` | 3,63 GiB (proceso: 4.230 MiB / 4,13 GiB) |
| Prefill pico (`pp256`) | 764,5 tok/s (TTFT 334,85 ms) |
| Prefill largo (`pp2048`) | 618,7 tok/s |
| Decode (`batch=1`) | 51,9 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,63 GiB a `ctx=4096` con KV en FP16; el proceso completo ocupa 4,13 GiB. El autor indica que cabe en cualquier GPU de portátil o escritorio de 6-8 GB o más.
- GPU recomendadas: el autor ha medido en RTX 5070 Laptop 12 GiB (`sm_120`); por el tamaño, también cabe en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 8 GB y superiores. No hay datos publicados para A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM.
- Opciones de despliegue: runtime propio `awzeal-core` (C/CUDA, sin PyTorch). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; el formato GGUF es estándar, pero el esquema `PTQ2_A32` con rotación Hadamard es específico de `awzeal-core`.
- Latencia y throughput: TTFT de 334,85 ms a `pp256`; 51,9 tok/s de decodificación a `batch=1` en RTX 5070 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| AitherCore-8B-Hadamard-PTQ2_A32 (este) | 8B denso | 256K | 2,99 GiB (GGUF) | orrl-1.0 | Requiere `awzeal-core`; 51,9 tok/s decode en RTX 5070 Laptop |
| AitherCore-8B-Hadamard-Mixed | 8B denso | 256K | 3,98 GiB (GGUF) | orrl-1.0 | Variante recomendada por el autor; 0,6397 en AitherBench |
| Ministral-3-8B-Instruct-2512-BF16 (base) | 8B denso | 256K | 17,0 GB (BF16) | Apache-2.0 | Modelo upstream sin cuantizar; mayor calidad, mucho más pesado |
| AitherCore-14B-Hadamard-PTQ2_A32 | 14B denso | no disponible | 4,57 GiB (GGUF) | orrl-1.0 | Flagship de la familia; requiere 8-12 GB+ de VRAM |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,50 bpw degrada la calidad de forma medible: 0,4899 en AitherBench frente a 0,6397 de la variante `Mixed`, y 3/6 en sondas de código frente a 5/6.
- Riesgo de alucinación: no hay evaluación publicada de tasas de alucinación; la cuantización agresiva puede aumentar la probabilidad de errores factuales.
- Idiomas soportados: no disponibles en la información; el comportamiento multilingüe real no está verificado.
- Licencia `orrl-1.0`: es una licencia propia de Aitherium, no Apache-2.0 como el base upstream. Las condiciones exactas de uso comercial no están detalladas en la información disponible; hay que consultar el archivo `LICENSE` del repositorio.
- Dependencia del runtime: el esquema `PTQ2_A32` con rotación Hadamard es específico de `awzeal-core`; no se documenta compatibilidad con llama.cpp, vLLM u otros motores, lo que limita la portabilidad.
- El recuento de parámetros del checkpoint GGUF está sin verificar; no se debe inferir el tamaño real de pesos ni la VRAM a partir de él.
- Las métricas de rendimiento proceden de una única configuración (RTX 5070 Laptop 12 GiB, `batch=1`); no hay datos de `batch` mayor ni de GPUs de datacenter.
- El modelo base es de diciembre de 2025 y el checkpoint se creó el 19 de diciembre de 2026; el ecosistema de referencia puede haber evolucionado desde entonces.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Variante `Mixed`: https://huggingface.co/Aitherium/AitherCore-8B-Hadamard-PTQ2_A32 (mismo repositorio, archivo `AitherCore-8B-Hadamard-Mixed.gguf`)
- Hermano 14B: https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
- Hermano 3B: https://huggingface.co/Aitherium/AitherCore-3B-Hadamard-PTQ2_A32
- Runtime `awzeal-core`: https://github.com/Aitherium/awzeal-core
- Blog de lanzamiento 14B: https://aitherium.com/blog/aithercore-14b-train-clean-bf16-serve-2-5-bits/
- Paper técnico: https://aitherium.com/blog/aithercore-14b-bf16-to-2-5-bit-pre-hadamard-lora-research/
- Blog Anima: https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
