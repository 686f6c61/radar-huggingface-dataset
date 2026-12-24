# moltherm5/Qwen3.6-27B

## Resumen

Qwen3.6-27B es un modelo de lenguaje causal con codificador de visión, publicado por el repositorio `moltherm5/Qwen3.6-27B` en Hugging Face el 23 de diciembre de 2026. Los pesos y la model card corresponden a la serie Qwen3.6 de Alibaba (Qwen), en su primera variante abierta de 27.000 millones de parámetros. El modelo está pensado para tareas de razonamiento multimodal (entrada de imagen y texto, salida de texto), con especial énfasis en programación agéntica: flujos de trabajo de frontend y razonamiento a nivel de repositorio.

La arquitectura es híbrida: combina capas de atención lineal con Gated DeltaNet y capas de atención con puerta (Gated Attention), organizadas en 16 bloques de 4 capas cada uno, con 64 capas en total y una dimensión oculta de 5120. La longitud de contexto nativa es de 262.144 tokens, extensible hasta 1.010.000 tokens. Se distribuye bajo licencia Apache 2.0 con pesos en formato Hugging Face Transformers, compatible con vLLM, SGLang y KTransformers.

Su relevancia ahora radica en que ofrece rendimiento de nivel frontera en tareas de agente de código (77,2 en SWE-bench Verified, por encima de Qwen3.5-27B y Gemma4-31B) en un tamaño que cabe en una sola GPU de gama alta, con una innovación específica: la preservación del contexto de razonamiento entre mensajes históricos, que reduce la sobrecarga en desarrollo iterativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Vision Encoder; 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27B |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Hugging Face Transformers (safetensors); compatible con vLLM, SGLang, KTransformers |

Detalles adicionales de arquitectura: dimensión oculta 5120; embedding de tokens 248.320 (con padding); 64 capas; Gated DeltaNet con 48 cabezas de atención lineal para V y 16 para QK, dimensión de cabeza 128; Gated Attention con 24 cabezas para Q y 4 para KV, dimensión de cabeza 256, dimensión de RoPE 64; FFN con dimensión intermedia 17.408; salida LM 248.320 (con padding); MTP entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El modelo es un lenguaje causal con codificador de visión, entrenado en dos fases: pre-entrenamiento y post-entrenamiento. La columna vertebral alterna capas de Gated DeltaNet (atención lineal con estado recurrente, 48 cabezas para V y 16 para QK, dimensión de cabeza 128) con capas de Gated Attention (atención con puerta, 24 cabezas para Q y 4 para KV, dimensión de cabeza 256 y RoPE de 64 dimensiones). Esta disposición híbrida reduce el coste cuadrático de la atención en contextos largos mientras mantiene la capacidad de recuperación de información exacta. El FFN tiene dimensión intermedia de 17.408.

El modelo incorpora MTP (multi-token prediction) entrenado con múltiples pasos, lo que habilita decodificación especulativa nativa. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La model card sí destaca dos innovaciones: la "preservación de pensamiento" (opción para retener el contexto de razonamiento de mensajes históricos, reduciendo la sobrecarga en desarrollo iterativo) y mejoras en programación agéntica para flujos de frontend y razonamiento a nivel de repositorio.

## Capacidades

- Generación de texto y razonamiento en contextos de hasta 262.144 tokens, extensibles a 1.010.000.
- Comprensión de imagen y texto (pipeline `image-text-to-text`): el modelo acepta imágenes junto con texto y genera respuestas textuales.
- Programación agéntica: razonamiento a nivel de repositorio y flujos de trabajo de frontend.
- Preservación de contexto de razonamiento entre turnos históricos (opción de "thinking preservation").
- Predicción multi-token (MTP) para decodificación especulativa.
- Capacidades multilingües: la model card incluye un benchmark SWE-bench Multilingual, pero no enumera los idiomas soportados.
- Compatibilidad con Hugging Face Transformers, vLLM, SGLang y KTransformers.
- No se documenta en la información disponible el soporte explícito de tool calling, function calling ni audio.

## Casos de uso

- Agente de resolución de incidencias de software: con 77,2 en SWE-bench Verified y 53,5 en SWE-bench Pro, el modelo puede recibir un repositorio y una descripción de bug, razonar sobre el árbol de ficheros y proponer un parche. Su contexto de 262.144 tokens permite cargar repositorios medianos completos sin trocear.
- Desarrollo de frontend iterativo: la preservación del contexto de razonamiento entre mensajes evita repetir el análisis de mensajes previos en cada iteración, lo que reduce tokens de entrada y latencia en ciclos de diseño de componentes.
- Asistencia de código en CI/CD: el modelo se puede integrar como paso de revisión automática de pull requests gracias a su compatibilidad con vLLM y SGLang y a su ventana de contexto larga, que admite diff y ficheros relacionados en la misma petición.
- Análisis de documentación técnica con imágenes: el codificador de visión permite procesar capturas de pantalla de interfaces, diagramas de arquitectura o esquemas junto con texto para generar documentación o explicaciones.
- Migración de código entre lenguajes: el benchmark SWE-bench Multilingual (73,0 en Qwen3.5-27B, no reportado para Qwen3.6-27B en la información disponible) sugiere aptitud para tareas de traducción de código entre ecosistemas.
- Procesamiento de repositorios extensos: la extensión hasta 1.010.000 tokens permite analizar monorepos o conjuntos de ficheros que exceden las ventanas típicas de 128.000 tokens.
- Chat conversacional multimodal: pipeline `image-text-to-text` para asistencia en conversaciones con adjuntos de imagen.

## Benchmarks y rendimiento

Resultados publicados en la model card (categoría Coding Agent):

| Benchmark | Qwen3.6-27B | Qwen3.5-27B | Qwen3.6-35B-A3B | Gemma4-31B | Claude 4.5 Opus | Qwen3.5-397B-A17B |
|---|---|---|---|---|---|---|
| SWE-bench Verified | 77,2 | 75,0 | 73,4 | 52,0 | 80,9 | 76,2 |
| SWE-bench Pro | 53,5 | 51,2 | 49,5 | 35,7 | 57,1 | 50,9 |
| SWE-bench Multilingual | no disponible | 69,3 | no disponible | 51,7 | 77,5 | 69,3 |

Nota: la model card menciona resultados adicionales de lenguaje en una figura externa no incluida en la información textual proporcionada; no se reproducen aquí para no inferir cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 11,8 GB, lo que corresponde a pesos en precisión reducida (aproximadamente 4 bits por parámetro para 27B). En BF16 el modelo completo requiere alrededor de 54 GB de VRAM solo para pesos; con cuantización de 8 bits, unos 27 GB; con 4 bits, unos 14-16 GB más la caché KV.
- GPU recomendadas: para BF16 se necesita una A100 80 GB o H100 80 GB (o varias GPUs de 40 GB); para cuantización de 8 bits, una A100 40 GB o una H100.
- GPU de consumo: con cuantización de 4 bits y contexto moderado, cabe en una RTX 4090 (24 GB); no cabe en GPUs de 12-16 GB salvo con cuantizaciones agresivas y contextos muy reducidos.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (los cuatro mencionados en la model card).
- Latencia y throughput: no disponibles en la información proporcionada. El uso de MTP habilita decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B | 27B | 262.144 (ext. 1.010.000) | 77,2 | Apache 2.0 | Pesos abiertos |
| Qwen3.5-27B | 27B | no disponible | 75,0 | no disponible | Pesos abiertos |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | no disponible | 73,4 | no disponible | Pesos abiertos |
| Gemma4-31B | 31B | no disponible | 52,0 | no disponible | Pesos abiertos |
| Qwen3.5-397B-A17B | 397B (MoE, 17B activos) | no disponible | 76,2 | no disponible | Pesos abiertos |
| Claude 4.5 Opus | no disponible | no disponible | 80,9 | Propietaria | Solo API |

Qwen3.6-27B supera a Qwen3.5-27B en SWE-bench Verified (+2,2) y SWE-bench Pro (+2,3), y se sitúa a 3,7 puntos de Claude 4.5 Opus en SWE-bench Verified y a 3,6 en SWE-bench Pro, con la diferencia de que es de pesos abiertos y cabe en una sola GPU de gama alta. Frente a Qwen3.6-35B-A3B, el modelo denso de 27B obtiene 3,8 puntos más en SWE-bench Verified pese a tener menos parámetros totales, lo que indica que el ahorro de la variante MoE tiene un coste en este tipo de tareas.

## Limitaciones y advertencias

- El repositorio `moltherm5/Qwen3.6-27B` no es el oficial de Alibaba: es una publicación con 0 descargas y 0 likes, aunque la model card enlaza la licencia oficial `Qwen/Qwen3.6-27B/blob/main/LICENSE`. Conviene verificar la procedencia de los pesos antes de usarlos en producción.
- La model card indica que existe una versión más reciente (`new_version: Qwen/Qwen3.8-27B`); este modelo puede quedar descatalogado.
- No se documentan sesgos, datos de entrenamiento ni composición del dataset, por lo que no se puede evaluar el riesgo de alucinación ni los sesgos demográficos o culturales.
- Los idiomas soportados no están disponibles; no uses el modelo en producción multilingüe sin validar antes.
- El tamaño del repositorio (11,8 GB) sugiere pesos cuantizados, no BF16; la descripción de arquitectura (27B parámetros) y el tamaño no son directamente consistentes en precisión completa.
- El contexto extendido hasta 1.010.000 tokens no está validado en benchmarks publicados en la información disponible; la extensibilidad puede degradar la calidad.
- La licencia Apache 2.0 permite uso comercial y modificación, sujeto a las condiciones estándar de atribución.
- No hay resultados de benchmarks de visión ni de lenguajes distintos del inglés en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moltherm5/Qwen3.6-27B
- Licencia oficial: https://huggingface.co/Qwen/Qwen3.6-27B/blob/main/LICENSE
- Blog de Qwen3.6-27B: https://qwen.ai/blog?id=qwen3.6-27b
- Qwen Chat: https://chat.qwen.ai
- Figura de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen3.6/Figures/qwen3.6_27b_score.png
- Logo: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3.6/logo.png
