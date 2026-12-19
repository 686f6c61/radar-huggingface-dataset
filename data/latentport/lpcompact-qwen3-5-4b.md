# latentport/LPCompact-Qwen3.5-4B

## Resumen

LPCompact-Qwen3.5-4B es un selector de compactación de memoria de atención entrenado por Simon P. Villani (proyecto LatentPort) para el modelo base Qwen/Qwen3.5-4B. No es un modelo de lenguaje completo, sino un artefacto de inferencia (`lpcompact_selector`) que puntúa los valores de atención en las capas 3, 15 y 31 para decidir qué claves y valores del KV-cache conviene retener y cuáles descartar, reduciendo el consumo de memoria durante contextos largos sin resumir texto ni reproducir tokens históricos.

El selector se expone a través de la API `state.compact()` de la librería LatentPort (versión 0.4.2 o superior) y actúa por defecto a partir de 65.536 posiciones físicas, con una ratio de compactación de 8× (configurable a 4×) y preservando siempre las primeras y últimas 512 posiciones, con un suelo de 1.024. Es relevante porque aborda uno de los cuellos de botella principales de la inferencia en contexto largo (el crecimiento del KV-cache) mediante una política aprendida en lugar de heurísticas fijas, manteniendo además el estado recurrente, el historial de convolución y el reloj lógico de continuación.

El repositorio contiene únicamente el selector (`model.safetensors`) y su `config.json`; los pesos del modelo base se distribuyen por separado. La licencia del selector y del código LatentPort es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de memoria de atención sobre Qwen/Qwen3.5-4B; puntúa valores de atención en capas 3, 15 y 31 |
| Parametros totales | 393.473 (pesos del selector, según metadatos del Hub); los parámetros del modelo base Qwen3.5-4B no se detallan |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Activación normal a partir de 65.536 posiciones físicas; evaluado hasta 131.072 tokens de historial |
| Tipos de cuantizacion | Compatible con BF16, NF4 y GGUF del checkpoint base compatible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (selector y código LatentPort; el modelo base y las dependencias conservan sus licencias upstream) |
| Formato de pesos | safetensors (`model.safetensors` con el selector; pesos base separados) |

## Arquitectura y entrenamiento

LPCompact es un selector aprendido de compactación de memoria de atención. Opera sobre los tensores de estado del modelo base y puntúa los valores de atención en tres capas concretas (3, 15 y 31) para seleccionar qué entradas históricas del KV-cache se conservan. Al compactar, LatentPort retiene las claves y valores seleccionados preservando el estado recurrente, el historial de convolución y el reloj lógico de continuación; no resume texto ni reproduce tokens históricos. La política por defecto mantiene las primeras y últimas 512 posiciones con un suelo de 1.024 posiciones, y el resultado compactado admite append, save/load y fork.

El entrenamiento se realizó sobre el modelo base Qwen3.5-4B congelado en BF16, que aportó todas las características y la supervisión derivada de la atención. Hubo un calentamiento de etiquetas de registro con 16 historiales independientes de 16K y 256 actualizaciones AdamW, seguido de un entrenamiento de utilidad con 32 historiales adicionales de 16K, 32K, 64K y 128K, 32 preguntas de estudio disjuntas por historial y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza cuando se elimina una entrada histórica. El selector desplegado consume únicamente tensores de estado.

## Capacidades

- Compactación de KV-cache en contexto largo mediante una política aprendida (ratio por defecto 8×, configurable a 4×).
- Preservación del estado recurrente, el historial de convolución y el reloj lógico de continuación tras la compactación.
- Soporte de operaciones de sesión: append, save/load y fork sobre el estado compactado.
- Compatibilidad con backends BF16, NF4 y GGUF del checkpoint base compatible.
- No realiza resumen de texto ni reproducción de tokens históricos.
- No es un modelo generativo autónomo: hereda las capacidades de generación, razonamiento, código y multilingüismo del modelo base Qwen3.5-4B, no del selector.
- No se documenta soporte de tool calling, agentes ni modos especiales propios del selector.

## Casos de uso

- Atención al cliente con historiales largos: el selector permite mantener conversaciones multi-turno que superan los 65.536 tokens compactando el KV-cache 8× y conservando las primeras y últimas 512 posiciones, lo que reduce la memoria necesaria sin perder el contexto reciente ni el arranque de la conversación.
- Búsqueda de funciones en repositorios de código: en la evaluación del autor, la tarea de "repository function lookup" mantuvo 32/32 aciertos con memoria completa y con compactación 8×, por lo que es adecuada para asistentes de código que consultan ficheros largos.
- Recuperación de la última decisión en flujos de trabajo: la tarea "latest decision" mantuvo 31/32 aciertos en ambos modos, útil en sistemas de agentes que necesitan recordar la decisión más reciente tras un historial extenso.
- Consulta de registros estructurados: la tarea "structured record lookup" mantuvo 32/32 aciertos, adecuada para pipelines que consultan tablas o registros embebidos en contexto largo.
- Despliegue con memoria limitada: al reducir el almacenamiento de KV en 8×, permite servir el modelo base en GPUs con menos VRAM efectiva para contextos de 64K-128K, integrándose con vLLM o backends GGUF.
- Sesiones persistentes con fork: el soporte de save/load y fork del estado compactado permite ramificar conversaciones o reanudar sesiones largas sin recalcular el prefill completo.
- Evaluación de políticas de compactación: el selector y su configuración permiten experimentar con ratios (4× frente a 8×) y comparar retención de respuestas frente a memoria completa.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación rápida con semillas fijas de un subconjunto de la evaluación original; una semilla de entrenamiento y tareas sintéticas de recuperación):

| Tokens de historial | Memoria completa | Compactación 8× | Respuestas de memoria completa retenidas |
| ---: | ---: | ---: | ---: |
| 65.536 | 49/64 | 51/64 | 49/49 |
| 131.072 | 47/64 | 49/64 | 47/47 |

| Tarea (ambas longitudes combinadas) | Memoria completa | Compactación 8× | Perdidas tras compactar | Ganadas tras compactar |
| --- | ---: | ---: | ---: | ---: |
| Búsqueda de funciones en repositorio | 32/32 | 32/32 | 0 | 0 |
| Última decisión | 31/32 | 31/32 | 0 | 0 |
| Consulta de registro estructurado | 32/32 | 32/32 | 0 | 0 |
| Consulta de documento a dos saltos | 1/32 | 5/32 | 0 | 4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Qwen3.5-4B y de la cuantización elegida (BF16, NF4 o GGUF). La compactación reduce el almacenamiento de KV, no los pesos del modelo base ni toda la memoria de trabajo pico.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el runtime requiere Python 3.11+, PyTorch con CUDA y las dependencias del backend seleccionado.
- Opciones de despliegue: librería LatentPort 0.4.2 o superior con backends BF16, NF4 y GGUF (para GGUF se debe aportar `model_path` y una librería nativa compatible); el tag del repositorio menciona vLLM como integración de inferencia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (selectores de compactación de KV-cache) ni datos de alternativas.

## Limitaciones y advertencias

- La compactación es con pérdida y depende de la tarea; los resultados provienen de una única semilla de entrenamiento y de tareas sintéticas de recuperación.
- Reduce el almacenamiento de atención KV, no los pesos del modelo base ni toda la memoria de trabajo pico.
- Un origen compactado no puede pasarse actualmente a un bridge.
- La calidad medida en un modelo, backend o panel de tareas no debe asumirse para otro; la disponibilidad del backend no implica la misma calificación de calidad.
- Las respuestas exactas dependen del modelo base y del historial.
- Los historiales cortos no se modifican por defecto; la activación normal comienza en 65.536 posiciones físicas.
- No se documentan sesgos conocidos ni riesgo de alucinación específicos del selector; el riesgo heredado es el del modelo base Qwen3.5-4B.
- Restricciones de licencia: el selector y el código LatentPort son Apache-2.0; el modelo base Qwen y las dependencias del runtime conservan sus licencias upstream, que deben revisarse para uso comercial.
- Para GGUF es necesario aportar `model_path` y una librería nativa compatible; los pines exactos de modelo y selector se registran en la configuración del runtime.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen3.5-4B
- GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
