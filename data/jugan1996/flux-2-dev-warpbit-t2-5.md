# Jugan1996/FLUX.2-dev-WarpBit-T2.5

## Resumen

FLUX.2-dev-WarpBit-T2.5 es una versión cuantizada del modelo de generación de imágenes por texto FLUX.2-dev de Black Forest Labs (32,22B parámetros, arquitectura MMDiT con 8 bloques dobles y 48 bloques simples). La cuantización, desarrollada por el usuario Jugan1996 sobre el formato WarpBit v0.6, reduce el tamaño del transformer de 60,02 GiB en BF16 a 8,97 GiB, lo que supone un factor de compresión de 6,69× y permite ejecutar el modelo completo en una única GPU de consumo de 12 GB (RTX 3060) sin descarga a CPU.

El interés de esta build reside en que aplica una cuantización data-free (sin datos de calibración ni destilación) que cubre el 99,47% de los parámetros con un esquema mixto (`v6_f2_x10` a 2,25 bits por peso y modulaciones globales `H4-Chirp` a 4,125 bits), manteniendo una similitud coseno de 0,999481 frente a la referencia BF16 con SDPA. El pipeline es text-to-image, con soporte declarado para inglés y chino, y se distribuye en dos shards safetensors compatibles con Diffusers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT (Flux2Transformer2DModel, 8 bloques dobles + 48 bloques simples) |
| Parametros totales | 32,22B (32,05B cuantizados, 99,47%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; la card menciona 4096 tokens de imagen + 256 tokens de texto en 1024×1024) |
| Tipos de cuantizacion | WarpBit v0.6 `v6_f2_x10` (2,25 b/w) + `H4-Chirp` (4,125 b/w) en modulaciones globales; 2,391 b/w efectivos |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Other (AGPL 3.0 / licencia comercial según WarpBit; hereda restricciones de FLUX.2-dev) |
| Formato de pesos | Safetensors (2 shards), compatible con Diffusers |

## Arquitectura y entrenamiento

El modelo base FLUX.2-dev emplea una arquitectura MMDiT (multimodal diffusion transformer) de 32,22B parámetros organizada en 8 bloques dobles y 48 bloques simples, con proyecciones lineales cuantizadas en esta build (199 capas lineales cuantizadas y 132 tensores protegidos). La cuantización WarpBit v0.6 aplica un esquema de rotación tipo "Chirp" (`F2-Chirp` de 128 elementos en registro, in-place) y un desempaquetado row-tiled con un límite de scratch de 192 MiB, pensado para proyecciones grandes como `to_qkv_mlp_proj` de forma (55296, 6144), que ocupa 680 MiB sin cuantizar.

No se ha realizado calibración con datos ni destilación (zero-calibration, zero-distillation): la cuantización es completamente data-free. La build incluye un "384-Byte Native64 Vault" (`vault_key_384b.json`) como bloqueo criptográfico de claves y activa SageAttention en 56 de 56 bloques (100%) en modo Full-Turbo. No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base, ya que esta ficha se refiere a una cuantización y no a un reentrenamiento.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) a resolución 1024×1024.
- Compatible con Diffusers como reemplazo directo del `Flux2Transformer2DModel` original.
- Modo Full-Turbo con acumulación FP16, SageAttention y desempaquetado row-tiled.
- Soporte multilingüe limitado a inglés y chino en los prompts.
- Ejecución con cero offload a CPU en GPUs de 12 GB.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso (es un modelo de difusión, no un LLM).

## Casos de uso

- Generación de imágenes en estaciones de trabajo con GPU de consumo: el modelo cabe en una RTX 3060 de 12 GB con 8,97 GiB residentes y 10,77 GiB de pico, lo que permite prototipar y generar a 1024×1024 sin alquilar GPUs de datacenter.
- Desarrollo y pruebas de pipelines Diffusers: al ser un reemplazo directo del transformer original, se puede integrar en código existente de FLUX.2-dev cambiando únicamente la carga de pesos, útil para validar prompts y parámetros antes de pasar a producción con el modelo completo.
- Generación de ilustraciones y assets en local para estudios pequeños: la compresión 6,69× reduce el coste de almacenamiento y de VRAM, haciendo viable el uso en entornos con presupuesto de hardware limitado.
- Investigación en cuantización de modelos de difusión: la build sirve como referencia reproducible de cuantización data-free con métricas publicadas (coseno 0,999481, 0 NaN) para comparar esquemas alternativos como GPTQ o bitsandbytes.
- Evaluación comparativa de calidad visual: permite medir la degradación introducida por la cuantización frente al BF16 original en un mismo prompt y resolución, con latencias documentadas (11,35 s/pass en Full-Turbo).
- Despliegue en entornos con restricciones de memoria: el modo zero-offload evita el intercambio con CPU, lo que reduce la latencia frente a configuraciones con offload y simplifica la gestión de memoria en servidores de 12 GB.
- Generación de imágenes para prototipado de producto o marketing con prompts en inglés o chino, aprovechando el soporte bilingüe declarado.

## Benchmarks y rendimiento

| Metrica | BF16-acc + PyTorch SDPA | Full-Turbo (FP16-acc + SageAttn + Row-Tile) |
|---|---|---|
| Latencia (1024×1024) | 13,485 s/pass | 11,346 s/pass (1,19×) |
| VRAM pico | 10,699 GiB | 10,766 GiB |
| SageAttention | No aplica | 56/56 (100%) |
| Coseno vs BF16-SDPA | 1,000000 (referencia) | 0,999481 |
| Valores finitos (0 NaN) | Sí | Sí |

Medido en una única NVIDIA GeForce RTX 3060 12 GB (WSL2, CUDA 13.0, Diffusers `Flux2Transformer2DModel`, 4096 tokens latentes + 256 tokens de texto). No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,97 GiB residentes y 10,77 GiB de pico en 1024×1024 con zero-offload.
- GPU verificada: NVIDIA RTX 3060 12 GB (medición publicada).
- Cabe en GPU de consumo de 12 GB o superior; el modelo BF16 original (60,02 GiB) no cabe en GPUs de 12, 24 ni 48 GB.
- Opciones de despliegue: Diffusers (librería declarada), con runtime WarpBit v0.6 disponible en GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión).
- Latencia: 11,35 s/pass en Full-Turbo y 13,49 s/pass en modo BF16-acc + SDPA sobre RTX 3060.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| FLUX.2-dev-WarpBit-T2.5 (esta build) | 32,22B (cuantizado a 8,97 GiB) | 1024×1024, 4096 tokens latentes + 256 texto | Other (AGPL 3.0 / comercial) | Hugging Face, ModelScope |
| FLUX.2-dev (BF16 original) | 32,22B (60,02 GiB) | 1024×1024 | Restringida (Black Forest Labs) | Hugging Face |
| Alternativas de difusión de 12 GB (p. ej. SDXL, FLUX.1-schnell) | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento (FID, CLIP) frente a otros modelos de difusión en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce una pérdida de fidelidad medida (coseno 0,999481 frente a BF16-SDPA); no es idéntica al modelo original.
- El modelo base FLUX.2-dev tiene licencia restrictiva de Black Forest Labs; la build declara licencia "other" con AGPL 3.0 / comercial de WarpBit, por lo que el uso comercial requiere verificar ambas licencias.
- El bloqueo criptográfico de 384 bytes (`vault_key_384b.json`) puede condicionar la carga de pesos y la portabilidad del modelo.
- Soporte de idiomas limitado a inglés y chino; no se garantiza calidad en otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinación específicas (es un modelo de imagen, no de texto).
- El modelo está pensado para ejecutarse con el runtime WarpBit v0.6; fuera de ese entorno, la compatibilidad con Diffusers estándar puede requerir pasos adicionales no detallados.
- No hay información sobre el dataset de entrenamiento ni sobre el proceso de alineación del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/FLUX.2-dev-WarpBit-T2.5
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-dev
- GitHub WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Arquitectura WarpBit v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/ARCHITECTURE_V6.md
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- ModelScope (mirror): https://modelscope.cn/models/jugan96/FLUX.2-dev-WarpBit-T2.5
