# ambitionmagician/drbrentallenjensen-mud-loggers-eye

## Resumen

Mud Logger's Eye Specialist (Demo) es un modelo de lenguaje de 3.000 millones de parámetros derivado de HuggingFaceTB/SmolLM3-3B, especializado en el dominio de la geología de perforación: descripción de ripios de perforación (cuttings), lectura e interpretación de registros de lodo (mud logs) y evaluación de indicios de hidrocarburos (show evaluation). Lo publica Dr. Brent Allen Jensen, investigador independiente de Radical Blueprinting Research, con el identificador `ambitionmagician/drbrentallenjensen-mud-loggers-eye` en Hugging Face.

El modelo se distribuye como un GGUF cuantizado en Q4_K_M de aproximadamente 1,9 GB, pensado para ejecutarse de forma totalmente offline en hardware de consumo mediante Ollama o cualquier runtime compatible con llama.cpp. Su propuesta de valor es operativa: permite consultar conceptos técnicos de perforación en campo, sin conexión a internet ni cuentas en la nube.

Es relevante como ejemplo de adaptación de dominio sobre un modelo base pequeño y abierto, con licencia Apache-2.0 y un caso de uso muy vertical (formación de personal de perforación y consulta de referencia). El autor declara una mejora de +0,6640 de F1 medio por conjunto de tokens sobre el modelo base en un examen interno de "Mud Logger's Eye", si bien se trata de ejercicios plantillados en distribución y no de una garantía de rendimiento en campo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de HuggingFaceTB/SmolLM3-3B con adaptador especializado fusionado) |
| Parámetros totales | 3B (heredados del modelo base SmolLM3-3B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de HuggingFaceTB.SmolLM3-3B, un transformer de 3.000 millones de parámetros, sobre el que se ha fusionado un adaptador especializado en el dominio de mud logging ("Mud Logger's Eye specialist adapter merged in"). El resultado se cuantiza a GGUF Q4_K_M para su distribución. No se detalla en la información disponible la arquitectura interna de SmolLM3-3B (número de capas, dimensión de atención, tipo de atención) ni el proceso de entrenamiento del adaptador (volumen de datos, composición del dataset, uso de RLHF o DPO).

El autor menciona un "sealed exam receipt" con un delta de +0,6640 de F1 medio por conjunto de tokens sobre el modelo base en un examen interno de Mud Logger's Eye, compuesto por ejercicios plantillados en distribución. No se especifican hiperparámetros de ajuste, número de pasos ni detalles del dataset de especialización. Tampoco se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, modo de razonamiento, etc.).

## Capacidades

- Generación de texto en inglés orientada a preguntas y respuestas técnicas sobre mud logging.
- Descripción e interpretación de ripios de perforación (cuttings) y evaluación de indicios de hidrocarburos (show evaluation).
- Explicación de conceptos: el autor sugiere pedirle explicaciones sencillas, comparación de dos opciones o recorrido por ejemplos resueltos.
- Generación de cuestionarios y preguntas de estudio para preparar exámenes o entrevistas con expertos.
- Ejecución offline en hardware de consumo mediante Ollama o llama.cpp.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Formación de personal de perforación: el modelo puede actuar como compañero de estudio para explicar conceptos de cuttings, mud logs y show evaluation, generar preguntas de repaso y recorrer ejemplos resueltos antes de un examen o de una incorporación a turno.
- Consulta en campo sin conectividad: al ejecutarse en local con GGUF Q4_K_M (1,9 GB) vía Ollama o llama.cpp, permite resolver dudas técnicas en plataforma, en vuelo o en zonas sin cobertura, sin depender de servicios en la nube.
- Apoyo a la redacción de informes de turno: puede ayudar a estructurar descripciones de ripios y observaciones de registro de lodo como borrador previo a la revisión del geólogo de guardia.
- Preparación de entrevistas y evaluaciones internas: útil para generar baterías de preguntas técnicas sobre evaluación de indicios y comparar respuestas entre candidatos o nuevos operadores.
- Asistente de referencia para personal no especialista: permite a perfiles de soporte, logística o HSE obtener explicaciones básicas de terminología de mud logging sin requerir acceso a documentación extensa.
- Prototipado de asistentes verticales: sirve como base para equipos que quieran construir un chatbot de dominio sobre Ollama y evaluar el enfoque de adaptador fusionado + cuantización GGUF antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento declarado por el autor es:

| Evaluación | Resultado |
|---|---|
| Examen interno Mud Logger's Eye (ejercicios plantillados en distribución) | Delta de +0,6640 de F1 medio por conjunto de tokens sobre el modelo base SmolLM3-3B |

El propio autor advierte que una puntuación en ejercicios plantillados no constituye una garantía de rendimiento en campo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,9 GB de pesos en Q4_K_M, más overhead de contexto y runtime; en la práctica, entre 2,5 y 3,5 GB de VRAM según longitud de contexto y backend.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) es suficiente; también funciona en CPU.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas con 4 GB o más.
- Opciones de despliegue: Ollama (`ollama run ambitionmagician/drbrentallenjensen-mud-loggers-eye`), llama.cpp y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mud Logger's Eye Specialist (Demo) | 3B | No disponible | Mud logging, cuttings, show evaluation | Apache-2.0 | GGUF en Hugging Face y Ollama |
| HuggingFaceTB/SmolLM3-3B (modelo base) | 3B | No disponible | Generalista | Apache-2.0 | Hugging Face |
| Alternativas de dominio geológico o de perforación | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación natural es con su modelo base SmolLM3-3B: misma familia, mismo tamaño y misma licencia, pero sin el adaptador especializado en mud logging. No se han identificado en la información disponible otros modelos comparables de la misma categoría (especialistas de dominio en geología de perforación de tamaño 3B).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un ajuste sobre un modelo base generalista en inglés, hereda los sesgos del modelo base.
- Riesgo de alucinación: el propio autor advierte explícitamente que el modelo "puede ser fluido y estar equivocado" y recomienda verificar contra fuentes primarias cualquier dato crítico.
- Limitaciones de contexto e idioma: solo inglés; la longitud de contexto no está documentada en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y avisos de licencia; no se indican restricciones adicionales.
- Caveats para producción: es un modelo demo de 3B cuantizado a Q4_K_M, no un sustituto del juicio profesional autorizado, de la normativa vigente ni de los procedimientos de sitio. La única métrica reportada procede de ejercicios plantillados en distribución, no de datos de campo. No se documentan soporte de tool calling, agentes ni modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-mud-loggers-eye
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-mud-loggers-eye
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
