# axyndra1/Axyndra-35B-A3B-R1-LoRA

## Resumen

Axyndra-35B-A3B-R1-LoRA es un adaptador LoRA de PEFT publicado por el usuario axyndra1 sobre el modelo base Qwen/Qwen4-35B-A3B-FP8, un modelo MoE (mixture of experts) desarrollado por Qwen. El adaptador se entrena para ajustar el comportamiento de razonamiento del modelo base con trazas concisas de DeepSeek-R1, con el objetivo de reducir la verbosidad en modo pensamiento ("overthinking") manteniendo la precision en tareas de codigo y matematicas.

El artefacto destaca por su enfoque experimental y su evaluacion honesta de "regime boundary": mejora la perplejidad y el rendimiento en tareas como HumanEval y MBPP, pero empeora ligeramente en problemas olimpicos (AIME, AMC). Es relevante como ejemplo de fine-tuning eficiente de un MoE de 35B parametros (con 3B activos) en hardware de consumo (Spark GB10), con el entrenamiento documentado en un paper en Zenodo.

El repositorio ocupa aproximadamente 0.1 GB (solo los pesos del adaptador LoRA, no el modelo base), y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE Qwen4-35B-A3B (transformer MoE; el tag "gdn" sugiere atencion con gated/delta attention, no confirmado) |
| Parametros totales | 35B (modelo base); adaptador LoRA con r=32, alpha=64 sobre 100 capas de atencion + GDN (parametros exactos del adaptador no disponibles) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; el modelo base se publica en FP8 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen4-35B-A3B-FP8, un transformer MoE con 35B parametros totales y 3B activos. La LoRA tiene rango r=32, alpha=64 y se aplica sobre 100 capas (atencion + GDN), con SHA-256 de pesos indicado en la model card (e49b2c11...). El entrenamiento consistio en 200 pasos sobre 3.200 trazas concisas y estrictamente descontaminadas de DeepSeek-R1, usando un Spark GB10 (pico de memoria 58,66 GiB, duracion de 9 h 08 min).

La model card senala explicitamente una frontera de regimen: al ser el "thinking" nativo de Qwen4-35B-A3B-FP8 ya ultraconciso, el ajuste con trazas fuera de politica (`p50=1.403 tokens`) de DeepSeek-R1 mejora la fluidez, la perplejidad y tareas de codigo, pero diluye ligeramente la precision en problemas olimpicos. El autor indica que para maximizar el rendimiento en Olimpiadas de matematicas seria preferible RLVR on-policy o Dual-LoRA Catalyzed Finetuning (planeado en la fase Path C).

## Capacidades

- Generacion de texto en ingles con modo de razonamiento (etiquetas think), preservando `</think>` con token id 248069.
- Ajuste del comportamiento de pensamiento: reduce la verbosidad del razonamiento y mejora la fluidez.
- Razonamiento matematico (MATH-500, AIME, AMC) en distancias de razonamiento cortas y medias.
- Generacion de codigo (HumanEval, MBPP).
- Soporte multilingue limitado al ingles segun la model card.
- No se reporta tool calling, function calling, vision ni audio.

## Casos de uso

- Generacion de codigo asistida en entornos de desarrollador: el adaptador mejora HumanEval a 34/35 y MBPP a 24/25, lo que lo hace adecuado para autocompletado y generacion de funciones en pipelines de CI/CD donde se evalua correccion automaticamente.
- Razonamiento matematico breve: con modo think_2048 mejora MATH-500 dev de 23 a 24/30, util para resolucion de problemas escolares o de nivel intermedio en menos tokens que el modelo base.
- Reduccion de coste de inferencia en tareas de chat: la mejora de NLL (1,5340 a 1,2722) y PPL en WikiText-2 sugiere un modelo mas fluido, util para asistentes conversacionales donde cada token cuenta.
- Fine-tuning experimental para investigacion: como artefacto reproducible de investigacion (paper en Zenodo) para estudiar la frontera entre trazas on-policy y off-policy en modelos Qwen4.
- Evaluacion comparativa de LoRA sobre MoE: permite medir el impacto de adaptadores de rango 32 en modelos MoE de 35B/3B activos con hardware de consumo.
- Prototipado de servidores de inferencia en equipos pequenos: al ser un adaptador de 0,1 GB sobre un modelo base FP8, se puede cargar en estaciones con Spark GB10 u GPUs con >=58 GiB de memoria como referencia.
- Benchmarking de contaminacion: el entrenamiento destaca por usar trazas "estrictamente descontaminadas", util para validacion metodologica de datasets de razonamiento.

## Benchmarks y rendimiento

| Benchmark | Modelo base | Con adaptador | Delta |
|---|---|---|---|
| Chat NLL | 1,5340 | 1,2722 | -17,1% (mejora) |
| WikiText-2 PPL | 12,2054 | 11,3455 | -7,0% (mejora) |
| MATH-500 dev (think_2048) | 23/30 | 24/30 (80,0%) | +1 |
| MBPP | 23/25 | 24/25 (96,0%) | +1 |
| HumanEval | no disponible | 34/35 (97,1%) | no disponible |
| MATH-500 dev (think_4096) | 26/30 | 25/30 | -1 |
| AIME 2024 | 20/30 | 17/30 | -3 |
| AMC 2023 | 36/40 | 34/40 | -2 |

Los datos provienen de la model card del autor. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen4-35B-A3B-FP8 en FP8 consume alrededor de 35 GB de pesos mas overhead; el entrenamiento del adaptador registro un pico de 58,66 GiB en Spark GB10.
- GPU recomendadas: NVIDIA Spark GB10 para el entrenamiento; para inferencia del modelo base se requiere una GPU con >=48 GB (A100 80GB, H100, H200) o configuraciones equivalentes.
- Cabe en consumer GPU: solo si se cuantiza el modelo base a GGUF de 4 bits (no confirmado que Qwen4-35B-A3B tenga soporte GGUF); no cabe en RTX 4090 (24 GB) en FP8.
- Opciones de despliegue: llama.cpp/Ollama solo si existe cuantizacion GGUF del modelo base; vLLM/TGI si soportan FP8 y la arquitectura MoE de Qwen4; el adaptador se carga con PEFT sobre el modelo base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Axyndra-35B-A3B-R1-LoRA (este) | 35B totales / 3B activos (base) + adaptador LoRA r=32 | No disponible | Apache 2.0 | HF, 0 descargas |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B / 3B activos | No disponible | No disponible | HF |
| DeepSeek-R1 (generador de trazas) | No disponible (familia de modelos) | No disponible | No disponible | No disponible |
| Alternativas MoE similares de 35B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinacion: inherente a modelos de lenguaje; la model card no reporta mediciones de factualidad.
- Limitaciones de idioma: solo ingles; no se garantiza rendimiento en castellano.
- Regresion en tareas olimpicas: AIME 2024 (-3) y AMC 2023 (-2) empeoran respecto al modelo base, lo que desaconseja su uso en problemas de matematicas avanzada.
- Evaluacion con etiquetas think: es imprescindible decodificar con `skip_special_tokens=False` y eliminar `<|im_end|>`/`<|endoftext|>` para preservar `</think>` (token 248069); si no, las evaluaciones pueden ser erroneas.
- Uso en produccion: artefacto de investigacion con 0 descargas y 0 likes; el autor recomienda RLVR o Dual-LoRA para maximizar rendimiento en matematicas, por lo que no debe asumirse como version "final" para produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base mientras no este confirmada.
- Dependencia del tokenizer Qwen4: los cambios en el manejo de tokens especiales pueden alterar el comportamiento del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/axyndra1/Axyndra-35B-A3B-R1-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Paper en Zenodo: https://doi.org/10.5281/zenodo.25585237
- Codigo y ledger: https://github.com/Axyndra-Research/axyndra-path-b (v1.0.0)
