# latentport/LPCompact-Qwen3.5-4B

## Resumen

LPCompact-Qwen3.5-4B es un selector de compactación de memoria de atención entrenado por LatentPort (Simon P. Villani) para el modelo base Qwen/Qwen3.5-4B. No es un modelo de lenguaje independiente: es un componente de 393.473 parámetros (metadatos del Hub) que puntúa los valores de atención en las capas 3, 15 y 31 y decide qué claves y valores retener cuando el historial de contexto crece. Se expone mediante la llamada `state.compact()` de la librería `latentport`.

El problema que resuelve es el coste de memoria de la caché KV en inferencia de contexto largo. Con una ratio por defecto de 8×, la compactación se activa a partir de 65.536 posiciones físicas y reduce el almacenamiento KV de atención sin resumir texto ni reproducir tokens históricos. El modelo conserva las primeras y últimas 512 posiciones, con un suelo de 1.024 posiciones, y mantiene el estado recurrente, el historial de convolución y el reloj lógico de continuación.

Es relevante ahora porque propone una alternativa aprendida a las técnicas de compresión de caché KV basadas en heurísticas, con evaluación publicada sobre historiales sintéticos de 65.536 y 131.072 tokens y compatibilidad declarada con pesos BF16, NF4 y GGUF del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de memoria de atención sobre Qwen/Qwen3.5-4B; puntúa valores de atención en las capas 3, 15 y 31 |
| Parametros totales | 393.473 (selector, según metadatos del Hub); los pesos del modelo base son independientes |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 65.536 posiciones físicas como umbral de activación por defecto; evaluado hasta 131.072 tokens de historial; el contexto máximo lo determina el modelo base Qwen3.5-4B |
| Tipos de cuantizacion | BF16, NF4 y GGUF del checkpoint base compatible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (selector y código LatentPort); los modelos base Qwen y las dependencias mantienen sus licencias originales |
| Formato de pesos | safetensors (`model.safetensors` contiene el selector; `config.json` registra arquitectura, política y huellas del checkpoint); compatible con BF16, NF4 y GGUF del base |

## Arquitectura y entrenamiento

El selector opera como una política aprendida de compactación: toma los tensores de estado de atención, asigna una puntuación a las entradas históricas en las capas 3, 15 y 31 y decide cuáles conservar. No genera resúmenes ni reinyecta tokens pasados; retiene un subconjunto de claves y valores y preserva el estado recurrente, el historial de convolución y el reloj lógico de continuación. La ratio por defecto es 8×, configurable a 4× para retener más memoria, y el resultado compactado admite `append`, guardado/carga y bifurcación.

El entrenamiento se realizó sobre el modelo base BF16 congelado, que aportó todas las características y la supervisión derivada de la atención. Se hizo un calentamiento de etiquetas de registro con 16 historiales independientes de 16K y 256 actualizaciones de AdamW, seguido de entrenamiento por utilidad con 32 historiales adicionales de 16K, 32K, 64K y 128K, 32 preguntas de estudio disjuntas por historial y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de cada cabeza cuando se elimina una entrada histórica. El selector desplegado toma únicamente tensores de estado.

## Capacidades

- Compactación selectiva de caché KV con ratio configurable (4× u 8×) y política que preserva las primeras y últimas 512 posiciones con un suelo de 1.024 posiciones.
- Funcionamiento sobre BF16, NF4 y GGUF del checkpoint base Qwen/Qwen3.5-4B compatible.
- Sesiones persistentes: el estado compactado soporta `append`, guardado/carga y bifurcación (`fork`).
- Compatibilidad con vLLM y con el ecosistema `latentport` (Python 3.11+, PyTorch con CUDA).
- No realiza resumen de texto ni reproducción de tokens históricos; los resultados dependen del modelo base y del historial.
- Las capacidades lingüísticas, de razonamiento, código o matemáticas no son propias del selector y dependen íntegramente de Qwen3.5-4B; el model card no las detalla.

## Casos de uso

- Atención al cliente con historiales largos: el selector mantiene la memoria de conversaciones de más de 65.536 tokens con una reducción de 8× en almacenamiento KV, preservando explícitamente el inicio del diálogo (primeras 512 posiciones) y el turno más reciente.
- Búsqueda de funciones en repositorios de código: la evaluación del autor obtiene 32/32 en la tarea de "repository function lookup" tanto con memoria completa como con compactación 8× a 65.536 y 131.072 tokens, lo que respalda su uso en asistentes de exploración de código con contexto de repositorio.
- Recuperación de decisiones recientes: la tarea "latest decision" alcanza 31/32 con y sin compactación, útil para agentes que deben recordar la última decisión tomada entre muchas iteraciones.
- Consulta de registros estructurados: 32/32 en "structured record lookup", aplicable a pipelines de datos donde el modelo debe localizar campos concretos en historiales largos de registros.
- Inferencia de contexto largo en memoria limitada: la reducción de KV de 8× permite atender historiales de 131.072 tokens en GPUs donde la caché KV completa no cabría, manteniendo la calidad en las tareas de búsqueda evaluadas.
- Sesiones de agente con bifurcación de estado: `fork` sobre estados compactados permite explorar varias continuaciones desde un mismo historial largo sin recalcular el prefill completo.
- Evaluación metodológica de compresión de contexto: la arquitectura de evaluación (ocho sondas sobre ocho historiales independientes por longitud, cuatro familias de tarea) sirve como referencia reproducible para comparar métodos de compresión de KV.

## Benchmarks y rendimiento

Evaluación del selector congelado frente al modelo BF16 sin comprimir, sobre historiales sintéticos de recuperación (ocho historiales independientes por longitud, ocho sondas por historial):

| Tokens de historial | Memoria completa | Compactación 8x | Respuestas de memoria completa retenidas |
| ---: | ---: | ---: | ---: |
| 65.536 | 49/64 | 51/64 | 49/49 |
| 131.072 | 47/64 | 49/64 | 47/47 |

| Tarea, ambas longitudes combinadas | Memoria completa | Compactación 8x | Perdidas tras compactar | Ganadas tras compactar |
| --- | ---: | ---: | ---: | ---: |
| Repository function lookup | 32/32 | 32/32 | 0 | 0 |
| Latest decision | 31/32 | 31/32 | 0 | 0 |
| Structured record lookup | 32/32 | 32/32 | 0 | 0 |
| Two-hop document lookup | 1/32 | 5/32 | 0 | 4 |

Resultados de una única semilla de entrenamiento y de tareas sintéticas de recuperación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Requiere LatentPort 0.4.2 o superior (Python 3.11+), PyTorch con CUDA y las dependencias del backend elegido.
- El selector en sí tiene 393.473 parámetros; el coste real de memoria corresponde a los pesos de Qwen3.5-4B y a la caché KV del historial. El card indica que la compactación reduce el almacenamiento KV de atención, no los pesos del modelo base ni el pico total de memoria de trabajo.
- VRAM estimada: no disponible en la información proporcionada; depende del formato de pesos (BF16, NF4, GGUF) y del historial.
- GPU recomendadas y encaje en GPUs de consumo: no disponible; el card solo indica compatibilidad con PyTorch CUDA.
- Despliegue: runtime `latentport` con backends BF16, NF4 y GGUF (para GGUF se debe proporcionar `model_path` y una librería nativa compatible). El tag "vllm" aparece en los metadatos, pero el card no detalla la integración.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LPCompact-Qwen3.5-4B | 393.473 (selector) + base Qwen3.5-4B | 65.536 posiciones de activación; evaluado a 131.072 | Apache-2.0 (selector y LatentPort) | Hugging Face, librería `latentport` |
| Qwen/Qwen3.5-4B | no disponible en la información | no disponible | licencia upstream Qwen | Hugging Face |
| Alternativas de compresión de caché KV (métodos heurísticos o aprendidos) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos en la información proporcionada para establecer una comparativa numérica con métodos alternativos de compresión de contexto; el card únicamente compara el modelo con compactación frente al mismo modelo base sin comprimir.

## Limitaciones y advertencias

- La compactación es con pérdida (lossy) y depende de la tarea; la precisión exacta depende del modelo base y del historial.
- Reduce el almacenamiento KV de atención, no los pesos del modelo base ni todos los picos de memoria de trabajo.
- En la tarea "two-hop document lookup" el rendimiento es muy bajo (1/32 sin compactar, 5/32 con compactación), por lo que no se debe asumir calidad en tareas de razonamiento multi-salto.
- Los resultados proceden de una única semilla de entrenamiento y de tareas sintéticas de recuperación; no se ha medido la calidad en otra combinación de modelo, backend o panel de tareas.
- El card advierte de que la calidad medida en un modelo, backend o tarea no debe asumirse para otro; la disponibilidad de un backend no implica una cualificación de calidad equivalente.
- Un estado compactado no puede pasarse actualmente a un bridge.
- Las sesiones con historiales cortos no se ven afectadas por defecto; el comportamiento en otros regímenes depende de la configuración de ratio y de los controles de capacidad a nivel de sesión.
- Licencia Apache-2.0 para el selector y el código LatentPort, pero los modelos base Qwen y las dependencias del runtime conservan sus licencias originales, que deben revisarse para uso comercial.
- Idiomas soportados y sesgos no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen3.5-4B
- GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- Documentación de API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- LinkedIn del autor: https://au.linkedin.com/in/simon-villani
- Contacto: simon@latentport.com
