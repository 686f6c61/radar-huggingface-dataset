# arvedo/Hy-Memory-30B-A3B-LibreChat-MLX-4bit

## Resumen
Hy-Memory-30B-A3B-LibreChat-MLX-4bit es una exportación cuantizada a 4 bits para Apple Silicon (formato MLX) de un modelo especializado en operaciones de memoria y generación de títulos de conversación para LibreChat. Lo desarrolla el autor independiente arvedo dentro del proyecto LibreMemo V2, cuyo objetivo es destilar un modelo profesor grande en un estudiante pequeño de 1,8B que pueda ejecutarse de forma continua en equipos locales sin consumir recursos desproporcionados. Este checkpoint concreto actúa como profesor para generar trazas de entrenamiento en Macs con chip Apple Silicon.

El modelo se construye sobre una arquitectura híbrida de tipo MoE (etiqueta hy_v3) con 30B parámetros totales y 3B activos, y está afinado específicamente para dos tareas acotadas: actualizaciones de memoria (set_memory y delete_memory) y títulos de conversación en 28 idiomas. No está pensado para chat general. Su relevancia actual reside en que permite a colaboradores con hardware de consumo (Macs de 24-48 GB de memoria unificada) participar en la fábrica de datos sintéticos del proyecto, generando trazas de alta calidad que luego alimentan el entrenamiento del modelo estudiante.

La exportación se realizó a partir del padre NVFP4 (b4-dpo) con un peso medio de 4,502 bits por parámetro y un tamaño de 16,93 GB. La licencia es Apache 2.0, lo que facilita su uso y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (etiqueta hy_v3), transformer con mezcla de expertos |
| Parametros totales | 30B (según denominación del modelo; recuento no verificado) |
| Parametros activos | 3B (según denominación A3B; recuento no verificado) |
| Longitud de contexto | 131.072 tokens (perfil longctx_first); 32.768 tokens (perfil standard) |
| Tipos de cuantizacion | 4 bits MLX (4,502 bpw); existe versión NVFP4 para vLLM y GGUF Q4_K_M para llama.cpp |
| Idiomas soportados | 28 idiomas: en, de, zh, fr, es, it, pt, nl, pl, ja, ko, ar, ru, uk, tr, vi, hi, id, sv, cs, el, hu, ro, da, fi, no, bg, sk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repo hermano |

## Arquitectura y entrenamiento
La arquitectura es un transformer con mezcla de expertos (MoE) identificado con la etiqueta hy_v3, con 30B parámetros totales y 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El modelo parte del checkpoint NVFP4 b4-dpo, que fue afinado con DPO (Direct Preference Optimization) sobre datos de entrenamiento del dataset arvedo/librememo-v2-teacher-training-data. La exportación MLX se generó a partir de la versión dequantizada del padre NVFP4, aplicando una cuantización de 4 bits con un peso medio de 4,502 bpw.

El entrenamiento se orienta exclusivamente a dos tareas: operaciones de memoria estructurada (set_memory y delete_memory) y generación de títulos de conversación multilingües. El modelo emplea etiquetas think para razonamiento interno y soporta un parámetro de esfuerzo de razonamiento (reasoning-effort). No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre la composición detallada del dataset más allá de su identificador en Hugging Face.

## Capacidades
- Generación de operaciones de memoria estructurada: set_memory y delete_memory para el sistema de memoria de LibreChat.
- Generación de títulos de conversación en 28 idiomas.
- Razonamiento interno mediante etiquetas think, con control de esfuerzo de razonamiento.
- Soporte de tool calling y function calling (integrado en el flujo de LibreChat).
- Capacidades multilingües amplias (28 idiomas, incluyendo lenguas europeas, asiáticas, árabe, ruso, ucraniano, turco, vietnamita, hindi e indonesio).
- Modo de razonamiento configurable (reasoning-effort).
- No está diseñado para chat general ni para tareas abiertas de conocimiento.

## Casos de uso
- Generación de trazas de entrenamiento para el estudiante LibreMemo 1.8B: el modelo actúa como profesor en la fábrica de datos sintéticos, produciendo pares de entrada-salida de alta calidad que se usan para destilar el modelo pequeño. Es adecuado porque su precisión en las tareas de memoria alcanza un ~93,9% de aceptación automatizada en peticiones estándar.
- Actualización de memoria en LibreChat: el modelo gestiona las operaciones set_memory y delete_memory sobre las claves válidas (user_preferences, conversation_context, personal_information, learned_facts) con un límite de 2.000 tokens de memoria, integrándose directamente en el endpoint personalizado de LibreChat.
- Generación automática de títulos de conversación: con titleConvo activado, el modelo produce títulos concisos en cualquiera de los 28 idiomas soportados, mejorando la organización del historial en la interfaz de LibreChat.
- Contribución distribuida en Macs: colaboradores con Apple Silicon de 24-48 GB de memoria unificada pueden ejecutar el modelo con mlx_lm.server o mediante el script mac_m4_contribute.sh para participar en la generación de datos del proyecto.
- Investigación sobre destilación de modelos especializados: sirve como referencia de profesor para estudiar cómo se transfieren capacidades acotadas (memoria y títulos) a un estudiante de 1,8B con arquitectura Looped Per-Layer Embeddings.
- Evaluación de cuantización MLX en Apple Silicon: permite comparar la paridad de calidad entre la versión MLX 4-bit y el padre NVFP4 en tareas de memoria estructurada (aunque la comprobación de paridad de 500 muestras está pendiente según la model card).
- Procesamiento de contexto largo en local: con 131.072 tokens de contexto en configuraciones de 48 GB o más, puede manejar conversaciones extensas para extraer y consolidar información de memoria.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. La model card reporta un ~93,9% de aceptación automatizada en peticiones estándar de la fábrica, aunque el propio autor advierte que las notas internas (EVAL_SUMMARY_B4.md) no son comparables entre versiones porque los conjuntos de validación cambiaron entre checkpoints. Las actualizaciones compuestas (DEL_PLUS_SET) y los contextos muy largos (32k+) siguen siendo áreas de mejora activa.

## Requisitos de hardware
- Memoria unificada recomendada: 48 GB o más (M1/M2/M3/M4 Max o Ultra, 128-512 GB) para contexto de 131.072 tokens en el perfil longctx_first.
- Memoria unificada mínima: 24-32 GB (M1/M2/M3/M4 Pro) para contexto de 32.768 tokens en el perfil standard.
- Tamaño en disco: 16,93 GB (15,77 GiB) para los pesos MLX 4-bit; el repositorio completo ocupa 33,8 GB.
- GPU dedicadas: no aplica para esta exportación MLX; para CUDA existe el repo hermano NVFP4 orientado a vLLM.
- Opciones de despliegue: mlx_lm.server (requiere soporte de la arquitectura hy_v3 en mlx-lm); alternativa con BACKEND=llamacpp usando el GGUF Q4_K_M sobre Apple Metal.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy-Memory-30B-A3B-LibreChat-MLX-4bit | 30B totales / 3B activos | 131.072 / 32.768 | MLX 4-bit | Apache 2.0 | Hugging Face |
| Hy-Memory-30B-A3B-LibreChat-NVFP4 | 30B totales / 3B activos | no disponible | NVFP4 (vLLM) | Apache 2.0 | Hugging Face |
| Hy-Memory-30B-A3B-LibreChat-GGUF | 30B totales / 3B activos | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face |
| LibreMemo_1.8B_E312.7M-642.0M (estudiante) | 1,8B | no disponible | no disponible | no disponible | Hugging Face |

Los tres primeros son el mismo modelo en distintos formatos; el cuarto es el estudiante que se destila a partir de este profesor y no es un competidor directo. No se dispone de comparativas con modelos de propósito general de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias
- Modelo especializado: no es apto para chat general ni para tareas de conocimiento abierto; su uso fuera de memoria y títulos producirá resultados pobres.
- Paridad de cuantización pendiente: la comprobación de paridad de 500 muestras entre la versión MLX 4-bit y el padre NVFP4 aún no se ha realizado.
- Debilidades conocidas: las actualizaciones compuestas (DEL_PLUS_SET) y los contextos superiores a 32k siguen siendo áreas de mejora activa.
- Riesgo de alucinación en la generación de operaciones de memoria: el modelo puede producir claves o valores incorrectos, por lo que se recomienda validación posterior en producción.
- Dependencia de soporte de arquitectura: requiere que mlx-lm soporte hy_v3; en caso contrario, hay que recurrir al backend llama.cpp con el GGUF.
- Sesgos: no se documentan sesgos específicos en la información disponible; al estar entrenado sobre datos sintéticos y de LibreChat, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al entrenado.
- Recuento de parámetros no verificado: el tamaño de 30B/3B proviene de la denominación del modelo y no de un recuento verificado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-MLX-4bit
- Repositorio GitHub del proyecto: https://github.com/Arvedo/librememo
- Dataset de entrenamiento del profesor: https://huggingface.co/datasets/arvedo/librememo-v2-teacher-training-data
- Dataset de entrenamiento del estudiante: https://huggingface.co/datasets/arvedo/librememo-v2-training-data
- Dataset de fábrica sintética: https://huggingface.co/datasets/arvedo/librememo-v2-synth-factory
- Versión NVFP4 (vLLM): https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-NVFP4
- Versión GGUF (llama.cpp): https://huggingface.co/arvedo/Hy-Memory-30B-A3B-LibreChat-GGUF
- Tokenizer del estudiante: https://huggingface.co/arvedo/librememo-v2-tokenizer
- Juez de calidad: https://huggingface.co/arvedo/nate-judge
- Notas de evaluación internas: https://huggingface.co/datasets/arvedo/librememo-v2-teacher-training-data/blob/main/evals/EVAL_SUMMARY_B4.md
- Guía para contribuidores: https://github.com/Arvedo/librememo/blob/main/skills/librememo-contributor/SKILL.md
