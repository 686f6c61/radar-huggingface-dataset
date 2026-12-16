# kiyosh11/Qwen4-35B-A3B-UD-Q4_K_XL-IQ3S

## Resumen

Qwen4-35B-A3B-UD-Q4_K_XL-IQ3S es una recuantización comunitaria en formato GGUF del modelo Qwen4-35B-A3B, publicada por el usuario kiyosh11. Se trata de una variante de 3 bits (IQ3_S) generada a partir de la versión UD-Q4_K_XL de unsloth/Qwen4-35B-A3B-GGUF, pensada para reducir el tamaño en disco y facilitar la ejecución en GPUs con menos VRAM.

El modelo conserva la arquitectura original MoE de Qwen4-35B-A3B (con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B) pero solo modifica los 120 tensores de expertos enrutados (bloques blk.0 a blk.39, ffn_gate/up/down_exps), pasándolos de Q4_K/Q5_K a IQ3_S mediante la matriz de importancia de Unsloth. El resto de tensores (atención, SSM, expertos compartidos, embeddings, tabla engram/PLE y el bloque MTP blk.40) permanecen sin cambios.

El resultado pesa 28,7 GB (26,7 GiB) con 4,07 bits por peso, frente a los 36,2 GB del original. Es una recuantización de compromiso tamaño/velocidad, no sin pérdidas: la perplejidad pasa de 2,5848 a 2,6810 (+3,7 %) y la coincidencia del token top-1 es del 89,6 %. Su interés radica en que permite ejecutar un MoE de 35B en hardware donde la versión Q4_K_XL no cabe, manteniendo el bloque MTP para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con componentes SSM, expertos compartidos y bloque MTP) |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S en expertos enrutados; Q4_K/Q5_K sin cambios en el resto de tensores; 4,07 BPW globales |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (912 tensores, 0 avisos de cuantización) |

## Arquitectura y entrenamiento

La ficha corresponde a una recuantización, no a un entrenamiento nuevo. El modelo base Qwen4-35B-A3B es un Mixture of Experts con 35B parámetros totales y unos 3B activos por token, cuya arquitectura combina capas de atención con componentes SSM (state space model), expertos compartidos y una tabla engram/PLE. Incluye además un bloque MTP (multi-token prediction) en blk.40 que habilita decodificación especulativa en llama.cpp.

La modificación de kiyosh11 afecta exclusivamente a los 120 tensores de expertos enrutados (blk.0–blk.39, ffn_{gate,up,down}_exps), recuantizados de Q4_K/Q5_K a IQ3_S con la matriz de importancia de Unsloth. El resto de tensores no se toca. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni si hubo RLHF o DPO, ya que la model card no lo detalla.

## Capacidades

- Generación de texto en formato GGUF compatible con llama.cpp.
- Razonamiento y matemáticas: la model card reporta 10/10 en tareas prácticas de matemáticas, código, JSON, lógica y traducción.
- Generación de código y salida estructurada (JSON).
- Decodificación especulativa mediante el bloque MTP incluido (blk.40), con `--spec-type draft-mtp --spec-draft-n-max 2`.
- Soporte de tool calling y agentes: no disponible explícitamente en la model card.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en GPU de gama alta consumer: al pesar 28,7 GB, el modelo puede cargarse en GPUs con 24-32 GB de VRAM usando offload parcial, algo inviable con el original de 36,2 GB. Adecuado para entornos de desarrollo sin servidor dedicado.
- Servidores con VRAM limitada: en despliegues con A6000, RTX 4090 o similares, la reducción de 7,5 GB frente al Q4_K_XL permite mayor margen para contexto KV cache y batch.
- Decodificación especulativa de bajo coste: el bloque MTP incluido permite acelerar la generación en llama-server con `--spec-type draft-mtp`, útil en aplicaciones interactivas donde la latencia importa.
- Prototipado de agentes y pipelines con salida JSON: la model card reporta 10/10 en tareas de JSON y lógica, por lo que es utilizable en extracción estructurada y validación de esquemas.
- Generación de código asistida en local: el modelo mantiene calidad en tareas de código según la evaluación del autor, apto para autocompletado y revisión en IDE con llama.cpp.
- Evaluación comparativa de cuantizaciones: como caso de estudio para medir el impacto de IQ3_S frente a Q4_K_XL (perplejidad +3,7 %, KL 0,069, top-1 89,6 %), útil en investigación sobre trade-offs de cuantización.
- Traducción y tareas multilingües básicas: la model card indica 10/10 en traducción dentro de la batería práctica, aunque no se declaran idiomas oficiales.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación sobre ~2K tokens de prosa, código y matemáticas mezclados):

| Metrica | Valor |
|---|---|
| Perplejidad (fuente UD-Q4_K_XL → este modelo) | 2,5848 → 2,6810 (+3,7 %) |
| Divergencia KL media | 0,069 |
| Coincidencia token top-1 | 89,6 % |
| Tareas prácticas (math, code, JSON, logic, translation) | 10/10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~28,7 GB de pesos; con contexto y KV cache, se recomienda al menos 32 GB de VRAM para carga completa, o 24 GB con offload parcial a RAM.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 (48 GB), RTX 4090 (24 GB con offload parcial), RTX 3090 (24 GB con offload parcial).
- Cabe en consumer GPU: sí, en RTX 4090/3090 con offload parcial; no cabe en GPUs de 16 GB o menos sin offload significativo.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con `--jinja -ngl 99`; compatible con Ollama y LM Studio por formato GGUF; vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles; la model card recomienda `--spec-type draft-mtp --spec-draft-n-max 2` para acelerar la generación mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-Q4_K_XL-IQ3S (este) | 35B totales / ~3B activos | no disponible | GGUF, 28,7 GB, 4,07 BPW | Apache-2.0 | Recuantización IQ3_S de expertos; perplejidad +3,7 % |
| unsloth/Qwen4-35B-A3B-GGUF (UD-Q4_K_XL) | 35B totales / ~3B activos | no disponible | GGUF, 36,2 GB | Apache-2.0 | Modelo fuente, mayor calidad, mayor tamaño |
| Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | safetensors (presumible) | Apache-2.0 | Pesos completos; no disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, DeepSeek, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- Es una recuantización con pérdida: la perplejidad empeora un 3,7 % y solo el 89,6 % de tokens top-1 coinciden con el original; no es apta para tareas que exijan fidelidad máxima al modelo fuente.
- La cuantización IQ3_S afecta solo a expertos enrutados; el resto de tensores mantiene Q4_K/Q5_K, pero el impacto agregado en calidad debe validarse en el caso de uso concreto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; como todo modelo generativo, requiere validación en producción.
- Idiomas soportados: no declarados; no se garantiza cobertura multilingüe más allá de lo reportado en la batería práctica.
- Licencia Apache-2.0 heredada del modelo base; permite uso comercial, pero es una recuantización no oficial no afiliada a Unsloth ni al equipo Qwen.
- El autor advierte explícitamente que es un "size/speed trade, not a lossless quant".
- No se declara pipeline ni tarea en Hugging Face; el uso previsto es inferencia GGUF en llama.cpp.
- Contexto máximo no especificado; no asumir ventanas largas sin verificar la configuración de llama.cpp.

## Enlaces

- Hugging Face: https://huggingface.co/kiyosh11/Qwen4-35B-A3B-UD-Q4_K_XL-IQ3S
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Archivo de configuración de ejecución: RUN_IT.txt (incluido en el repositorio del modelo)
