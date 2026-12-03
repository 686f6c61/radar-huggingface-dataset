# arunachala-ai/thuli-arunachala-ai

## Resumen

Thuli Arunachala AI es un modelo de lenguaje especializado en tutoría académica para estudiantes de ingeniería de la Universidad Anna (India). Lo desarrolla un equipo de estudiantes del Departamento de AI & DS del Arunachala Hitech College of Engineering, bajo la mentoría de Zyora Labs, mediante un ajuste fino supervisado sobre el modelo base google/gemma-4-E4B-it. Su propósito es cubrir el ciclo completo de estudio de un alumno de ingeniería: explicar conceptos con analogías, escribir y depurar código en lenguajes técnicos, resolver problemas numéricos y preparar respuestas con el formato exacto de los exámenes de la Universidad Anna (Parte A de 2 marcas, Parte B de 13 y Parte C de 15).

El modelo parte de la arquitectura Gemma 4 en su variante E4B, con aproximadamente 7.940 millones de parámetros totales según los pesos en safetensors, y un tamaño de repositorio de 15,9 GB. Está entrenado para responder en inglés o en tanglish (mezcla natural de tamil e inglés), y su pipeline declarado es text-generation con soporte de image-text-to-text según las etiquetas de Hugging Face. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia actual radica en dos decisiones de diseño poco habituales en modelos educativos: por un lado, el ajuste fino se realizó exclusivamente sobre datos sintéticos generados a partir de los currículos oficiales R2021 y R2025 de la Universidad Anna; por otro, el modelo no memoriza códigos de asignatura, créditos ni unidades en los pesos, sino que está entrenado para consumirlos desde una base de datos estructurada en tiempo de ejecución y para rechazar códigos inexistentes. Con 102 descargas y 0 likes en el momento de la consulta, se trata de un modelo de nicho, reciente (publicado el 29 de noviembre de 2026) y orientado a un despliegue local mediante su build GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basada en Gemma 4 (variante E4B) |
| Parámetros totales | 7.941.100.832 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | QLoRA 4-bit durante el entrenamiento; GGUF disponible en build separado; pesos en safetensors (bfloat16) |
| Idiomas soportados | inglés (en), tamil (ta) y tanglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio independiente |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-E4B-it, una arquitectura transformer de la familia Gemma 4 en su variante E4B, con 7.941.100.832 parámetros totales según los tensores publicados. No se dispone de información sobre el número de parámetros activos, la longitud de contexto nativa ni detalles internos de atención, capas o mecanismos de decodificación del modelo base. El ajuste fino se realizó con QLoRA en 4 bits, con rango 32 y alpha 64, durante 2 épocas, alcanzando una pérdida de evaluación final de 0,561. El conjunto de entrenamiento son datos de instrucción sintéticos generados a partir de los currículos oficiales R2021 y R2025 de la Universidad Anna.

La innovación técnica más destacable no está en la arquitectura, sino en la estrategia de grounding: los códigos de asignatura, créditos y temas de cada unidad no se memorizan en los pesos, sino que se inyectan desde una base de datos estructurada en tiempo de ejecución. El modelo está entrenado para usar esos datos y para negarse a inventar cuando un código no existe (por ejemplo, respondiendo que un código ficticio no aparece en el plan de estudios). No se documentan en la información disponible técnicas como decodificación especulativa, atención lineal o RLHF/DPO posteriores al ajuste supervisado.

## Capacidades

- Generación de texto y explicación de conceptos de ingeniería con analogías y ejemplos resueltos, cubriendo CSE, ECE, EEE, Mechanical, Civil, Chemical y Biotech.
- Escritura de código completo en C, C++, Java, Python, Verilog, ensamblador 8051, MATLAB y SQL, con explicación del mismo.
- Depuración de código: identifica el error (límites de array, puntero nulo, errores de sintaxis o de tipos) y entrega la versión corregida.
- Resolución de problemas numéricos: teorema maestro, momentos flectores, circuitos y cinemática.
- Preparación de exámenes con el formato de la Universidad Anna: Parte A (2 marcas), Parte B (13) y Parte C (15), con distribución de marcas.
- Generación de cuestionarios, preguntas tipo test estructuradas y corrección de respuestas escritas con retroalimentación.
- Salida en JSON válido para generación de flashcards con esquema estricto y sin vallas de markdown.
- Diagramas en Mermaid y matemáticas renderizadas en LaTeX.
- Multilingüe limitado: inglés y tanglish, con mezcla natural de tamil e inglés y terminología técnica en inglés.
- Comportamiento de rechazo ante códigos de asignatura, regulaciones o unidades inexistentes.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión: la etiqueta image-text-to-text aparece en los metadatos, pero no se documentan en la model card.

## Casos de uso

- Tutoría conversacional multi-turno para estudiantes de ingeniería: el modelo mantiene el contexto de la conversación y adapta el nivel de explicación, usando analogías y ejemplos resueltos para conceptos como punteros en C o análisis de circuitos.
- Asistencia en programación académica: un alumno pega su código en C, Java, Verilog o MATLAB y el modelo identifica el error, explica la causa y devuelve la versión corregida, lo que encaja en sesiones de laboratorio y prácticas.
- Generación de material de estudio: a partir de un tema del currículo R2021 o R2025, produce cuestionarios, flashcards en JSON estricto y preguntas tipo test con una única respuesta correcta y explicación, listos para integrarse en una aplicación de repaso.
- Simulación de exámenes de la Universidad Anna: genera enunciados y respuestas con la estructura Parte A/B/C y la distribución de marcas oficial, útil para academias y grupos de estudio que preparan los exámenes de fin de semestre.
- Integración en una aplicación educativa con recuperación de información: el modelo consume códigos de asignatura y créditos desde una base de datos en tiempo de ejecución y se niega a inventar códigos inexistentes, lo que permite construir un chatbot de consulta de plan de estudios fiable.
- Atención a estudiantes tamilófonos: responde en tanglish cuando el alumno lo hace, manteniendo los términos técnicos en inglés, lo que reduce la barrera idiomática en la enseñanza de ingeniería en Tamil Nadu.
- Despliegue local en laboratorios o portátiles de estudiantes: gracias a la build GGUF y a sus ~7,9 mil millones de parámetros, puede ejecutarse en hardware de consumo sin depender de servicios en la nube.

## Benchmarks y rendimiento

El autor publica una suite conductual de 77 tareas diseñada para este caso de uso, no benchmarks generales como MMLU o HumanEval.

| Tarea | Resultado | Qué se evaluó |
|---|---|---|
| Explicar conceptos | 12 / 12 | CSE, ECE, EEE, Mechanical, Civil, Chemical, Biotech |
| Código completo | 12 / 12 | C, C++, Java, Python, Verilog, 8051, MATLAB, SQL |
| Depurar y corregir código | 4 / 4 | Límites de array, puntero nulo, sintaxis, tipos |
| Resolver numéricos | 6 / 6 | Teorema maestro, momentos flectores, circuitos, cinemática |
| Respuestas en formato de examen | pass | Estructura Parte A / B / C con distribución de marcas |
| Rechazar códigos desconocidos | 8 / 8 | Códigos inventados, regulaciones inválidas, unidades inexistentes |
| Fundamentar respuestas en datos dados | pass | Cita códigos y créditos exactos; difiere si no hay dato |
| Corrección factual | 8 / 8 | Complejidad, estructuras de datos, formas normales, sistemas operativos |
| Mantener contexto de ingeniería | pass | LIFO como pila, no como contabilidad de inventario |
| Inglés cuando se solicita | 10 / 10 | Prompt de sistema respetado en todas las asignaturas |
| Tanglish cuando se solicita | 5 / 5 | Mezcla natural tamil-inglés, términos técnicos en inglés |
| Salida JSON válida | 6 / 6 | Flashcards, esquema estricto, sin vallas de markdown |
| MCQs estructuradas | 3 / 3 | Formato exacto, una respuesta correcta, explicaciones |
| Comprobaciones end-to-end de aplicación | 26 / 26 | Chat, consulta de plan de estudios, recuperación, flashcards, quizzes, planes |

No se han publicado resultados en benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (~15,9 GB de repositorio), se requieren aproximadamente 16 GB de VRAM; en cuantización GGUF de 4 bits, el requisito baja a unos 5-6 GB.
- GPU recomendadas: A100 o H100 para despliegue en bfloat16 con holgura; RTX 4090 (24 GB) para bfloat16 en una sola GPU; RTX 3090 o RTX 4080 para cuantizaciones de 8 bits.
- GPU de consumo: sí cabe en GPUs consumer de 12-16 GB usando la build GGUF cuantizada; en 8 GB es posible con cuantizaciones de 4 bits agresivas, a costa de calidad.
- Opciones de despliegue: transformers (código de ejemplo incluido en la model card), llama.cpp u Ollama mediante la build GGUF del repositorio thuli-arunachala-ai-gguf; vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thuli Arunachala AI | 7.941.100.832 | no disponible | Tutoría de ingeniería (Universidad Anna), inglés y tanglish | Apache 2.0 | Hugging Face, safetensors y GGUF |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Modelo generalista instruido | Gemma (según modelo base) | Hugging Face |
| Modelos de tutoría genéricos | no disponible | no disponible | Tutoría general | variable | no disponible |

La comparación con alternativas de la misma categoría (tutores educativos ajustados) no está disponible en la información proporcionada. El único comparable directo documentado es el modelo base google/gemma-4-E4B-it, del que Thuli hereda arquitectura y licencia y al que añade el ajuste específico para el currículo de la Universidad Anna.

## Limitaciones y advertencias

- Riesgo de alucinación: el propio autor advierte que el modelo puede afirmar cosas incorrectas con seguridad, especialmente códigos de asignatura, créditos, fórmulas y respuestas de examen; debe verificarse siempre contra el plan de estudios oficial y los libros de texto.
- Cobertura idiomática limitada: solo inglés, tamil y tanglish; no se documenta soporte para castellano ni otros idiomas.
- Contexto: no se ha publicado la longitud de contexto soportada, lo que impide garantizar conversaciones o documentos largos.
- Especialización estrecha: el ajuste fino se limita a los currículos R2021 y R2025 de la Universidad Anna; su utilidad fuera de ese plan de estudios o de otras universidades no está validada.
- Dependencia de una base de datos externa: la precisión sobre códigos, créditos y unidades depende de la base de datos inyectada en tiempo de ejecución; sin ella, el modelo no dispone de esa información en los pesos.
- Evaluación limitada: los 77 tests son una suite conductual propia del autor, no benchmarks independientes ni revisados por pares; no hay datos de MMLU, HumanEval ni GSM8K.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Gemma 4 de Google para confirmar la compatibilidad en producción.
- Madurez: modelo reciente (noviembre de 2026), con 102 descargas y 0 likes, sin comunidad ni informes independientes de uso en producción.
- Capacidades multimodales: aunque la etiqueta image-text-to-text figura en los metadatos, no se documenta el soporte real de visión, por lo que no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arunachala-ai/thuli-arunachala-ai
- Build GGUF: https://huggingface.co/arunachala-ai/thuli-arunachala-ai-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
