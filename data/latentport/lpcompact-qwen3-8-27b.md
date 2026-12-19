# latentport/LPCompact-Qwen3.8-27B

## Resumen

LPCompact-Qwen3.8-27B es un selector de compactación de memoria de atención entrenado por LatentPort (Simon P. Villani) para el modelo base Qwen/Qwen3.8-27B. No es un modelo de lenguaje completo, sino un artefacto auxiliar de 393.473 parámetros en FP32 que puntúa los valores de atención en las capas 3, 15 y 31 para decidir qué claves y valores (KV) del caché de atención se conservan y cuáles se descartan durante la inferencia.

El problema que resuelve es el coste de memoria del KV cache en contextos largos: a 128K posiciones, la compactación 8x reduce el almacenamiento de los tensores de atención en BF16 de 8 GiB a 1 GiB, sin resumir el texto ni reproducir tokens históricos, preservando el estado recurrente, el historial de convolución y el reloj lógico de continuación. Se expone mediante la API `state.compact()` de la librería LatentPort 0.4.2 o superior.

Es relevante ahora porque permite extender la longitud efectiva de contexto en despliegues de Qwen3.8-27B con backends BF16, NF4 y GGUF (vLLM, llama.cpp y compatibles) sin reentrenar el modelo base. La activación normal comienza a partir de 65.536 posiciones físicas, con una ratio por defecto de 8 y preservación de las primeras y últimas 512 posiciones (suelo de 1.024 posiciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de memoria de atención (MLP: 3.072 features de entrada, capa oculta de 128 unidades con GELU, 1 score de salida) sobre Qwen/Qwen3.8-27B |
| Parametros totales | 393.473 (selector en FP32); parámetros del modelo base: no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Evaluado a 64K y 128K; activación por defecto a partir de 65.536 posiciones físicas |
| Tipos de cuantizacion | BF16, NF4 y GGUF (Q4_K_M, Q8_0 cualificados en runtime) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (selector y código LatentPort); el modelo base Qwen y las dependencias mantienen sus licencias upstream |
| Formato de pesos | safetensors (`model.safetensors` contiene el selector; `config.json` registra arquitectura, política y huellas del checkpoint); pesos base separados |

## Arquitectura y entrenamiento

El artefacto es un selector aprendido de compactación de memoria de atención: una red MLP de 393.473 parámetros FP32 con 3.072 features de entrada, una capa oculta de 128 unidades con activación GELU y una única puntuación de salida. Puntúa los valores de atención en las capas 3, 15 y 31 del modelo base Qwen/Qwen3.8-27B y, a partir de esas puntuaciones, retiene las claves y valores seleccionados mientras preserva el estado recurrente, el historial de convolución y el reloj lógico de continuación. No resume texto ni reproduce tokens históricos.

La política de compactación preserva las primeras y últimas 512 posiciones con un suelo de 1.024 posiciones, usa una ratio por defecto de 8 (configurable, por ejemplo `ratio=4` para retener más memoria) y deja sin cambios las historias cortas. El resultado admite append, save/load y fork. No se han publicado datos sobre el conjunto de entrenamiento, el número de tokens utilizados ni si hubo RLHF o DPO para el selector.

## Capacidades

- Compactación de KV cache en inferencia de Qwen/Qwen3.8-27B mediante `state.compact()`, con selección basada en puntuaciones de atención en las capas 3, 15 y 31.
- Reducción del almacenamiento de tensores de atención: de 8 GiB a 1 GiB en BF16 a 128K con ratio 8x.
- Preservación del estado recurrente, el historial de convolución y el reloj lógico de continuación tras la compactación.
- Continuación de generación tras compactar, con soporte de append, save/load y fork del estado compactado.
- Compatibilidad con backends BF16, NF4 y GGUF (Q4_K_M, Q8_0) del checkpoint base compatible.
- Control de capacidad a nivel de sesión para reservar espacio a más entrada.
- No realiza resumen de texto ni reproducción de tokens históricos.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible (depende del modelo base, no documentado en la información proporcionada).

## Casos de uso

- Atención al cliente con conversaciones largas: el selector compacta el KV cache cuando la sesión supera las 65.536 posiciones físicas, permitiendo mantener diálogos multi-turno extensos en Qwen3.8-27B con una fracción de la memoria de atención (1 GiB frente a 8 GiB a 128K en BF16).
- Procesamiento de documentos extensos en una sola pasada: para tareas de pregunta-respuesta sobre contratos, informes o expedientes de más de 64K tokens, la compactación 8x reduce la huella de memoria del KV cache y hace viable el despliegue en GPUs con VRAM limitada.
- Despliegue en GPU de consumo con GGUF: con pesos Q4_K_M o Q8_0 y el selector compatible con GGUF, se puede servir Qwen3.8-27B en entornos con llama.cpp y VRAM reducida, manteniendo contextos largos gracias a la compactación.
- Sesiones persistentes con save/load y fork: el estado compactado se puede guardar, recargar y bifurcar, lo que resulta útil para agentes que necesitan ramificar hipótesis sobre un mismo historial largo sin recomputar el prefijo.
- Pipelines de inferencia con vLLM: integración del selector en servidores vLLM para reducir el coste de memoria por petición en cargas con prompts largos y muchas peticiones concurrentes.
- Investigación en compresión de contexto: el selector sirve como banco de pruebas para estudiar políticas de retención de KV cache (ratio 4 frente a 8, preservación de posiciones iniciales y finales) y su impacto en la calidad de respuesta.
- Evaluación de continuidad tras compactación: las comprobaciones de continuación, save/load, forks y compactación repetida permiten validar que el estado compactado mantiene coherencia en generaciones posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las comprobaciones estructurales y de continuación (cualificación de runtime a 64K y 128K con BF16, Q4_K_M y Q8_0) no constituyen un benchmark amplio de calidad de respuesta. El único dato cuantitativo de rendimiento es la reducción de almacenamiento de tensores de atención en BF16 a 128K: de 8 GiB a 1 GiB con selección 8x.

## Requisitos de hardware

- VRAM del selector: 393.473 parámetros en FP32, aproximadamente 1,5 MB; el coste dominante es el del modelo base Qwen/Qwen3.8-27B (27B parámetros), cuyos requisitos exactos no están disponibles en la información proporcionada.
- VRAM del KV cache: a 128K en BF16, 8 GiB sin compactar y 1 GiB con selección 8x; la compactación no reduce los pesos del modelo base ni toda la memoria de trabajo pico.
- GPU recomendadas: no disponible en la información proporcionada; la model card solo indica CUDA PyTorch y backends BF16, NF4 y GGUF.
- GPU de consumo: no disponible; la compatibilidad con GGUF (Q4_K_M, Q8_0) y NF4 sugiere viabilidad en GPUs con VRAM limitada, pero no se especifican modelos concretos.
- Opciones de despliegue: LatentPort 0.4.2 o superior con Python 3.11+, CUDA PyTorch y dependencias del backend elegido; backends BF16, NF4 y GGUF (para GGUF se requiere `model_path` y una librería nativa compatible); la etiqueta `vllm` aparece en los tags del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (selectores de compactación de KV cache) ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La compactación es con pérdida (lossy) y depende de la tarea; la calidad tras compactar puede degradarse de forma variable según el caso de uso.
- Reduce el almacenamiento de atención KV, no los pesos del modelo base ni toda la memoria de trabajo pico.
- Un origen compactado no se puede pasar actualmente a un bridge.
- La calidad medida en un modelo, backend o panel de tareas no debe asumirse para otro; la disponibilidad de un backend no implica una cualificación de calidad idéntica.
- La calidad con operaciones repetidas y cargas de trabajo más amplias requiere evaluación separada.
- Las comprobaciones publicadas son estructurales y de continuación, no un benchmark amplio de calidad de respuesta.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada (dependen del modelo base Qwen3.8-27B).
- Restricciones de licencia: el selector y el código LatentPort son Apache-2.0; el modelo base Qwen y las dependencias de runtime mantienen sus licencias upstream, que deben revisarse para uso comercial.
- Idiomas soportados: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen3.8-27B
- GitHub de LatentPort: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentación de la API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Registro de validación de compactación: https://github.com/LatentPort/latentport/blob/main/docs/compaction-validation.json
- LinkedIn del autor: https://au.linkedin.com/in/simon-villani
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
