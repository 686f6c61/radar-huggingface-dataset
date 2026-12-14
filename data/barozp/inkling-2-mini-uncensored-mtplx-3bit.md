# barozp/Inkling-2-Mini-Uncensored-MTPLX-3bit

## Resumen

Inkling-2-Mini-Uncensored-MTPLX-3bit es un empaquetado cuantizado a 3 bits en formato MLX del modelo abliterado Inkling 2 Mini, desarrollado originalmente por thinkingmachines y liberado de comportamientos de rechazo por OpenUncensored. El empaquetado lo firma barozp y está pensado para ejecutarse en Macs con Apple Silicon mediante el runtime MTPLX, que aprovecha la cabeza de borrador DSpark del propio modelo para decodificación especulativa. Ocupa 15,24 GB en disco e incluye tanto el tronco cuantizado de forma mixta como la cabeza de borrador byte a byte idéntica a la del release oficial.

La relevancia de esta ficha está en que combina tres elementos poco habituales: una arquitectura MoE con transformer en bucle (looped transformer), una cuantización mixta que mantiene atención a 8 bits y proyecciones de expertos entre 3 y 4 bits, y un esquema de decodificación especulativa con profundidad de borrador configurable. Sobre un Apple M5 Pro con 24 GB de memoria unificada alcanza 33,3 tok/s de media con drafting activo, frente a 25,5 tok/s en modo autorregresivo puro.

El modelo es multimodal (image-text-to-text) e incorpora torre de visión en precisión original. Su licencia es Apache 2.0, lo que facilita el uso comercial, aunque la naturaleza abliterada implica que no aplica ningún filtrado de contenido más allá de lo que haya en los pesos. Está disponible únicamente en inglés según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer en bucle (looped transformer), torre de visión, cabeza de borrador DSpark |
| Parametros totales | no disponible (el alcance del recuento no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible explícitamente; se han validado recuperaciones needle a 7.931 y 31.543 tokens |
| Tipos de cuantizacion | Mixta: 3 bits (grupo 64, GPTQ act-order), 4 bits (grupo 128 y grupo 64, GPTQ), NVFP4 original, 8 bits (grupo 64), 5/6 bits en embeddings y cabeza, BF16 en atención sink y short-conv |
| Idiomas soportados | en (inglés); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con fichero `mtp.safetensors` para la cabeza de borrador |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini emplea una arquitectura MoE con transformer en bucle: un núcleo de capas recurrentes (identificadas como loop core 6-17 en el esquema de cuantización) que se reutiliza varias veces, combinado con proyecciones de expertos dispersas. La versión aquí descrita añade una torre de visión de 422 tensores en precisión original y una cabeza de borrador DSpark (`mtp.safetensors`) idéntica byte a byte a la del release oficial, que propone hasta siete tokens que el modelo completo verifica en una sola pasada, preservando la distribución de salida.

El proceso de cuantización parte de los códigos GPTQ del release MLX-3bit sin paso de desquantización-recuantización intermedio. Las proyecciones gate/up de expertos en capas 0-5 y 18-23 quedan a 3 bits con grupo 64 y act-order; el loop core 6-17 a 4 bits con grupo 128; las proyecciones down de expertos en capas 0-19 conservan NVFP4 original byte a byte y las capas 20-23 pasan a 4 bits con grupo 64. Las proyecciones de atención (q, k, v, r, gate, o) se mantienen a 8 bits con grupo 64. La única diferencia respecto al release MLX es que las 32 proyecciones de atención sink y short-conv, que allí iban a 8 bits, aquí vienen directamente de la fuente en BF16. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset original.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en MMLU, ARC Challenge, WinoGrande, HellaSwag).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) gracias a la torre de visión.
- Decodificación especulativa mediante la cabeza DSpark con profundidad configurable (hasta siete tokens propuestos por ronda).
- Recuperación de información en contextos largos (needle retrieval validado a 7.931 y 31.543 tokens).
- Generación de código (evaluado en prompts de funciones Python y listas de consejos JavaScript en las pruebas de velocidad).
- Comportamiento sin rechazo (abliterated): responde a solicitudes que el modelo original rechazaría.
- No se dispone de información sobre soporte de tool calling, function calling ni capacidades de agente multi-paso.

## Casos de uso

- Asistencia conversacional local en Mac: el modelo gestiona diálogos multi-turno con plantilla de chat y cabe en 24 GB de memoria unificada, lo que permite desplegarlo en un portátil Apple Silicon sin GPU dedicada.
- Generación de código en estación de trabajo: los 33,3 tok/s medios con drafting activo y la validación en prompts de funciones Python lo hacen viable para autocompletado y generación de scripts en local.
- Análisis de documentos con imagen y texto: la torre de visión permite procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales en un mismo prompt.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar diferencias de comportamiento respecto al modelo original en tareas de rechazo.
- Procesamiento de contextos largos: la recuperación needle validada a 31.543 tokens permite resumir o extraer información de documentos extensos en una sola pasada.
- Evaluación de esquemas de decodificación especulativa: el empaquetado incluye la cabeza DSpark y permite comparar directamente el modo autorregresivo (25,5 tok/s) frente al especulativo (33,3 tok/s) sobre el mismo tronco.
- Despliegue en entornos con memoria ajustada: el pico de 17,2 GB en prompts normales y 18,1 GB con prompts de 3.779 tokens lo sitúa dentro del presupuesto de un Mac de 24 GB configurado con `--prefill-chunk-tokens 512`.

## Benchmarks y rendimiento

Resultados de tareas con `lm-evaluation-harness` 0.4.13, 0-shot, loglikelihood, plantilla de chat desactivada, comparando la fuente (20 GB) con el tronco cuantizado:

| Tarea | Metrica | Fuente (20 GB) | Tronco 3-bit | Delta | ± stderr |
|---|---|---:|---:|---:|---:|
| mmlu (2.847 preguntas) | acc | 0,7856 | 0,7891 | +0,0035 | 0,0073 |
| arc_challenge (1.172 preguntas) | acc_norm | 0,6911 | 0,6954 | +0,0043 | 0,0134 |
| winogrande (1.267 preguntas) | acc | 0,7127 | 0,7103 | -0,0024 | 0,0127 |
| hellaswag (1.000 preguntas) | acc_norm | 0,6480 | 0,6420 | -0,0060 | 0,0152 |
| media | | 0,7094 | 0,7092 | -0,0002 | |

Fidelidad respecto a la fuente (teacher forcing en mlx-lm, referencia = checkpoint sin censura, A100 80 GB, backend MLX CUDA): divergencia KL de 0,0130 en texto crudo (24.576 tokens, wikitext-2 + Python) y 0,0686 en conversaciones con plantilla de chat (12 conversaciones UltraChat, 12.288 tokens); acuerdo top-1 del 96,19 % y 91,37 %; recuperación needle 3/3 a 7.931 y 31.543 tokens.

Velocidad en Apple M5 Pro, 24 GB de memoria unificada, macOS 27.2.1, MTPLX 2.13.0 con perfil `serve`, chunks de prefill de 512 tokens, decodificación greedy, profundidad DSpark 3, hasta 256 tokens nuevos por prompt:

| Prompt | AR tok/s | DSpark tok/s | vs AR | Tokens por ronda de verificación | Borradores aceptados |
|---|---:|---:|---:|---:|---:|
| Función Python (código) | 25,2 | 36,2 | 1,44x | 2,56 | 156/300 |
| Por qué el cielo es azul (explicación) | 25,6 | 36,5 | 1,43x | 2,52 | 146/288 |
| Pregunta en turco | 25,7 | 29,1 | 1,13x | 2,01 | 128/380 |
| Consejos JavaScript (lista) | 25,7 | 31,2 | 1,21x | 2,21 | 140/345 |
| media | 25,5 | 33,3 | 1,30x | 2,32 | 570/1313 (43,4 %) |

## Requisitos de hardware

- Memoria: pico de 17,2 GB en los prompts de prueba y 18,1 GB con un prompt de 3.779 tokens (prompt + 64 tokens nuevos en 16,6 s). El paquete ocupa 15,24 GB en disco y carga en menos de un minuto.
- Macs de 24 GB de memoria unificada: servir con `--prefill-chunk-tokens 512`. Si se invoca el runtime de MTPLX desde Python sin el perfil `serve`, el prompt completo se prefija en una sola pasada y un prompt de 3.779 tokens alcanzó 24,5 GB con swap.
- GPU recomendadas: Apple Silicon con al menos 24 GB de memoria unificada (medido en M5 Pro). No se dispone de datos para GPU NVIDIA o AMD en esta ficha.
- Cabe en GPU de consumo: sí, en Macs Apple Silicon de 24 GB o más; no se dispone de información sobre GPUs de consumo discretas.
- Opciones de despliegue: MTPLX 2.13 o superior (runtime específico para Apple Silicon con soporte de decodificación especulativa). El hermano MLX-3bit sin cabeza de borrador funciona en mlx-lm.
- Latencia y throughput: 33,3 tok/s medios con drafting y 25,5 tok/s en autorregresivo sobre M5 Pro; prefill de 957 tok/s medido en el hermano MLX-3bit en mlx-lm.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| barozp/Inkling-2-Mini-Uncensored-MTPLX-3bit | no disponible | no disponible | 33,3 tok/s (M5 Pro, drafting); media 0,7092 en 4 tareas | Apache 2.0 | Hugging Face, formato MLX |
| barozp/Inkling-2-Mini-Uncensored-MLX-3bit | mismos pesos cuantizados | no disponible | 38,3 tok/s (M5 Pro, mlx-lm); prefill 957 tok/s | Apache 2.0 | Hugging Face, formato MLX |
| barozp/Inkling-2-Mini-MTPLX-3bit (original censurado) | misma receta | no disponible | no disponible | Apache 2.0 | Hugging Face, formato MLX |
| OpenUncensored/Inkling-2-Mini-Uncensored (fuente) | no disponible | no disponible | media 0,7094 en 4 tareas (20 GB) | Apache 2.0 | Hugging Face |

La model card indica explícitamente que no se comparó con otros builds MTPLX o MLX del mismo checkpoint. El hermano MLX-3bit en mlx-lm es más rápido en el mismo hardware; este empaquetado está pensado para entornos ya construidos sobre MTPLX.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo ha sido eliminado por OpenUncensored. Cumplirá solicitudes que el Inkling 2 Mini original rechazaría. No se aplica filtrado de contenido más allá de lo que haya en los pesos.
- Uso responsable: el autor recomienda emplearlo conforme a las leyes locales y a la licencia del modelo.
- Idioma: la model card solo declara inglés; no se dispone de información sobre calidad en otros idiomas. La prueba de velocidad con una pregunta en turco mostró menor tasa de aceptación de borradores (1,13x frente a 1,44x en código).
- Rendimiento en MTPLX inferior al hermano MLX: 25,5 tok/s en modo autorregresivo frente a 38,3 tok/s del MLX-3bit en mlx-lm sobre el mismo Mac. La decodificación especulativa no cierra la brecha en el tronco abliterado.
- Riesgo de swap en Macs de 24 GB si se omite `--prefill-chunk-tokens 512` al invocar el runtime desde Python.
- Fidelidad degradada en conversaciones con plantilla de chat: divergencia KL de 0,0686 frente a 0,0130 en texto crudo, y acuerdo top-1 del 91,37 % frente al 96,19 %.
- No se dispone de información sobre sesgos específicos, soporte de tool calling, ni comportamiento en contextos superiores a 31.543 tokens.
- El alcance del recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/barozp/Inkling-2-Mini-Uncensored-MTPLX-3bit
- Hermano MLX-3bit (mlx-lm, sin cabeza de borrador): https://huggingface.co/barozp/Inkling-2-Mini-Uncensored-MLX-3bit
- Versión censurada con la misma receta: https://huggingface.co/barozp/Inkling-2-Mini-MTPLX-3bit
- Checkpoint abliterated de origen: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime MTPLX: https://github.com/youssofal/mtplx
