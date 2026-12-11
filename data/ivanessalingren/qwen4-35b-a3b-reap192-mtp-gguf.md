# ivanessalingren/Qwen4-35B-A3B-REAP192-MTP-GGUF

## Resumen

Qwen4-35B-A3B-REAP192-MTP-GGUF es una cuantización GGUF derivada del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario independiente ivanessalingren. No es un modelo entrenado desde cero, sino una conversión de posentrenamiento que aplica poda de expertos (pruning) sobre la arquitectura MoE original y genera tres presets de cuantización mixta orientados a inferencia local con llama.cpp. El autor parte del GGUF Q8_0 de Unsloth y reduce los expertos enrutados de 256 a 192 por capa en las 41 capas del modelo, manteniendo el enrutamiento top-8.

La relevancia de esta ficha radica en que demuestra una técnica concreta para reducir el peso de un MoE grande (48.116.926.336 parámetros totales declarados en safetensors) sin reentrenar, conservando la capa MTP (multi-token prediction) integrada y el shard Engram de n-gramas en IQ4_NL. El resultado son ficheros de entre 19,73 GiB y 25,27 GiB que caben en GPUs de consumo de 12 a 24 GB con offload parcial, algo imposible con el modelo completo en Q8_0.

La licencia es Apache 2.0, lo que facilita el uso comercial, aunque el modelo hereda las limitaciones y sesgos del Qwen4 original. No hay información sobre idiomas soportados ni sobre el contexto nativo del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutamiento top-8, capa MTP integrada y shard Engram de n-gramas |
| Parametros totales | 48.116.926.336 (dato de safetensors del repo) |
| Parametros activos | 3B (según el nombre A3B del modelo base) |
| Longitud de contexto | no disponible (los benchmarks usan hasta 20.480 tokens en decodificación) |
| Tipos de cuantizacion | IQ4_XS, IQ3_XXS, IQ2_XS (mixtas con overrides Q6_K, Q8_0, Q4_K, IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por preset) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que activa aproximadamente 3B parámetros por token mediante enrutamiento top-8. Esta versión REAP192 conserva esa arquitectura pero reduce el número de expertos enrutados de 256 a 192 en cada una de las 41 capas, incluido el bloque MTP 40. El autor aplicó una adaptación de Cerebras REAP a GGUF usando los segundos momentos de entrada del imatrix y las normas al cuadrado de las columnas de la proyección down en Q8_0, con la puntuación `sqrt(sum_j(in_sum2[e,j] * ||W_down[e,:,j]||²))`. Se conservaron los 192 mejores de cada capa y se rebanaron los tensores de expertos, las entradas del router y las estadísticas del imatrix con los mismos índices.

No hubo entrenamiento ni fine-tuning: es una conversión de posentrenamiento. La calibración se hizo con llama-imatrix en CUDA con `-c 2048 -b 512 --chunks 48 --nextn --parse-special`, mezclando WikiText-2 en inglés, Wikipedia en ruso, razonamiento GSM8K, MBPP/Python, código multilingüe y ejemplos de tool-call en ChatML. La requantización se ejecutó una vez por preset con `--allow-requantize` y `--keep-split`, manteniendo los routers en F32 y aplicando overrides Q6_K a las proyecciones de salida, atención, SSM, expertos compartidos, mHC y MTP, con el indexador disperso y la salida mHC en Q8_0. Los expertos enrutados del MTP usan Q4_K; los embeddings de tokens usan Q6_K en IQ4_XS e IQ3_XXS, e IQ4_NL en IQ2_XS.

## Capacidades

- Generación de texto conversacional en formato ChatML, con soporte de plantilla Jinja (`--jinja`).
- Razonamiento con modo thinking habilitado, usado en la evaluación de HumanEval con un límite de 4.096 tokens.
- Generación de código: HumanEval evaluado con una muestra por tarea.
- Razonamiento matemático: el corpus de calibración incluye GSM8K.
- Tool calling / function calling: el imatrix se calibró con ejemplos de tool-call en ChatML.
- Decodificación especulativa mediante la capa MTP integrada (`--spec-type draft-mtp`), con hasta 3 tokens de borrador.
- Recuperación de contexto largo: NIAH con 7/7 aciertos en todas las variantes con 8.954 tokens de prompt.
- Capacidad multilingüe parcial: la calibración incluye Wikipedia en ruso y código multilingüe, aunque no se declaran idiomas oficiales.

## Casos de uso

- Asistente de código en estación de trabajo local: con IQ4_XS (25,27 GiB en dos shards) y una RTX 4090 de 24 GB, se puede ejecutar con offload parcial del shard Engram a CPU y SSD, ofreciendo generación de código con tool calling en un entorno sin conexión.
- Evaluación de técnicas de poda en MoE: investigadores pueden comparar el impacto de reducir de 256 a 192 expertos usando las métricas de perplejidad y HumanEval publicadas como referencia reproducible.
- Despliegue de bajo coste en GPU de 12 GB: con IQ3_XXS (21,93 GiB) o IQ2_XS (19,73 GiB) en una RTX 3060 o 4070, útil para prototipos de agentes conversacionales con contexto corto.
- Razonamiento multi-paso con decodificación especulativa: la capa MTP permite acelerar la decodificación de 57 a 75 tok/s en IQ3_XXS, adecuado para pipelines de agentes que encadenan varias llamadas.
- Procesamiento de documentos largos con NIAH: la ventana de 8.954 tokens evaluada con 7/7 aciertos permite tareas de extracción y respuesta sobre contexto moderado en IQ4_XS.
- Experimentación con cuantización mixta: el repo documenta la receta exacta (imatrix, overrides por tensor, rebanado de estadísticas) para que otros reproduzcan el proceso sobre otros MoE.

## Benchmarks y rendimiento

Resultados publicados por el autor en Colab con NVIDIA L4 (22,5 GiB) y llama.cpp CUDA. La perplejidad usa el conjunto completo de test de WikiText-2 y ~30k tokens reservados de Wikipedia en ruso. HumanEval usa una muestra por tarea con thinking y tope de 4.096 tokens. La decodificación usa un prompt y un slot, con contexto 8.192 desactivado y 20.480 activado.

| Build | WikiText-2 PPL (menor es mejor) | RU Wiki PPL (menor es mejor) | HumanEval (mayor es mejor) | Decode tok/s, MTP off → on |
|---|---:|---:|---:|---:|
| Q8_0 baseline | 7,5200 | 6,2034 | — | — |
| REAP192 Q8_0 | 7,6334 | 6,2557 | 102/164 | 16,04 → 19,62 |
| IQ4_XS | 7,6696 | 6,2852 | 104/164 | 57,80 → 67,64 |
| IQ3_XXS | 7,9787 | 6,5288 | 117/164 | 57,19 → 74,97 |
| IQ2_XS | 8,8335 | 7,5731 | 86/164 | 59,26 → 77,25 |

La recuperación NIAH puntuó 7/7 en todas las variantes con 8.954 tokens de prompt. Las filas Q8_0 son referencias con offload parcial de GPU.

## Requisitos de hardware

- VRAM estimada: IQ4_XS ocupa 25,27 GiB en dos shards (14,54 GiB el primero); IQ3_XXS 21,93 GiB (11,20 GiB el primero); IQ2_XS 19,73 GiB (9,00 GiB el primero). Hay que sumar KV cache y buffers de runtime.
- GPU recomendadas: RTX 3090 / 4090 (24 GB) y L4 (24 GB) para IQ4_XS; RTX 4060 Ti 16 GB para IQ3_XXS o IQ4_XS a contexto corto; RTX 3060 12 GB y RTX 4070 12 GB para IQ3_XXS o IQ2_XS; RTX 3080 10 GB y RTX 4060 8 GB para IQ2_XS con offload parcial a CPU.
- Cabe en GPU de consumo: sí, en las configuraciones anteriores con offload del shard Engram (10,73 GiB idéntico en los tres presets) a CPU y SSD.
- Opciones de despliegue: llama.cpp con soporte qwen4exp y `draft-mtp` (llama-server). El ejemplo del autor usa `-ngl 99 -fa on -c 4096 -np 1 -ot per_layer_token_embd=CPU --load-mode mmap --lazy-mode on --spec-type draft-mtp --spec-draft-n-max 3 --jinja`.
- Latencia y throughput: decodificación de 57,80 → 67,64 tok/s en IQ4_XS, 57,19 → 74,97 en IQ3_XXS y 59,26 → 77,25 en IQ2_XS con MTP activado, medidos en L4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (REAP192) | 48,1B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Poda a 192 expertos, MTP y Engram |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors, GGUF | Modelo original sin poda |
| Qwen4-35B-A3B-GGUF de Unsloth | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Fuente del Q8_0 usado aquí |

No se dispone de datos de benchmarks del modelo base ni de Unsloth en la información proporcionada, por lo que no se puede comparar rendimiento directamente.

## Limitaciones y advertencias

- La poda de 256 a 192 expertos degrada la perplejidad: IQ4_XS sube de 7,5200 (Q8_0 baseline) a 7,6696 en WikiText-2 y de 6,2034 a 6,2852 en ruso.
- IQ2_XS muestra una degradación notable: PPL 8,8335 en WikiText-2 y HumanEval de 86/164, frente a 117/164 en IQ3_XXS.
- El shard Engram de 10,73 GiB debe residir en CPU y SSD; sin SSD la latencia se degrada.
- Requiere una build de llama.cpp con soporte qwen4exp y `draft-mtp`; no funciona en versiones estándar.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de fidelidad factual.
- No se declaran idiomas soportados oficialmente; el soporte multilingüe es inferido de la calibración, no verificado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el proceso de poda ni sobre la calidad en producción.
- El modelo tiene 28 descargas y 0 likes en el momento de la ficha; es una publicación reciente (diciembre de 2026) sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ivanessalingren/Qwen4-35B-A3B-REAP192-MTP-GGUF
- Modelo base en GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Cerebras REAP: https://github.com/CerebrasResearch/reap
- Resultados raw de benchmarks: https://huggingface.co/ivanessalingren/Qwen4-35B-A3B-REAP192-MTP-GGUF/resolve/main/benchmarks_a100.json
- Carpeta IQ4_XS: https://huggingface.co/ivanessalingren/Qwen4-35B-A3B-REAP192-MTP-GGUF/tree/main/IQ4_XS
- Carpeta IQ3_XXS: https://huggingface.co/ivanessalingren/Qwen4-35B-A3B-REAP192-MTP-GGUF/tree/main/IQ3_XXS
- Carpeta IQ2_XS: https://huggingface.co/ivanessalingren/Qwen4-35B-A3B-REAP192-MTP-GGUF/tree/main/IQ2_XS
