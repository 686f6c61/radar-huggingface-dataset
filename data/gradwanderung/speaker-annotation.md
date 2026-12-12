# Gradwanderung/speaker-annotation

## Resumen

speaker-annotation es un ajuste fino (fine-tune) del modelo base Qwen3-4B-Base, desarrollado por el usuario Gradwanderung, especializado en una tarea muy concreta: la atribución de hablante en novelas. El modelo recibe segmentos de discurso directo extraídos de un libro y debe decidir a qué personaje pertenecen, gestionando además un catálogo de personajes que crece y se actualiza a lo largo de la lectura. No es un modelo de propósito general, sino una herramienta de anotación literaria.

El modelo resuelve un problema clásico de procesamiento de lenguaje natural aplicado a literatura: identificar quién habla en cada diálogo de una obra narrativa, algo trivial para un humano pero complejo para una máquina cuando hay múltiples personajes, pronombres y referencias indirectas. Para ello, el modelo trabaja en un bucle secuencial donde procesa el libro de principio a fin, manteniendo un catálogo de personajes con descripciones y decidiendo para cada segmento si asignarlo a un personaje existente, crear uno nuevo, actualizar una descripción o declarar que no es discurso de un personaje.

Con 4.022 millones de parámetros y una licencia Apache 2.0, el modelo se distribuye únicamente en formato GGUF cuantizado Q4_K_M (2.5 GB), pensado para ejecutarse con llama.cpp mediante un script específico del repositorio del autor. Su relevancia radica en que demuestra que un modelo pequeño ajustado para una tarea estrecha puede superar ampliamente a su versión instruct genérica en esa misma tarea, aunque queda lejos de modelos mucho más grandes en precisión absoluta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion evaluada y distribuida) |
| Idiomas soportados | Ingles unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (catalog-v9-Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer decoder-only de 4.022 millones de parámetros. Sobre esta base se realizó un ajuste fino supervisado orientado a la tarea de atribución de hablante, entrenando al modelo para emitir respuestas JSON estructuradas con cuatro acciones posibles: assign, create, update y not_speech. El prompt de entrenamiento tiene un formato muy específico que incluye una línea inicial fija ("first"), un catálogo de personajes con identificadores aleatorios y etiquetas de proximidad temporal (now, near, far, past), un pasaje de aproximadamente 200 palabras alrededor del segmento a clasificar, y el segmento objetivo delimitado por marcadores.

El modelo fue entrenado con el pensamiento desactivado (enable_thinking: false en la plantilla de chat de Qwen3) y con una gramática de decodificación que restringe la salida al esquema JSON esperado, limitando los identificadores a los presentes en la página. El autor indica que el modelo fue entrenado para hacer una segunda pasada correctiva, aunque en la evaluación esta no mejoró la precisión. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se realizó sobre un conjunto de verificación de diez novelas modernas no vistas durante el entrenamiento, con etiquetas de referencia generadas por agentes de Claude Opus 5.5.

## Capacidades

- Atribución de hablante en discurso directo: asigna cada segmento de diálogo a un personaje del catálogo.
- Creación de entradas de catálogo: genera nuevas entradas de personaje con descripciones cuando detecta un hablante no registrado.
- Actualización de descripciones: enriquece las descripciones de personajes existentes con nueva información contextual.
- Detección de discurso no atribuible: clasifica segmentos que no son habla de un personaje (not_speech).
- Gestión de catálogo secuencial: mantiene y actualiza el estado de personajes a lo largo de la lectura completa de un libro.
- Manejo de narrador en primera persona: crea una entrada específica para el narrador y le añade el nombre cuando el libro lo revela.
- Salida estructurada JSON: responde con un esquema fijo de acciones, adecuado para integración en pipelines.
- Procesamiento de epub y texto plano: mediante el script annotate.py del repositorio del autor.
- No soporta tool calling, function calling genérico, agentes multi-paso ni otras capacidades generales fuera de su tarea específica.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Anotación automática de audiolibros: el modelo identifica qué personaje pronuncia cada diálogo, permitiendo asignar voces distintas en la producción de audiolibros de forma automatizada y a bajo coste.

- Análisis literario y estudios académicos: investigadores pueden obtener estadísticas de participación de personajes, distribución de diálogos por capítulo o evolución de personajes a lo largo de una obra, procesando corpus de novelas en inglés.

- Generación de guiones y adaptaciones: para convertir una novela en guion teatral, cinematográfico o radiofónico, el modelo etiqueta cada línea de diálogo con su hablante, facilitando la estructuración de escenas.

- Enriquecimiento de bibliotecas digitales: plataformas de lectura pueden ofrecer funciones de resaltado por personaje o visualizaciones de redes de diálogo, usando las anotaciones del modelo como base.

- Preprocesamiento para otros sistemas de NLP: las anotaciones de hablante sirven como entrada para sistemas de resumen, análisis de sentimiento por personaje o generación de resúmenes de tramas.

- Herramienta de asistencia a traductores: al traducir una novela, conocer el hablante de cada diálogo ayuda a mantener registros y estilos de voz consistentes por personaje.

- Prototipado de bajo coste: equipos con recursos limitados pueden ejecutar el modelo localmente en hardware de consumo (2.5 GB en Q4_K_M) para experimentar con atribución de hablante sin depender de APIs costosas.

## Benchmarks y rendimiento

Los resultados se midieron sobre un conjunto de verificación de diez novelas modernas no vistas, con 33.230 de los 34.621 segmentos evaluados (aquellos que la referencia considera habla y de los que está segura). Las métricas son B³ F1 (comparación de agrupaciones de líneas) y precisión (porcentaje de líneas con hablante correcto).

| Modelo | B³ F1 | Precisión | Tiempo por novela | Coste por novela |
|---|---|---|---|---|
| Qwen3-4B fine-tune (speaker-annotation) | 86,2% | 86,7% | 20 min | No disponible |
| Qwen3-4B-Instruct | 30,9% | 33,9% | 18 min | No disponible |
| DeepSeek V4 Pro | 95,0% | 94,5% | 41 min | 1,00 USD |
| Claude Opus 5.5 | Referencia | Referencia | 2 min | 5,55 USD |

En novelas individuales, el fine-tune obtiene entre 74,2% y 94,5% de B³ F1. El autor señala que el modelo instruct de la misma familia casi nunca crea nuevas entradas de catálogo, lo que indica que no comprende las instrucciones del arnés. Los errores más graves son la división de un personaje en dos entradas o la fusión de dos personajes, problemas que se propagan por el resto del libro.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB para el archivo GGUF Q4_K_M, más overhead del servidor llama.cpp (estimación razonable de 3-4 GB en total).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el modelo cabe holgadamente en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 4 GB o más de VRAM.
- Opciones de despliegue: llama.cpp mediante llama-server (el script annotate.py lo gestiona automáticamente); también podría ejecutarse con Ollama u otros frontends compatibles con GGUF, aunque el autor solo ha evaluado el uso a través de su script.
- Latencia y throughput: el autor reporta 20 minutos por novela completa en la configuración evaluada, sin especificar el hardware utilizado.
- Almacenamiento: 2,5 GB para el archivo del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | B³ F1 (tarea) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| speaker-annotation (Qwen3-4B fine-tune) | 4.022 M | No disponible | 86,2% | Apache 2.0 | Hugging Face (GGUF) |
| Qwen3-4B-Instruct | 4.022 M | No disponible | 30,9% | Apache 2.0 | Hugging Face |
| DeepSeek V4 Pro | No disponible | No disponible | 95,0% | No disponible | API (OpenRouter) |
| Claude Opus 5.5 | No disponible | No disponible | Referencia | Propietaria | API |

La comparación directa más relevante es con Qwen3-4B-Instruct, del mismo tamaño y familia, que sin ajuste fino específico obtiene resultados muy inferiores (30,9% frente a 86,2% de B³ F1). Frente a modelos grandes como DeepSeek V4 Pro o Claude Opus 5.5, el fine-tune pierde en precisión absoluta pero ofrece ejecución local sin coste por token y sin dependencia de APIs externas.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- La precisión es mediocre en términos absolutos (86,7%), con variación entre novelas de 74,2% a 94,5% de B³ F1.
- Los errores en la gestión del catálogo (dividir un personaje en dos entradas o fusionar dos personajes) se propagan por el resto del libro y degradan gravemente la calidad.
- El modelo está diseñado para funcionar únicamente con el formato de prompt exacto del script annotate.py; usarlo de otra forma produce respuestas peores.
- Solo se ha evaluado una cuantización (Q4_K_M); no hay datos sobre el rendimiento de otras cuantizaciones.
- Riesgo de alucinación en la creación y descripción de personajes, especialmente cuando la información del pasaje es ambigua.
- El autor reconoce que aproximadamente el 40% de los errores de DeepSeek V4 Pro en el mismo arnés se deben al propio arnés (descripciones vagas o ventana de contexto insuficiente), lo que sugiere limitaciones estructurales del enfoque.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- No es un modelo de propósito general: no soporta tool calling, agentes, visión ni otras capacidades fuera de la atribución de hablante.
- La fecha de creación del repositorio (2026-12-09) y los modelos de referencia citados (DeepSeek V4 Pro, Claude Opus 5.5) son posteriores al conocimiento estándar; los datos se presentan tal como aparecen en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gradwanderung/speaker-annotation
- Repositorio del script de anotación: https://github.com/quknon/speaker_annotation
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset PDNC (mencionado en la evaluación, sin enlace directo proporcionado): no disponible
- Paper o blog del modelo: no disponible en la información proporcionada
