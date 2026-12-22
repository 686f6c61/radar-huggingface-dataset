# arkapravasinha/sakshya-0.6b-td

## Resumen

Sakshya 0.6B TD es un modelo pequeño de código abierto especializado en "decisiones tipadas" (typed decisions): dado un texto en inglés y una o más preguntas con un conjunto cerrado de respuestas permitidas, devuelve siempre una de esas opciones con su probabilidad, o un entero en el caso de preguntas de conteo. Nunca genera texto libre. Lo desarrolla arkapravasinha y se distribuye bajo licencia Apache 2.0 en Hugging Face.

Se construye sobre Qwen/Qwen3-0.6B mediante un adaptador LoRA de rango 16 más una pequeña cabeza transformer de decisión y una cabeza de conteo, con 45 millones de parámetros entrenados adicionales. Esta variante `-td` está afinada específicamente sobre el conjunto de datos typed-decisions, orientado a triaje de agentes y operaciones, y acepta entradas en inglés de hasta 2.048 tokens.

Su relevancia radica en que propone una alternativa determinista y acotada a la generación libre para tareas de clasificación y enrutamiento: en lugar de pedir a un LLM que "decida" en texto, expone una interfaz estructurada con tipos de pregunta (choice, boolean, score e integer de 0 a 1000), varias preguntas simultáneas sobre el mismo texto y un indicador de escalado cuando no puede resolver una cuestión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B) con adaptador LoRA (rango 16) más cabeza transformer de decisión y cabeza de conteo |
| Parámetros totales | Qwen3-0.6B más 45M parámetros entrenados adicionales (el recuento exacto de parámetros totales no está verificado) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 2.048 tokens de entrada |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 0,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B y le añade un adaptador LoRA de rango 16, junto con una pequeña cabeza transformer de decisión y una cabeza de conteo. La inferencia no produce texto libre: para cada pregunta devuelve una opción permitida con probabilidad, o un entero para preguntas de conteo. Soporta cuatro tipos de pregunta (choice, boolean, score e integer en el rango 0-1000), permite formular varias preguntas sobre el mismo texto y expone una bandera de escalado (escalate) para las preguntas que no puede resolver con confianza.

El entrenamiento se realizó en un Apple M4 Max. Primero se usaron los datos del modelo general y después 3 épocas sobre 1.080 ejemplos de entrenamiento de typed-decisions más copias aumentadas de los mismos. Las etiquetas de typed-decisions provienen de modelos profesor, no de anotadores humanos. Algunas fuentes de datos tienen licencias CC BY o CC BY-SA; los conjuntos con licencias no comerciales o poco claras se emplearon únicamente para evaluación. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación con opciones cerradas (tipo choice) y devolución de probabilidad por opción.
- Preguntas booleanas (sí/no) con probabilidad asociada.
- Puntuación numérica (tipo score) y conteo entero en el rango 0-1000.
- Formulación de varias preguntas simultáneas sobre un mismo texto de entrada.
- Bandera de escalado (escalate) para señalar preguntas que el modelo no puede resolver.
- Salida estrictamente estructurada: nunca escribe texto libre.
- Procesamiento de entradas en inglés de hasta 2.048 tokens.
- Diseñado para triaje de agentes y operaciones.
- No dispone de tool calling, capacidades multimodales ni modo de razonamiento explícito.

## Casos de uso

- Triaje de ejecuciones de agentes: ante la traza de un agente (reintentos, errores, gasto acumulado), el modelo decide entre "continue", "human_review" o "stop" y marca escalado si procede, tal como muestra el ejemplo de la model card.
- Enrutamiento de tickets y solicitudes: clasificar cada entrada en una categoría cerrada (por ejemplo, tipo de incidencia o equipo responsable) con probabilidad, para dirigirla automáticamente al flujo adecuado.
- Verificación de condiciones en pipelines: preguntas booleanas del tipo "¿se completó la operación?" o "¿supera el umbral de gasto?" sobre registros de texto, con salida determinista y probabilidad asociada.
- Moderación y filtrado con etiquetas fijas: asignar etiquetas predefinidas (spam, sentimiento, categoría) aprovechando que el modelo ya se ha evaluado en tareas de sentimiento y spam en los conjuntos held-out.
- Monitorización de operaciones: extraer puntuaciones (tipo score) o conteos enteros (tipo integer) sobre descripciones en prosa para alimentar paneles o alertas.
- Control de calidad de decisiones automatizadas: usar la probabilidad y la bandera de escalado para derivar a revisión humana los casos de baja confianza, integrándolo como paso previo a una acción automática.
- Evaluación de políticas sobre texto: plantear varias preguntas a la vez sobre el mismo documento (por ejemplo, si cumple una condición y qué acción corresponde) y obtener todas las respuestas en una sola llamada.

## Benchmarks y rendimiento

Resultados de precisión (accuracy) publicados en la model card, con Laya 0.5.12 evaluado sobre las mismas preguntas. La negrita indica una ventaja estadísticamente significativa sobre Laya en un benchmark donde Sakshya también supera la apuesta por la respuesta más común.

| Benchmark | Sakshya | Laya | Sakshya-td | Laya-td |
|---|---|---|---|---|
| Tareas generales | **0,823** | 0,736 | 0,815 | – |
| Conjuntos held-out | **0,800** | 0,764 | 0,800 | – |
| typed-decisions | 0,436 | 0,363 | 0,757 | 0,766 |
| typed-decisions, entradas largas | 0,376 | 0,253 | **0,508** | 0,473 |
| typed-decisions, definiciones intercambiadas | 0,353 | 0,341 | **0,746** | 0,567 |

Notas del autor sobre estos resultados: las puntuaciones pueden ser optimistas porque los datos de entrenamiento se eligieron tras ver resultados previos en estos benchmarks y no se han confirmado en conjuntos de test nuevos; todos los resultados proceden de una única ejecución de entrenamiento. En typed-decisions, elegir siempre la respuesta más común obtiene 0,461, por encima del modelo general. Dos diferencias no son estadísticamente significativas: Sakshya-td frente a Laya-td en typed-decisions y Sakshya frente a Laya en definiciones intercambiadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB en safetensors, lo que sugiere que el modelo cabe con holgura en GPUs de consumo, aunque el recuento de parámetros no está verificado y no se deben inferir tamaños de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponible; el autor indica que la carga usa MPS, CUDA o CPU.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del repositorio, pero no hay datos confirmados de VRAM ni de modelos concretos de GPU.
- Opciones de despliegue: librería `sakshya` (instalable desde `git+https://github.com/arkapravasinha/sakshya`) con `Sakshya.load(...)`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| Sakshya 0.6B TD | Qwen3-0.6B | 0,6B más 45M entrenados | 2.048 tokens | Apache 2.0 | Decisiones tipadas sobre typed-decisions |
| Sakshya 0.6B | Qwen3-0.6B | 0,6B más parámetros entrenados no especificados | No disponible | Apache 2.0 | Decisiones tipadas de propósito general |
| Laya 0.5.12 | No disponible | No disponible | No disponible | No disponible | Modelo de referencia usado en la evaluación del autor |
| Qwen3-0.6B | – | 0,6B | No disponible en la información | Apache 2.0 (según el modelo base) | LLM generativo general |

En los benchmarks del autor, Sakshya-td obtiene 0,757 en typed-decisions frente a 0,766 de Laya-td (diferencia no significativa), 0,508 frente a 0,473 en entradas largas y 0,746 frente a 0,567 en definiciones intercambiadas. Frente al modelo general Sakshya, la variante `-td` es claramente superior en tareas de tipo typed-decisions (0,757 frente a 0,436) y ligeramente inferior en tareas generales (0,815 frente a 0,823). No hay datos comparativos con otros modelos de clasificación de propósito general.

## Limitaciones y advertencias

- La precisión varía según la tarea; el autor recomienda probar el modelo con ejemplos propios antes de confiar en él.
- Los conteos grandes son estimaciones y contar eventos descritos en prosa es menos fiable.
- El modelo se diseñó para reunir evidencia en varios pasos internos, pero en pruebas de versiones anteriores los pasos adicionales apenas cambiaron las respuestas.
- Las etiquetas de typed-decisions provienen de modelos profesor, no de anotadores humanos.
- No debe usarse para decisiones sobre salud, crédito, seguridad o derechos legales sin revisión humana.
- Las puntuaciones de los benchmarks pueden ser optimistas: los datos de entrenamiento se eligieron tras observar resultados previos y no se han confirmado en conjuntos de test nuevos; además, los resultados proceden de una única ejecución de entrenamiento.
- Dos de los cinco conjuntos held-out son de sentimiento y spam, tareas para las que el modelo se entrenó con otros conjuntos, por lo que no son tipos de tarea completamente nuevos.
- Soporte exclusivo de inglés y entradas limitadas a 2.048 tokens.
- Licencia Apache 2.0 (igual que el modelo base), sin restricciones comerciales conocidas; algunas fuentes de datos tienen licencias CC BY o CC BY-SA, y los conjuntos con licencias no comerciales o poco claras solo se usaron para evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arkapravasinha/sakshya-0.6b-td
- Modelo general Sakshya 0.6B: https://huggingface.co/arkapravasinha/sakshya-0.6b
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de la librería sakshya: https://github.com/arkapravasinha/sakshya
