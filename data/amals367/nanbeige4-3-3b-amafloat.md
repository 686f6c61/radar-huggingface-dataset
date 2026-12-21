# AmaLS367/Nanbeige4.3-3B-AmaFloat

## Resumen

Nanbeige4.3-3B-AmaFloat es una redistribución del modelo Nanbeige4.3-3B de Nanbeige, empaquetado en el formato propietario AmaFloat por el usuario AmaLS367. No se trata de un finetune ni de una cuantización: los pesos BF16 originales se conservan bit a bit (201 de 201 tensores verificados) y se comprimen sin pérdida mediante codificación Huffman del byte alto de cada valor BF16, dejando el byte bajo en bruto. El resultado ocupa 5,616 GB en disco (67,3 % del BF16 original) y reduce la VRAM del modelo completo de 8914 MiB a 6706 MiB.

El modelo base Nanbeige4.3-3B es un transformer con capas en bucle (`num_loops: 2`): sus 22 capas se ejecutan dos veces por token, lo que implica que cada token recorre los pesos dos veces. AmaFloat explota esta característica manteniendo los pesos codificados en VRAM y decodificándolos dentro de un kernel CUDA persistente (megakernel) con el mismo orden de evaluación FMA que el kernel BF16 estándar, de modo que los logits son idénticos a los del checkpoint original.

Su relevancia radica en que permite ejecutar un modelo de 3B en BF16 exacto (sin pérdida de precisión) en GPUs con menos VRAM, a costa de una penalización de velocidad en GPUs con poca capacidad de cómputo por byte de ancho de banda (20 % más lento en una Tesla T4). Requiere un runtime propio (AmaFloat, escrito en Rust) y no es cargable directamente con `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas en bucle (looped transformer), 22 capas × 2 loops por token |
| Parámetros totales | no disponible (modelo base de 3B, cifra exacta no publicada en la información disponible) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no es cuantización; compresión sin pérdida de pesos BF16 (formato `.amaf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.amaf` (formato propietario AmaFloat, 2 shards); decodificable a `.safetensors` BF16 byte a byte |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea un transformer con capas en bucle: las 22 capas se ejecutan dos veces por token (`num_loops: 2`), con una caché KV por pasada y una normalización final aplicada al residuo entre pasadas. Esta arquitectura implica que cada token recorre los pesos dos veces, lo que duplica el tráfico de memoria durante la decodificación y motiva la compresión de pesos.

AmaFloat no modifica el entrenamiento ni los pesos: aplica una codificación Huffman canónica de longitud limitada al byte alto de cada valor BF16 (signo, exponente y bit superior de mantisa, con ~2,6 bits de entropía en redes entrenadas) y almacena el byte bajo (cola de mantisa) en bruto. La decodificación se realiza en registros dentro del GEMV, con el mismo orden de evaluación FMA que el kernel BF16 plano. El comando `amafloat verify` decodifica los 201 tensores de los 2 shards y comprueba que coinciden byte a byte con el original. El modo `--hz` mantiene los pesos codificados en VRAM y ejecuta el paso de decodificación completo en un único kernel CUDA persistente. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, tags `conversational`).
- Razonamiento y generación de código: capacidades heredadas del modelo base Nanbeige4.3-3B, no detalladas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Inferencia con pesos BF16 exactos (bit-identical) mediante el runtime AmaFloat.
- Decodificación en un megakernel CUDA persistente con pesos comprimidos en VRAM (`--hz`).
- Restauración del checkpoint original a `.safetensors` para uso con cualquier runtime.

## Casos de uso

- Inferencia de precisión BF16 exacta en GPUs con VRAM limitada: el modelo completo ocupa 6706 MiB con `--hz` frente a 8914 MiB en BF16, lo que permite ejecutarlo en GPUs de 8 GB donde el checkpoint original no cabe con margen.
- Evaluación reproducible de modelos: al ser bit-exacto (perplejidad WikiText-2 idéntica, 21,5205 en ambos casos), sirve para comparar resultados sin introducir error de cuantización.
- Investigación sobre compresión sin pérdida de pesos: el formato `.amaf` y el megakernel de decodificación en GEMV son un caso de estudio para técnicas de compresión de pesos en inferencia.
- Despliegue en entornos con almacenamiento restringido: el repo ocupa 5,616 GB frente a 8,340 GB del BF16, un 32,7 % menos en disco.
- Prototipado en Colab gratuito (Tesla T4, 16 GB): el notebook oficial permite ejecutar el modelo en una T4 con 15,0 tok/s de decodificación.
- Conversación de texto general: el pipeline es `text-generation` con tag `conversational`, adecuado para chatbots y asistentes de texto en el runtime AmaFloat.
- Restauración a `.safetensors` para pipelines existentes: el comando `amafloat decompress` recupera el checkpoint original byte a byte para usar con `transformers`, vLLM u otros runtimes.

## Benchmarks y rendimiento

Datos medidos en Tesla T4 (16 GB, sm_75, Colab gratuito, driver 580.82, CUDA 13.0):

| Métrica | BF16 `.safetensors` | AmaFloat `.amaf` + `--hz` |
|---|---|---|
| Tamaño en disco | 8,340 GB | 5,616 GB (67,3 %) |
| Pesos GEMV en VRAM | 7953 MiB | 5487 MiB (−31 %) |
| VRAM, modelo completo | 8914 MiB | 6706 MiB |
| Decodificación (batch 1, media de 3 rondas) | 18,7 tok/s (18,70–18,73) | 15,0 tok/s (15,00–15,04) |
| Perplejidad WikiText-2 (`wiki.test.raw`, 1023 tokens) | 21,5205 | 21,5205 (logits idénticos) |
| Carga (2 núcleos de CPU) | 43,1 s | 76,9 s |

Comparación frente a `transformers` (misma T4, BF16, atención eager): los mismos 5 tokens siguientes para el prompt por defecto (el 4.º y el 5.º intercambiados), perplejidad 21,5536 frente a 21,5205 sobre los mismos 1023 tokens (NLL −0,05 %), diferencia atribuida al orden de suma sobre 44 pasadas de capa. En un Nanbeige aleatorio pequeño (3 capas × 2 loops), el megakernel está tan cerca del modelo en `fp32` como el propio BF16 de `transformers`.

## Requisitos de hardware

- VRAM para inferencia: 6706 MiB con AmaFloat `--hz` (modelo completo); 8914 MiB en BF16.
- Pesos GEMV en VRAM: 5487 MiB con AmaFloat frente a 7953 MiB en BF16.
- GPU recomendadas: Tesla T4 (medido), GPUs con CUDA sm_75 o superior. En GPUs memory-bound como las RTX 30/40 de portátil, los mismos kernels decodifican entre un 7 % y un 20 % más rápido que BF16 en otros modelos (dato del autor, no medido en este modelo).
- Cabe en GPU de consumo: sí, en GPUs de 8 GB o más con `--hz` (6706 MiB). No cabe en 4 GB ni siquiera con `--hz`.
- Opciones de despliegue: runtime AmaFloat (`amafloat-run`, escrito en Rust, requiere compilación con `cargo build --release`); notebook de Colab oficial; restauración a `.safetensors` mediante `amafloat decompress` para usar con `transformers` u otros runtimes. No es cargable directamente con `transformers`, vLLM, llama.cpp ni Ollama en formato `.amaf`.
- Latencia y throughput: 15,0 tok/s de decodificación en Tesla T4 con `--hz` (batch 1); 18,7 tok/s en BF16. Carga: 76,9 s con AmaFloat frente a 43,1 s en BF16 (2 núcleos de CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-AmaFloat | ~3B (cifra exacta no disponible) | no disponible | `.amaf`, BF16 sin pérdida | Apache 2.0 | Hugging Face (84 descargas, 1 like) |
| Nanbeige4.3-3B (base) | ~3B (cifra exacta no disponible) | no disponible | `.safetensors`, BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de ~3B en BF16 | no disponible | no disponible | `.safetensors` | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El formato `.amaf` requiere el runtime AmaFloat; `transformers` no puede cargarlo directamente. Para usar el modelo con herramientas estándar hay que decompressar a `.safetensors` (5,616 GB → 8,340 GB en disco).
- La decodificación con `--hz` es un 20 % más lenta en Tesla T4 que en BF16, porque cada peso se decodifica dos veces por token y la T4 tiene poco cómputo por byte de ancho de banda.
- El tiempo de carga con AmaFloat es de 76,9 s frente a 43,1 s en BF16 (2 núcleos de CPU).
- No cabe en GPUs de 4 GB ni siquiera con `--hz`.
- La perplejidad frente a `transformers` difiere ligeramente (21,5205 frente a 21,5536, NLL −0,05 %) por el orden de suma sobre 44 pasadas de capa.
- Los datos de benchmarks se midieron únicamente en Tesla T4; no hay mediciones en otras GPUs para este modelo.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma del modelo base en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base enlaza a su propio README de licencia; conviene verificar las condiciones del modelo base Nanbeige4.3-3B antes de producción.
- El repo tiene muy poca adopción (84 descargas, 1 like), lo que limita la validación comunitaria del formato y del runtime.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Nanbeige4.3-3B-AmaFloat
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio GitHub de AmaFloat: https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Benchmarks de modelos: https://github.com/AmaLS367/AmaFloat/blob/master/docs/model-benchmarks.md#nanbeige43-3b-looped-layers
- Licencia del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/README.md
