# danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen (Alibaba). El checkpoint que nos ocupa, `danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit`, es una cuantización de 4 bits preparada por Daniel Han (Unsloth) para el entrenamiento y la inferencia eficientes con la librería Unsloth. El modelo base `unsloth/Qwen4-35B-A3B` es la fuente sin cuantizar en bf16 (113,7 GB), y esta versión lo reduce a 65,9 GB.

La particularidad de esta cuantización es que solo cuantiza los expertos enrutados (routed experts) de las 40 capas del decodificador con NF4 de bitsandbytes (blocksize 64, doble cuantización), mientras que mantiene en bf16 byte a byte el resto de componentes: atención completa con indexador QSA, Gated DeltaNet, experto compartido, router, normas, hyper-connections, proyecciones PLE, `embed_tokens`, `lm_head`, torre de visión y capa MTP. La tabla n-gram del módulo Engram/PLE se conserva en bf16.

El modelo resuelve el problema de ejecutar y afinar (fine-tuning con LoRA) un MoE multimodal de gran tamano en hardware modesto, incluidas GPUs consumer como la T4 de 16 GB, mediante planificación de offload a RAM de host. Es relevante ahora porque demuestra que es posible entrenar adaptadores LoRA sobre los expertos enrutados de un MoE de 56.800 millones de parámetros con pérdidas dentro de 0,03 por paso respecto al modelo bf16, algo impracticable con la carga de 4 bits estándar de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención completa + QSA indexer, Gated DeltaNet, expertos compartidos, hyper-connections, módulo Engram/PLE (n-gram) y torre de visión; 40 capas de decodificador |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | no disponible (el nombre indica 3B activos, dato no confirmado en la información proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (bitsandbytes, blocksize 64, doble cuantización) solo en expertos enrutados; resto en bf16; variante FP8 de la tabla n-gram en el repo `-fp8ngram` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers, compatible con Unsloth) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas de decodificador. Cada capa contiene expertos enrutados (`mlp.experts.gate_up_proj`, `mlp.experts.down_proj`) más un experto compartido y un router. La arquitectura incorpora atención completa con un indexador QSA, capas de Gated DeltaNet (atención lineal), hyper-connections, proyecciones PLE y un módulo Engram con tabla de embeddings n-gram particionada (`ple.ple_embedding.ngram_embedding.shard_*`). Incluye además una torre de visión (lo que habilita la tarea image-text-to-text) y una capa MTP (multi-token prediction).

En esta cuantización, solo los expertos enrutados se almacenan en NF4; el resto de pesos es idéntico byte a byte al fuente bf16. Los códigos de los expertos son bit-idénticos a los que produce la carga `load_in_4bit` de Unsloth en tiempo de carga. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la preservación en bf16 de los componentes sensibles a la precisión (atención, Gated DeltaNet, experto compartido, router, tabla n-gram) para minimizar la degradación, junto con el planificador `offload_layers = "auto"` que permite mantener capas del decodificador en RAM de host.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes mediante torre de visión integrada.
- Entrenamiento con LoRA, incluido LoRA sobre los expertos enrutados (`gate_proj`, `up_proj`, `down_proj`).
- Inferencia y fine-tuning en GPUs de baja VRAM mediante offload de capas a RAM de host.
- Predicción multi-token (capa MTP) como componente arquitectónico.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking / etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Fine-tuning de bajo rango en hardware consumer: con una T4 de 16 GB y `offload_layers = "auto"`, se puede entrenar LoRA sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) manteniendo 25 de 40 capas en RAM de host, con pérdidas dentro de 0,034 por paso respecto al modelo bf16.
- Adaptación de dominio sobre expertos enrutados: en GPUs con más VRAM (por ejemplo, 2x T4 en Kaggle con 31 GB de RAM), se puede incluir `gate_proj`, `up_proj` y `down_proj` en `target_modules` para afinar los expertos enrutados, con pérdidas dentro de 0,03 por paso.
- Experimentación en cuadernos gratuitos: la variante FP8-table (45,4 GB) cabe en el límite de escritura en disco de Kaggle (~50 GB), mientras que la build bf16-table (65,9 GB) no; útil para prototipado rápido en entornos cloud gratuitos.
- Inferencia multimodal image-text-to-text: al conservar la torre de visión en bf16, el modelo puede procesar pares imagen-texto para tareas de descripción o respuesta a preguntas visuales, aunque el contexto máximo no está documentado.
- Evaluación de calidad de cuantización: sirve como referencia para medir la degradación de una cuantización selectiva (PPL 8,5764 frente a 8,5368 del bf16, KLD media 0,0777) frente a la carga estándar de 4 bits (PPL 8,7840, KLD 0,1467).
- Despliegue con planificación de memoria: el planificador de offload permite servir el modelo en configuraciones de VRAM limitada, priorizando qué capas residen en GPU y cuáles en RAM de host.

## Benchmarks y rendimiento

Evaluación de perplejidad y divergencia sobre wikitext-2 test (64 secuencias de 1024 tokens, KLD de distribuciones next-token frente a bf16):

| Modelo | Tamano | PPL | KLD media | KLD p99 | Acuerdo top-1 |
|---|---|---|---|---|---|
| Fuente bf16 | 113,7 GB | 8,5368 | - | - | - |
| Experts-only NF4, tabla n-gram bf16 (este repo) | 65,9 GB | 8,5764 | 0,0777 | 0,875 | 88,95% |
| Experts-only NF4, tabla n-gram FP8 | 45,4 GB | 8,5710 | 0,0777 | 0,849 | 89,04% |
| Carga 4 bits estándar de Unsloth (cuantiza también atención, Gated DeltaNet y experto compartido) | - | 8,7840 | 0,1467 | 1,432 | 84,33% |

Resultados en T4 (fp16, 10 pasos LoRA sobre q/k/v/o y generación posterior):

| Configuración | Modelo | Colocación | VRAM pico | RAM de host | s/paso tras warm-up | Pérdidas frente a bf16 |
|---|---|---|---|---|---|---|
| Kaggle 2x T4 (31 GB RAM) | Build tabla FP8 | 2 GPUs, 4 de 40 capas en RAM | 12,3 / 13,3 GiB | 19,0 GiB pico | 8,5 a 9,9 | dentro de 0,03 por paso |
| Colab T4 high-RAM (51 GB RAM) | Build tabla bf16 | 1 GPU, 25 de 40 capas en RAM | 12,6 GiB | 35,5 GiB pico (22 GiB de caché de fichero reclamable) | 9,1 a 10,5 | dentro de 0,034 por paso |

Con cómputo float16 (como en T4): PPL 8,582 con la tabla FP8 y 8,584 con la tabla bf16; la activación máxima es 406, muy por debajo del límite de float16. En 10 pasos LoRA (atención + compartido + expertos enrutados, misma semilla y datos): pérdida final 1,300 aquí, 1,278 en el modelo bf16 y 1,363 en la carga 4 bits estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 65,9 GB en disco y requiere offload a RAM de host en GPUs pequeñas.
- GPU recomendadas: T4 (16 GB) funciona con offload de capas; 2x T4 en Kaggle con 31 GB de RAM de host; GPUs con más VRAM reducen la necesidad de offload.
- Cabe en GPU consumer: sí, en T4 de 16 GB con `offload_layers = "auto"` (VRAM pico de 12,3 a 12,6 GiB). En una T4 de 16 GB no hay espacio para LoRA sobre los expertos, por lo que debe limitarse `target_modules` a `q_proj`, `k_proj`, `v_proj`, `o_proj`.
- Opciones de despliegue: Unsloth es obligatorio para cargar las pilas de expertos en 4 bits; transformers + bitsandbytes estándar falla con un error de desajuste de formas. Para colocar un modelo sobre dos T4 de Kaggle se necesita la rama `gguf-offload-multi-gpu` de Unsloth (no fusionada aún); en la release main actual la carga usa una T4 más offload a RAM.
- Latencia y throughput: 8,5 a 10,5 segundos por paso LoRA tras warm-up en T4; throughput de inferencia no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B unsloth bnb-4bit) | ~56,8 B totales | no disponible | safetensors NF4 + bf16 | no disponible | 65,9 GB; PPL 8,5764; KLD media 0,0777 |
| Qwen4-35B-A3B fuente bf16 (`unsloth/Qwen4-35B-A3B`) | ~56,8 B totales | no disponible | safetensors bf16 | no disponible | 113,7 GB; PPL 8,5368 |
| Variante FP8-table (`danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram`) | ~56,8 B totales | no disponible | safetensors NF4 + FP8 n-gram | no disponible | 45,4 GB; PPL 8,5710; cabe en disco de Kaggle |
| Carga 4 bits estándar de Unsloth | ~56,8 B totales | no disponible | 4 bits (todos los componentes) | no disponible | PPL 8,7840; KLD media 0,1467; menor fidelidad |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría (por ejemplo, otros MoE multimodales) en la información proporcionada.

## Limitaciones y advertencias

- La carga requiere Unsloth; transformers + bitsandbytes estándar no puede cargar las pilas de expertos en 4 bits y falla con error de desajuste de formas.
- En una T4 de 16 GB no cabe LoRA sobre los expertos enrutados; debe limitarse `target_modules` a las proyecciones de atención.
- El límite de escritura en disco de Kaggle (~50 GB) impide descargar la build de 65,9 GB; solo cabe la variante FP8 de 45,4 GB.
- La colocación multi-GPU en 2x T4 requiere una rama no fusionada de Unsloth (`gguf-offload-multi-gpu`).
- El offload a RAM de host exige mucha memoria del sistema: 35,5 GiB pico en Colab high-RAM (22 GiB de caché de fichero reclamable) y 19,0 GiB en Kaggle 2x T4.
- Se trata de una "testing build" según el autor, no de una versión de producción estable.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- No se documentan sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto; deben evaluarse empíricamente antes de usarlo en producción.
- El modelo base se identifica como `unsloth/Qwen4-35B-A3B`; la información sobre el modelo original de Qwen y sus condiciones de uso no está incluida en los datos proporcionados.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Variante FP8 n-gram: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram
- Unsloth: https://github.com/unslothai/unsloth
- Papers, blogs, repos y demos adicionales: no disponible en la información proporcionada.
