# ashcash15/course-assistant-model

## Resumen

`ashcash15/course-assistant-model` es un adaptador LoRA de PEFT entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, orientado a responder preguntas de estudiantes sobre el material de un curso universitario. Desarrollado por el usuario ashcash15, el adaptador combina un calentamiento supervisado (una época de fine-tuning LoRA de rango 32 sobre 293 respuestas etiquetadas) con una fase de aprendizaje por refuerzo que optimiza la precisión de las respuestas y la capacidad de admitir explícitamente cuando la información no está en los materiales del curso.

El modelo emplea una herramienta `file_search(query: string)` para recuperar pasajes de los ficheros del curso, sigue las instrucciones del profesor incluidas en el prompt de sistema y responde en pocas frases tras razonar internamente. Su relevancia radica en el enfoque de entrenamiento con RL verificado en código (recompensas calculadas a partir de una clave de respuestas, con un segundo modelo que confirma los casos negativos) y en su objetivo de reducir las alucinaciones en un dominio educativo concreto.

El adaptador tiene un tamaño de repositorio de 1,5 GB, licencia Apache 2.0 y está publicado en formato safetensors compatible con PEFT. No se dispone de datos sobre idiomas soportados ni de resultados de benchmarks estándar (MMLU, HumanEval, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `thinkingmachines/Inkling-2-Mini` (arquitectura del base no disponible) |
| Parametros totales | No disponible (rango LoRA 32; tamaño del repositorio 1,5 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `thinkingmachines/Inkling-2-Mini` mediante LoRA de rango 32, entrenado en dos fases. En la primera, un calentamiento supervisado de una época sobre 293 respuestas calificadas, la mayoría generadas por el propio Inkling 2 Mini con best-of-4 y modo de razonamiento (etiquetas think), complementadas con respuestas de un modelo profesor de mayor tamaño en los casos en que Mini fallaba. Los datos de entrenamiento son aproximadamente 100 cursos de empresa sintéticos, cada uno con temario, tareas, anuncios, políticas e instrucciones del profesor, junto con preguntas y una clave de respuestas que incluye fechas, puntos, pesos, políticas y preguntas cuya respuesta no está en los materiales. No se usaron datos reales de cursos ni de estudiantes.

La segunda fase aplica aprendizaje por refuerzo: en cada paso se muestrean 8 preguntas con 8 intentos cada una, y la ventaja se calcula como la recompensa menos la media del grupo. La recompensa se computa en código a partir de la clave de respuestas: 1 por respuesta correcta, 0,9 por indicar correctamente que no está en los materiales, 0,5–0,8 por respuestas parciales, 0 por no responder y −1 por respuesta incorrecta. Se aplican multiplicadores por reglas para las instrucciones del profesor, y un segundo modelo confirma cada penalización de −1 antes de contabilizarla. El adaptador publicado corresponde al checkpoint del paso 250, seleccionado por obtener la mejor puntuación en el examen de validación.

## Capacidades

- Generación de texto con razonamiento previo (etiquetas think) antes de responder.
- Uso de herramientas (tool calling) con una única herramienta `file_search(query: string)` que devuelve pasajes de los ficheros del curso.
- Recuperación (retrieval) iterativa: el modelo puede buscar una o varias veces antes de responder.
- Seguimiento de instrucciones del profesor incluidas en el prompt de sistema, con multiplicadores de recompensa específicos durante el entrenamiento.
- Reconocimiento explícito de información ausente: indica de forma clara cuando algo no está en los materiales en lugar de inventarlo.
- Respuestas concisas de pocas frases tras el razonamiento.
- Capacidad multilingüe: no disponible.
- Soporte de agentes multi-paso: limitado al bucle de búsqueda y respuesta descrito; no se documentan otras capacidades de agente.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de preguntas frecuentes de un curso: el modelo responde consultas sobre fechas de entrega, pesos de evaluación y políticas del curso usando `file_search` sobre el temario y los anuncios, con la lista de ficheros y las instrucciones del profesor en el prompt de sistema.
- Atención a estudiantes sobre logística académica: gestión de preguntas sobre plazos, criterios de calificación y normas, con la ventaja de que el modelo admite explícitamente cuando la información no consta en los documentos, reduciendo respuestas inventadas.
- Integración en un chatbot de LMS (learning management system): el adaptador se carga con PEFT sobre Inkling 2 Mini y se conecta a un índice de los documentos del curso para servir respuestas en un entorno de producción educativo.
- Verificación de políticas y reglamentos: consultas sobre normativa del curso (por ejemplo, políticas de entrega tardía) donde el modelo busca en los ficheros y cita la información encontrada en lugar de improvisar.
- Evaluación de asistentes educativos: el adaptador y su metodología de recompensa verificada en código sirven como referencia para entrenar y evaluar asistentes con RL en dominios documentales.
- Filtrado de preguntas fuera de alcance: el modelo está ajustado para distinguir preguntas de logística y materiales de preguntas de tutoría o de contenido de la materia, lo que permite derivar estas últimas a otro sistema.
- Prototipado de asistentes con tool calling: como ejemplo reproducible de un pipeline PEFT + RL con una herramienta de búsqueda de ficheros, útil para equipos que quieran adaptar un modelo base a un corpus documental propio.

## Benchmarks y rendimiento

Resultados publicados por el autor en el examen de validación durante el RL (200 preguntas sobre cursos no vistos en entrenamiento, con el mismo evaluador en cada paso):

| Checkpoint | Precisión | Indica correctamente "no está en los materiales" | Hechos inventados | Puntuación del examen |
|---|---|---|---|---|
| Calentamiento (paso 0) | 96,5 % | 89 % | 0 | 0,797 |
| Este adaptador (paso 250) | 98,3 % | 93 % | 0 | 0,852 |

Comparación anterior sobre el conjunto de validación completo (unas 1.200 respuestas, con una versión antigua del evaluador sin el paso de confirmación, por lo que no es directamente comparable con la tabla anterior):

| Modelo | Precisión | Indica correctamente "no está en los materiales" | Hechos inventados | Puntuación |
|---|---|---|---|---|
| Inkling 2 Mini (base) | 94,5 % | 92 % | 0,6 % | 0,776 |
| Calentamiento | 95,2 % | 91 % | 0,9 % | 0,778 |
| Modelo de chat frontera (muestra de 800 respuestas) | 88,5 % | 92 % | 0,2 % | 0,767 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Inkling 2 Mini y de la cuantización elegida.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PEFT y Transformers (`PeftModel.from_pretrained` sobre `AutoModelForCausalLM`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.
- Tamaño del repositorio del adaptador: 1,5 GB en safetensors.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (examen del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (paso 250) | No disponible (LoRA rango 32 sobre Inkling 2 Mini) | No disponible | 98,3 % precisión; 0,852 puntuación | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Inkling 2 Mini (base) | No disponible | No disponible | 94,5 % precisión; 0,776 puntuación | No disponible | Hugging Face |
| Modelo de chat frontera (sin identificar) | No disponible | No disponible | 88,5 % precisión; 0,767 puntuación | No disponible | No disponible |

No se dispone de información sobre otros adaptadores o modelos comparables en la misma categoría (asistentes educativos con tool calling sobre corpus documental).

## Limitaciones y advertencias

- Datos de entrenamiento sintéticos: entrenado y evaluado con cursos sintéticos; los ficheros reales (PDF escaneados, fechas contradictorias, páginas largas) son más sucios y cabe esperar menor precisión.
- Alcance estrecho: ajustado para preguntas de logística y materiales del curso (fechas, calificación, políticas, tareas), no para tutoría ni para preguntas de contenido de la materia.
- Examen pequeño: el conjunto de validación tiene 200 preguntas, por lo que diferencias de uno o dos puntos entre checkpoints están dentro del ruido.
- Sin revisión en producción: no se ha evaluado con preguntas de estudiantes reales.
- Riesgo de alucinación: aunque el autor reporta 0 hechos inventados en el examen, el modelo base presentaba un 0,6 % y el adaptador no ha sido validado fuera de datos sintéticos.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Inkling 2 Mini, no disponible en la información proporcionada.
- Idiomas soportados: no disponibles; no se garantiza el rendimiento en castellano.
- Dependencia de la herramienta `file_search`: el comportamiento esperado requiere proporcionar la lista de ficheros, las instrucciones del profesor y la fecha actual en el prompt de sistema, además de implementar la herramienta de búsqueda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashcash15/course-assistant-model
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
