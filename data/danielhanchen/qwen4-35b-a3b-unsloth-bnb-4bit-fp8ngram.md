# danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, distribuido originalmente por Unsloth en formato bf16. Esta ficha concreta corresponde a una cuantizacion pre-empaquetada publicada por danielhanchen (Daniel Han, mantenedor de Unsloth) bajo el identificador `Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram`, pensada para cargarse directamente con `FastLanguageModel.from_pretrained(..., load_in_4bit=True)` sin cuantizar en tiempo de carga.

La particularidad de esta build es que solo cuantiza los expertos enrutados del MoE (40 capas de decoder) a NF4 de bitsandbytes con bloques de 64 y doble cuantizacion, mientras que mantiene en bf16 el resto de componentes (atencion completa, indexador QSA, Gated DeltaNet, experto compartido, router, normas, hyper-connections, proyecciones PLE, `embed_tokens`, `lm_head`, torre de vision y capa MTP). La tabla n-gram del modulo Engram/PLE se guarda en FP8 (F8_E4M3 con escala por tensor), tomada del checkpoint FP8 oficial de Qwen.

El resultado es un checkpoint de 45,4 GB (frente a los 113,7 GB del bf16 original) que preserva casi por completo la calidad del modelo fuente: perplejidad de 8,5710 frente a 8,5368 del bf16 en wikitext-2, con una concordancia top-1 del 89,04 %. Es una build de pruebas orientada a entrenamiento LoRA en GPUs pequenas (T4 de 16 GB) y a despliegues con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa, Gated DeltaNet, indexador QSA, hyper-connections, modulo Engram/PLE con tabla n-gram y torre de vision (qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el identificador A3B sugiere aproximadamente 3B activos, dato no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible (la carga de ejemplo usa `max_seq_length=2048`) |
| Tipos de cuantizacion | Expertos enrutados en NF4 (bitsandbytes, blocksize 64, doble cuantizacion); tabla n-gram PLE en FP8 E4M3 con escala por tensor; resto en bf16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers, con `Params4bit` de bitsandbytes para expertos) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de decoder. Combina atencion completa con un indexador QSA, capas Gated DeltaNet (atencion lineal de estado recurrente), un experto compartido junto a los expertos enrutados, hyper-connections, proyecciones PLE y un modulo Engram con tabla n-gram. Incluye ademas una torre de vision (de ahi el pipeline `image-text-to-text`) y una capa MTP (multi-token prediction).

Esta build no reentrena el modelo: es una conversion de cuantizacion del checkpoint bf16 de Unsloth. Los codigos de los expertos son identicos bit a bit a los que produce `load_in_4bit` en tiempo de carga de Unsloth, y la tabla n-gram se copia literalmente del checkpoint FP8 oficial de Qwen. El resto de tensores se mantiene byte-identico al fuente. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni las fases de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento: el modelo es un LLM de proposito general con modo de razonamiento, segun la arquitectura del modelo base.
- Procesamiento de imagen y texto: el pipeline declarado es `image-text-to-text`, lo que implica entrada multimodal con torre de vision.
- Codigo y matematicas: capacidades esperables en la familia Qwen, aunque no se aportan evaluaciones especificas en la informacion disponible.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Entrenamiento LoRA: soportado, incluido LoRA sobre los expertos enrutados (`gate_proj`, `up_proj`, `down_proj`), con `offload_layers="auto"` para descargar capas a RAM de host.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` presente en el repo.

## Casos de uso

- Fine-tuning LoRA en GPUs de consumo: con 45,4 GB en disco y 12,3-12,6 GiB de VRAM pico en T4, permite entrenar adaptadores sobre un MoE de 56,8B parametros en hardware modesto, descargando capas a RAM de host.
- Entrenamiento en Kaggle o Colab: el limite de escritura de disco de Kaggle (~50 GB) admite esta build de 45,4 GB, mientras que la variante de 65,9 GB no cabe; util para experimentacion reproducible en notebooks.
- Despliegue con memoria limitada: al reducir el peso de 113,7 GB a 45,4 GB manteniendo una perplejidad casi identica, sirve para servir el modelo en nodos con VRAM ajustada.
- Ajuste fino sobre tareas multimodales: al conservar la torre de vision en bf16, permite adaptar el modelo a tareas image-text sin degradar el encoder visual.
- Investigacion sobre cuantizacion selectiva: la build es un caso de estudio de cuantizar solo expertos y dejar el resto en bf16, con metricas KLD y concordancia top-1 publicadas.
- Prototipado de asistentes con contexto corto: la carga de ejemplo usa 2048 tokens, adecuada para pruebas de generacion y evaluacion rapida antes de escalar.

## Benchmarks y rendimiento

Evaluacion en wikitext-2 test (64 secuencias de 1024 tokens), KLD de distribuciones de siguiente token frente al bf16:

| Modelo | Tamano | PPL | KLD media | KLD p99 | Concordancia top-1 |
|---|---|---|---|---|---|
| Fuente bf16 | 113,7 GB | 8,5368 | - | - | - |
| Solo expertos NF4, tabla n-gram bf16 | 65,9 GB | 8,5764 | 0,0777 | 0,875 | 88,95 % |
| Solo expertos NF4, tabla n-gram FP8 (esta build) | 45,4 GB | 8,5710 | 0,0777 | 0,849 | 89,04 % |
| `load_in_4bit` por defecto de Unsloth | - | 8,7840 | 0,1467 | 1,432 | 84,33 % |

Con computo en float16 (como en T4): PPL 8,582 con tabla FP8 y 8,584 con tabla bf16. La activacion maxima es 406, muy por debajo del limite de float16. En un LoRA de 10 pasos (atencion, compartido y expertos enrutados, misma semilla y datos), la perdida final es 1,300 en esta build, 1,278 en la bf16 y 1,363 en la carga 4-bit por defecto.

Resultados en T4 (fp16, 10 pasos LoRA sobre q/k/v/o y generacion):

| Entorno | Build | Colocacion | VRAM pico | RAM de host | s/paso tras calentamiento | Perdidas vs bf16 |
|---|---|---|---|---|---|---|
| Kaggle 2x T4 (31 GB RAM) | tabla FP8 | 2 GPUs, 4 de 40 capas en RAM | 12,3 / 13,3 GiB | 19,0 GiB pico | 8,5 a 9,9 | dentro de 0,03 por paso |
| Colab T4 high-RAM (51 GB RAM) | tabla bf16 | 1 GPU, 25 de 40 capas en RAM | 12,6 GiB | 35,5 GiB pico (22 GiB de cache de fichero recuperable) | 9,1 a 10,5 | dentro de 0,034 por paso |

## Requisitos de hardware

- VRAM de inferencia: no se publican cifras de inferencia; en entrenamiento LoRA la VRAM pico medida es de 12,3 a 12,6 GiB en T4 de 16 GB.
- RAM de host: entre 19 y 35,5 GiB segun la configuracion, por el offload de capas (`offload_layers="auto"`).
- GPU recomendadas: T4 de 16 GB como minimo documentado; GPUs con mas VRAM permiten mantener mas capas en dispositivo. No se documentan A100, H100 ni RTX 4090 en la informacion disponible.
- En consumer GPU: cabe en T4 con offload a RAM; en una GPU de 16 GB no hay espacio para LoRA sobre los expertos, por lo que se recomienda limitar `target_modules` a `q_proj`, `k_proj`, `v_proj`, `o_proj`.
- Despliegue: cargador Unsloth (`FastLanguageModel`); transformers con bitsandbytes no puede cargar las pilas de expertos 4-bit (error de shape mismatch). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8,5-9,9 s/paso en Kaggle 2x T4 y 9,1-10,5 s/paso en Colab T4 high-RAM durante el entrenamiento LoRA; no se publica throughput de inferencia.
- Multi-GPU: repartir el modelo entre dos T4 de Kaggle requiere la rama `gguf-offload-multi-gpu` de Unsloth (no fusionada); en `main` se usa una T4 mas offload a RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (wikitext-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (NF4 expertos + tabla FP8) | 56,8B totales | no disponible | 8,5710 | no disponible | Hugging Face, 740 descargas |
| `danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit` (tabla bf16) | 56,8B totales | no disponible | 8,5764 | no disponible | Hugging Face |
| `unsloth/Qwen4-35B-A3B` (bf16) | 56,8B totales | no disponible | 8,5368 | no disponible | Hugging Face |
| Carga 4-bit por defecto de Unsloth | 56,8B totales | no disponible | 8,7840 | no disponible | generada en tiempo de carga |

No se dispone de comparacion con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Build de pruebas: la propia model card la etiqueta como "testing build", no como version de produccion.
- Perdida de calidad respecto al bf16: KLD media de 0,0777 y p99 de 0,849, con concordancia top-1 del 89,04 %; un 11 % de tokens cambia de prediccion top-1.
- Compatibilidad restringida: transformers con bitsandbytes falla al cargar las pilas de expertos 4-bit; es obligatorio usar Unsloth.
- LoRA limitado en GPUs de 16 GB: no cabe LoRA sobre los expertos enrutados; hay que restringir los modulos objetivo.
- Offload a RAM obligatorio en GPUs pequenas: requiere entre 19 y 35,5 GiB de RAM de host, lo que puede no estar disponible en entornos compartidos.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base `unsloth/Qwen4-35B-A3B` y del original de Qwen.
- Idiomas no disponibles: no se documenta cobertura linguistica.
- Riesgo de alucinacion y sesgos: no se aportan evaluaciones de sesgo ni de robustez en la informacion disponible.
- Contexto: la carga de ejemplo usa 2048 tokens; no se confirma la ventana maxima real.
- Multi-GPU: el reparto entre dos T4 requiere una rama no fusionada de Unsloth, lo que anade riesgo de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit-fp8ngram
- Variante con tabla n-gram bf16: https://huggingface.co/danielhanchen/Qwen4-35B-A3B-unsloth-bnb-4bit
- Modelo base en Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B
- Unsloth (repositorio): https://github.com/unslothai/unsloth
