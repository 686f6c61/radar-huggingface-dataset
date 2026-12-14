# donedynamics/Inkling-2-Mini-Uncensored-MLX

## Resumen

Inkling-2-Mini-Uncensored-MLX es una conversión a formato MLX del modelo thinkingmachines/Inkling-2-Mini (26,4B parámetros totales en arquitectura MoE, 3,4B activos, núcleo con bucles —looped core— y entrada de texto e imagen) con la edición de eliminación de rechazos de AtomicChat/Inkling-2-Mini-Uncensored-GGUF incorporada. Lo publica el usuario donedynamics y está pensado específicamente para ejecutarse en Apple Silicon mediante mlx-lm y oMLX.

El modelo resuelve el problema de disponer de un vision-language MoE de gran tamaño con supresión de la dirección de rechazo, empaquetado para memoria unificada de Mac. El repositorio ocupa 22,2 GB en disco, de los cuales 0,6 GB corresponden al drafter DSpark de decodificación especulativa, con un pico de memoria de unos 21,7 GB para prompts cortos.

Es relevante porque combina tres elementos poco habituales en el ecosistema MLX: un núcleo con bucles (inkling2_loop), un cabezal de predicción multi-token (MTP) para decodificación especulativa y una torre de visión en bf16 sin cuantizar. El soporte de Inkling 2 aún no está en una versión publicada de mlx-lm, por lo que requiere una rama concreta del PR ml-explore/mlx-lm#2086.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped core, vision-language, atención transformer con depth-attention |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: NVFP4 (expertos enrutados, capas 0-19), MXFP8 (capas 20-23), 8-bit affine group 64 (down projections editadas, atención, embedding, output head), float32 (router, gates, depth-attention), bf16 (torre de visión) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4-bit |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con núcleo con bucles (looped core), 24 capas y 26,4B parámetros totales de los que 3,4B están activos por token. Incluye un router, loop message gates y depth-attention queries en float32 sin cuantizar, y una torre de visión en bf16 sin cuantizar que procesa entrada de imagen junto con texto (pipeline image-text-to-text). El modelo incorpora además un cabezal de predicción multi-token DSpark (mtp.safetensors) que permite decodificación especulativa.

Sobre el entrenamiento original no hay datos en la información disponible (número de tokens, composición del dataset, RLHF/DPO). La edición específica de este repositorio aplica un LoRA de rango 1 publicado por AtomicChat sobre 49 tensores que escriben en el flujo residual: la salida de atención (o_proj) y la down projection de los expertos enrutados de las 24 capas, más el token embedding. En cada punto elimina una dirección de rechazo unitaria d mediante W' = W − d(dᵀW). Los expertos cuantizados se dequantizaron, editaron y recuantizaron en 8-bit affine group 64 para preservar la edición (dejando ~1% de la proyección de rechazo total), ya que recuantizar en la rejilla original NVFP4/MXFP8 eliminaba entre el 21% y el 73% de la edición según la capa.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables mediante reasoning_effort (none, minimal, low, medium, high, xhigh, max).
- Entrada de imagen (vision-language): la torre de visión está incluida en bf16 y se envían imágenes como image_url en mensajes de chat.
- Generación de código y matemáticas (capacidad esperada del modelo base; sin benchmarks publicados en la información disponible).
- Decodificación especulativa mediante el cabezal DSpark incluido (mtp.safetensors), que acelera la generación.
- Modo de razonamiento con bloques de pensamiento; escribe un bloque de razonamiento incluso con reasoning_effort=none.
- Conversacional multi-turno con plantilla de chat propia.
- Supresión de rechazos (abliterated/uncensored) mediante edición de pesos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: solo inglés (en).

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo se ejecuta en un Mac de 32 GB con contexto modesto y de forma cómoda en 48 GB o más, lo que permite desplegar un asistente privado sin conexión a servicios en la nube.
- Análisis de imágenes en escritorio: gracias a la torre de visión incluida, se pueden enviar imágenes como image_url a un servidor mlx_lm.server y obtener descripciones o respuestas sobre el contenido visual en local.
- Generación de texto con razonamiento controlado: ajustando reasoning_effort entre none y max se puede equilibrar latencia y profundidad de razonamiento según la tarea, útil en pipelines donde el coste por token importa.
- Servicio multi-usuario en Apple Silicon: con hasta 284 tok/s agregados y 32 peticiones concurrentes en M3 Ultra, es adecuado para servir a un pequeño equipo interno mediante oMLX.
- Investigación sobre alineación y edición de pesos: al ser una versión abliterated con scripts de merge y evaluación incluidos, sirve para estudiar cómo afecta la eliminación de la dirección de rechazo al comportamiento del modelo.
- Prototipado de aplicaciones vision-language: al correr en hardware de consumo Apple, permite iterar sobre prototipos de imagen-texto sin GPU dedicada.
- Evaluación de decodificación especulativa: el drafter DSpark incluido permite medir el impacto del MTP en throughput real sobre MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de velocidad de inferencia:

| Escenario | Hardware / runtime | Throughput |
|---|---|---|
| Single-stream con oMLX | M3 Ultra | 67 tok/s |
| Single-stream con drafter DSpark | M3 Ultra | 84 tok/s |
| Single-stream con mlx-lm | M3 Ultra | 38 tok/s |
| Single-stream | M4 Pro 48 GB | ~30 tok/s |
| 32 peticiones concurrentes | M3 Ultra | hasta 284 tok/s agregados |

## Requisitos de hardware

- Memoria: 22,2 GB en disco; pico de ~21,7 GB para prompts cortos. Funciona en un Mac de 32 GB con contexto modesto; 48 GB o más es lo cómodo.
- Hardware objetivo: Apple Silicon con memoria unificada (M3 Ultra, M4 Pro, etc.). No está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en Mac con memoria unificada suficiente (32 GB mínimo, 48 GB recomendado).
- Despliegue: mlx-lm (rama del PR ml-explore/mlx-lm#2086, probado en commit e2b5bbd con mlx 0.32.5) y oMLX 0.8.6rc1, que además es el runtime que usa el cabezal DSpark para decodificación especulativa.
- Latencia y throughput: ver tabla de la sección anterior.
- Requisito adicional: el parser de respuesta de Inkling 2 (mlx-lm#2115) es necesario para separar razonamiento y respuesta; sin él, el servidor devuelve los marcadores crudos de contenido de pensamiento y texto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MLX | 26,4B totales / 3,4B activos | no disponible | apache-2.0 | MLX, Apple Silicon | Versión abliterated con visión y MTP |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | no disponible | no disponible | safetensors original | Modelo base sin edición de rechazos |
| AtomicChat/Inkling-2-Mini-Uncensored-GGUF | 26,4B totales / 3,4B activos | no disponible | no disponible | GGUF | Misma edición abliterated en formato GGUF |
| devrim-1283/qwen38-27b-heretic-mlx | no disponible | no disponible | no disponible | MLX | Referencia de metodología de benchmarks citada por el autor |

Los datos de contexto y benchmarks de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (en); no hay capacidades multilingües declaradas.
- Es una versión abliterated/uncensored: la supresión de rechazos implica que el modelo puede generar contenido que el modelo base rechazaría, con los riesgos de seguridad y cumplimiento que ello conlleva en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan cuantificarlo.
- Requiere una rama no publicada de mlx-lm (PR #2086); la API puede cambiar y no hay garantía de estabilidad hasta que se publique oficialmente.
- Sin el parser de respuesta (PR #2115), el servidor devuelve razonamiento y respuesta mezclados con marcadores crudos, lo que complica la integración en producción.
- La edición de pesos deja aproximadamente un 1% de la proyección de rechazo tras la cuantización, por lo que la supresión no es total.
- Limitación de hardware: solo Apple Silicon; no hay soporte para CUDA ni GPU NVIDIA en este repositorio.
- La longitud de contexto no está especificada; con 32 GB de memoria el contexto útil es modesto.
- Licencia apache-2.0 permite uso comercial, pero el modelo base y los componentes derivados deben verificarse por separado.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Inkling-2-Mini-Uncensored-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo con edición abliterated (GGUF): https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- PR de soporte Inkling 2 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2086
- PR del parser de respuesta: https://github.com/ml-explore/mlx-lm/pull/2115
- Runtime oMLX: https://github.com/jundot/omlx
- Scripts de construcción y benchmarks de referencia: https://github.com/devrim-1283/donelabs-mlx-builds
- Benchmarks de referencia: https://github.com/devrim-1283/qwen38-27b-heretic-mlx/blob/main/BENCHMARKS.md
