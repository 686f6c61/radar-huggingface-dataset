# arjunmano/decision-model-pilot-separate

## Resumen

`arjunmano/decision-model-pilot-separate` (denominado "pilot-separate" en su model card) es un ajuste fino de tipo LoRA/full fine-tune del modelo base Qwen/Qwen3-0.6B, publicado por el usuario arjunmano bajo licencia Apache 2.0. No es un modelo conversacional ni de generación de texto libre: su tarea es seleccionar una de entre varias opciones suministradas y asignar a cada opción una probabilidad, es decir, funciona como un clasificador de opciones puntuado individualmente.

El modelo se entrenó con una disposición denominada `separate`, en la que cada opción se evalúa de forma aislada (las opciones no se ven entre sí) y recibe su propia puntuación. Según la model card, el ajuste se realizó sobre 19.977 preguntas y alcanzó una precisión del 52,5 % de media sobre las preguntas de validación de cada habilidad (en el paso 625). El repositorio incluye `validation.parquet` con las probabilidades calculadas para cada pregunta de validación.

Su relevancia es acotada pero interesante para investigación aplicada: muestra cómo adaptar un transformer pequeño (unos 596 millones de parámetros, 0,6 B nominales) para tareas de selección entre opciones con salida probabilística, en lugar de usar generación libre. El tamaño reducido y la licencia Apache 2.0 permiten experimentar y desplegarlo en entornos con recursos limitados, aunque el uso debe respetar la interfaz `SeparateOptions` proporcionada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B, con mecánica de atención Qwen3) |
| Parametros totales | 596.049.920 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada; repo en safetensors, compatible con cuantización estándar (GGUF/AWQ/GPTQ) por política del Hub, aunque no documentada por el autor |
| Idiomas soportados | No disponibles (etiqueta languages vacía en el Hub) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | Selección de opción con probabilidad por opción (layout `separate`) |
| Modelo base | Qwen/Qwen3-0.6B |
| Tamaño del repo | 2,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-0.6B: un transformer decoder-only denso de aproximadamente 0,6 B de parámetros, con las innovaciones propias de la familia Qwen3 (atención con mecanismos de QK-Norm y soporte de etiquetas think en el modelo base, no necesariamente activas en este ajuste). Sobre este base se aplicó un ajuste fino que reorganiza la entrada para el layout `separate`, en el que el modelo recibe una pregunta y una única opción a evaluar, produciendo una puntuación/probabilidad para esa opción. Como las opciones no se condicionan entre sí, la comparación entre ellas se realiza a nivel de puntuaciones individuales.

El entrenamiento se llevó a cabo con 19.977 preguntas, según la model card. La precisión media sobre el conjunto de validación, ponderada por habilidad, fue del 52,5 % en el paso 625. No se detalla en la información disponible la composición del dataset, el número de tokens de entrenamiento, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado exclusivamente. La model card advierte explícitamente de que el modelo no es conversacional: la generación de texto ordinaria o `transformers serve` produce resultados incorrectos, y el uso correcto requiere cargar el modelo mediante la clase `SeparateOptions` de `separate_options.py` incluida en el repositorio.

## Capacidades

- Selección de una opción entre varias suministradas por el usuario, con salida de una probabilidad por opción.
- Evaluación independiente de cada opción (layout `separate`): las opciones no comparten contexto entre sí.
- Clasificación probabilística apta para tareas de decisión puntuada (por ejemplo, ranking de candidatos por probabilidad).
- No es un modelo conversacional ni de generación libre de texto.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles según el Hub; el modelo base Qwen3 soporta múltiples idiomas, pero el ajuste no documenta su desempeño por idioma.
- Capacidad especial: interfaz `SeparateOptions` obligatoria para inferencia correcta.

## Casos de uso

- Evaluación de decisiones en investigación: comparar el layout `separate` con otros layouts (e.g. listwise) sobre el mismo conjunto de validación incluido (`validation.parquet`) para medir el efecto de aislar las opciones.
- Sistemas de recomendación con pocas opciones: puntuar cada opción candidata de forma independiente y ordenarlas por probabilidad, útil en escenarios donde las opciones son heterogéneas y no conviene condicionarlas entre sí.
- Enrutamiento de consultas: dada una pregunta y un conjunto de categorías (por ejemplo, departamentos de atención al cliente), puntuar cada categoría y elegir la de mayor probabilidad con un modelo de 0,6 B desplegable en hardware modesto.
- Clasificación con salida calibrada a nivel de opción: usar las probabilidades por opción como señal de confianza para derivar a revisión humana las decisiones de baja probabilidad.
- Experimentación educativa: didáctica de ajuste fino y de diseños no conversacionales sobre modelos pequeños, con un repositorio que incluye el script de inferencia (`separate_options.py`) y el conjunto de validación.
- Prototipado de pipelines de decisión en entornos con GPUs de consumo, aprovechando el tamaño reducido (596 M de parámetros) y licencia Apache 2.0 para pruebas sin restricciones de uso.
- Línea base para estudios de evaluación: comparar la precisión del 52,5 % frente a heurísticas o modelos más grandes en la misma tarea para justificar o descartar el uso de modelos pequeños.

## Benchmarks y rendimiento

La model card reporta únicamente el siguiente dato propio:

| Metrica | Valor | Contexto |
|---|---|---|
| Precisión media (por habilidad) en validación | 52,5 % | Checkpoint en paso 625, 19.977 preguntas de entrenamiento, layout `separate` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. No se han publicado comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 596 M de parámetros en fp16/bf16, aproximadamente 1,2 GB de pesos más overhead de activaciones; en cuantización de 8 bits (int8) en torno a 0,6 GB; en 4 bits (NF4/GGUF Q4) en torno a 0,3-0,4 GB.
- GPU recomendadas: cualquier GPU con ≥ 2 GB de VRAM para fp16 (por ejemplo, RTX 3050, RTX 4060, T4), y ≥ 4 GB para batched processing; modelos como A100 o H100 no son necesarios y estarían infrautilizados.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con al menos 4 GB de VRAM (GTX 1650 4 GB, RTX 2060, RTX 3050, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: la model card advierte explícitamente que `transformers serve` y la generación ordinaria no funcionan correctamente; debe usarse la clase `SeparateOptions` de `separate_options.py` en el repositorio. No se documenta compatibilidad con vLLM, TGI, llama.cpp u Ollama, aunque el pipeline `text-generation-inference` aparece como etiqueta del Hub; la interfaz no estándar de inferencia sugiere que esos motores requerirían adaptaciones.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño de 0,6 B, se esperan latencias de pocos milisegundos por opción en GPU de consumo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| arjunmano/decision-model-pilot-separate | 596 M | No disponible | apache-2.0 | Hugging Face | Finetune de Qwen3-0.6B para selección de opciones con probabilidades; 52,5 % en validación propia |
| Qwen/Qwen3-0.6B (modelo base) | ~0,6 B | No disponible | apache-2.0 | Hugging Face | Modelo generalista conversacional; no produce la salida probabilística por opción del layout `separate` |
| Otros finetunes de Qwen3-0.6B | No disponibles | No disponible | Variable | Hugging Face | No se dispone de datos verificables para comparar |

No se han localizado comparativas publicadas específicas con modelos de la misma tarea (clasificación de opciones con layout separado) en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es conversacional: la generación de texto libre y `transformers serve` devuelven resultados incorrectos según la model card. La inferencia debe hacerse con `SeparateOptions` de `separate_options.py`.
- La precisión reportada es del 52,5 % de media en validación sobre sus propias preguntas; es un valor bajo y no se ha verificado externamente. En tareas reales fuera de distribución debe esperarse un rendimiento inferior.
- Anclaje al modelo base Qwen3-0.6B: cualquier sesgo, sesgo de idioma o limitación de conocimiento de Qwen3-0.6B se hereda en el ajuste.
- Riesgo de alucinación: no aplica a generación de texto, pero sí a la confianza de las probabilidades; no se documenta calibración ni métodos de temperature scaling.
- Idiomas soportados no documentados: la etiqueta de idiomas está vacía; el ajuste podría degradar idiomas distintos del inglés, presentes en los datos de entrenamiento, que no se describen.
- Longitud de contexto no documentada; se desconoce la longitud máxima efectiva soportada por el ajuste.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y aviso de cambios. No obstante, al ser un finetune de Qwen3-0.6B (Apache 2.0), deben conservarse los términos de la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el mismo día de la consulta (2027-01-01): se trata de un modelo recién publicado, sin validación de la comunidad.
- No se documenta la composición del dataset de entrenamiento (19.977 preguntas) ni posibles sesgos derivados de su procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arjunmano/decision-model-pilot-separate
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Script de inferencia `SeparateOptions` en el repositorio: `separate_options.py` (incluido en https://huggingface.co/arjunmano/decision-model-pilot-separate/tree/main)
- Conjunto de validación `validation.parquet`: incluido en https://huggingface.co/arjunmano/decision-model-pilot-separate/tree/main
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
