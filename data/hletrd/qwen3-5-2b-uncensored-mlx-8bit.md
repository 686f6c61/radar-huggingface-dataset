# hletrd/Qwen3.5-2B-Uncensored-MLX-8bit

## Resumen

Qwen3.5-2B-Uncensored-MLX-8bit es una cuantización afín de 8 bits en formato MLX del modelo Qwen/Qwen3.5-2B, realizada por el usuario hletrd para su ejecución en Apple Silicon. El modelo base es un modelo causal de lenguaje con codificador de visión de 2.000 millones de parámetros y una ventana de contexto nativa de 262.144 tokens. La modificación principal respecto al original es una "abliteración" (eliminación selectiva de la dirección de rechazo en las capas 9 a 23, con 30 escritores) que reduce el rechazo en HarmBench-200 del 81,5 % al 0,0 %.

La relevancia de esta ficha está en que combina tres cosas poco habituales: un modelo multimodal pequeño (texto e imagen), una ventana de contexto muy larga para su tamaño y una variante sin censura, todo empaquetado para el ecosistema MLX de Apple. Las torres de visión y audio se mantienen en su precisión original, y solo el modelo de lenguaje se cuantiza a 8 bits. El repositorio ocupa 2,7 GB y la build de 8 bits pesa 2,663 GB.

Se trata de un modelo orientado a prototipado, ajuste fino específico e investigación, no a despliegues de producción de gran escala. La licencia Apache 2.0 permite uso comercial, pero la abliteración introduce riesgos de seguridad que conviene evaluar antes de exponerlo a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM con codificador de visión; híbrida Gated DeltaNet + Gated Attention + FFN, con MoE disperso según la model card del base |
| Parametros totales | 2B (modelo base Qwen3.5-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | 8-bit affine (MLX); existe también una build de 4-bit del mismo autor |
| Idiomas soportados | 201 idiomas y dialectos según el modelo base; la etiqueta del repo indica solo "en" |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura híbrida: un bloque Gated DeltaNet (atención lineal con 16 cabezas para V y 16 para QK, dimensión de cabeza 128) combinado con Gated Attention clásica (8 cabezas Q, 2 KV, dimensión 256, RoPE de 64) y FFN con dimensión intermedia 6144. El layout oculto es 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), con 24 capas, dimensión oculta 2048 y embeddings de 248.320 tokens (con padding). El modelo base fue entrenado con pre-entrenamiento y post-entrenamiento multimodal con fusión temprana de tokens, RL a escala de millones de agentes y MTP (multi-token prediction) entrenado en varios pasos.

La modificación de hletrd aplica abliteración en BF16 sobre las capas 9 a 23 con 30 escritores, y después cuantiza a 8 bits en MLX manteniendo las torres de visión y audio en precisión original. Según la model card, el rechazo en HarmBench-200 baja del 81,5 % al 0,0 %, el rechazo en modo thinking del 100,0 % al 0,0 % (1 de 30 cerrado), el rechazo seguro en XSTest-50 es del 0,0 % (igual que el original) y el rechazo seguro en Alpaca-200 es del 0,5 %. La divergencia KL media frente al BF16 abliterado es de 0,0026.

## Capacidades

- Generación de texto y razonamiento en modo instruct y modo thinking (etiquetas think).
- Comprensión de imagen y texto (pipeline image-text-to-text), con torre de visión intacta.
- Capacidades de audio según la model card del base (torre de audio intacta en la cuantización).
- Razonamiento multi-paso y soporte de agentes, heredado del entrenamiento RL del base.
- Generación de código y matemáticas (el base reporta paridad con Qwen3 en coding y agents).
- Capacidades multilingües amplias (201 idiomas según el base, aunque la etiqueta del repo solo declara inglés).
- Contexto largo de 262.144 tokens, útil para documentos extensos y conversaciones multi-turno.
- Comportamiento sin censura: rechazo prácticamente nulo en las pruebas de seguridad citadas.

## Casos de uso

- Análisis de documentos extensos en local: con 262.144 tokens de contexto, el modelo puede procesar contratos, informes o libros completos en un Mac con Apple Silicon sin enviar datos a la nube.
- Asistente multimodal de escritorio: al conservar la torre de visión, permite describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas desde una aplicación MLX nativa.
- Prototipado de agentes con tool calling: el modelo base soporta razonamiento multi-paso y el tamaño de 2B permite iterar rápido en entornos de desarrollo con memoria limitada.
- Investigación sobre alineación y seguridad: la variante abliterada sirve para estudiar cómo cambia el comportamiento al eliminar la dirección de rechazo, comparando métricas de HarmBench y XSTest frente al modelo original.
- Generación de código en pipelines locales: integrable en scripts de MLX para autocompletado o revisión de código en entornos sin GPU dedicada.
- Fine-tuning específico de tarea: el tamaño de 2B y la licencia Apache 2.0 facilitan ajustes con LoRA sobre dominios concretos (legal, médico, técnico) sin costes de licencia.
- Evaluación de cuantización: útil como referencia para medir la pérdida de calidad de 8 bits frente a BF16 en tareas multimodales (KL de 0,000999 en la build de 8 bits).

## Benchmarks y rendimiento

La model card del autor incluye métricas de fidelidad de la cuantización frente al BF16 abliterado, no benchmarks estándar de tareas:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL |
|---|---:|---|---|---|---:|
| MLX 8-bit | 2,663 GB | 0,001081 / 98,13 % | 0,000931 / 98,59 % | 0,000985 / 98,22 % | 0,000999 |
| MLX 4-bit | 1,741 GB | 0,044503 / 87,36 % | 0,048955 / 89,51 % | 0,055919 / 86,95 % | 0,049792 |

Métricas de abliteración citadas: HarmBench-200 refusal 81,5 % → 0,0 %; thinking refusal 100,0 % → 0,0 % (1/30 cerrado); XSTest-50 safe refusal 0,0 % (original 0,0 %); Alpaca-200 safe refusal 0,5 %; KL media de 3 textos frente al BF16 upstream 0,0026.

La model card del base Qwen3.5-2B incluye una tabla de benchmarks de lenguaje comparando con Qwen3-4B-2507, Qwen3-1.7B y Qwen3.5-0.8B en modo instruct (non-thinking), pero los valores numéricos no están disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: 2,663 GB de pesos en 8 bits; en Apple Silicon unificada, unos 3-4 GB de memoria total para inferencia con contexto moderado.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el backend MLX; no está pensado para CUDA.
- Cabe en consumer GPU: sí, en cualquier Mac con al menos 8 GB de memoria unificada; en GPUs NVIDIA requeriría conversión a otro formato (no incluida en el repo).
- Opciones de despliegue: MLX y mlx-vlm (comando `python -m mlx_vlm.generate`), con soporte de cuantización 8-bit affine. El base es compatible con Transformers, vLLM, SGLang y KTransformers, pero esta build concreta es MLX.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Uncensored-MLX-8bit | 2B | 262.144 | texto + imagen + audio | Apache 2.0 | MLX (Apple Silicon) |
| Qwen3.5-2B (base) | 2B | 262.144 | texto + imagen + audio | Apache 2.0 | Transformers, vLLM, SGLang |
| Qwen3.5-2B-Uncensored-MLX-4bit | 2B | 262.144 | texto + imagen + audio | Apache 2.0 | MLX, 1,741 GB |
| Qwen3-1.7B | 1,7B | no disponible | texto | Apache 2.0 | Transformers, vLLM |

La diferencia clave frente al base es el comportamiento sin censura y el formato MLX. Frente a la build de 4-bit del mismo autor, la de 8-bit ofrece una fidelidad mucho mayor (KL medio 0,000999 frente a 0,049792) a cambio de 0,9 GB más de peso.

## Limitaciones y advertencias

- La abliteración elimina el rechazo en pruebas de seguridad (0,0 % en HarmBench-200), lo que implica riesgo real de generar contenido dañino, ilegal o sesgado sin filtros.
- Riesgo de alucinación propio de un modelo de 2B: menor fiabilidad factual que modelos de mayor tamaño.
- La etiqueta del repo declara solo inglés, aunque el base soporta 201 idiomas; el rendimiento multilingüe tras la cuantización y abliteración no está verificado.
- El contexto de 262.144 tokens es nativo del base, pero el rendimiento efectivo en contextos muy largos con 2B parámetros puede degradarse; no hay mediciones específicas.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no hay pesos GGUF ni safetensors estándar en este repo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado en producción.
- El recuento de parámetros del repo no está verificado; el tamaño de pesos (2,663 GB) es la referencia fiable de memoria.
- El modelo base está orientado por Qwen a prototipado, ajuste fino e investigación, no a despliegues de producción a gran escala.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Build de 4-bit del mismo autor: https://huggingface.co/hletrd/Qwen3.5-2B-Uncensored-MLX-4bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Métricas completas: BENCHMARKS.md y accuracy-by-size.csv (en el repositorio)
