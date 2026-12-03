# intersect1on/ucu-ukrainian-math-gemma3-4b-lora

## Resumen

El modelo `intersect1on/ucu-ukrainian-math-gemma3-4b-lora` es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `google/gemma-3-4b-it` de Google. Lo desarrolla el usuario de Hugging Face `intersect1on` en el contexto de la competición académica Ukrainian School Math SLM HW4 (UCU AI 2026). Su propósito es concreto: resolver problemas de matemáticas de quinto curso del currículo ucraniano a partir de enunciados en ucraniano, devolviendo una solución trabajada paso a paso.

Se trata de un adaptador pequeño (524.288 parámetros entrenables, rango 8) que no modifica la arquitectura del modelo base, sino que ajusta las proyecciones query y value de los últimos ocho bloques del transformer de Gemma 3 4B. El modelo no es un modelo generalista: está especializado en una única tarea y un único idioma (ucraniano), y su evaluación se realiza con el scorer de exact-match canónico de la competición.

Es relevante como ejemplo de adaptación eficiente de un modelo multimodal de Google (Gemma 3 4B IT) a un dominio educativo estrecho mediante LoRA sobre Apple MPS, con un pipeline de entrenamiento reproducible publicado en GitHub. No obstante, su utilidad fuera del ámbito de la competición es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only del modelo base `google/gemma-3-4b-it` |
| Parametros totales | No disponible (el adaptador tiene 524.288 parámetros entrenables; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Gemma 3 4B IT, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base puede cuantizarse según soporte de Gemma 3) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 con alpha 16 sobre las proyecciones query y value de los últimos ocho bloques del transformer de Gemma 3 4B IT (revisión `093f9f388b31de276ce2de164bdc2081324b9767`). El entrenamiento se realizó sobre Apple MPS con el modelo base congelado en BF16, un único pase barajado, optimizador AdamW con learning rate 0,00002, microbatch de tamaño 1, acumulación de gradiente de 8 y semilla 42. La pérdida cubre la respuesta trabajada del asistente y el token de fin de turno.

El conjunto de datos fijo contiene 1.297 problemas de ajuste y 229 de validación repartidos en 29 habilidades. El modelo base congelado generó soluciones trabajadas sobre los problemas de ajuste, excluyendo el ID de consulta de la recuperación de demostraciones. Los primeros intentos rechazados recibieron un reintento con pistas del curso y valores intermedios disponibles distintos de la respuesta final. Los filtros comprobaron la respuesta final, la presencia de trabajo numérico, los valores intermedios disponibles y ecuaciones e inecuaciones explícitas seleccionadas; estos filtros pueden pasar por alto errores de razonamiento. De las 1.024 soluciones aceptadas, 761 procedieron del primer intento y 263 del reintento asistido por pistas. El estudiante recibió los campos públicos del problema y dos ejemplos del conjunto de ajuste. En la generación se usa decodificación greedy con límite inicial de 256 tokens nuevos y regeneración a 512 si no hay respuesta parseable.

## Capacidades

- Resolución de problemas de matemáticas de quinto curso del currículo ucraniano a partir de enunciados en ucraniano.
- Generación de soluciones trabajadas paso a paso, incluyendo trabajo numérico y ecuaciones o inecuaciones explícitas.
- Respuesta en formato de turno de asistente compatible con el scorer de exact-match de la competición.
- Recuperación de dos demostraciones de entrenamiento como contexto (few-shot) en el prompt.
- Mecanismo de reintento condicional: si la respuesta alcanza el límite de 256 tokens sin respuesta parseable, se regenera desde el prompt original con 512 tokens.
- No soporta tool calling, function calling, agentes, visión, audio ni modo thinking explícito (el modelo base Gemma 3 4B IT es multimodal, pero el adaptador se describe como text-only).
- Capacidad multilingüe limitada al ucraniano para esta tarea.

## Casos de uso

- Evaluación académica de modelos pequeños en matemáticas escolares: el adaptador sirve como referencia reproducible para comparar políticas de decodificación y recuperación de demostraciones en la competición UCU AI 2026.
- Tutor automático de matemáticas de quinto curso en ucraniano: el modelo puede generar soluciones paso a paso para problemas del currículo, útil en plataformas educativas que ya operen en ucraniano y acepten la licencia Gemma.
- Investigación sobre LoRA de bajo rango: con solo 524.288 parámetros entrenables y entrenamiento en Apple MPS, es un caso práctico para estudiar la eficiencia de adaptadores pequeños en dominios estrechos.
- Generación de datos sintéticos de soluciones matemáticas: las soluciones trabajadas pueden usarse como material de aumento de datos para otros modelos, siempre que se validen manualmente por el riesgo de errores de razonamiento.
- Reproducción de pipelines de fine-tuning: los enlaces al repositorio de entrenamiento y al runner de submission permiten replicar el flujo completo (retriever, prompt, parser y reintento).
- Benchmark interno de exact-match: útil para medir la sensibilidad de un modelo base a la política de decodificación (256 vs 512 tokens) y al uso de ejemplos recuperados.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de validación fijo de 229 problemas, con scorer de exact-match canónico de la competición:

| Modelo y política | Correctas / 229 | Exactitud |
|---|---:|---:|
| Step 128 con reintento condicional | 219 | 95,63% |
| Adaptador desactivado con decodificación idéntica | 213 | 93,01% |
| Referencia congelada Part 1 con dos ejemplos a 256 tokens | 211 | 92,14% |

El reintento recuperó cinco de los seis cortes iniciales. La receta seleccionada tuvo cero respuestas inválidas y falló en cinco de las nueve preguntas de redondeo. El split de validación fijo informó la selección de la receta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El adaptador es mínimo (524.288 parámetros), pero requiere cargar el modelo base Gemma 3 4B IT en memoria; en BF16 el base ocupa aproximadamente 8 GB de pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas por el autor. El entrenamiento se realizó en Apple MPS; para inferencia se puede usar cualquier GPU con memoria suficiente para el base en BF16 o cuantizado.
- Cabe en GPU consumer: probablemente sí en GPUs con 12-16 GB o más si se cuantiza el base, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: Transformers + PEFT (flujo indicado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la compatibilidad con ellos no está verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `intersect1on/ucu-ukrainian-math-gemma3-4b-lora` | 524.288 entrenables (base 4B) | No disponible | 95,63% exact-match en validación propia (229 problemas) | Gemma | Hugging Face |
| `google/gemma-3-4b-it` (base, adaptador desactivado) | 4B | No disponible | 93,01% en la misma evaluación | Gemma | Hugging Face |
| Referencia congelada Part 1 con dos ejemplos | No disponible | No disponible | 92,14% en la misma evaluación | No disponible | No disponible |

No se dispone de comparaciones con otros adaptadores o modelos similares fuera del contexto de la competición.

## Limitaciones y advertencias

- Especialización extrema: el adaptador solo cubre matemáticas de quinto curso en ucraniano; no es un modelo generalista.
- Riesgo de alucinación y errores de razonamiento: los filtros de entrenamiento pueden pasar por alto errores lógicos, y la evaluación se basa en exact-match de la respuesta final, no en la validez del razonamiento.
- Fallos conocidos en redondeo: la receta seleccionada falló en cinco de las nueve preguntas de redondeo del split de validación.
- Dependencia de la política de decodificación: el rendimiento reportado incluye un reintento condicional a 512 tokens; sin ese mecanismo, la exactitud cae.
- Dependencia de demostraciones recuperadas: el prompt incluye dos ejemplos del conjunto de ajuste; el comportamiento fuera de ese formato no está evaluado.
- Idiomas: solo ucraniano; no hay evidencia de generalización a otros idiomas.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribución.
- Sesgos: no se documentan sesgos específicos, pero el dataset se limita a problemas de un currículo concreto y puede reflejar sesgos de ese material.
- Reproducibilidad: el autor fija la revisión del base y el SHA-256 del adaptador, pero el split de validación fijo informó la selección de la receta, lo que puede introducir sobreajuste al conjunto de validación.
- Sin datos de benchmarks externos ni comparativas independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/intersect1on/ucu-ukrainian-math-gemma3-4b-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Competición (Kaggle): https://www.kaggle.com/competitions/ukrainian-school-math-slm-hw4-ucu-ai-2026/
- Repositorio de entrenamiento: https://github.com/intersect1on/ai-hw4/blob/main/src/finetune.py
- Runner de submission: https://github.com/intersect1on/ai-hw4/blob/main/src/gemma_submission.py
