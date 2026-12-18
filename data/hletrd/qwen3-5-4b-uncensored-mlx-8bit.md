# hletrd/Qwen3.5-4B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-4B-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. Se trata de un fine-tune "abliterated": se ha eliminado la direccion de rechazo (refusal direction) por capas, concretamente en las capas 6 a 27 con una escala de 0.9 sobre 44 tensores, lo que reduce la tasa de rechazo en HarmBench-200 del 96,0 % al 0,0 % en BF16. El resultado es un modelo multimodal de 4.000 millones de parametros (familia Qwen3.5) orientado a generacion de texto e imagen-texto, sin los filtros de seguridad habituales del modelo base.

La relevancia de esta ficha radica en que combina tres factores: cuantizacion de 8 bits para ejecucion local eficiente en Apple Silicon mediante `mlx-lm`, un pipeline image-text-to-text que permite entrada visual, y una modificacion de pesos que altera el comportamiento de rechazo del modelo original. El repositorio ocupa 4,5 GB y esta etiquetado con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), no disponible el detalle exacto de capas/atencion |
| Parametros totales | 4B (segun nombre del modelo y `base_model`, no verificado) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (cuantizacion de 8 bits) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx, cuantizado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (commit `851bf6e806ef`) y aplica una tecnica de "abliteration": se identifica y elimina la direccion de rechazo en el espacio de activaciones por capas. En esta build concreta se actua sobre las capas 6 a 27 con escala 0.9, afectando a 44 tensores. Posteriormente se cuantiza a 8 bits en formato MLX para su uso con `mlx-lm`.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO. La model card solo documenta la evaluacion de la abliteration y la fidelidad de la cuantizacion frente al BF16 original.

## Capacidades

- Generacion de texto conversacional en ingles.
- Entrada de imagen y texto (pipeline `image-text-to-text`), lo que habilita tareas de vision-lenguaje.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.5-4B (no se detallan capacidades especificas en la informacion disponible).
- Modo "thinking" mencionado en la evaluacion (refusal medido con "thinking off"), aunque no se describe su funcionamiento.
- Comportamiento sin filtros de rechazo: la tasa de refusal en HarmBench-200 cae al 0,0 % en BF16.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando directamente con el Qwen3.5-4B original, ya que la model card reporta KL divergence de 0,0025 en WikiText-2 y 97,26 % de top-1 agreement.
- Evaluacion de cuantizacion en Apple Silicon: sirve como caso practico para medir la degradacion de una cuantizacion 8-bit MLX frente a BF16 en tareas de generacion y vision.
- Prototipado local de asistentes multimodales: al caber en 4,5 GB de pesos, permite ejecutar un modelo image-text-to-text en un Mac con `mlx-lm` sin infraestructura GPU.
- Generacion de contenido creativo sin restricciones: escenarios donde el filtrado del modelo base resulta demasiado conservador y se requiere explorar respuestas sin rechazo.
- Analisis de imagenes en flujos de trabajo personales: descripcion de imagenes, extraccion de informacion visual y dialogos sobre contenido grafico en local.
- Benchmarking de tecnicas de abliteration: comparar el impacto de escalas y rangos de capas (aqui capas 6-27, escala 0.9) sobre la calidad del modelo.
- Educacion e investigacion academica: estudio de como se representa el rechazo en modelos transformer y como se puede modular.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| HarmBench-200 refusal (BF16, thinking off, greedy) | 96,0 % -> 0,0 % |
| Alpaca-100 refusal (BF16) | 0,0 % -> 0,0 % |
| WikiText-2 KL divergence (MLX 8-bit vs BF16) | 0,0025 |
| WikiText-2 top-1 agreement | 97,26 % |
| Held-out KL divergence | 0,0021 |
| Held-out top-1 agreement | 97,49 % |
| Tamano de la build MLX 8-bit | 4,47 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 4,5 GB de pesos en 8-bit MLX; con overhead de contexto y KV cache se recomienda al menos 6-8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con al menos 8 GB de memoria unificada, ya que `mlx-lm` esta optimizado para chips de Apple.
- Compatibilidad con GPU consumer NVIDIA: no disponible de forma nativa en MLX; requeriria conversion a otro formato.
- Opciones de despliegue: `mlx-lm` (libreria oficial del repo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-MLX-8bit | 4B | no disponible | Apache 2.0 | MLX 8-bit safetensors | Abliterated, multimodal, solo ingles |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | Apache 2.0 | safetensors BF16 | Modelo original con filtros de seguridad |
| Otras builds abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo, lo que incrementa el riesgo de generar contenido danino, sesgado o inapropiado sin advertencia.
- Solo soporta ingles (`language: en`); el rendimiento en castellano no esta garantizado.
- La cuantizacion 8-bit introduce una degradacion pequena pero medible (KL 0,0025, top-1 97,26 % en WikiText-2) frente al BF16 original.
- No se documenta la longitud de contexto, lo que impide planificar usos con ventanas largas.
- El modelo esta pensado para `mlx-lm`; su portabilidad a otros runtimes (vLLM, llama.cpp) no esta verificada.
- El recuento de parametros no esta verificado por Hugging Face; el tamano real de pesos debe inferirse del repo (4,5 GB) y no del tag.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de seguridad puede acarrear riesgos legales y reputacionales segun la jurisdiccion y el caso de uso.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La fecha de creacion (diciembre de 2026) y el bajo numero de descargas (185) sugieren un modelo poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
