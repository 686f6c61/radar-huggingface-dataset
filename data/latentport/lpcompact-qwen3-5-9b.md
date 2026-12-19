# latentport/LPCompact-Qwen3.5-9B

## Resumen

LPCompact-Qwen3.5-9B es un selector de compactación de memoria de atención entrenado por LatentPort (Simon P. Villani) para el modelo base Qwen/Qwen3.5-9B. No es un modelo de lenguaje independiente: es un componente auxiliar que decide qué entradas de la caché KV conservar y cuáles descartar cuando el contexto supera la ventana física disponible, expuesto a través de la API `state.compact()` de la librería LatentPort.

El selector puntúa los valores de atención en las capas 3, 15 y 31 del modelo base y retiene las claves y valores seleccionados preservando el estado recurrente, el historial de convolución y el reloj lógico de continuación. A diferencia de técnicas de resumen de texto o de repetición de tokens históricos, la compactación opera directamente sobre tensores de estado, lo que permite reducir el almacenamiento de la caché KV en un factor de 8× por defecto en contextos de 65.536 posiciones físicas o más.

Su relevancia radica en que aborda el cuello de botella de memoria en inferencia de contexto largo sin modificar los pesos del modelo base, siendo compatible con pesos BF16, NF4 y GGUF del checkpoint Qwen3.5-9B. La licencia Apache-2.0 del selector facilita su integración en pipelines de producción, aunque la calidad medida se limita a tareas sintéticas de recuperación con una única semilla de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de memoria de atención (lpcompact_selector) sobre Qwen/Qwen3.5-9B; puntúa capas 3, 15 y 31 |
| Parametros totales | 393,473 (pesos del selector en `model.safetensors`; los pesos del modelo base son separados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Activación normal a partir de 65.536 posiciones físicas; evaluación hasta 131.072 tokens de historial |
| Tipos de cuantizacion | BF16, NF4 y GGUF compatibles (según el checkpoint base) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3.5-9B, no especificados en la ficha) |
| Licencia | Apache-2.0 (selector y código LatentPort); el modelo base Qwen retiene su licencia upstream |
| Formato de pesos | safetensors (`model.safetensors` + `config.json`); compatible con GGUF del base |

## Arquitectura y entrenamiento

El componente es un selector aprendido de memoria de atención que opera sobre los tensores de estado del modelo base. Puntúa los valores de atención en tres capas concretas (3, 15 y 31) y retiene las claves y valores seleccionados, preservando además el estado recurrente, el historial de convolución y el reloj lógico de continuación. La política por defecto preserva las primeras y últimas 512 posiciones con un suelo de 1.024 posiciones, y aplica una ratio de compactación de 8× (configurable con `ratio=4` para retener más memoria). El resultado soporta operaciones de append, save/load y fork.

El entrenamiento se realizó sobre el modelo base congelado en BF16, que proporcionó todas las características y la supervisión derivada de la atención. Hubo una fase de warm-up con etiquetas de registro sobre 16 historias independientes de 16K y 256 actualizaciones de AdamW. La fase de entrenamiento de utilidad empleó 32 historias adicionales de 16K, 32K, 64K y 128K, con 32 preguntas de estudio disjuntas por historia y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza cuando se elimina una entrada histórica. El selector desplegado toma únicamente tensores de estado.

## Capacidades

- Compactación de caché KV en contextos largos (65.536 posiciones físicas en adelante) con ratio configurable (8× por defecto, 4× opcional).
- Preservación de estado recurrente, historial de convolución y reloj lógico de continuación durante la compactación.
- Soporte de operaciones de sesión: append, save/load y fork sobre el estado compactado.
- Compatibilidad con pesos BF16, NF4 y GGUF del checkpoint base Qwen3.5-9B.
- Integración con vLLM como backend de inferencia (según tags del repositorio).
- Recuperación de información en historias largas: búsqueda de funciones en repositorios, recuperación de decisiones recientes, búsqueda de registros estructurados y búsqueda documental de dos saltos.
- No realiza resumen de texto ni repetición de tokens históricos: opera sobre tensores de estado.
- Capacidades lingüísticas, de razonamiento, código o tool calling: heredadas del modelo base Qwen3.5-9B, no documentadas específicamente en esta ficha.

## Casos de uso

- Atención al cliente con historial extenso: el selector permite mantener conversaciones multi-turno que superan los 65.536 tokens compactando la caché KV 8×, reduciendo el consumo de memoria sin perder las primeras y últimas 512 posiciones (contexto inmediato y anclaje inicial).
- Análisis de repositorios de código en contexto largo: en la evaluación, la tarea de búsqueda de funciones de repositorio mantuvo 32/32 aciertos con compactación 8×, lo que lo hace adecuado para asistentes que consultan codebases extensos.
- Recuperación de registros estructurados en pipelines de datos: la tarea de búsqueda de registros estructurados también mantuvo 32/32 aciertos, útil en sistemas que consultan tablas o logs largos.
- Sesiones de agente con memoria persistente: el soporte de save/load y fork permite serializar el estado compactado y reanudar sesiones o ramificar exploraciones sin recalcular el prefill completo.
- Despliegue en GPU con memoria limitada: al reducir el almacenamiento de la caché KV en 8×, permite servir contextos de 131.072 tokens en GPUs donde el modelo base en BF16 no cabría con caché completa.
- Integración en servidores vLLM: el selector se expone mediante la librería LatentPort 0.4.2+ con backend vLLM, adecuado para servicios de inferencia de contexto largo en producción.
- Evaluación de decisiones recientes en flujos de trabajo: la tarea "Latest decision" retuvo 30/32 aciertos con compactación, útil para asistentes que deben recordar la última decisión tomada en una sesión larga.

## Benchmarks y rendimiento

La model card reporta evaluación sobre tareas sintéticas de recuperación con una única semilla de entrenamiento. El selector congelado y el modelo BF16 sin comprimir respondieron las mismas ocho sondas en cada una de ocho historias independientes por longitud.

| Tokens de historial | Memoria completa | Compactación 8× | Respuestas de memoria completa retenidas |
| ---: | ---: | ---: | ---: |
| 65.536 | 49/64 | 50/64 | 47/49 |
| 131.072 | 48/64 | 48/64 | 48/48 |

| Tarea (ambas longitudes combinadas) | Memoria completa | Compactación 8× | Perdidas tras compactar | Ganadas tras compactar |
| --- | ---: | ---: | ---: | ---: |
| Búsqueda de función en repositorio | 32/32 | 32/32 | 0 | 0 |
| Última decisión | 32/32 | 30/32 | 2 | 0 |
| Búsqueda de registro estructurado | 32/32 | 32/32 | 0 | 0 |
| Búsqueda documental de dos saltos | 1/32 | 4/32 | 0 | 3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Qwen3.5-9B (aproximadamente 18 GB en BF16 para pesos, más la caché KV compactada). El selector añade 393.473 parámetros, despreciable frente al base.
- GPU recomendadas: no especificadas en la ficha; el modelo base de 9B en BF16 requiere GPUs con al menos 24 GB (RTX 4090, A10, L4) o superiores (A100, H100) para contextos largos con caché compactada.
- Compatibilidad con GPU de consumo: viable en RTX 4090 (24 GB) con cuantización NF4 o GGUF del base; en BF16 el margen para contexto largo es ajustado.
- Opciones de despliegue: librería LatentPort 0.4.2+ con Python 3.11+, PyTorch CUDA; backends BF16, NF4 y GGUF; integración con vLLM según tags del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La ficha no proporciona comparativas con otras técnicas de compresión de caché KV (como H2O, StreamingLLM o SnapKV) ni con modelos de contexto largo alternativos. El único punto de comparación interno es el modelo base Qwen/Qwen3.5-9B sin compactación, cuyos resultados aparecen en la tabla de benchmarks.

## Limitaciones y advertencias

- La compactación es con pérdida (lossy) y dependiente de la tarea: en la tarea "Última decisión" se perdieron 2 de 32 aciertos con compactación 8×.
- Reduce el almacenamiento de la caché KV de atención, no los pesos del modelo base ni toda la memoria de trabajo pico.
- Un origen compactado no puede pasarse actualmente a un bridge.
- La calidad medida en un modelo, backend o panel de tareas no debe asumirse para otro.
- Los resultados provienen de una única semilla de entrenamiento y de tareas sintéticas de recuperación; la generalización a dominios reales no está verificada.
- Las respuestas exactas dependen del modelo base y del historial concreto.
- Requiere LatentPort 0.4.2 o superior con Python 3.11+, PyTorch CUDA y las dependencias del backend elegido.
- Para GGUF es necesario proporcionar `model_path` y una librería nativa compatible.
- La disponibilidad del backend no implica una cualificación de calidad idéntica entre backends.
- El modelo base Qwen3.5-9B y las dependencias del runtime retienen sus licencias upstream; la licencia Apache-2.0 cubre solo el selector y el código LatentPort.
- Sesgos conocidos: no documentados en la ficha (heredados del modelo base no especificados).
- Riesgo de alucinación: no documentado específicamente; heredado del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen3.5-9B
- GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
