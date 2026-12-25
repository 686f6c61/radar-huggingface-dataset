# latentport/LPCompact-Qwen3.8-27B

## Resumen

LPCompact-Qwen3.8-27B es un selector de compactación de memoria de atención aprendido, desarrollado por Simon P. Villani bajo el proyecto LatentPort, y pensado para funcionar sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo de lenguaje nuevo, sino un artefacto auxiliar de 393.473 parámetros que selecciona qué claves y valores (KV) de la caché de atención se conservan cuando el contexto crece, reduciendo así el consumo de memoria durante la inferencia en ventanas largas.

El componente puntúa los valores de atención en las capas 3, 15 y 31 y aplica una política de retención que preserva las primeras y últimas 512 posiciones, con un suelo de 1.024 posiciones. La activación normal comienza a las 65.536 posiciones físicas y el ratio por defecto es 8x; con ratio 4 se conserva más memoria. Todo esto se expone mediante la API `state.compact()` de LatentPort 0.4.2 o superior, compatible con pesos BF16, NF4 y GGUF del checkpoint base.

Su relevancia ahora es práctica: permite reducir el almacenamiento de los tensores de atención de 8 GiB a 1 GiB a 128K de contexto en BF16, sin resumir texto ni reproducir tokens históricos, lo que facilita el despliegue de contextos largos en hardware con VRAM limitada. Conviene señalar que el repositorio tiene un tamaño de 0,0 GB y solo 89 descargas, y que el autor no publica benchmarks amplios de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de memoria de atención (red feedforward: 3.072 características de entrada, capa oculta de 128 unidades con GELU y una puntuación de salida) sobre Qwen/Qwen3.8-27B |
| Parametros totales | 393.473 parámetros en FP32 (selector); el modelo base Qwen3.8-27B tiene 27B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Activación por defecto a partir de 65.536 posiciones físicas; validado a 64K y 128K; hereda la ventana del modelo base (dato exacto no disponible) |
| Tipos de cuantizacion | BF16, NF4 y GGUF compatibles (Q4_K_M y Q8_0 cualificados) |
| Idiomas soportados | No disponibles (dependen del modelo base) |
| Licencia | Apache-2.0 (selector y código LatentPort; el modelo base y las dependencias mantienen sus licencias originales) |
| Formato de pesos | safetensors (`model.safetensors`) con `config.json`; requiere pesos del checkpoint base por separado |

## Arquitectura y entrenamiento

El artefacto es un selector de compactación de memoria de atención aprendido. Toma como entrada 3.072 características y las procesa mediante una capa oculta de 128 unidades con activación GELU hasta producir una única puntuación por posición. Esas puntuaciones se calculan en las capas 3, 15 y 31 del transformer base y determinan qué claves y valores se retienen en la caché KV; el resto se descarta. LatentPort conserva además el estado recurrente, el historial de convolución y el reloj lógico de continuación, de modo que la compactación no rompe la generación posterior.

El modelo no resume texto ni reproduce tokens históricos: opera directamente sobre los tensores de atención. La política de retención fija las primeras y últimas 512 posiciones, con un mínimo de 1.024 posiciones, y el resultado admite `append`, `save`/`load` y `fork`. Se etiqueta como `v0.1` el checkpoint original. No se dispone de información sobre el dataset de entrenamiento del selector, el número de tokens utilizados, la composición de los datos ni si hubo RLHF o DPO; tampoco se detalla el procedimiento de optimización de la red.

## Capacidades

- Compactación de la caché KV mediante selección aprendida de claves y valores en las capas 3, 15 y 31.
- Reducción del almacenamiento de tensores de atención a 128K: de 8 GiB a 1 GiB en BF16 con selección 8x.
- Preservación del estado recurrente, el historial de convolución y el reloj lógico de continuación tras la compactación.
- Operaciones sobre el estado compactado: `append`, `save`/`load` y `fork`.
- Control del ratio de compactación (`ratio=8` por defecto, `ratio=4` para retener más memoria).
- Compatibilidad con pesos BF16, NF4 y GGUF (Q4_K_M y Q8_0) del checkpoint base.
- Integración con el runtime LatentPort 0.4.2 o superior, Python 3.11+, PyTorch con CUDA y la librería nativa correspondiente para GGUF.
- No incluye capacidades generativas propias: la generación, el razonamiento, el código o el multilingüismo dependen íntegramente de Qwen3.8-27B.

## Casos de uso

- Atención al cliente con historiales largos: se compacta la caché de conversaciones de más de 65.536 posiciones con ratio 8 para mantener el contexto operativo en GPU de menor VRAM, conservando las primeras y últimas 512 posiciones para no perder instrucciones iniciales ni el turno reciente.
- Procesamiento de documentos extensos: en pipelines de análisis de contratos o informes de 128K, la compactación reduce la memoria de atención de 8 GiB a 1 GiB en BF16, lo que permite ejecutar el modelo en una única GPU de 24 GB.
- Sesiones persistentes en agentes: el soporte de `save`/`load` y `fork` permite guardar un estado compactado tras una fase de investigación y reutilizarlo o bifurcarlo en varias ramas de razonamiento sin reprocesar el historial.
- Inferencia con cuantización agresiva: al ser compatible con NF4 y GGUF Q4_K_M, encaja en despliegues donde el modelo base ya está cuantizado y la caché KV era el cuello de botella de memoria.
- Evaluación de código sobre repositorios largos: con el contexto base cargado y compactado, se pueden plantear preguntas sobre un repositorio completo manteniendo el estado recurrente y la continuación lógica de la generación.
- Despliegue en vLLM o backends GGUF: el selector se integra en el runtime LatentPort con backend BF16, NF4 o GGUF, permitiendo reservar capacidad de sesión para entradas adicionales mediante los controles de capacidad a nivel de sesión.
- Repetición controlada de compactaciones: los chequeos de continuación, `save`/`load`, `fork` y compactación repetida a 64K y 128K están cualificados, lo que permite usarlo en flujos de trabajo de larga duración con compactaciones periódicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor solo documenta cualificaciones estructurales y de continuación a 64K y 128K con BF16, Q4_K_M y Q8_0 (generación continuada, `save`/`load`, `fork` y compactación repetida), y la reducción de almacenamiento de tensores de atención de 8 GiB a 1 GiB a 128K en BF16. El propio autor advierte de que estas comprobaciones no constituyen un benchmark amplio de calidad de respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica. El selector añade 393.473 parámetros FP32 (menos de 2 MB), pero los pesos del modelo base Qwen3.8-27B deben cargarse por separado. La compactación 8x reduce el almacenamiento de tensores de atención a 128K de 8 GiB a 1 GiB en BF16.
- GPU recomendadas: no disponibles en la información proporcionada. El runtime requiere PyTorch con CUDA.
- Encaje en GPU de consumo: no disponible; depende del modelo base de 27B y de la cuantización elegida (BF16, NF4 o GGUF Q4_K_M/Q8_0).
- Opciones de despliegue: runtime LatentPort 0.4.2 o superior con Python 3.11+, backend BF16, backend NF4, o backend GGUF con `model_path` y librería nativa compatible. La etiqueta `vllm` figura entre las etiquetas del repositorio, pero no se detallan instrucciones de integración.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCompact-Qwen3.8-27B | 393.473 (selector) sobre base de 27B | Activación a 65.536 posiciones; validado a 128K | Sin benchmarks de calidad publicados; reducción de 8 GiB a 1 GiB a 128K en BF16 | Apache-2.0 | Hugging Face, 89 descargas |
| Qwen/Qwen3.8-27B (modelo base) | 27B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de compresión de caché KV (p. ej. políticas de evicción tipo H2O o SnapshotKV) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas; cualquier cifra adicional sería inventada.

## Limitaciones y advertencias

- La compactación es con pérdida y depende de la tarea; el ratio alto (8x por defecto) puede descartar información relevante.
- Reduce el almacenamiento de la caché KV, pero no los pesos del modelo base ni toda la memoria de trabajo en pico.
- Un origen ya compactado no puede pasarse actualmente a un bridge.
- La calidad medida en un modelo, backend o panel de tareas no debe asumirse para otro; la calidad con operaciones repetidas y cargas de trabajo más amplias requiere evaluación separada.
- No hay benchmarks amplios de calidad de respuesta publicados: las pruebas son estructurales y de continuación.
- Requiere LatentPort 0.4.2 o superior, Python 3.11+ y PyTorch con CUDA; para GGUF hace falta una librería nativa compatible.
- El repositorio tiene un tamaño de 0,0 GB, 89 descargas y 0 likes, lo que sugiere adopción temprana y poca validación comunitaria.
- Los pesos del modelo base no están incluidos y mantienen sus licencias originales; el selector y el código LatentPort son Apache-2.0.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación del modelo base en este artefacto; esos atributos corresponden a Qwen3.8-27B.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen3.8-27B
- GitHub del proyecto: https://github.com/LatentPort/latentport
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentación de la API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Registro de validación de compactación: https://github.com/LatentPort/latentport/blob/main/docs/compaction-validation.json
- PyPI: https://pypi.org/project/latentport/
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
