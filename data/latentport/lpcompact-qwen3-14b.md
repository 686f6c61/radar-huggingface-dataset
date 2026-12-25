# latentport/LPCompact-Qwen3-14B

## Resumen

LPCompact-Qwen3-14B es un selector de compactación de memoria de atención entrenado por latentport (Simon P. Villani) sobre el modelo base Qwen/Qwen3-14B. No es un modelo de lenguaje completo, sino un artefacto complementario que se expone mediante la API `state.compact()` del runtime LatentPort: puntúa los valores de atención en las capas 3, 15 y 31 y decide qué entradas históricas del KV-cache pueden descartarse, manteniendo las posiciones originales y el reloj lógico de continuación.

El problema que resuelve es el coste de memoria del KV-cache en contextos largos: con una ratio por defecto de 8×, reduce el almacenamiento de claves y valores en todas las cuarenta capas de atención de Qwen3-14B a partir de los 32.768 tokens físicos de activación, preservando las primeras y últimas 512 posiciones con un mínimo de 1.024 posiciones. Está diseñado para escenarios de recuperación sobre historiales largos (búsqueda de funciones en repositorios, última decisión, registros estructurados, consultas documentales de dos saltos).

Es relevante ahora porque el repositorio tiene una actividad muy baja (68 descargas, 0 likes, creado en noviembre de 2026) y sus resultados proceden de una única semilla de entrenamiento y tareas sintéticas de recuperación, por lo que debe tratarse como una técnica experimental de optimización de inferencia más que como un modelo listo para producción. El tamaño del repositorio es de 0,0 GB porque los pesos base de Qwen3-14B son separados: el único fichero `model.safetensors` contiene el selector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de KV-cache sobre Qwen/Qwen3-14B (transformer); puntúa valores de atención en capas 3, 15 y 31 |
| Parametros totales | 393.473 (metadatos del Hub para el selector; los 14B corresponden al modelo base Qwen3-14B, no incluidos en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens de longitud lógica total máxima; activación normal de la compactación a partir de 32.768 posiciones físicas |
| Tipos de cuantizacion | Compatible con BF16 (ruta cualificada), NF4 y GGUF según los tags del repositorio; la ruta verificada es BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (selector y código LatentPort); los modelos base Qwen y dependencias conservan sus licencias upstream |
| Formato de pesos | safetensors (`model.safetensors` con el selector; `config.json` con arquitectura, política y huellas de checkpoint) |

## Arquitectura y entrenamiento

El selector es un módulo ligero de 393.473 parámetros que opera sobre tensores de estado de atención: puntúa los valores de atención en las capas 3, 15 y 31 y, a partir de esas puntuaciones, decide qué claves y valores históricos se conservan en las cuarenta capas de atención del modelo base. El runtime LatentPort recopila las claves y valores seleccionados preservando las posiciones originales y el reloj lógico de continuación, de modo que la sesión puede seguir haciendo append, guardado, carga y fork del estado compactado. La ratio por defecto es 8× (con `ratio=4` se retiene más memoria) y la política preserva las primeras y últimas 512 posiciones, con un suelo de 1.024 posiciones.

El entrenamiento parte de un Qwen3-14B congelado en BF16, que suministra todas las características y la supervisión derivada de la atención. Un calentamiento con etiquetas de registro usó 16 historiales independientes de 16K tokens y 256 actualizaciones de AdamW. El entrenamiento de utilidad usó 32 historiales adicionales repartidos en 4K, 8K, 16K y 32K tokens, 32 preguntas de estudio disjuntas por historial y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza de atención al eliminar una entrada histórica. No se emplean datos de RLHF ni DPO: el entrenamiento es puramente supervisado sobre utilidad de retención. El desplegable final toma únicamente tensores de estado.

## Capacidades

- Compactación de contextos largos mediante `state.compact()`, con ratio configurable (por defecto 8×) y límite de longitud lógica total de 40.960 tokens.
- Recuperación de información en historiales largos: búsqueda de funciones en repositorios, última decisión tomada, búsqueda de registros estructurados y consultas documentales de dos saltos.
- Sesiones con estado: soporte de append, fork y guardado/carga del estado compactado.
- Compatibilidad con cuantización BF16, NF4 y GGUF (solo BF16 está cualificada en la documentación).
- Inferencia de texto de una sola secuencia; no se documentan capacidades multimodales, de audio, ni de visión.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso; la ruta cualificada se limita a inferencia de texto en BF16 con configuración de posiciones nativa.

## Casos de uso

- Atención al cliente con historiales muy largos: el selector reduce el KV-cache 8× a partir de 32.768 posiciones, permitiendo mantener conversaciones de decenas de miles de tokens en una única secuencia BF16 con un consumo de memoria de atención significativamente menor.
- Búsqueda de funciones en repositorios: en el panel de evaluación del autor es la tarea con más aciertos bajo compactación (23/32 frente a 32/32 con memoria completa), adecuada para asistentes que localizan definiciones en ficheros de código extensos.
- Localización de la última decisión en un hilo: útil en debates, actas o registros de diseño donde importa la conclusión final; con pérdida notable bajo compactación (18/32 frente a 32/32), se recomienda usar `ratio=4` o mantener la política de preservación de las últimas 512 posiciones.
- Recuperación de registros estructurados: tareas tipo base de datos conversacional, donde el modelo mantuvo 25/32 frente a 26/32 con memoria completa.
- Consultas documentales de dos saltos: el caso con más pérdida base (9/32 con memoria completa, 8/32 compactado); útil si el estado resultante se va a ramificar con `fork` para varias preguntas sobre el mismo historial compacto.
- Servicios de inferencia con vLLM y memorias limitadas: la reducción de almacenamiento KV permite elevar la concurrencia efectiva o alargar la sesión en GPUs donde el modelo base en BF16 no cabría con contexto completo.

## Benchmarks y rendimiento

El autor publica una evaluación interna sobre tareas sintéticas de recuperación con decodificación greedy, respuestas canónicas completas y token de parada válido, con una única semilla de entrenamiento. Los resultados comparan memoria completa frente a compactación 8×:

| History tokens | Full memory | 8× compaction | Full-memory answers retained |
| ---: | ---: | ---: | ---: |
| 16.384 | 44/64 | 24/64 | 21/44 |
| 32.768 | 55/64 | 50/64 | 50/55 |

| Task, both lengths combined | Full memory | 8× compaction | Lost after compaction | Gained after compaction |
| --- | ---: | ---: | ---: | ---: |
| Repository function lookup | 32/32 | 23/32 | 9 | 0 |
| Latest decision | 32/32 | 18/32 | 14 | 0 |
| Structured record lookup | 26/32 | 25/32 | 3 | 2 |
| Two-hop document lookup | 9/32 | 8/32 | 2 | 1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas con modelos de terceros.

## Requisitos de hardware

- Repositorio del selector: 393.473 parámetros y 0,0 GB en el Hub; los pesos base de Qwen3-14B deben obtenerse por separado.
- Ruta cualificada: BF16 en una sola secuencia de texto, Python 3.11 o superior, CUDA PyTorch y dependencias del backend BF16, con LatentPort 0.4.7 o posterior.
- La documentación del autor indica explícitamente que la compactación reduce el almacenamiento KV de atención, no los pesos del modelo base ni toda la memoria de trabajo pico; la VRAM total dominante sigue siendo la del Qwen3-14B en BF16 (no se publican cifras exactas).
- GPU recomendadas: no disponible; el autor no especifica modelos concretos (por ejemplo, A100, H100 o RTX 4090).
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: LatentPort (API `load_model`, `prefill`, `state.compact()`, `model.session().ask()`); los tags del repositorio citan vLLM y GGUF, pero la ruta cualificada es BF16 nativa de LatentPort.
- Latencia y throughput: no disponibles; no se publican mediciones de tiempo ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCompact-Qwen3-14B | 393.473 en el selector + Qwen3-14B base separado | 40.960 tokens lógicos (activación a 32.768) | Compactación de KV-cache aprendida sobre Qwen3-14B | Apache-2.0 (selector); licencia upstream para el base | Hugging Face, 68 descargas, 0 likes |
| Qwen/Qwen3-14B | 14B | Según la configuración nativa del base (no disponible en la información) | Transformer estándar sin compactación de selectores aprendidos | Según el modelo base Qwen3 | Hugging Face (modelo base de referencia) |
| Alternativas de compresión de KV-cache (por ejemplo, cuantización KV o evicción por atención) | No aplica (técnicas) | Depende del modelo base | Compresión de memoria de atención | Diversas | No disponible |

No se han encontrado en la información proporcionada modelos comparables con un selector de compactación entrenado equivalente.

## Limitaciones y advertencias

- La compactación es con pérdida y depende de la tarea: la pérdida de respuestas correctas es relevante en tareas como "última decisión" (18/32 frente a 32/32 con memoria completa) y en el panel de 16K, donde la evaluación baja de 44/64 a 24/64.
- Reduce el almacenamiento de KV de atención, pero no los pesos del modelo base ni toda la memoria de trabajo pico.
- Un estado compactado no puede pasarse actualmente a un bridge.
- Los resultados proceden de una única semilla de entrenamiento y de tareas sintéticas de recuperación; no deben extrapolarse a otro modelo, backend o panel de tareas sin evaluación propia.
- El panel de 16K fuerza la compactación por debajo del umbral de activación de 32K, lo que explica el bajo rendimiento a esa longitud.
- La ruta cualificada es inferencia de texto de una sola secuencia en BF16 con la configuración de posiciones nativa; no se documentan otros modos ni verificación en NF4/GGUF.
- El repositorio tiene actividad muy baja (68 descargas, 0 likes, creado el 17 de noviembre de 2026, actualizado el 24 de diciembre de 2026), lo que sugiere bajo escrutinio de la comunidad.
- La licencia Apache-2.0 aplica al selector y al código LatentPort; el uso comercial debe revisar también las licencias upstream de Qwen3-14B y de las dependencias del runtime.
- El repo tiene tamaño 0,0 GB: no incluye los pesos base, por lo que el despliegue exige descargar Qwen3-14B por separado.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de sesgo ni de alucinación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Qwen3-14B
- Perfil del autor: https://au.linkedin.com/in/simon-villani
- Repositorio GitHub: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Contacto: simon@latentport.com
