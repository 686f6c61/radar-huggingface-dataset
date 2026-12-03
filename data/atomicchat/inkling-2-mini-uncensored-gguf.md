# AtomicChat/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini Uncensored es una variante sin censura del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines, publicada por AtomicChat. Se distribuye en formato GGUF listo para llama.cpp, además de un adaptador LoRA que puede aplicarse sobre cualquier cuantización del modelo base. El modelo original emplea una arquitectura MoE de 26.400 millones de parámetros totales con 3.400 millones activos y un núcleo con bucles ("looped core"), acepta entrada de texto e imagen y se publica bajo licencia Apache-2.0.

El objetivo de esta versión es eliminar los filtros de rechazo y las negativas del modelo original, manteniendo al mismo tiempo la fidelidad respecto a los pesos BF16 de referencia. AtomicChat reporta métricas de divergencia (KLD y top-1) para cada cuantización, lo que permite evaluar de forma objetiva cuánto se degrada el modelo en cada nivel de compresión. Es relevante ahora porque combina tres factores poco habituales en modelos abiertos: multimodalidad, arquitectura MoE eficiente en inferencia local y disponibilidad inmediata en GGUF con soporte en llama.cpp.

El modelo está pensado para despliegue local y offline, con especial atención a GPU de consumo. La variante AD-Q4_K ocupa 16,53 GB en disco y mantiene un KLD de 0,0115 frente al BF16 original, lo que la sitúa como la opción de compromiso recomendada para equipos con 24 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con núcleo con bucles ("looped core"), transformer multimodal (texto e imagen) |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | 3,4 B |
| Longitud de contexto | Hasta 185.000 tokens documentados en pruebas con llama.cpp; ventana recomendada de 32.768 tokens |
| Tipos de cuantizacion | AD-Q4_K, AD-IQ3_S, AD-IQ2_M, AD-IQ4_XS (referenciada), LoRA en GGUF (BF16 a 1-bit), proyector visual F16/BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), LoRA GGUF, mmproj GGUF |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini de Thinking Machines emplea una arquitectura Mixture-of-Experts con 26,07 mil millones de parámetros totales y 3,4 mil millones activos por token, organizada en torno a un núcleo con bucles ("looped core") que procesa de forma iterativa un bloque de capas compartidas. Esta estructura reduce el coste de memoria y cómputo frente a un transformer denso equivalente, manteniendo una capacidad de representación elevada. El pipeline es image-text-to-text, con un proyector visual independiente (mmproj) que se mantiene sin cambios respecto al original.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base. La variante Uncensored se construye mediante un adaptador LoRA aplicado sobre los pesos originales, pre-fusionado en las cuantizaciones publicadas. AtomicChat documenta el proceso de cuantización con imatrix y publica métricas de divergencia frente al BF16 de referencia sobre un corpus neutral de 87 fragmentos de 4.096 tokens. La implementación en llama.cpp requiere la arquitectura "Inkling 2 loop" introducida en el PR #32694 y builds b12600 o superiores.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo.
- Comprensión de imágenes (image-text-to-text) mediante proyector visual F16/BF16.
- Razonamiento y respuesta a instrucciones en modo conversacional.
- Comportamiento sin censura: ausencia de rechazos y filtros de contenido del modelo original.
- Compatible con decodificación especulativa mediante el drafter DSpark Q8_0 (481 MiB).
- Soporte de tool calling y function calling: no documentado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede mantener diálogos multi-turno sobre temas que el modelo base rechazaría, ejecutándose íntegramente en local con llama-server y una ventana de 32.768 tokens.
- Análisis de documentos e imágenes en escritorio: con el proyector mmproj F16 se pueden procesar capturas, diagramas o páginas escaneadas junto a preguntas de texto, sin enviar datos a servicios externos.
- Investigación en alineación y seguridad: útil para estudiar el comportamiento de un modelo sin rechazos frente a uno alineado, comparando respuestas sobre el mismo conjunto de prompts.
- Generación creativa y escritura de ficción: la ausencia de censura permite abordar narrativa adulta, temas sensibles o personajes moralmente ambiguos sin interrupciones.
- Procesamiento por lotes en GPU de consumo: la variante AD-IQ4_XS con expertos parciales en CPU permite ejecutar el modelo en una RTX 3060 o A10 con 13-15 GiB de VRAM pico, según las mediciones de AtomicChat.
- Evaluación comparativa de cuantizaciones: las métricas KLD y top-1 publicadas por variante permiten elegir el nivel de compresión adecuado para un presupuesto de VRAM concreto en pipelines de investigación.
- Despliegue offline en entornos aislados: al ser GGUF y ejecutarse con llama.cpp, puede operar sin conexión en estaciones de trabajo con GPU única.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. AtomicChat publica métricas de fidelidad de cuantización frente al BF16 original:

| Archivo | Tamano (GB) | KLD vs BF16 | Top-1 |
|---|---:|---:|---:|
| `Inkling-2-Mini-Uncensored-AD-Q4_K.gguf` | 16,53 | 0,0115 | 95,6% |
| `Inkling-2-Mini-Uncensored-AD-IQ3_S.gguf` | 13,34 | 0,0235 | 93,8% |
| `Inkling-2-Mini-Uncensored-AD-IQ2_M.gguf` | 8,67 | 0,132 | 85,7% |
| `Inkling-2-Mini-Uncensored-LoRA.gguf` | 0,04 | — | — |
| `mmproj-Inkling-2-Mini-Uncensored-F16.gguf` | 0,64 | — | — |

Referencia del repositorio base para comparación: AD-Q4_K 0,0080 / 96,3%; AD-IQ3_S 0,0205 / 94,2%; AD-IQ2_M 0,130 / 85,7%.

Rendimiento medido en NVIDIA A10 con llama.cpp b12600 y AD-IQ4_XS:

| Ventana y microbatch | Colocación de expertos | VRAM pico (GiB) | Decodificación (tok/s) |
|---|---|---:|---:|
| `-c 32000 -ub 336` | Todos en GPU | 16,70 | 44,1 |
| `-c 32000 -ub 336` | Expertos en CPU (split) | 13,62 | 39,3 |
| `-c 185000 -ub 128` | Todos en GPU | 21,58 | 43,6 |
| `-c 185000 -ub 128` | Expertos en CPU (split) | 15,40 | 35,3 |

Con 180.000 tokens de entrada reales, la configuración de 185K procesó el prompt a 104,4 tok/s y generó a 19,2 tok/s en la A10.

## Requisitos de hardware

- VRAM estimada: ~16,7 GiB pico con AD-IQ4_XS y todos los expertos en GPU; ~13,6 GiB con expertos parciales en CPU; ~21,6 GiB para ventana de 185K con todos los expertos en GPU.
- GPU recomendadas: NVIDIA A10, RTX 4090, A100 o H100 para despliegue completo en GPU; RTX 3060 12 GB o superior con offload parcial de expertos a CPU.
- Cabe en GPU de consumo: sí, con AD-IQ4_XS o AD-IQ3_S y colocación selectiva de expertos en CPU. La variante AD-Q4_K requiere ~16,5 GB en disco y es viable en GPU de 24 GB.
- Opciones de despliegue: llama.cpp (build b12600 o superior con soporte de Inkling 2 loop, PR #32694), llama-server. El drafter DSpark requiere un build del PR #32218 (probado en commit e4b1cb5).
- Latencia y throughput: 35-44 tok/s de decodificación en A10 según configuración; 104,4 tok/s de procesamiento de prompt con 180K tokens de entrada.
- Flags recomendados: `--no-mmproj-offload -ngl 99 --no-op-offload -b 2048 -fa on -ctk q8_0 -ctv q8_0 -np 1 --fit off --cache-ram 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Multimodal | Licencia | Formato |
|---|---|---:|---|---|---|---|
| Inkling-2-Mini Uncensored (este) | 26,07 B | 3,4 B | hasta 185K (documentado) | Sí | Apache-2.0 | GGUF, LoRA |
| Inkling-2-Mini (base) | 26,07 B | 3,4 B | no disponible | Sí | Apache-2.0 | safetensors, GGUF |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de censura implica que el modelo puede generar contenido sensible, ofensivo o inapropiado sin filtros; requiere supervisión y políticas de uso en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos sobre tasas de alucinación en la información disponible.
- Idiomas soportados no documentados; el rendimiento fuera del inglés no está verificado.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de filtros traslada al desplegador la responsabilidad legal y ética sobre el contenido generado.
- Requiere builds específicos de llama.cpp (b12600+ para el modelo, PR #32218 para el drafter DSpark); no funciona con versiones antiguas.
- El rendimiento con ventanas superiores a 32K exige offload de expertos a CPU y reduce el throughput de decodificación (de 44,1 a 35,3 tok/s en las pruebas de AtomicChat).
- El proyector visual no ha sido modificado respecto al original, por lo que las capacidades de imagen son las del modelo base.
- El repositorio ocupa 260,7 GB; conviene descargar solo los archivos necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GGUF del modelo base: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-uncensored-locally
- Aplicación Atomic Chat: https://atomic.chat/
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- PR llama.cpp #32694 (arquitectura Inkling 2 loop): https://github.com/ggml-org/llama.cpp/pull/32694
- PR llama.cpp #32695 (implementación antigua): https://github.com/ggml-org/llama.cpp/pull/32695
- PR llama.cpp #32218 (soporte DSpark): https://github.com/ggml-org/llama.cpp/pull/32218
- Commit de referencia DSpark: https://github.com/ggml-org/llama.cpp/commit/e4b1cb5318f1ac55d148be228c6347c6a94cc4c6
- Drafter DSpark Q8_0: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/resolve/main/dspark-Inkling-2-Mini-Q8_0.gguf
- Discusión con configuraciones de VRAM: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/discussions/6#6b0b252a9e5243b50dd90142
