# latentport/LPCompact-Qwen4-35B-A3B

## Resumen

LPCompact-Qwen4-35B-A3B es un selector de compactación de memoria de atención entrenado por latentport (Simon P. Villani) sobre el modelo base Qwen/Qwen4-35B-A3B. No es un modelo de lenguaje independiente, sino un componente ligero que se acopla al runtime LatentPort para reducir las posiciones de KV-cache de una secuencia larga mediante `state.compact()`, manteniendo el estado recurrente, el contexto de n-gramas y el reloj de continuación lógica del modelo base.

El selector puntúa los valores de atención en las capas 3, 15 y 31 de Qwen4-35B-A3B y retiene bloques completos de cuatro tokens en las diez capas de atención dispersa del modelo. Con su configuración por defecto (ratio 8), reduce una historia de 65.537 posiciones a 8.189, con una bajada de KV de atención de 1.280 MiB a 160 MiB y una mejora de decodificación del 11 % a 64K y del 23 % a 128K en una única NVIDIA L40S.

El interés actual reside en que aborda el cuello de botella de memoria de los contextos largos en modelos MoE Qwen4 sin tocar los pesos del modelo base: el selector es un `model.safetensors` aparte y funciona con backends BF16, NF4 y GGUF (llama.cpp b12977).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de memoria de atención sobre Qwen/Qwen4-35B-A3B (MoE con 10 capas de atención dispersa); lib latentport |
| Parametros totales | 196.865 (pesos completos del Hub; el checkpoint del selector es un safetensors aparte) |
| Parametros activos | no disponible |
| Longitud de contexto | Activación por defecto a partir de 65.536 posiciones físicas; evaluado hasta 131.072 tokens |
| Tipos de cuantizacion | BF16, NF4 y GGUF Q4_K_M (llama.cpp b12977) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (selector y código LatentPort; el modelo base retiene su licencia upstream) |
| Formato de pesos | safetensors (`model.safetensors` con el selector + `config.json`); GGUF para el flujo llama.cpp |

## Arquitectura y entrenamiento

El selector puntúa los valores de atención en las capas 3, 15 y 31 del modelo base y decide qué entradas históricas conservar. Retiene bloques completos de cuatro tokens en las diez capas de atención dispersa de Qwen4-35B-A3B y preserva además el estado recurrente, el contexto de n-gramas y el reloj de continuación lógica. La política conserva las primeras y últimas 512 posiciones, con un suelo de 1.024 posiciones, y admite ajustar el ratio (por defecto 8; `ratio=4` retiene más memoria). El resultado compactado soporta append, save/load y fork.

El entrenamiento partió de las características del modelo base BF16 congelado y de supervisión derivada de la atención. Una fase de calentamiento de etiquetado de registros usó 16 historias independientes de 16K y 256 actualizaciones de AdamW. El entrenamiento de utilidad usó 32 historias adicionales de 16K, 32K, 64K y 128K, con 32 preguntas de estudio disjuntas por historia y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza al eliminar una entrada histórica. El selector desplegado toma únicamente tensores de estado.

## Capacidades

- Compactación de KV-cache de atención con ratio configurable (por defecto 8) mediante `state.compact()`.
- Reducción verificada de 65.537 posiciones a 8.189 en BF16, NF4 y GGUF Q4_K_M.
- Preservación del estado recurrente, el contexto de n-gramas y el reloj de continuación lógica.
- Soporte de append, save/load y fork sobre el estado compactado.
- Compatibilidad con CUDA PyTorch (BF16 y NF4) y llama.cpp b12977 (GGUF).
- Tareas evaluadas: búsqueda de funciones en repositorio, última decisión, búsqueda de registro estructurado y búsqueda documental de dos saltos.
- Uso comercial permitido por Apache-2.0 en el selector; el modelo base mantiene su licencia upstream.

## Casos de uso

- Asistentes de código sobre repositorios largos: una historia de 128K tokens de contexto de proyecto compactada 8× reduce el KV de atención de 2.560 MiB a 320 MiB y acelera la decodificación un 23 %, lo que permite mantener conversaciones multipaso con el código en una sola GPU.
- Atención al cliente con historial prolongado: el selector conserva las primeras y últimas 512 posiciones y el estado recurrente, suficiente para mantener el identificador de cliente y las decisiones recientes en sesiones de decenas de miles de tokens.
- Recuperación documental de dos saltos: la evaluación reporta 30/32 aciertos con memoria completa y 30/32 con compactación 8× en búsqueda documental de dos saltos, lo que lo hace apto para RAG con contexto extenso.
- Registro estructurado y auditoría de decisiones: las tareas de búsqueda de registro estructurado y última decisión puntúan 32/32 en ambos modos, útil para sistemas que rastrean decisiones en logs largos.
- Inference serving con restricción de VRAM: en una L40S la decodificación pasa de 3,07 a 3,39 tok/s a 64K y de 2,74 a 3,36 tok/s a 128K, con latencia de primer token de 2,00 s a 1,91 s a 64K.
- Despliegue mixto BF16/NF4/GGUF: la misma API `lp.load_model()` y `state.compact()` funciona con los tres backends, lo que permite servir en GPUs de 48 GB (NF4) o vía llama.cpp en hardware más modesto.

## Benchmarks y rendimiento

Evaluación del selector congelado frente al modelo BF16 sin comprimir, ocho sondas sobre ocho historias independientes por longitud:

| Tokens de historia | Memoria completa | Compactación 8× | Respuestas de memoria completa retenidas |
|---|---:|---:|---:|
| 65.536 | 62/64 | 63/64 | 61/62 |
| 131.072 | 64/64 | 63/64 | 63/64 |

Por familia de tarea, ambas longitudes combinadas:

| Tarea | Memoria completa | Compactación 8× | Perdidas | Ganadas |
|---|---:|---:|---:|---:|
| Búsqueda de función en repositorio | 32/32 | 32/32 | 0 | 0 |
| Última decisión | 32/32 | 32/32 | 0 | 0 |
| Búsqueda de registro estructurado | 32/32 | 32/32 | 0 | 0 |
| Búsqueda documental de dos saltos | 30/32 | 30/32 | 2 | 2 |

Verificación de 65.537 tokens en una NVIDIA L40S:

| Backend | Posiciones KV antes → después | Memoria completa | Estado compactado restaurado |
|---|---:|---:|---:|
| BF16 | 65.537 → 8.189 | 2/2 | 2/2 |
| NF4 | 65.537 → 8.189 | 2/2 | 2/2 |
| GGUF Q4_K_M | 65.537 → 8.189 | 2/2 | 2/2 |

Rendimiento en decodificación (BF16, L40S, LatentPort 0.4.14, mediana de tres ejecuciones emparejadas con 16 tokens de continuación):

| Tokens de historia | Decodificación completa → compacta (tok/s) | Mejora | Primer token completo → compacto (s) | KV de atención completo → compacto (MiB) |
|---:|---:|---:|---:|---:|
| 65.536 | 3,07 → 3,39 | +11 % | 2,00 → 1,91 | 1.280 → 160 |
| 131.072 | 2,74 → 3,36 | +23 % | 2,10 → 1,96 | 2.560 → 320 |

El prefill inicial tardó 30,7 s a 64K y 76,7 s a 128K; aplicar el selector ya caliente supuso 14,6 ms y 26,8 ms respectivamente.

## Requisitos de hardware

- VRAM de KV de atención: 160 MiB compactado a 64K (frente a 1.280 MiB sin compactar) y 320 MiB a 128K (frente a 2.560 MiB).
- GPU de referencia: una única NVIDIA L40S (48 GB) para el flujo BF16 completo hasta 128K; también probado en AWS con L40S.
- Backends de cuantización: NF4 para reducir el peso del modelo base, GGUF Q4_K_M vía llama.cpp b12977 para despliegue en memoria más limitada.
- No cabe en GPU consumer con los pesos del modelo base de 196.865M en BF16; no hay datos publicados de ejecución en RTX 4090.
- Despliegue: runtime LatentPort (`latentport[qwen4]>=0.4.17`, `latentport[qwen4-nf4]`, `latentport[qwen4-gguf]`), con llama.cpp para GGUF. No se documenta integración con vLLM, Ollama ni TGI.
- Latencia: primer token de 1,91 s a 64K y 1,96 s a 128K tras compactar; decodificación de 3,39 y 3,36 tok/s respectivamente.
- Coste de prefill no amortiguado: 30,7 s a 64K y 76,7 s a 128K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCompact-Qwen4-35B-A3B | Selector sobre base de 196.865M | 65K por defecto, evaluado a 128K | Compactación de KV-cache de atención | Apache-2.0 | Hugging Face (latentport) |
| Qwen/Qwen4-35B-A3B (base) | 196.865M | no disponible | Generación de texto | upstream Qwen | Hugging Face |
| ggml-org/Qwen4-35B-A3B-GGUF | 196.865M (cuantizado) | no disponible | Inferencia GGUF en llama.cpp | upstream Qwen | Hugging Face |

No hay datos publicados de otros selectores de compactación de KV con los que comparar cifras de retención o speedup. Las cifras de LPCompact solo son válidas para Qwen4-35B-A3B y el panel de tareas sintéticas probado.

## Limitaciones y advertencias

- La compactación es con pérdida y dependiente de la tarea: en la evaluación se pierden 2 de 32 respuestas en búsqueda documental de dos saltos, aunque se ganan otras 2.
- Solo reduce el almacenamiento de KV de atención, no los pesos del modelo base ni toda la memoria pico en funcionamiento.
- No se puede pasar una fuente ya compactada a un bridge.
- Los resultados provienen de una única semilla de entrenamiento y de tareas sintéticas de recuperación; no deben extrapolarse a otros modelos, backends o dominios.
- No se han publicado evaluaciones en benchmarks estándar (MMLU, HumanEval, GSM8K); los números disponibles son de recuperación sintética.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Sesgos conocidos del selector no documentados; hereda los del modelo base Qwen4.
- Riesgo de alucinación no medido para el estado compactado más allá de las sondas de recuperación.
- La licencia Apache-2.0 cubre el selector y el código LatentPort, pero no los pesos del modelo base ni las dependencias, que retienen sus licencias upstream.
- La activación por defecto empieza a las 65.536 posiciones físicas; historias más cortas no se compactan salvo configuración explícita.
- El checkpoint del selector es un safetensors independiente y el tamaño del repo es 0.0 GB, por lo que requiere descargar los pesos del modelo base por separado.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF oficial: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/06c1bf24df22f0045948928730f4ac8169a81f30
- GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Contacto: simon@latentport.com
