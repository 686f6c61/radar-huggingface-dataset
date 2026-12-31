# ambitionmagician/examforge-super-smollm3-3b-lora

## Resumen

ExamForge SUPER es un adaptador LoRA de rango 32 desarrollado por Dr. Brent Allen Jensen (Radical Blueprinting Research) sobre el modelo base SmolLM3-3B de HuggingFaceTB. Su propósito es transformar pasajes fuente en items de examen parseables por máquina cuyas respuestas estén fundamentadas en el propio pasaje, de forma que el conjunto de evaluación permanezca "sellado" (fuera del entrenamiento del modelo que se quiere evaluar) y las puntuaciones obtenidas sean significativas.

El problema que aborda es metodológico: si los items de evaluación se filtran al conjunto de entrenamiento de un modelo especializado, la puntuación deja de medir capacidad real. ExamForge SUPER permite generar exámenes held-out a partir de un texto de referencia con respuestas verificables y formato estructurado, evitando limpieza manual y alucinaciones fuera del material fuente.

Es relevante para creadores de datasets y constructores de modelos especializados que necesitan pruebas honestas y automatizables. El autor reporta en su "receipt" una mejora de F1 de 0,3372 (base) a 0,6502 sobre 120 items held-out, con tasa de parseo de 1,000 y tasa de respuesta presente en el pasaje de 1,000, siempre dentro de la misma distribución de tareas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (SmolLM3-3B) |
| Parametros totales | No disponible para el adaptador; el base SmolLM3-3B tiene 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Adaptador PEFT/LoRA (r32, aproximadamente 242 MB); el repo gratuito solo contiene tarjeta y receipt, sin pesos |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre SmolLM3-3B, un modelo base de 3.000 millones de parámetros de la familia SmolLM3 de HuggingFaceTB. Se carga con `transformers` y `peft` mediante `PeftModel.from_pretrained` sobre el base descargado de Hugging Face. El adaptador completo ocupa aproximadamente 242 MB.

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor indica que el adaptador fue entrenado para una distribución de tarea concreta (generación de items de examen fundamentados en un pasaje) y que el receipt proviene de un examen sellado de 120 items en esa misma distribución. El kit de pago incluye una biblioteca de referencia RAG de 953 fragmentos sobre diseño de exámenes y protocolo de examen sellado, con embeddings de 1024 dimensiones de `BAAI/bge-large-en-v1.5`, un script `rag_search.py` offline y un arnés de verificación.

## Capacidades

- Generación de items de examen parseables por máquina a partir de un pasaje fuente.
- Fundamentación estricta: las respuestas generadas se restringen al contenido del pasaje (tasa de respuesta-en-pasaje reportada de 1,000).
- Salida estructurada y consistente (tasa de parseo reportada de 1,000).
- Generación de texto en inglés (el material de referencia y los ejemplos están en inglés; los idiomas oficialmente soportados no están declarados).
- Integración con pipelines de evaluación automatizada al producir items con formato verificable.
- Compatibilidad con búsqueda RAG offline mediante el kit de pago (embeddings BAAI/bge-large-en-v1.5 y `rag_search.py`).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Generación de exámenes held-out para evaluar modelos especializados: el adaptador convierte un pasaje de referencia en items con respuesta verificable, de modo que el examen puede mantenerse fuera del entrenamiento y la puntuación refleja capacidad real.
- Creación de datasets de evaluación en dominios técnicos: a partir de documentación, papers o manuales se generan items automáticamente parseables, reduciendo la limpieza manual y el trabajo con expresiones regulares.
- Evaluación de sistemas RAG: usar el pasaje recuperado como fuente para generar preguntas cuya respuesta debe estar en ese pasaje, comprobando si el sistema recupera y responde correctamente.
- Docencia y elaboración de bancos de preguntas: profesores que necesitan items consistentes, graduables automáticamente y anclados al material del curso.
- Control de calidad de pipelines de datos: generar items de verificación para comprobar que un modelo especializado ha mejorado tras un ciclo de entrenamiento frente a una línea base.
- Auditoría de "contaminación" de benchmarks: producir exámenes nuevos y sellados en lugar de reutilizar benchmarks públicos que pueden estar filtrados en los datos de entrenamiento.
- Prototipado rápido de pruebas de comprensión lectora: el modelo base de 3B y el adaptador de 242 MB permiten ejecución offline tras la descarga inicial, útil en entornos sin conexión.

## Benchmarks y rendimiento

| Metrica | Base (SmolLM3-3B) | ExamForge SUPER (LoRA) | Delta |
|---|---|---|---|
| F1 (120 items held-out) | 0,3372 | 0,6502 | +0,3130 |
| Tasa de parseo | No disponible | 1,000 | No disponible |
| Tasa de respuesta en el pasaje | No disponible | 1,000 | No disponible |

Los datos provienen del receipt del autor sobre un examen sellado de 120 items en la misma distribución de tarea del entrenamiento. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo base SmolLM3-3B ocupa aproximadamente 6 GB en precisión completa, por lo que la inferencia en fp16 requiere del orden de 6-7 GB de VRAM, más el adaptador LoRA de 242 MB.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con al menos 8 GB de VRAM permite cargar el base en fp16. Una RTX 4090, A100 o H100 son opciones holgadas.
- Compatibilidad con GPU de consumo: sí, el base de 3B cabe en GPUs de consumo con 8 GB o más (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: `transformers` + `peft` + `torch` según la tarjeta; el autor indica que funciona en CPU aunque lentamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- El kit de pago funciona offline tras la descarga inicial del base (~6 GB).

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. La categoría (adaptadores LoRA especializados en generación de items de examen fundamentados en pasajes) no cuenta con referencias documentadas en esta ficha.

## Limitaciones y advertencias

- El receipt proviene de un examen sellado dentro de la misma distribución de tareas del entrenamiento; demuestra rendimiento in-distribution, no inteligencia general ni rendimiento en formatos no relacionados.
- El autor recomienda verificar manualmente los items generados antes de usarlos en evaluaciones de alto impacto.
- El repositorio gratuito de Hugging Face contiene únicamente la tarjeta y el receipt: los pesos del adaptador no están en el repo y se distribuyen a través del kit de pago en Gumroad (29 dólares).
- Los idiomas soportados no están declarados oficialmente; los ejemplos y la biblioteca de referencia están en inglés.
- La longitud de contexto no está documentada en la información disponible.
- Riesgo de alucinación: aunque el modelo reporta tasa de respuesta-en-pasaje de 1,000 en el examen sellado, no hay garantía fuera de esa distribución.
- Licencia Apache-2.0 en el adaptador; conviene revisar también la licencia del modelo base SmolLM3-3B antes de uso comercial.
- Sesgos conocidos: no documentados en la información disponible.
- Estado del repo comprobado el 24 de diciembre de 2026: sin pesos en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/examforge-super-smollm3-3b-lora
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Kit completo (Gumroad): https://drbrentallenjensen.gumroad.com/l/klpsjf
- Modelo de embeddings de referencia en el kit: https://huggingface.co/BAAI/bge-large-en-v1.5
