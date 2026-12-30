# dreamtensor/zils-lite-1230a

## Resumen

`zils-lite-1230a` es un modelo de decisión del tipo *decision model* publicado por `dreamtensor`, diseñado para responder preguntas de sí/no, de elección entre opciones y de puntuación mediante el tokenizador, el formato de prompt y la lectura de salida de `vllm-sr/d3-lite`. No es un modelo conversacional generalista: su función es emitir decisiones estructuradas a partir de un contexto y una pregunta, lo que lo hace útil como componente de clasificación, enrutamiento o validación dentro de pipelines.

El modelo parte de `joamCriff123/zils-lite-l1226a`, a su vez derivado de `vllm-sr/d3-lite` y de `Qwen/Qwen3.5-0.8B`, una base de aproximadamente 853 millones de parámetros en pesos BF16. Sobre ese punto de partida se han entrenado diez ejecuciones independientes con unos 12 millones de tokens cada una, y los pesos finales se obtienen extrapolando cinco veces la actualización media de esas diez ejecuciones. Los pesos de visión, si los hay en la base, no se han modificado.

Es relevante ahora por su enfoque metodológico: demuestra un esquema de fine-tuning corto con objetivos suaves (*soft targets*) y extrapolación de actualizaciones, pensado para evaluar si es posible obtener un modelo de decisión competente sin la ejecución de entrenamiento larga empleada en mezclas anteriores. Su licencia Apache 2.0 y su tamaño inferior a 1.000 millones de parámetros lo hacen desplegable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-0.8B (detalles de capas y atención no disponibles) |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; cuantizaciones GGUF/INT8 no publicadas por el autor) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de `Qwen/Qwen3.5-0.8B`, un transformer de unos 853 millones de parámetros. El autor no documenta en la model card el número de capas, cabezas de atención ni la ventana de contexto efectiva, por lo que esos datos figuran como no disponibles. El modelo hereda el tokenizador, el formato de prompt y el mecanismo de lectura de salida de `vllm-sr/d3-lite`, que es lo que define su comportamiento como modelo de decisión: la salida se interpreta como una respuesta de sí/no, una opción elegida o una puntuación, en lugar de texto libre.

El entrenamiento consistió en diez ejecuciones de fine-tuning independientes desde `joamCriff123/zils-lite-l1226a`, cada una con aproximadamente 12 millones de tokens, objetivos suaves y AdamW con tasa de aprendizaje 1.5e-6. Los pesos finales del modelo publicado no son los de una ejecución concreta, sino los pesos de partida más la mitad de la suma de las diez actualizaciones aprendidas, lo que equivale a extrapolar cinco veces la actualización media. La suma se calculó en doble precisión antes de redondear a BF16. Los pesos de visión quedaron sin cambios.

Las fuentes de entrenamiento incluyen preguntas de decisión nuevas generadas con la receta Zils a partir de Qwen y `gpt-oss-120b`, con respuestas verificadas de forma cruzada por Qwen o `zils-ai/z3-weekly`; ejemplos del conjunto `tasksource/jev typed decisions` filtrados por uso comercial y por fuente; y ejemplos de *function calling* adaptados a preguntas de decisión desde Glaive function calling v2, ToolACE, Hermes function calling (Apache 2.0) y When2Call de NVIDIA (CC BY 4.0). No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Respuesta a preguntas binarias de sí/no sobre un contexto dado.
- Selección entre varias opciones (elección múltiple) según el formato de prompt de `vllm-sr/d3-lite`.
- Emisión de puntuaciones o valores de confianza en la escala definida por el mecanismo de lectura heredado.
- Evaluación de llamadas a funciones: el modelo se entrenó con ejemplos de *function calling* convertidos en preguntas de decisión, por lo que puede decidir si procede invocar una herramienta y cuál.
- Uso como clasificador o enrutador dentro de pipelines, dado su tamaño reducido y su salida estructurada.
- Capacidades multilingües: no documentadas; no disponibles.
- Modo de razonamiento extendido (*thinking*): no disponible en la información proporcionada.
- Visión: los pesos de visión se conservan sin cambios respecto a la base, pero el autor no documenta capacidades visuales específicas para este modelo de decisión.

## Casos de uso

- Enrutamiento de consultas en un sistema multiagente: el modelo recibe la consulta y una lista de agentes disponibles y devuelve qué agente debe atenderla. Su tamaño de 853 millones de parámetros permite mantenerlo residente en GPU junto a otros componentes y su salida es directamente parseable.
- Validación previa de llamadas a herramientas: antes de ejecutar una función, el modelo decide si la llamada propuesta es pertinente y segura según el contexto de la conversación, aprovechando los ejemplos de *function calling* de Glaive, ToolACE, Hermes y When2Call.
- Clasificación de tickets de soporte: se formula cada ticket como una pregunta de elección entre categorías y el modelo devuelve la categoría asignada, con la posibilidad de obtener una puntuación de confianza para derivar los casos dudosos a revisión humana.
- Filtrado de contenido y moderación binaria: el modelo responde sí/no a preguntas del tipo "¿este texto cumple la política X?", con la ventaja de que la decisión es una salida estructurada y auditable frente a la generación libre.
- Control de calidad en generación de datos sintéticos: dado un par pregunta/respuesta, el modelo emite una puntuación de calidad o una decisión de aceptación, integrable en un pipeline que descarte muestras antes de incorporarlas a un conjunto de entrenamiento.
- Detección de necesidad de escalado en atención al cliente: ante una conversación, el modelo decide si el caso requiere intervención humana, usando los ejemplos de decisión tipada de `tasksource/jev`.
- Evaluación automática de sistemas de recomendación o ranking: el modelo puntúa pares contexto-candidato para ordenar alternativas, siempre que el formato de prompt se ajuste al esperado por el mecanismo de lectura de `vllm-sr/d3-lite`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas sobre el conjunto de evaluación oficial ni sobre conjuntos estándar como MMLU, HumanEval o GSM8K; el propio autor indica que el efecto de la extrapolación sobre el pool oficial es desconocido.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 1,7 GB solo para pesos, más la memoria de activaciones y la caché KV, que depende de la longitud de contexto (no documentada). En la práctica, entre 2 y 4 GB para inferencia con contextos moderados.
- VRAM estimada en INT8: alrededor de 0,9 GB de pesos. En INT4/GGUF Q4: aproximadamente 0,5 GB de pesos.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM es suficiente en BF16; una RTX 3090, RTX 4090, A10, L4 o incluso una RTX 3060 de 12 GB pueden alojarlo con holgura. En GPU de datacenter (A100, H100) el modelo queda infrautilizado salvo que se despliegue en lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas con 4-8 GB de VRAM en cuantización INT8 o INT4, y en 8 GB o más en BF16.
- Opciones de despliegue: vLLM y TGI para servir con batching en producción; llama.cpp y Ollama si se generan cuantizaciones GGUF a partir de los safetensors; Transformers con el tokenizador y el formato de prompt de `vllm-sr/d3-lite` para integración directa.
- Latencia y throughput estimados: no disponibles. Al tratarse de un modelo de 853 millones de parámetros con salidas muy cortas (sí/no, opción o puntuación), la latencia esperada por petición es baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dreamtensor/zils-lite-1230a | 852.985.920 | No disponible | Decision (si/no, eleccion, puntuacion) | Apache 2.0 | Hugging Face |
| vllm-sr/d3-lite | No disponible | No disponible | Decision, define tokenizador y formato de prompt | No disponible | Hugging Face |
| joamCriff123/zils-lite-l1226a | No disponible | No disponible | Decision, punto de partida del fine-tuning | No disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B | Aproximadamente 0,8 B | No disponible | LLM generativo generalista | No disponible | Hugging Face |

La comparación con modelos de decisión de propósito general no está disponible en la información proporcionada. Frente a `Qwen/Qwen3.5-0.8B`, el modelo comparte tamaño pero especializa la salida en decisiones estructuradas en lugar de generación libre; frente a `vllm-sr/d3-lite` y `joamCriff123/zils-lite-l1226a`, se diferencia por el procedimiento de extrapolación de actualizaciones descrito en la model card.

## Limitaciones y advertencias

- El autor advierte explícitamente de que esta entrega prueba ejecuciones cortas de fine-tuning sin la ejecución larga empleada en mezclas anteriores, por lo que el comportamiento puede diferir del esperado.
- La extrapolación de actualizaciones (cinco veces la media de diez ejecuciones) puede amplificar errores y afectar a la calibración de las puntuaciones emitidas.
- El efecto de la extrapolación sobre el conjunto de evaluación oficial es desconocido según el propio autor.
- Se recomienda revisión humana en decisiones con consecuencias relevantes.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de decisión con salida restringida, el riesgo se traslada a la corrección de la decisión más que al texto generado.
- Idiomas soportados no documentados: no hay garantía de comportamiento multilingüe fuera de los idiomas presentes en los datos de entrenamiento.
- Longitud de contexto no documentada: no debe asumirse una ventana concreta sin verificarla con el tokenizador de `vllm-sr/d3-lite`.
- Licencia Apache 2.0: permite uso comercial, pero los conjuntos de datos de origen tienen condiciones propias (When2Call es CC BY 4.0 y requiere atribución; los ejemplos de Glaive, ToolACE y Hermes son Apache 2.0; los datos de `tasksource` se filtraron por uso comercial). Quien redistribuya el modelo debe conservar los avisos de atribución correspondientes.
- El modelo no es un asistente conversacional: usarlo fuera del formato de prompt y del mecanismo de lectura previstos produce salidas sin interpretación fiable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se creó el 29 de diciembre de 2026: no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dreamtensor/zils-lite-1230a
- Modelo base d3-lite: https://huggingface.co/vllm-sr/d3-lite
- Punto de partida del fine-tuning: https://huggingface.co/joamCriff123/zils-lite-l1226a
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Receta Zils: https://github.com/ooo-hq/zils
- Qwen usado para generar preguntas: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
- gpt-oss-120b: https://huggingface.co/openai/gpt-oss-120b
- Verificador z3-weekly: https://huggingface.co/zils-ai/z3-weekly
- Conjunto de decisiones tipadas: https://huggingface.co/datasets/tasksource/tasksource-jev-typed-decisions
- When2Call de NVIDIA: https://huggingface.co/datasets/nvidia/When2Call
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
