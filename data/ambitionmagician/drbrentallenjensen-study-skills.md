# ambitionmagician/drbrentallenjensen-study-skills

## Resumen
`ambitionmagician/drbrentallenjensen-study-skills` es un modelo especializado derivado de `HuggingFaceTB/SmolLM2-1.7B` mediante LoRA, orientado a habilidades de estudio y ciencia del aprendizaje. Lo publica el usuario de Hugging Face `ambitionmagician`, asociado en la model card a Dr. Brent Allen Jensen y a Radical Blueprinting Research. El objetivo es actuar como entrenador de método de estudio: preguntas de recuperación activa, repetición espaciada, interleaving, uso de ejemplos resueltos y distinción entre reconocimiento y producción.

La relevancia radica en su carácter de especialista pequeño y desplegable en local: se distribuye como GGUF Q4_K_M de 1,06 GB, también disponible en Ollama, y se entrenó con 500 pasos completos de LoRA en una Jetson Orin Nano. Según la model card, el ajuste mejora un token-F1 greedy de 0,2057 a 0,2721 en un conjunto de 100 ítems reservados, con un delta de +0,0664.

Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, licencia Apache 2.0 y fines de coaching académico. No es un tutor generalista ni un modelo de propósito general; su comportamiento está restringido a orientar métodos de estudio y evitar la resolución directa de tareas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de SmolLM2-1.7B con ajuste LoRA; detalles internos no disponibles |
| Parametros totales | 1.711.376.384 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; pesos originales del modelo base no disponibles en el repositorio |

## Arquitectura y entrenamiento
El modelo parte de `HuggingFaceTB/SmolLM2-1.7B`, un transformer denso de aproximadamente 1,71 mil millones de parámetros. Sobre esa base se aplicó un ajuste LoRA de 500 pasos sobre 500 pasos, ejecutado en una Jetson Orin Nano. La model card no detalla el rango LoRA, la composición exacta del dataset, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

El entrenamiento se orientó a una distribución sintética de preguntas y respuestas sobre métodos de estudio. La evaluación se realizó sobre un examen sellado de 100 ítems no vistos, con generación greedy y métrica token-F1: la referencia del modelo base pasa de 0,2057 a 0,2721 en el especialista, con una mejora de +0,0664 frente a un umbral de aprobación de +0,05. La NLL de referencia baja de 2,2306 a 1,8376. Se trata de una mejora medible en una distribución concreta, no de una garantía general de calidad educativa.

## Capacidades
- Generación de texto conversacional orientada a coaching de estudio.
- Diseño de preguntas de recuperación activa a partir de capítulos o apuntes.
- Planificación de repetición espaciada a lo largo de días o semanas.
- Explicación de cuándo aplicar interleaving frente a práctica en bloque.
- Uso guiado de ejemplos resueltos sin copia mecánica.
- Diferenciación entre reconocimiento pasivo y recuperación desde cero.
- Respuestas en formato de método primero y respuesta después.
- Rechazo de hacer trabajo evaluado por el usuario; el modelo enseña el procedimiento.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento explícito: no disponible; la model card no menciona etiquetas think.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso
- Preparación de exámenes universitarios: el modelo convierte un capítulo en una batería de preguntas de recuperación y un calendario de repaso espaciado, adecuado para estudiantes que quieren sustituir la relectura por práctica activa.
- Planificación semanal de estudio: a partir de temas y fechas de examen, propone sesiones distribuidas con intervalos crecientes y evita el cramming de última hora.
- Entrenamiento en técnicas de recuperación: explica cómo cerrar el libro, formular preguntas y comprobar respuestas de forma honesta, útil en talleres de técnicas de estudio.
- Diseño de materiales docentes: un docente puede pedirle esquemas de preguntas y actividades de interleaving para una asignatura, y revisar después el resultado.
- Coaching autoasistido en local: al ejecutarse como GGUF Q4_K_M de 1,06 GB, puede desplegarse en un portátil o en una Jetson sin conexión a servicios externos.
- Integración en asistentes de estudio mediante Ollama: el comando `ollama run ambitionmagician/drbrentallenjensen-study-skills` permite incorporarlo a interfaces de chat locales para consultas de método.
- Apoyo a la metacognición: ayuda al estudiante a distinguir entre "lo reconozco al leerlo" y "puedo producirlo sin ayuda", una distinción útil en tutorías y sesiones de autorregulación.

## Benchmarks y rendimiento
La model card publica una evaluación interna sobre 100 ítems reservados, con generación greedy y métrica token-F1:

| Modelo | Token-F1 greedy | NLL de referencia |
|---|---|---|
| SmolLM2-1.7B base | 0,2057 | 2,2306 |
| Especialista LoRA | 0,2721 | 1,8376 |
| Delta | +0,0664 | -0,3930 |

El umbral de aprobación declarado por el autor es +0,05. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: alrededor de 1,1 GB con la cuantización GGUF Q4_K_M distribuida; el tamaño exacto del archivo es de 1.055.608.896 bytes.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, cualquier GPU con al menos 2 GB de VRAM libre debería poder cargar la cuantización Q4_K_M, incluidas GTX 1650, RTX 3050, RTX 4060 o superiores; A100 y H100 son innecesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 2 GB o más de VRAM; también puede ejecutarse en CPU.
- Opciones de despliegue: Ollama, con el identificador `ambitionmagician/drbrentallenjensen-study-skills`; llama.cpp u otros runtimes compatibles con GGUF. vLLM y TGI no están confirmados para este repositorio.
- Latencia y throughput estimados: no disponibles.
- Entrenamiento: el autor indica que el ajuste LoRA se realizó en una Jetson Orin Nano, lo que confirma que el proceso es viable en hardware de borde.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ambitionmagician/drbrentallenjensen-study-skills` | 1,71 B | no disponible | Coaching de métodos de estudio | Apache 2.0 | GGUF en Hugging Face y Ollama |
| `HuggingFaceTB/SmolLM2-1.7B` | 1,71 B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Otros especialistas de estudio de 1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros especialistas de estudio no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es el ajuste LoRA orientado a métodos de aprendizaje y una mejora documentada de +0,0664 en token-F1 sobre el conjunto sellado del autor.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; el autor no documenta sesgos específicos.
- Riesgo de alucinación: el propio autor advierte de que el modelo puede equivocarse y que debe verificarse cualquier contenido relevante contra los materiales del curso.
- La mejora de rendimiento se mide en una distribución sintética y en un conjunto sellado de 100 ítems; no es una garantía de mejora de calificaciones.
- Alcance limitado: es un entrenador de estudio, no un profesor, tutor ni orientador; no está diseñado para resolver tareas evaluadas.
- Longitud de contexto e idiomas soportados no disponibles; no se puede asumir buen rendimiento multilingüe.
- Sin datos sobre tool calling, agentes ni modo de razonamiento explícito.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero conviene revisar las condiciones de redistribución del modelo base.
- Repositorio recién creado y sin tracción: 0 descargas y 0 likes en la fecha de consulta; ausencia de validación externa.
- El autor menciona kits de pago en Gumroad; el modelo gratuito no incluye esas bibliotecas de referencia.

## Enlaces
- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-study-skills
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B
- Ollama: comando `ollama run ambitionmagician/drbrentallenjensen-study-skills` (no se proporciona URL directa)
- Kits de pago del autor: https://drbrentallenjensen.gumroad.com
- El resultado de búsqueda web disponible corresponde a un canal de YouTube sin relación con el modelo y no se incluye como enlace relevante.
