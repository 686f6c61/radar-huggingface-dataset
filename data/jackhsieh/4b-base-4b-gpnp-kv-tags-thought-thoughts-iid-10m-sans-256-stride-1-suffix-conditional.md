# JackHsieh/4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-10M-sans-256.stride-1.suffix-conditional

## Resumen

El modelo `4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-10M-sans-256.stride-1.suffix-conditional` es un checkpoint de investigación desarrollado por el usuario JackHsieh, consistente en un ajuste por preentrenamiento continuado (continued pretraining) sobre Qwen/Qwen3-4B-Base. Su particularidad es que cada fragmento de documento de entrenamiento lleva antepuesto un bloque de "pensamiento" (thought) generado por otro modelo, delimitado por los tokens especiales `<|note|>` y `<|/note|>`, que describe los 8 tokens anteriores al fragmento. El objetivo es estudiar si la inserción de notas de razonamiento durante el preentrenamiento mejora la modelización del lenguaje.

El modelo tiene 4.022.468.096 parámetros en formato safetensors (copia maestra en fp32, sin conversión de precisión) y se entrena sobre un subconjunto de 2.176 documentos de arXiv de la categoría stat.ML, cada uno de 4.096 tokens, con un 10 % de replay de DCLM. La ventana de contexto de entrenamiento es de 4.096 tokens y el checkpoint se exporta en fp32, lo que explica un repositorio de 16,1 GB.

Se trata de un artefacto de investigación, no de un modelo listo para producción: los resultados de evaluación muestran que el paso "thoughtful" no supera al "thoughtless" en los fragmentos con nota (NLL 1,2268 frente a 1,2267, win rate del 50,4 %), lo que sugiere que el mecanismo no aporta una mejora medible en esta configuración. Es relevante para quienes investigan chain-of-thought interno, preentrenamiento con tokens latentes y dinámicas de entrenamiento con notas antepuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (ventana de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos exportados en fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (copia maestra fp32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer decoder-only de 4.000 millones de parámetros, y se somete a preentrenamiento continuado con un esquema de "thought prepending": a cada fragmento de 8 tokens de cada documento se le antepone un bloque `<|note|>\nKEY:{los 8 tokens previos}\nTHOUGHT:{nota}\n<|/note|>`, donde la nota la genera el modelo `JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv` (Qwen3-4B con thinking desactivado y prompt `general-paragraph-nothink-prefill`, respuesta prefillada con "The text"), con longitud máxima de pensamiento de 576 tokens. Se usa condicionamiento por sufijo: todos los fragmentos de 8 tokens salvo el primero llevan nota (stride 1, k=8).

Los datos son `JackHsieh/statML-arxiv-iid-160M-20M` `train[:2176]` (2.176 documentos × 4.096 tokens), con un 10 % de replay de `JackHsieh/dclm-replay.seq-4096.tokens-32B` y reordenación aleatoria por época. La optimización usa AdamW con lr 3e-06 (β 0,9/0,95, ε 1e-08, weight decay 0,01), schedule coseno con 5 % de warmup, grad clip 1,0, batch de 32 documentos, 2 épocas (152 pasos) y semilla 0. El entrenamiento se ejecutó con FSDP2 full-shard, pesos maestros fp32, cómputo bf16, flash-attention-2 y 8×H100. Se añadieron los tokens `<|note|>` (151669) y `<|/note|>` (151670) con inicialización gaussiana diagonal, incluidos en el tokenizer del repositorio. La evaluación final (paso 152, rejilla de test iid stride-32) da NLL/token thoughtful de 1,2268 frente a 1,2267 del propio pase thoughtless sobre fragmentos con nota (win rate 50,4 %); el NLL híbrido de todos los fragmentos es 1,2482.

## Capacidades

- Generación de texto autoregresiva sobre dominio científico (arXiv stat.ML), heredada de Qwen3-4B-Base.
- Modelización de lenguaje condicionada a notas antepuestas: el modelo aprende a leer bloques `<|note|>` con la clave de contexto previo y el pensamiento asociado.
- Razonamiento chain-of-thought interno durante el preentrenamiento (no es un modo de inferencia interactivo).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (entrenado solo con datos arXiv en inglés y LaTeX).
- No se documenta visión, audio ni modo thinking explícito en inferencia.

## Casos de uso

- Investigación en preentrenamiento con notas de razonamiento: sirve como checkpoint de referencia para estudiar si anteponer pensamientos por fragmento mejora la NLL; el resultado nulo (win rate 50,4 %) es en sí mismo un dato útil para diseñar experimentos.
- Estudio de condicionamiento por sufijo: permite reproducir el esquema stride-1/k=8 y comparar con variantes sin nota o con otras longitudes de pensamiento.
- Evaluación de RL sobre el conjunto retenido: los documentos `train[2176:2432]` quedan fuera del entrenamiento y pueden usarse como entorno de evaluación o de RL contra este modelo.
- Análisis de tokens especiales añadidos: el repositorio incluye el tokenizer con `<|note|>` y `<|/note|>`, útil para estudiar cómo afecta la inicialización gaussiana diagonal de embeddings nuevos al entrenamiento.
- Reproducción de experimentos de continued pretraining con FSDP2: la configuración (8×H100, fp32 master, bf16 compute, flash-attention-2) es un punto de partida documentado para replicar el pipeline.
- Base para experimentos de destilación de pensamientos: el modelo puede usarse como estudiante de las notas generadas por el modelo TRIP, comparando la fidelidad de la nota antepuesta frente a la generación libre.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| NLL/token thoughtful (paso 152, test iid stride-32) | 1,2268 |
| NLL/token thoughtless propio sobre fragmentos con nota | 1,2267 |
| Win rate thoughtful vs thoughtless | 50,4 % |
| NLL híbrido todos los fragmentos | 1,2482 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos, más KV cache; en bf16/fp16 bajaría a unos 8 GB, aunque no se documentan conversiones oficiales.
- GPU recomendadas: H100 o A100 para reproducir el entrenamiento (8×H100 en el run original); para inferencia, una GPU con al menos 16-24 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) si se convierte a bf16 o cuantización de 8/4 bits, aunque dicha conversión no está documentada.
- Opciones de despliegue: transformers con safetensors; vLLM, llama.cpp, Ollama o TGI no están documentados para este checkpoint y requerirían conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (JackHsieh) | 4,02 B | 4.096 | Apache 2.0 | Hugging Face, 94 descargas |
| Qwen/Qwen3-4B-Base | 4 B (aprox.) | no disponible en la informacion | Apache 2.0 | Hugging Face, modelo base |
| JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv | 4 B (aprox.) | no disponible | no disponible | Hugging Face, generador de notas |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Resultado nulo en la evaluación: el pase thoughtful no supera al thoughtless (win rate 50,4 %), por lo que no hay evidencia de mejora por el mecanismo de notas.
- Entrenado exclusivamente sobre arXiv stat.ML en inglés y LaTeX; el rendimiento fuera de ese dominio es incierto.
- Ventana de contexto de 4.096 tokens, insuficiente para muchas aplicaciones de producción con documentos largos.
- Pesos en fp32 (16,1 GB de repositorio), lo que encarece el despliegue y requiere conversión manual para cuantización.
- Tokenizer modificado con tokens nuevos (`<|note|>`, `<|/note|>`): puede causar incompatibilidades con herramientas que asuman el tokenizer original de Qwen3.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un checkpoint de investigación no se han realizado auditorías de sesgo.
- No es un modelo instruction-tuned ni chat: no se recomienda su uso directo en atención al cliente ni en agentes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base y los datasets de terceros pueden tener condiciones adicionales que deben verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-10M-sans-256.stride-1.suffix-conditional
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/v935dgfm
