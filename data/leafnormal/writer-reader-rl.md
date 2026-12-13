# leafnormal/writer-reader-rl

## Resumen

Writer-reader-rl es un experimento de aprendizaje por refuerzo sobre Qwen3 que separa la resolución de problemas matemáticos en dos roles entrenados conjuntamente. Un "writer" basado en Qwen3-8B lee los hechos del enunciado y el inicio de la resolución, y produce una nota breve antes de ver la pregunta de seguimiento. Un "reader" basado en Qwen3-4B recibe esa nota junto con una única pregunta y emite la respuesta. La misma nota puede reutilizarse para varias preguntas sobre el mismo problema.

El repositorio no contiene pesos completos, sino dos adaptadores LoRA (rank 8, alpha 16) más los estados de entrenamiento de los checkpoints intermedios. El objetivo declarado es reducir el coste de decodificación en tareas de razonamiento matemático conversacional: el writer comprime la información relevante en pocos tokens y el reader responde con un presupuesto corto, lo que según la model card rebaja el total de tokens decodificados por pregunta de 49,05 a 24,71 en el punto de control seleccionado.

Es relevante para quienes investigan descomposición de roles, compresión de contexto mediante notas intermedias y entrenamiento RL multiagente con modelos pequeños. No es un modelo listo para producción: es un artefacto de investigación con licencia no declarada, idioma inglés y dependencias explícitas del código y los datos del proyecto original para reproducir resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA sobre atención y proyecciones feed-forward |
| Parametros totales | Writer: Qwen3-8B (8B aprox.); Reader: Qwen3-4B (4B aprox.); adaptadores LoRA rank 8, alpha 16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen3-8B y Qwen3-4B; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantización depende de la carga del modelo base) |
| Idiomas soportados | Inglés (tag `en`) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) y `pair.pt` para estados de entrenamiento |

## Arquitectura y entrenamiento

El sistema es un pipeline de dos modelos Qwen3 independientes, cada uno con su propio LoRA entrenado de forma conjunta. El writer (Qwen3-8B) recibe los hechos del problema y el arranque de la solución, y genera una nota de longitud limitada (presupuesto bajo de 48 tokens, techo principal de 96). El reader (Qwen3-4B) consume la nota más una pregunta de seguimiento y responde con un máximo de 192 tokens. Ambos adaptadores usan rank 8 y alpha 16 y se aplican a las capas de atención y a las proyecciones feed-forward de sus respectivos modelos base.

El entrenamiento se realizó con aprendizaje por refuerzo en un esquema de actualizaciones conjuntas: la model card menciona 2.048 actualizaciones de ocho GPUs hasta el paso 7.936, con un checkpoint seleccionado en el paso 7.168 sobre el conjunto de validación `public_compact_accuracy_v1` y un padre previo en el paso 5.888 (`public_accuracy_v1`). No se detallan el número de tokens de entrenamiento, la composición del corpus ni si hubo RLHF/DPO clásico; el pipeline declarado es `reinforcement-learning`. La evaluación se hace con plantilla de chat propia, `enable_thinking=False` y decodificación greedy, lo que sugiere que el modelo base Qwen3 soporta etiquetas think pero aquí se desactivan.

## Capacidades

- Generación de notas intermedias comprimidas a partir de enunciados matemáticos y del inicio de una resolución (rol writer).
- Respuesta a preguntas de seguimiento sobre un problema matemático a partir de una nota previa (rol reader).
- Reutilización de una misma nota para múltiples preguntas del mismo problema, sin regenerarla.
- Razonamiento aritmético y de problemas verbales, orientado a GSM8K-Socratic.
- Razonamiento sobre tablas, evaluado en TabMWP.
- Decodificación con presupuesto de tokens controlado (48/96 en writer, 192 en reader).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en compresión de contexto: usar el writer para destilar un enunciado largo en una nota de menos de 50 tokens y medir la pérdida de exactitud frente a pasar el texto completo al reader.
- Evaluación de arquitecturas writer-reader: comparar el checkpoint 7.168 con el 5.888 en GSM8K-Socratic y TabMWP para estudiar el compromiso entre precisión y coste de decodificación.
- Reducción de coste en asistentes de matemáticas multi-turno: generar una nota una vez por problema y responder varias preguntas con el reader, aprovechando que la nota es reutilizable.
- Reproducción de experimentos RL: cargar `pair.pt` con estados de AdamW, scheduler y paso para continuar el entrenamiento conjunto desde el paso 7.168 o 7.936.
- Estudio de separación de roles con modelos de distinto tamaño: analizar si un writer de 8B y un reader de 4B bastan para mantener exactitud en problemas verbales.
- Benchmarking de decodificación greedy con plantillas de chat específicas: usar los límites de tokens documentados (48/96/192) como configuración de referencia para comparar métodos de compresión.
- Docencia e investigación sobre PEFT: inspeccionar adaptadores LoRA rank 8 sobre atención y FFN como ejemplo de ajuste eficiente con dos bases distintas.

## Benchmarks y rendimiento

Datos de la model card, comparando el paso 5.888 (inicio) con el 7.168 (seleccionado). Cada ítem se puntúa por pregunta individual.

| Dataset | Límite writer (tokens) | Aciertos paso 5.888 | Aciertos paso 7.168 |
|---|---:|---:|---:|
| GSM8K-Socratic (subconjunto de 95 problemas, 217 preguntas) | 48 | 105 / 217 | 120 / 217 |
| GSM8K-Socratic (mismo subconjunto) | 96 | 110 / 217 | 131 / 217 |
| TabMWP (conjunto reservado) | 48 | 226 / 256 | 219 / 256 |
| TabMWP (mismo conjunto) | 96 | 225 / 256 | 225 / 256 |

En el límite de 48 tokens, la longitud media de nota del writer en GSM8K-Socratic bajó de 43,19 a 41,77 tokens. El total de tokens decodificados por pregunta (writer más reader) cayó de 49,05 a 24,71, con el reader aportando el 97,4 % del ahorro. La exactitud en tablas empeora con el presupuesto bajo (226 a 219 sobre 256).

## Requisitos de hardware

- VRAM estimada: cargar Qwen3-8B en bfloat16 requiere del orden de 16 GB solo para pesos, más overhead de activaciones y caché KV; Qwen3-4B en bfloat16 ronda los 8 GB. El pipeline completo necesita ambos modelos simultáneamente si se ejecutan en el mismo proceso.
- GPU recomendadas: A100 40/80 GB o H100 para ejecutar ambos roles con holgura y contexto largo; una RTX 4090 (24 GB) puede alojar el writer en bfloat16 o ambos roles con cuantización, pero no se documenta una configuración validada.
- GPU de consumo: el reader de 4B cabe en GPUs de 8-12 GB con cuantización de 4 bits; el writer de 8B requiere al menos 16 GB en bfloat16 o cuantización para tarjetas de 12-16 GB.
- Despliegue: PEFT + Transformers es el camino documentado (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la integración con ellos requeriría fusionar los adaptadores o usar soporte de LoRA en el servidor.
- Latencia y throughput: no disponibles. La model card solo aporta el recuento de tokens decodificados por pregunta (24,71 en el paso 7.168 con límite 48), no tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| writer-reader-rl (este) | 8B (writer) + 4B (reader), LoRA rank 8 | No disponible | RL conjunto writer-reader para matemáticas | No disponible | Hugging Face, solo adaptadores |
| Qwen3-8B base | 8B | No disponible en esta ficha | LLM generalista con modo thinking | Apache 2.0 (según Qwen) | Hugging Face |
| Qwen3-4B base | 4B | No disponible en esta ficha | LLM generalista con modo thinking | Apache 2.0 (según Qwen) | Hugging Face |
| Alternativas de compresión de contexto (p. ej. resumidores dedicados) | Variable | Variable | Notas o resúmenes intermedios | Variable | Variable |

No se han publicado comparaciones directas con otros sistemas writer-reader en la información disponible. Los datos de benchmark solo permiten comparar el checkpoint 7.168 con su padre 5.888, no con modelos externos.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorización explícita para uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Solo inglés: no se documenta soporte de castellano ni de otros idiomas.
- Dependencia del código y los datos originales: la model card indica que la reproducción exacta requiere los prompts, las reglas de enmascaramiento de tokens especiales y las muestras de evaluación del proyecto; sin ellos los números no son replicables.
- No incluye pesos base: hay que descargar Qwen3-8B y Qwen3-4B por separado y cargar dos modelos, lo que duplica requisitos de memoria.
- Degradación en tablas: con presupuesto de 48 tokens, TabMWP baja de 226 a 219 aciertos sobre 256 respecto al checkpoint anterior.
- Riesgo de alucinación: no evaluado en la model card; el pipeline está especializado en matemáticas y no se documenta comportamiento fuera de dominio.
- Sesgos: no documentados.
- Artefacto de investigación: 0 descargas y 0 likes en el momento de la consulta, sin validación externa; los checkpoints incluyen estados de optimizador pensados para continuar el entrenamiento, no para inferencia directa.
- Configuración de evaluación frágil: requiere plantilla de chat propia, `enable_thinking=False`, decodificación greedy y límites de tokens concretos (48/96/192) para acercarse a los resultados publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/leafnormal/writer-reader-rl
- Adaptadores writer: https://huggingface.co/leafnormal/writer-reader-rl/tree/main/adapters/writer
- Adaptadores reader: https://huggingface.co/leafnormal/writer-reader-rl/tree/main/adapters/reader
- Checkpoint paso 5.888: https://huggingface.co/leafnormal/writer-reader-rl/tree/main/checkpoints/step5888
- Checkpoint paso 7.168: https://huggingface.co/leafnormal/writer-reader-rl/tree/main/checkpoints/step7168
- Checkpoint paso 7.936: https://huggingface.co/leafnormal/writer-reader-rl/tree/main/checkpoints/step7936
- Código del proyecto (GitHub, commit 35d960d): https://github.com/leaf-normal/writer-reader-rl/tree/35d960d81051957bfcd0559a682259b722cca362
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
