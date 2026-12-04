# mseo3/klear8b-planswap-rl-v9-s20

## Resumen

klear8b-planswap-rl-v9-s20 es un checkpoint de ajuste fino por aprendizaje por refuerzo (RL) sobre la familia Qwen3, publicado por el usuario mseo3 en Hugging Face. Con 8.190.735.360 parámetros totales (unos 8,19 mil millones) y pesos en formato safetensors, se distribuye como una copia en bf16 (casteo exacto `.to(bf16)`) de un guardado en fp32. El modelo se enmarca en una línea de experimentos denominada "plan-swap", orientada a que el modelo aprenda a escribir un plan explícito y a ejecutarlo por pasos con una señal de recompensa verificable.

La relevancia de este checkpoint es metodológica más que de producto: documenta con detalle un ciclo de RL (v9, paso global 20) partiendo del checkpoint RL v7 s60, que actúa también como referencia KL. La innovación descrita consiste en incluir la línea de plan que el estudiante escribe tras el traspaso dentro del tramo entrenado de cada fila, aplicándole la ventaja de finalización con un coeficiente específico (NEXT_PLAN_COEF), limitado a filas DONE y UNDER. El motivo declarado es que la etiqueta de fin de paso sigue más esa línea de plan que el propio cuerpo de la respuesta, y ni v7 ni v8 la entrenaban.

No hay información pública sobre licencia, idiomas, pipeline ni resultados de evaluación. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 16,4 GB, coherente con pesos bf16 de ~8,19B de parámetros más ficheros auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, según tag del repositorio); detalles de capas y atención no disponibles |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 (copia de un guardado fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,4 GB |
| Version de entrenamiento | RL v9, paso global 20 (centralia, 2026-12-03) |
| Checkpoint base | mseo3/klear8b-planswap-rl-v7-s60 (también referencia KL) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá del tag `qwen3`, por lo que se asume una familia transformer densa de aproximadamente 8B parámetros, sin datos publicados sobre número de capas, cabezas, tipo de atención ni vocabulario. El checkpoint es una conversión exacta a bf16 de un guardado fp32, sin cambios de pesos respecto al original.

El entrenamiento descrito es un ciclo de RL con las siguientes características: se parte de RL v7 s60 (que también sirve de referencia KL), se usan las filas de entrenamiento de RL v8 en el orden de RL v8, con 8 cuerpos por punto y 64 puntos por paso. La recompensa es un producto de seguimiento por finalización: 1,0 cuando el cuerpo sigue el plan forzado y el juez de fin de paso dictamina DONE; 0,5 para UNDER, OVER u OFF; 0 cuando no sigue el plan; los cuerpos truncados por límite reciben 0. La parte de finalización de la ventaja se calcula sobre los últimos 256 tokens del cuerpo, comparando entre los seguidores del grupo. Se aplica un anclaje de token de cierre (coeficiente 5) sobre la deriva media del lote, KL de 0,001 y pérdida media por token. La modificación de v9 respecto a v8 es incorporar la línea de plan posterior al traspaso al tramo entrenado, con la ventaja de finalización multiplicada por NEXT_PLAN_COEF y restringida a filas DONE y UNDER.

El repositorio se organiza como parche sobre un árbol de trabajo (`plan-swap-rl @ba5b7dfd` más parches v7, v8 y v9) y el autor indica que MANIFEST.md5, subido en último lugar, lista el resto de ficheros.

## Capacidades

- Generación de texto y razonamiento por pasos: el entrenamiento refuerza la escritura de un plan explícito y su ejecución hasta una etiqueta de finalización (DONE/UNDER/OVER/OFF).
- Seguimiento de instrucciones con plan forzado: el modelo está optimizado para respetar un plan impuesto externamente y completarlo.
- Razonamiento multi-paso con traspaso: el diseño "plan-swap" implica relevos entre cuerpo y plan, lo que sugiere capacidad para tareas encadenadas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no confirmadas explícitamente; el esquema de plan y juez de finalización es compatible con flujos agénticos, pero no se documenta integración con herramientas.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.
- Capacidades de código y matemáticas: no disponibles como evaluación específica.

## Casos de uso

- Evaluación de metodologías de RL: el checkpoint sirve como referencia reproducible para estudiar el efecto de entrenar la línea de plan posterior al traspaso, comparándolo con v7 y v8 bajo el mismo esquema de recompensa.
- Investigación en seguimiento de planes: útil para experimentos donde se fuerza un plan y se mide si el modelo lo ejecuta hasta DONE, gracias a la señal de recompensa diseñada específicamente para ello.
- Generación de trazas de razonamiento estructuradas: el modelo produce cuerpo y plan separados, lo que facilita extraer y auditar cadenas de decisión en pipelines de investigación.
- Baseline para ajuste por RL con verificación automática: su configuración (juez de fin de paso, recompensa compuesta, KL bajo) puede reutilizarse como punto de partida en proyectos que necesiten un modelo de 8B con RL verificado.
- Destilación y comparación de checkpoints: al existir versiones v7, v8 y v9 del mismo linaje, permite estudiar la evolución del comportamiento entre iteraciones sin cambiar de arquitectura.
- Experimentos de alineación con KL y anclajes: el uso de KL 0,001 y anclaje de token de cierre con coeficiente 5 lo hace adecuado para investigar estabilidad del entrenamiento RL en modelos de 8B.
- Despliegue en investigación con recursos moderados: al ser un modelo denso de 8,19B en bf16, puede servirse en una sola GPU de 24 GB o superior para pruebas internas, aunque no se documenta rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 16,4 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto moderado.
- Cuantización a 8 bits: en torno a 8-9 GB de pesos; a 4 bits, en torno a 4-5 GB, aunque no se publican ficheros GGUF ni cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto limitado; RTX 3090/4080 para cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 con contexto ajustado, y en GPUs de 12-16 GB si se cuantiza, siempre que se generen los pesos cuantizados a partir del safetensors.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversión a GGUF; al no publicarse plantilla de chat ni configuración, habrá que definirla a partir de la familia Qwen3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| klear8b-planswap-rl-v9-s20 | 8,19B | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint RL experimental, pesos bf16 |
| mseo3/klear8b-planswap-rl-v7-s60 | ~8,19B (mismo linaje) | no disponible | no disponible | Hugging Face | Base y referencia KL de v9 |
| Qwen3 8B (modelo base de referencia) | ~8B | no disponible en esta ficha | según Qwen3 | Hugging Face | Arquitectura de origen; sin ajuste RL de plan-swap |
| Alternativas de 7-8B densas (p. ej. Llama 3.1 8B) | ~8B | 128K en Llama 3.1 | Llama 3.1 Community License | Amplia | Comparación de categoría; sin datos de rendimiento para este checkpoint |

No se dispone de datos de rendimiento comparables para este checkpoint, por lo que la comparativa se limita a parámetros, linaje y disponibilidad.

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial; hay que contactar con el autor o consultar el repositorio antes de cualquier despliegue productivo.
- Sin evaluación publicada: no hay benchmarks, por lo que se desconoce su calidad real frente a v7, v8 o el Qwen3 base.
- Riesgo de alucinación: inherente a modelos generativos de 8B; el entrenamiento RL con juez automático puede reforzar respuestas que satisfacen al juez sin ser correctas.
- Sesgos: no documentados; al desconocerse la composición del dataset de entrenamiento, no se pueden evaluar sesgos de género, idioma o dominio.
- Idiomas: no se declaran; probablemente herede los del Qwen3 base, pero no está verificado.
- Contexto: no se indica la longitud de contexto soportada; usar ventanas largas sin verificación puede degradar el rendimiento.
- Naturaleza experimental: el nombre, la fecha (2026-12-03) y la ausencia de descargas sugieren un artefacto de investigación, no un modelo listo para producción.
- Dependencia de la plantilla de chat y del formato de plan: al estar entrenado con un esquema específico de plan y etiquetas de finalización, un uso fuera de ese formato puede degradar el comportamiento.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; conviene verificar MANIFEST.md5 y la integridad de los ficheros antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo3/klear8b-planswap-rl-v9-s20
- Checkpoint base y referencia KL: https://huggingface.co/mseo3/klear8b-planswap-rl-v7-s60
- Repositorio de la familia Qwen3: no disponible en la información proporcionada
- Paper, blog o demo del autor: no disponible en la información proporcionada
