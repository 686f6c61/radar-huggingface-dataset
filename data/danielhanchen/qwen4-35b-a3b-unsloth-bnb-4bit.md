# danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision multimodal de arquitectura MoE (mixture of experts) desarrollado por el equipo Qwen (Alibaba). La variante aquí descrita es una cuantización de 4 bits preparada por Daniel Han (Unsloth) a partir del checkpoint base `unsloth/Qwen4-35B-A3B`, pensada para cargar el modelo sin cuantizar en tiempo de carga y para permitir ajuste fino con LoRA en hardware modesto.

El checkpoint tiene 45,4 GB frente a los 113,7 GB del original en bf16, y cuantiza únicamente los expertos enrutados de las 40 capas del decodificador con bitsandbytes NF4 (bloques de 64, doble cuantización), dejando en bf16 el resto de componentes: atención completa, indexador QSA, Gated DeltaNet, experto compartido, router, normas, hyper-connections, proyecciones PLE, `embed_tokens`, `lm_head`, torre de visión y capa MTP. La tabla n-gram de Engram/PLE se toma en FP8 del checkpoint oficial de Qwen.

Su relevancia radica en que permite ejecutar y entrenar con LoRA un modelo MoE multimodal de esta escala en GPUs de 16 GB (T4) con descarga de capas a RAM del host, manteniendo una perplejidad de 8,571 frente a 8,537 del modelo bf16 original en wikitext-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (decodificador de 40 capas, atención completa + QSA indexer + Gated DeltaNet, hyper-connections, capa MTP, torre de visión) |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes, bloques de 64, doble cuantización) en expertos enrutados; FP8 (F8_E4M3) en tabla n-gram Engram/PLE; bf16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers, bitsandbytes, Params4bit) |

## Arquitectura y entrenamiento

El modelo combina un decodificador de 40 capas con mezcla de expertos enrutados, atención completa con un indexador QSA, capas de Gated DeltaNet (atención lineal), hyper-connections, un experto compartido, una torre de visión para entradas image-text-to-text y una capa MTP (multi-token prediction). Incorpora además una tabla n-gram de Engram/PLE para predicción de tokens.

La cuantización no altera los componentes densos: atención, Gated DeltaNet, experto compartido, router, normas, proyecciones PLE, embeddings, `lm_head`, torre de visión y capa MTP permanecen en bf16 byte a byte idénticos al original. Solo los expertos enrutados (`mlp.experts.gate_up_proj`, `mlp.experts.down_proj`) se almacenan como pilas `Params4bit` NF4, con códigos bit a bit idénticos a los que produce la cuantización en tiempo de carga de Unsloth. En GPUs float16 (T4), Unsloth descomprime los expertos a float16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes junto con texto mediante torre de visión integrada.
- Predicción multi-token mediante capa MTP.
- Ajuste fino con LoRA, incluido LoRA sobre las pilas de expertos enrutados (`gate_proj`, `up_proj`, `down_proj`).
- Carga directa en 4 bits sin cuantización en tiempo de carga (`load_in_4bit = True` en Unsloth).
- Descarga automática de capas a RAM del host (`offload_layers = "auto"`) para GPUs pequeñas.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Ajuste fino con LoRA en GPUs T4 de 16 GB: cargando el modelo con `offload_layers = "auto"` y limitando `target_modules` a `q_proj`, `k_proj`, `v_proj`, `o_proj`, se puede entrenar en una T4 con 12,6 GiB de VRAM pico y 35,5 GiB de RAM del host (25 de 40 capas descargadas), con pérdidas dentro de 0,034 por paso respecto al modelo bf16.
- Entrenamiento distribuido en 2x T4 (Kaggle): el modelo se reparte entre ambas GPUs con 4 de 40 capas en RAM del host, alcanzando 12,3/13,3 GiB de VRAM pico y 19,0 GiB de RAM del host, con 8,5 a 9,9 s por paso tras el calentamiento.
- Evaluación rápida de modelos MoE multimodales en entornos con disco limitado: el build de 45,4 GB cabe en el límite de escritura de disco de Kaggle (~50 GB), mientras que el build con tabla n-gram en bf16 (65,9 GB) no cabe.
- Fine-tuning de bajo rango sobre expertos enrutados: incluyendo `gate_proj`, `up_proj` y `down_proj` en `target_modules` se adjunta LoRA a las pilas de expertos, con pérdida final de 1,300 en 10 pasos frente a 1,278 del modelo bf16 y 1,363 de la carga 4-bit por defecto.
- Inferencia multimodal image-text-to-text en producción con requisitos de memoria reducidos: al mantener atención y torre de visión en bf16, se preserva la fidelidad de las distribuciones de salida (KLD medio 0,0777, acuerdo top-1 del 89,04 % frente a bf16).
- Despliegue en GPUs float16 (T4): con perplejidad de 8,582 en wikitext-2 y activación máxima de 406, muy por debajo del límite de float16, el modelo es viable en hardware sin soporte bf16 nativo.
- Integración en flujos de trabajo con Unsloth: carga directa con `FastLanguageModel.from_pretrained(..., load_in_4bit = True)` y entrenamiento LoRA posterior sin recuantizar, reduciendo el tiempo de arranque en pipelines de experimentación.

## Benchmarks y rendimiento

Evaluación en wikitext-2 test (64 x 1024 tokens), KLD de distribuciones next-token frente a bf16:

| Modelo | Tamano | PPL | KLD mean | KLD p99 | Top-1 agreement |
|---|---|---|---|---|---|
| bf16 source | 113,7 GB | 8,5368 | - | - | - |
| Experts-only NF4, bf16 n-gram table | 65,9 GB | 8,5764 | 0,0777 | 0,875 | 88,95% |
| Experts-only NF4, FP8 n-gram table (este modelo) | 45,4 GB | 8,5710 | 0,0777 | 0,849 | 89,04% |
| Unsloth default on-the-fly `load_in_4bit` | - | 8,7840 | 0,1467 | 1,432 | 84,33% |

Resultados en T4 (fp16, 10 pasos LoRA sobre q/k/v/o, después generación):

| Setup | Modelo | Colocación | VRAM pico | RAM host | s/paso tras warm-up | Pérdidas vs bf16 |
|---|---|---|---|---|---|---|
| Kaggle 2x T4 (31 GB RAM) | FP8-table build | 2 GPUs, 4 de 40 capas en RAM | 12,3 / 13,3 GiB | 19,0 GiB pico | 8,5 a 9,9 | dentro de 0,03 por paso |
| Colab T4 high-RAM (51 GB RAM) | bf16-table build | 1 GPU, 25 de 40 capas en RAM | 12,6 GiB | 35,5 GiB pico (22 GiB de caché reclamable) | 9,1 a 10,5 | dentro de 0,034 por paso |

En float16 (T4): PPL 8,582 con tabla FP8 y 8,584 con tabla bf16; activación máxima 406. En 10 pasos LoRA (atención + compartido + expertos enrutados, misma semilla y datos): pérdida final 1,300 aquí, 1,278 para el modelo bf16 y 1,363 para la carga 4-bit por defecto.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; en entrenamiento LoRA sobre T4 se han medido 12,3 a 12,6 GiB de VRAM pico con descarga de capas a RAM del host.
- GPU recomendadas: T4 (16 GB) con `offload_layers = "auto"`; 2x T4 en Kaggle; el modelo requiere Unsloth 2026.12.9 o superior para repartirse entre dos T4.
- Cabe en GPU consumer: sí, en T4 de 16 GB con descarga de capas; en una T4 de 16 GB no hay espacio para LoRA sobre las pilas de expertos, por lo que hay que limitar `target_modules` a `q_proj`, `k_proj`, `v_proj`, `o_proj`.
- Opciones de despliegue: Unsloth (obligatorio; transformers + bitsandbytes por separado falla con error de shape mismatch al cargar las pilas de expertos 4-bit). Otras opciones (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: 8,5 a 9,9 s por paso LoRA tras warm-up en 2x T4; 9,1 a 10,5 s por paso en 1x T4 con 25 capas en RAM. Throughput de inferencia: no disponible.
- RAM del host necesaria: 19,0 GiB pico en 2x T4; 35,5 GiB pico en 1x T4 (22 GiB de caché de fichero reclamable).
- Disco: el build de 45,4 GB cabe en el límite de escritura de Kaggle (~50 GB); el build de 65,9 GB no.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL wikitext-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B unsloth bnb-4bit (este) | 35B (A3B) | no disponible | 8,5710 | no disponible | Hugging Face, 45,4 GB |
| Qwen4-35B-A3B unsloth bnb-4bit (tabla bf16) | 35B (A3B) | no disponible | 8,5764 | no disponible | Hugging Face, 65,9 GB |
| Qwen4-35B-A3B bf16 source | 35B (A3B) | no disponible | 8,5368 | no disponible | Hugging Face, 113,7 GB |
| Unsloth default on-the-fly 4-bit | 35B (A3B) | no disponible | 8,7840 | no disponible | carga bajo demanda |

No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Es un build de prueba ("Testing build"), no una versión estable de producción.
- Plain transformers + bitsandbytes no puede cargar las pilas de expertos 4-bit: falla con error de shape mismatch. Es obligatorio usar Unsloth.
- En una T4 de 16 GB no hay espacio para LoRA sobre las pilas de expertos; hay que excluir `gate_proj`, `up_proj` y `down_proj` de `target_modules`.
- El build de 65,9 GB (tabla n-gram en bf16) no cabe en el límite de disco de Kaggle (~50 GB).
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no están disponibles en la información proporcionada.
- La longitud de contexto no está disponible en la información proporcionada.
- El recuento de parámetros no está verificado; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.
- La cuantización introduce una degradación medible: KLD medio de 0,0777 y acuerdo top-1 del 89,04 % frente a bf16, con PPL 8,5710 frente a 8,5368.
- En float16 (T4) la perplejidad sube ligeramente a 8,582 (tabla FP8) y 8,584 (tabla bf16).
- No se han publicado resultados de benchmarks estándar ni evaluación de sesgos o alucinaciones en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Variante con tabla n-gram en bf16: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-bf16ngram
- Repositorio Unsloth: no disponible en la información proporcionada.
- Paper, blog o demo: no disponible en la información proporcionada.
