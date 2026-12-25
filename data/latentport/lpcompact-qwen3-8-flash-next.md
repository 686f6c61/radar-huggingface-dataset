# latentport/LPCompact-Qwen3.8-Flash-Next

## Resumen

LPCompact-Qwen3.8-Flash-Next es un selector de compactación de memoria de atención entrenado para el modelo base Qwen/Qwen3.8-Flash-Next, desarrollado por latentport (Simon P. Villani) y publicado en Hugging Face con licencia Apache-2.0. No es un modelo de lenguaje completo: el repositorio contiene únicamente los pesos del selector (`model.safetensors`), mientras que los pesos del modelo base se distribuyen por separado desde Qwen.

El componente resuelve un problema concreto de inferencia en contexto largo: reducir el almacenamiento de la caché KV durante la generación sin resumir el texto ni reproducir tokens históricos. Para ello puntúa los valores de atención en las capas 3, 15 y 31 y conserva bloques dispersos de cuatro tokens con sus claves de indexador y posiciones originales, manteniendo además el estado recurrente, la convolución, el historial de n-gramas y el reloj lógico de continuación.

Es relevante ahora porque la compactación se activa automáticamente a partir de 65.536 posiciones físicas con una ratio por defecto de 8 (configurable a 4), y según la evaluación publicada por el autor la pérdida de respuestas correctas en tareas sintéticas de recuperación es de 0 a 1 respuestas sobre 64 en longitudes de 65.536 y 131.072 tokens. La integración se realiza mediante `state.compact()` en la librería `latentport` 0.4.4 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Selector de compactación de memoria de atención sobre Qwen/Qwen3.8-Flash-Next (puntuación en capas 3, 15 y 31; retención de bloques dispersos de 4 tokens) |
| Parámetros totales | 196,865 parámetros en los pesos del selector (metadatos del Hub); los parámetros del modelo base no están disponibles en la información proporcionada |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Activación de la compactación a partir de 65.536 posiciones físicas; evaluación publicada hasta 131.072 tokens |
| Tipos de cuantización | Compatible con BF16, NF4 y GGUF según las etiquetas del repositorio; la ruta cualificada documentada es BF16 con batch uno |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (selector y código LatentPort); los modelos base Qwen y las dependencias del runtime mantienen sus licencias de origen |
| Formato de pesos | safetensors (`model.safetensors` con el selector; `config.json` con arquitectura, política y huellas de checkpoint) |

## Arquitectura y entrenamiento

El selector es una pieza compacta de 196.865 parámetros que opera sobre tensores de estado, no sobre texto. Puntúa los valores de atención en las capas 3, 15 y 31 del modelo base y decide qué entradas históricas retener. La política preserva las primeras y últimas 512 posiciones con un suelo de 1.024 posiciones, conserva bloques de atención dispersa de cuatro tokens junto con sus claves de indexador y posiciones originales, y mantiene intactos el estado recurrente, la convolución, el historial de n-gramas y el reloj lógico de continuación. Los historiales cortos no se modifican por defecto y la ratio de compactación es 8 por defecto, ajustable a 4 para retener más memoria.

El entrenamiento se realizó sobre el modelo base BF16 congelado, que aportó todas las características y la supervisión derivada de la atención. El calentamiento con etiquetas de registro usó 16 historiales independientes de 16K y 256 actualizaciones de AdamW. El entrenamiento de utilidad empleó 32 historiales adicionales de 16K, 32K, 64K y 128K, con 32 preguntas de estudio disjuntas por historial y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza al eliminar una entrada histórica. El selector desplegado consume únicamente tensores de estado.

## Capacidades

- Compactación de la caché KV de atención en contexto largo: reduce el almacenamiento de atención reteniendo bloques dispersos de cuatro tokens en lugar de resumir o reproducir el texto.
- Preservación del estado de continuidad: mantiene el estado recurrente, la convolución, el historial de n-gramas y el reloj lógico de continuación tras la compactación.
- Operaciones de estado: el resultado de `state.compact()` admite append, save/load y fork según la model card.
- Control de capacidad a nivel de sesión para reservar espacio a más entrada.
- Compatibilidad declarada con BF16, NF4 y GGUF; la ruta cualificada documentada es inferencia de texto BF16 con batch uno y checkpoint base fijado.
- Integración mediante la API `state.compact()` de la librería `latentport` 0.4.4 o superior, con Python 3.11+, CUDA PyTorch y dependencias del backend BF16.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes propias: esas capacidades residen en el modelo base y no en el selector.

## Casos de uso

- Inferencia con ventanas de más de 65.536 tokens en memoria limitada: el selector reduce el almacenamiento de la caché KV a partir de 65.536 posiciones físicas con ratio 8, útil en sesiones de análisis de documentos largos donde la VRAM del acelerador está acotada.
- Búsqueda de funciones en repositorios de código bastante extensos: la tarea "repository function lookup" del panel de evaluación obtuvo 32/32 aciertos con memoria completa y 32/32 con compactación 8×, por lo que es un escenario adecuado para asistentes de código sobre árboles de repositorio de cientos de miles de tokens.
- Recuperación de registros estructurados en CSV o JSON largos: la tarea "structured record lookup" obtuvo 32/32 en ambos modos, lo que respalda el uso en consultas sobre tablas extensas sin recuperación externa.
- Seguimiento de la última decisión en conversaciones o actas largas: la tarea "latest decision" obtuvo 31/32 con compactación frente a 32/32 con memoria completa, un caso realista para resúmenes de reuniones con decisiones dispersas a lo largo de 65.536 a 131.072 tokens.
- Consultas de dos saltos sobre documentos largos: la tarea "two-hop document lookup" obtuvo 32/32 con compactación frente a 31/32 con memoria completa, útil en preguntas que exigen combinar un dato de un documento con otro referenciado previamente.
- Servidores de inferencia con batch uno y checkpoint base fijado en BF16: la ruta cualificada encaja en despliegues de una sola petición por proceso con `latentport`, y el estado compactado se puede guardar y bifurcar para ramificar sesiones sin recomputar el prefill.
- Experimentación con estado bifurcado: gracias a fork y save/load del estado compactado, se pueden explorar varias continuaciones sobre el mismo prefill largo sin volver a procesar la historia.

## Benchmarks y rendimiento

Evaluación publicada por el autor con selector congelado frente al modelo BF16 sin comprimir, ocho sondas por longitud y ocho historiales independientes por longitud. Se exige respuesta canónica y token de parada válido en generación codiciosa.

| Tokens de historial | Memoria completa | Compactación 8× | Respuestas de memoria completa retenidas |
| ---: | ---: | ---: | ---: |
| 65.536 | 64/64 | 63/64 | 63/64 |
| 131.072 | 63/64 | 64/64 | 63/63 |

| Tarea (ambas longitudes combinadas) | Memoria completa | Compactación 8× | Perdidas tras compactar | Ganadas tras compactar |
| --- | ---: | ---: | ---: | ---: |
| Búsqueda de funciones en repositorio | 32/32 | 32/32 | 0 | 0 |
| Última decisión | 32/32 | 31/32 | 1 | 0 |
| Búsqueda de registros estructurados | 32/32 | 32/32 | 0 | 0 |
| Búsqueda documental de dos saltos | 31/32 | 32/32 | 0 | 1 |

Estos resultados provienen de una única semilla de entrenamiento y de tareas sintéticas de recuperación.

## Requisitos de hardware

- VRAM para la inferencia: no disponible. El selector solo aporta 196.865 parámetros; la memoria necesaria viene determinada por el modelo base Qwen/Qwen3.8-Flash-Next, cuyos requisitos no se detallan en la información disponible.
- GPU recomendadas: no disponible. La model card indica CUDA PyTorch como requisito del backend BF16, sin listar modelos de GPU concretos.
- Compatibilidad con GPU de consumo: no disponible, ya que depende de los requisitos del modelo base, no especificados.
- Opciones de despliegue: la ruta documentada es la librería `latentport` 0.4.4 o superior con backend BF16; las etiquetas del repositorio declaran compatibilidad con vLLM, NF4 y GGUF, pero no se documenta una ruta de integración cerrada para esas opciones.
- Latencia y throughput: no disponibles. No se publican medidas de tiempo ni de tokens por segundo.
- Nota de memoria: la model card advierte que la compactación reduce el almacenamiento KV de atención, no los pesos del modelo base ni toda la memoria de trabajo de pico.

## Comparativa con modelos similares

No se han identificado en la información proporcionada selectores de compactación de caché KV para modelos Qwen publicados con datos comparables.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCompact-Qwen3.8-Flash-Next | Selector de compactación de memoria de atención | 196.865 (selector) | Activación a 65.536 posiciones; evaluación hasta 131.072 | Apache-2.0 | Hugging Face, 78 descargas, 1 like |
| Modelo base Qwen/Qwen3.8-Flash-Next | Modelo de lenguaje (pesos completos) | No disponible | No disponible | Licencia de origen Qwen | Repositorio distinto en Hugging Face |
| Alternativas de compresión de contexto | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La compactación es con pérdida y depende de la tarea: en la evaluación publicada se perdió una respuesta en "última decisión" al pasar de memoria completa a compactación 8×.
- Reduce el almacenamiento KV de atención, no los pesos del modelo base ni toda la memoria de trabajo de pico.
- Un origen compactado no puede pasarse actualmente a un bridge, según la model card.
- La calidad medida sobre un modelo, backend o panel de tareas no debe extrapolarse a otro.
- La evaluación usa una única semilla de entrenamiento y tareas sintéticas de recuperación; las respuestas exactas dependen del modelo base y del historial.
- La ruta cualificada es batch uno, BF16, con el checkpoint base fijado; no se garantiza el comportamiento con otros lotes, cuantizaciones o checkpoints.
- No hay datos de idiomas soportados en la información disponible.
- Licencia Apache-2.0 para selector y código LatentPort; los modelos base Qwen y las dependencias del runtime mantienen sus licencias de origen, que deben revisarse para uso comercial.
- Riesgo de sesgo y de alucinación no cuantificado: no se publican evaluaciones de sesgo ni tasas de alucinación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen3.8-Flash-Next
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GitHub de LatentPort: https://github.com/LatentPort/latentport
- Paquete en PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentación de la API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Contacto del autor: simon@latentport.com
- Perfil del autor: https://au.linkedin.com/in/simon-villani
