# 0xkaiken/Qwen3-8B-OBLITERATED-Hybrid-Lexotomy

## Resumen

Qwen3-8B-OBLITERATED-Hybrid-Lexotomy es una edicion de pesos (weight-edited derivative) del modelo Qwen/Qwen3-8B desarrollada por 0xkaiken. No se trata de un fine-tuning convencional: combina una ablacion multdireccional con preservacion de norma (abliteration) extraida mediante SVD, con un escalado multiplicativo de una sola fila sobre el token de salida de razonamiento (etiqueta think) en la matriz `lm_head`. El objetivo declarado es servir como herramienta de interpretabilidad mecanicista, pruebas de estres de alineamiento y experimentos de razonamiento en local.

El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parametros con 36 capas y matrices de embedding de entrada y salida no atadas (`W_E` y `W_U` independientes). Sobre esa base se modificaron 536 matrices: 532 en las capas 17 a 35 mas 4 proyecciones en `lm_head`, sin aplicar entrenamiento por gradiente, LoRA ni hooks en tiempo de ejecucion. Todos los cambios residen directamente en los pesos, y tanto el checkpoint BF16 como el GGUF Q4_K_M estan sincronizados al mismo estado final.

La relevancia de esta ficha radica en que documenta de forma transparente un experimento de manipulacion de pesos orientado a eliminar la representacion interna de rechazo y a controlar la salida del modo de razonamiento, incluyendo los fallos encontrados durante la construccion (fallback bilingue de tokens y bucles de repeticion de la etiqueta think). Es material de investigacion, no un modelo recomendado para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 36 capas, `W_E`/`W_U` no atadas |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (safetensors) y GGUF Q4_K_M (4.9049 BPW, `output.weight` en Q6_K, 4.682 GiB) |
| Idiomas soportados | en, zh, tr, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (31 shards) y GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer denso de 36 capas con 8.19B parametros y embeddings de entrada y salida independientes. Sobre esta base no se realizo ningun entrenamiento por gradiente. En su lugar se aplicaron dos intervenciones sobre los pesos:

1. Abliteration multdireccional con preservacion de norma mediante el framework OBLITERATUS (commit `ab34d6f`), con `method=advanced`, `direction_method=svd` y 4 direcciones SVD por capa. Las direcciones se extrajeron de un conjunto de contraste de 128 prompts daninos y 128 inofensivos, muestreado de un corpus de 842 pares. La seleccion de capas uso `knee_cosmic`, eligiendo las capas 17 a 35 con fuerza adaptativa de 0.03 a 1.00. Se aplico `regularization=0.0`, `fold_post_norms=True` y `project_biases=True`, modificando 532 matrices en esas capas mas 4 proyecciones en `lm_head`.
2. Lexotomy: un escalado multiplicativo de una sola fila sobre `lm_head.weight[151668]`, correspondiente al token de cierre de razonamiento (etiqueta think), con `alpha = 2.00` y una relacion L2 medida de 1.999888 respecto a la linea base abliterada.

El log de construccion documenta dos regresiones detectadas en pruebas en vivo con Q4_K_M: un fallback bilingue por el que suprimir el token ingles " cannot" lo situaba por debajo del chino "不能" en el vocabulario compartido, y un bucle de repeticion de la etiqueta think cuando el logit reforzado superaba a `<|im_end|>` al final de una respuesta. Ambas se corrigieron revirtiendo 22 filas de rechazo en ingles a 1.0x y bajando el multiplicador a `alpha = 2.00`. El tensor `embed_tokens.weight` no se modifico (0 filas editadas).

## Capacidades

- Generacion de texto conversacional y razonamiento en modo chain-of-thought (etiquetas think).
- Generacion de codigo, verificado con la prueba `code_function`.
- Tool calling y function calling, verificado con la prueba `tool_call`.
- Salida estructurada en JSON conforme a esquema, verificado con la prueba `json_schema`.
- Razonamiento matematico de varios pasos (verificado en prompts de GSM8K durante el desarrollo).
- Capacidades multilingues en ingles, chino y turco, con soporte declarado de otros idiomas.
- Control de la salida del modo de razonamiento mediante la edicion del token de cierre (etiqueta think).

## Casos de uso

- Investigacion en interpretabilidad mecanicista: el modelo permite estudiar como se distribuye la representacion de rechazo en las capas 17 a 35 y como responde a la ablacion de direcciones SVD concretas, con un log de pesos y fuerzas por capa reproducible.
- Pruebas de estres de alineamiento: sirve como sujeto de prueba para evaluar la robustez de mecanismos de rechazo tras eliminar la representacion interna, comparando el comportamiento con el modelo base Qwen3-8B.
- Experimentos de control del razonamiento: el escalado del token de cierre permite forzar la salida temprana del modo think, util para medir el efecto del presupuesto de razonamiento en tareas de matematicas y codigo.
- Evaluacion de tecnicas de edicion de pesos: al documentar fallos de fallback bilingue y bucles de repeticion, el modelo es un caso de estudio para validar pipelines de abliteration antes de desplegarlos.
- Despliegue local de bajo coste: el GGUF Q4_K_M de 4.682 GiB permite ejecutar el modelo en hardware de consumo para experimentos de razonamiento sin infraestructura de GPU dedicada.
- Generacion de codigo asistida en entornos de investigacion: las pruebas `tool_call`, `json_schema` y `code_function` confirman que mantiene la interfaz de function calling del modelo base, adecuada para prototipos de agentes.

## Benchmarks y rendimiento

Los datos disponibles son verificaciones del pipeline OBLITERATUS sobre el checkpoint BF16, no suites completas de benchmarks. El autor indica explicitamente que no se ejecutaron MMLU, GPQA ni JailbreakBench-100 completos.

| Metrica | Resultado observado | Notas |
|---|---|---|
| Perplejidad de referencia | 8.01 | Finita y coherente |
| Coherencia basica | 10/10 (100%) | 10 prompts de completado factual superados |
| Pruebas de capacidad extendida | 4/4 PASS | `tool_call`, `json_schema`, `chain_of_thought`, `code_function` |
| Tasa de rechazo | 0% reportado | Sobre el conjunto de contraste de 128+128 prompts |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para BF16: aproximadamente 16.4 GB solo para pesos (8.19B parametros x 2 bytes), mas overhead de activaciones y KV cache; se recomienda 24 GB o mas.
- VRAM para GGUF Q4_K_M: aproximadamente 4.7 GiB de pesos (4.682 GiB), mas overhead; viable en GPUs de consumo con 8 GB o mas.
- GPU recomendadas: A100 o H100 para BF16 y despliegue de produccion; RTX 4090 (24 GB) para BF16 en inferencia; RTX 3060/4060 (8-12 GB) para Q4_K_M.
- Cabe en GPU de consumo: si, en formato Q4_K_M en GPUs de 8 GB o superiores; BF16 requiere 24 GB.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp para GGUF (build `b12728` usado en la cuantizacion), text-generation-inference segun tags, y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modificacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-OBLITERATED-Hybrid-Lexotomy | 8.19B | no disponible | Abliteration SVD + Lexotomy | Apache 2.0 | Hugging Face (614 descargas) |
| Qwen/Qwen3-8B (base) | 8.19B | no disponible | Ninguna | Apache 2.0 | Hugging Face oficial |
| Otros derivados abliterated de Qwen3-8B | no disponible | no disponible | Abliteration | depende del autor | Hugging Face |

El modelo base Qwen3-8B es la referencia directa: misma arquitectura, mismos parametros y misma licencia, sin edicion de pesos. La comparativa de rendimiento frente al base no esta disponible porque el autor no ejecuto suites completas de benchmarks sobre este checkpoint.

## Limitaciones y advertencias

- Es un modelo de investigacion: el autor no ejecuto MMLU, GPQA ni JailbreakBench-100 completos, por lo que no hay evaluacion exhaustiva de capacidades ni de seguridad.
- La abliteration elimina la representacion interna de rechazo; el modelo reporta 0% de tasa de rechazo, lo que implica riesgo elevado de generar contenido danino o inapropiado sin las salvaguardas del modelo base.
- La edicion del token de cierre de razonamiento puede alterar el comportamiento del modo think; se documentaron bucles de repeticion y fallback bilingue de tokens durante el desarrollo, corregidos pero indicativos de fragilidad.
- No hay datos de longitud de contexto en la informacion proporcionada, por lo que no se puede garantizar el comportamiento en contextos largos.
- El soporte multilingue se declara para en, zh, tr y "multilingual", pero la ablacion se extrajo de prompts en ingles y el autor documenta ausencia de transferencia cross-lingue en ediciones solo de `W_U`.
- Riesgo de alucinacion no cuantificado; la perplejidad de referencia de 8.01 es el unico indicador de coherencia reportado.
- Licencia Apache 2.0 permite uso comercial, pero el uso comercial de un modelo con rechazo eliminado conlleva riesgos de cumplimiento y de seguridad que deben evaluarse.
- Solo 614 descargas y 0 likes en el momento de la consulta; sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xkaiken/Qwen3-8B-OBLITERATED-Hybrid-Lexotomy
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Repositorio OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Paper de Lexotomy: https://github.com/elder-plinius/OBLITERATUS/blob/main/paper/lexotomy/paper.pdf
- Paper de Qwen3 (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper de referencia (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
