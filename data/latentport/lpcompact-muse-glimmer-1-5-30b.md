# latentport/LPCompact-Muse-Glimmer-1.5-30B

## Resumen

LPCompact-Muse-Glimmer-1.5-30B es un selector de compactación de memoria de atención entrenado por Simon P. Villani (proyecto LatentPort) para el modelo base meta-models/Muse-Glimmer-1.5-30B. No es un modelo de lenguaje completo, sino un artefacto auxiliar que se expone mediante `state.compact()` en el runtime LatentPort y decide qué posiciones del KV-cache deben retenerse cuando el contexto crece.

El selector puntúa valores de las capas 3, 15 y 31 del modelo base y, tras la compactación, conserva las posiciones seleccionadas en las 13 capas de atención global, mantiene las 39 ventanas deslizantes y continúa desde el reloj lógico original. Su objetivo es reducir el coste de memoria del KV-cache en contextos muy largos (la ventana nativa del base son 1.048.576 posiciones lógicas) sin degradar la recuperación de información relevante.

Es relevante porque aborda un cuello de botella práctico: la memoria KV en inferencia de contexto largo. Según la evaluación del autor, con compactación 8× el almacenamiento KV total se reduce aproximadamente un 80% en BF16, NF4 y GGUF INT4 Q4_K, manteniendo la precisión en tareas sintéticas de recuperación. El selector se distribuye bajo Apache-2.0, mientras que los pesos del modelo base y las dependencias del runtime conservan sus licencias originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Selector de compactación de memoria de atención sobre transformer (modelo base Muse-Glimmer-1.5-30B); puntúa valores de las capas 3, 15 y 31 |
| Parametros totales | 98,561 (metadatos del Hub para el artefacto del selector; el modelo base es de 30B según su nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana nativa del base: 1.048.576 posiciones lógicas; activación normal de la compactación a partir de 65.536 posiciones físicas |
| Tipos de cuantizacion | BF16, NF4 y GGUF INT4 Q4_K (según backends soportados por LatentPort) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (selector y código LatentPort); el modelo base y las dependencias conservan sus licencias upstream |
| Formato de pesos | safetensors (`model.safetensors` con el selector) y `config.json`; el base en BF16 y GGUF Q4_K |

## Arquitectura y entrenamiento

El artefacto es un selector aprendido de compactación de memoria de atención. Opera sobre el estado de atención del modelo base Muse-Glimmer-1.5-30B: puntúa valores extraídos de las capas 3, 15 y 31, y tras `state.compact()` retiene las posiciones elegidas en las 13 capas de atención global, preserva las 39 ventanas deslizantes y continúa la generación desde el reloj lógico original. La política conserva por defecto las primeras y últimas 512 posiciones, con un suelo de 1.024 posiciones; el ratio por defecto es 8 y puede ajustarse (por ejemplo, `ratio=4` retiene más memoria). Las historias cortas no se modifican por defecto.

El entrenamiento parte de un base BF16 congelado que aporta todas las características y la supervisión derivada de la atención. Hubo un warm-up de etiquetas de registro con 16 historias independientes de 16K y 256 actualizaciones AdamW, seguido de entrenamiento de utilidad con 32 historias adicionales de 16K, 32K, 64K y 128K, 32 preguntas de estudio disjuntas por historia y 1.024 actualizaciones. Las etiquetas estiman el cambio en la salida en espacio de valores de una cabeza cuando se elimina una entrada histórica. El selector desplegado toma únicamente tensores de estado.

## Capacidades

- Compactación de KV-cache en contextos largos mediante `state.compact()`, con ratio configurable (por defecto 8×) y política de protección de extremos (primeras y últimas 512 posiciones, suelo de 1.024).
- Retención de posiciones seleccionadas en las 13 capas de atención global y preservación de las 39 ventanas deslizantes.
- Continuidad del reloj lógico tras la compactación, de modo que la generación prosigue sin reiniciar el contexto.
- Soporte de estado compactado para append, guardado/carga y fork a nivel de sesión.
- Controles de capacidad a nivel de sesión para reservar espacio a más entrada.
- Soporte de texto de secuencia única; el modelo card indica que el selector no cubre imagen, vídeo, decodificación especulativa ni transferencia de estados compactados entre puentes.
- Backends BF16, NF4 y GGUF INT4 Q4_K; el runtime usa llama.cpp b12977 para GGUF.

## Casos de uso

- Recuperación de información en repositorios de código con historiales muy largos: el selector permite mantener en memoria las posiciones relevantes de un contexto de decenas o cientos de miles de tokens, reduciendo el KV-cache un 80% aproximadamente y conservando la capacidad de localizar funciones o decisiones previas.
- Asistentes de larga conversación: con historiales que superan los 65.536 tokens, la compactación evita el crecimiento lineal del KV-cache y permite seguir respondiendo preguntas sobre decisiones tomadas al inicio de la sesión.
- Búsqueda de registros estructurados en documentos extensos: la evaluación del autor muestra 32/32 aciertos en búsqueda de registros estructurados tanto con memoria completa como con compactación 8×.
- Recuperación de dos saltos en documentación: el modelo card reporta 22/32 con compactación frente a 20/32 con memoria completa en la tarea de two-hop document lookup, lo que lo hace adecuado para consultas que requieren encadenar evidencia de varias secciones.
- Despliegue en GPU de gama profesional con presupuesto de VRAM ajustado: al reducir el almacenamiento KV alrededor del 80%, permite servir contextos de 65K-131K en una sola NVIDIA L40S con BF16, NF4 o GGUF INT4.
- Pipelines de análisis de documentos largos con guardado y recarga de estado: el soporte de save/load y fork del estado compactado facilita reanudar sesiones o ramificar consultas sobre el mismo historial sin reprocesarlo.
- Evaluación de políticas de retención de memoria: investigadores pueden comparar ratios (por ejemplo 4× frente a 8×) y medir el compromiso entre ahorro de memoria y precisión en tareas de recuperación.

## Benchmarks y rendimiento

Evaluación del autor con memoria BF16 completa frente a compactación 8×, Transformers 5.17.0, ocho sondas por cada una de ocho historias independientes por longitud. Una respuesta cuenta como correcta si todos los tokens greedy coinciden con la respuesta esperada, incluido el token de fin de turno.

| History tokens | Full memory | 8× compaction | Full-memory answers retained |
| ---: | ---: | ---: | ---: |
| 65,536 | 57/64 | 57/64 | 56/57 |
| 131,072 | 59/64 | 61/64 | 58/59 |

| Task, both lengths combined | Full memory | 8× compaction | Lost after compaction | Gained after compaction |
| --- | ---: | ---: | ---: | ---: |
| Repository function lookup | 32/32 | 32/32 | 0 | 0 |
| Latest decision | 32/32 | 32/32 | 0 | 0 |
| Structured record lookup | 32/32 | 32/32 | 0 | 0 |
| Two-hop document lookup | 20/32 | 22/32 | 2 | 4 |

En una historia separada de 65.537 tokens, con una pregunta por tarea en cada backend antes y después de compactación 8× (con guardado y recarga del estado compactado), todos los registros de soporte estaban fuera de los extremos protegidos. Incluyendo ventanas deslizantes, el almacenamiento KV total bajó aproximadamente un 80% en cada backend, ejecutado en una NVIDIA L40S con LatentPort 0.4.19 y Transformers 5.26.0.

| Backend | Global positions retained | Full memory | Restored compacted memory |
| --- | ---: | ---: | ---: |
| BF16 | 8,192 | 4/4 | 4/4 |
| NF4 | 8,192 | 4/4 | 4/4 |
| GGUF INT4 Q4_K | 8,192 | 4/4 | 4/4 |

Los resultados proceden de una sola semilla de entrenamiento y de tareas sintéticas de recuperación; las respuestas exactas dependen del modelo base y de la historia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base de 30B y del backend (BF16, NF4 o GGUF INT4 Q4_K). La compactación reduce el almacenamiento KV alrededor de un 80% con ratio 8×.
- GPU recomendadas: la evaluación del autor se ejecutó en una NVIDIA L40S por backend; no se especifican otras GPU.
- GPU de consumo: no disponible; el modelo base de 30B y las dependencias CUDA PyTorch hacen poco probable su ejecución cómoda en GPU de consumo, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: runtime LatentPort 0.4.19 o posterior con Python 3.11+ y CUDA PyTorch; extras `latentport[muse]` para BF16 y GGUF, `latentport[muse-nf4]` para NF4; llama.cpp b12977 para GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El artefacto es un selector de compactación específico para Muse-Glimmer-1.5-30B y no un modelo de lenguaje comparable; no se dispone de datos de otros selectores o mecanismos de compresión de KV-cache en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LPCompact-Muse-Glimmer-1.5-30B | 98,561 (selector) sobre base 30B | Base: 1.048.576 posiciones lógicas | Compactación 8×: 57/64 y 61/64 en 65K y 131K; ~80% menos KV | Apache-2.0 (selector) | Hugging Face, runtime LatentPort |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La compactación puede descartar evidencia útil; el modelo card lo advierte explícitamente.
- El ratio solicitado se aplica a las posiciones KV globales; las ventanas locales y los pesos base permanecen en memoria.
- Los resultados cubren recuperación de texto sintético con una sola semilla de entrenamiento; no hay validación en dominios reales ni en múltiples semillas.
- La evaluación no cubre imagen, vídeo, decodificación especulativa ni transferencia de estados compactados entre puentes.
- El selector solo soporta texto de secuencia única.
- La licencia Apache-2.0 cubre el selector y el código LatentPort; el modelo base de Meta y las dependencias del runtime conservan sus licencias upstream, que deben revisarse para uso comercial.
- El repositorio indica 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB; los pesos base se distribuyen por separado.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del selector; estos dependen del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/latentport/LPCompact-Muse-Glimmer-1.5-30B
- GitHub de LatentPort: https://github.com/LatentPort/latentport
- PyPI: https://pypi.org/project/latentport/
- Guía de instalación: https://github.com/LatentPort/latentport/blob/main/docs/installation.md
- API: https://github.com/LatentPort/latentport/blob/main/docs/api.md
- Guía de compactación: https://github.com/LatentPort/latentport/blob/main/docs/compaction.md#muse-glimmer-15-30b
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF INT4 Q4_K del base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/tree/916bf4e6737f6e99751310a7d4c569f21da516aa
- Perfil del autor: https://au.linkedin.com/in/simon-villani
