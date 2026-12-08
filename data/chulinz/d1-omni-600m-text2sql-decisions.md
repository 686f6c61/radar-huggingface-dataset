# Chulinz/d1-omni-600m-text2sql-decisions

## Resumen

D1 Omni 600M Text2SQL Decisions es un ajuste fino (fine-tune) del modelo LiquidAI/d1-omni-600M desarrollado por el usuario Chulinz. No es un modelo generador de SQL: actúa como modelo de decisión dentro de la aplicación decisionmodel-text-to-sql, puntuando las opciones que la aplicación construye a partir del esquema (medida, agrupación, filtros, orden, plan) para una pregunta en inglés. La aplicación compila posteriormente esas elecciones a PostgreSQL, de modo que el modelo nunca escribe SQL directamente.

El modelo resuelve el problema de la interpretación ambigua en text-to-SQL: en lugar de generar una única consulta, clasifica y ordena interpretaciones candidatas, permitiendo que la interfaz presente al usuario la opción más probable o varias alternativas. La versión 2.0 se entrenó sobre siete esquemas y se evaluó en preguntas retenidas de esos mismos esquemas y en el esquema no visto Chinook.

Con 587 millones de parámetros, el modelo es lo bastante pequeño para desplegarse en hardware modesto, pero su rendimiento es limitado: cuando la aplicación devuelve una única respuesta, esta es correcta aproximadamente el 47% de las veces en esquemas fuera de Olist. El propio autor recomienda usarlo detrás de una interfaz donde el usuario confirme o elija la interpretación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de LiquidAI/d1-omni-600M; etiqueta d1_omni en el repo) |
| Parametros totales | 587.161.089 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors, custom_code |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint LiquidAI/d1-omni-600M, del que hereda la arquitectura base; la model card no detalla la arquitectura interna ni la composición del dataset de preentrenamiento. La tarea de ajuste es de clasificación de texto (pipeline text-classification): el modelo puntúa opciones candidatas construidas por la aplicación a partir del esquema de base de datos, no genera texto libre ni SQL.

La versión 2.0 se entrenó sobre siete esquemas (Pagila, Northwind, AdventureWorks, nycflights13, Synthea, HR y Olist) y se evaluó en preguntas retenidas de esos esquemas y en Chinook, un esquema de tienda de música con 11 tablas excluido del entrenamiento. La versión 1.0, entrenada solo con Olist, está disponible bajo la etiqueta `v1.0`. Las preguntas de test y las consultas de referencia fueron escritas por un modelo de lenguaje que nunca vio el generador de entrenamiento; un segundo modelo escribió una referencia independiente, un tercero resolvió entre el 15% y el 29% de desacuerdos y cada referencia conservada se volvió a ejecutar sobre la base de datos. Los conjuntos de test no son públicos. No se especifica en la información disponible si hubo RLHF, DPO ni el número de tokens de entrenamiento.

## Capacidades

- Puntuación de interpretaciones candidatas para preguntas en inglés sobre esquemas de bases de datos relacionales.
- Selección de medida, agrupación, filtros, orden y plan de consulta entre las opciones que construye la aplicación.
- Clasificación de peticiones que deben rechazarse (preguntas no respondibles): 91,2% de rechazos correctos en el conjunto combinado de siete esquemas.
- Producción de listas de interpretaciones ofrecidas (media de 2,4 interpretaciones por lista).
- Capacidad de abstención: el modelo puede no responder cuando ninguna opción le parece suficientemente fiable.
- No genera SQL: la compilación a PostgreSQL la realiza la aplicación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad del modelo; el razonamiento multi-paso reside en la aplicación.
- Capacidades multilingües: solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente de consultas sobre bases de datos corporativas: el modelo puntúa las interpretaciones de una pregunta en lenguaje natural sobre un esquema conocido y la aplicación presenta al usuario la opción más probable para que la confirme antes de ejecutar la consulta.
- Desambiguación en herramientas de business intelligence: ante preguntas como "ventas por región el último trimestre", el modelo elige entre las combinaciones de medida, filtro temporal y agrupación que la aplicación genera, reduciendo la necesidad de que el analista escriba SQL.
- Rechazo controlado de peticiones no respondibles: con un 91,2% de rechazos correctos, el modelo sirve para filtrar preguntas fuera de alcance antes de que lleguen a la base de datos, evitando consultas costosas o erróneas.
- Interfaz de confirmación de interpretaciones: dado que acierta en respuesta única en torno al 47% fuera de Olist, encaja en flujos donde se ofrecen varias interpretaciones al usuario (34,0% correctas o ofrecidas en Chinook) en lugar de una respuesta automática.
- Evaluación de esquemas nuevos: el modelo se probó en Chinook sin haberlo visto, con un 34,0% de respuestas correctas o ofrecidas, dentro del rango de los esquemas de entrenamiento (18,9% a 35,3%), lo que permite usarlo como primer paso para validar la calidad de un pipeline text-to-SQL sobre un esquema desconocido.
- Componente de verificación cruzada con modelos que escriben SQL: la model card documenta el uso combinado con SLM-SQL, donde el modelo de decisión aporta el plan y el generador de SQL recibe solo las tablas de ese plan, lo que reduce la longitud de los prompts a una cuarta parte.
- Prototipado de bajo coste: con 587 millones de parámetros, permite montar un entorno de pruebas de text-to-SQL asistido sin depender de APIs externas de modelos de decisión alojados.

## Benchmarks y rendimiento

Resultados sobre Chinook (esquema no visto, 1.600 preguntas respondibles y 400 para rechazar):

| Modelo de decisión | Strict | Correctas u ofrecidas | Aceptadas erróneas | Respuestas únicas correctas | Rechazos correctos |
|---|---|---|---|---|---|
| Este modelo | 29,6% | 34,0% | 31,8% | 48% | 89,2% |
| Clef Flash | 28,1% | 38,1% | 14,9% | 65% | 95,0% |
| D1 3B | 22,2% | 33,6% | 9,1% | 71% | 99,0% |

Resultados combinados sobre Chinook y seis esquemas de entrenamiento (11.200 respondibles, 2.800 para rechazar):

| Modelo de decisión | Strict | Ofrecidas con acierto | Ofrecidas sin acierto | Aceptadas erróneas | Rechazadas | Respuestas únicas correctas | Rechazos correctos |
|---|---|---|---|---|---|---|---|
| Este modelo | 27,0% | 2,7% | 4,6% | 30,2% | 35,5% | 47% | 91,2% |
| Clef Flash | 23,0% | 11,1% | 10,3% | 15,8% | 39,8% | 59% | 95,2% |
| D1 3B | 19,2% | 7,8% | 3,5% | 9,2% | 60,4% | 68% | 97,8% |

Comparación con modelos que escriben SQL en el mismo conjunto:

| Modelo | Strict | Aceptadas erróneas | Respuestas únicas correctas | Select | Detail list | Anomaly | Period change | Rechazos correctos |
|---|---|---|---|---|---|---|---|---|
| Este modelo | 27,0% | 30,2% | 47% | 40,5% | 2,9% | 37,1% | 27,3% | 91,2% |
| SLM-SQL-1.5B | 21,5% | 43,9% | 33% | 51,2% | 35,0% | 0,0% | 0,0% | 58,2% |
| SLM-SQL-0.5B | 16,2% | 43,5% | 27% | 41,8% | 23,1% | 0,0% | 0,0% | 57,7% |

Datos adicionales: sobre Olist, con un bundle escrito a mano, el modelo alcanza 48,7% correctas u ofrecidas y 39,5% strict sobre 1.619 preguntas respondibles (versión 1.0: 37,6% y 24,0%; Clef Flash: 52,1% y 23,7%; D1 3B: 38,9% y 28,4%) y rechaza 278 de 299 peticiones que debería declinar. SLM-SQL-1.5B obtiene 26,0% strict en Olist. A tasa de error igualada (9,4% de aceptadas erróneas de D1 3B), este modelo mantiene 16,6% strict frente a 19,2% de D1 3B y 14,5% de Clef Flash; al 15,7% de Clef Flash mantiene 21,8% frente a 22,7%. La precisión cae con la longitud del plan: del 61% con planes de 20 a 27 decisiones al 5% por encima de 46. La calibración no transfiere bien: el error de calibración esperado es 0,001 en las 147.822 decisiones de calibración y 0,13 en las 3.886 respuestas aceptadas de test (confianza media 0,59, precisión 0,47).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 587 millones de parámetros, en fp16 ocuparía aproximadamente 1,2 GB de pesos, y en cuantizaciones de 8 o 4 bits bastante menos, aunque no se publican cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPUs de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí por tamaño, pero no se confirma en la información disponible.
- Opciones de despliegue: el repo usa custom_code, lo que exige cargar el código del modelo; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Respuestas únicas correctas (combinado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 587 M | no disponible | Modelo de decisión (no escribe SQL) | 47% | lfm1.0 | Hugging Face |
| Clef Flash | no disponible | no disponible | Modelo de decisión alojado (OpenRouter) | 59% | no disponible | API alojada |
| D1 3B | no disponible | no disponible | Modelo de decisión alojado (OpenRouter) | 68% | no disponible | API alojada |
| SLM-SQL-1.5B | 1,5 B | no disponible | Generación directa de SQL | 33% | no disponible | no disponible |
| SLM-SQL-0.5B | 0,5 B | no disponible | Generación directa de SQL | 27% | no disponible | no disponible |

## Limitaciones y advertencias

- Precisión limitada en respuesta única: en torno al 47% de acierto en esquemas fuera de Olist; el autor desaconseja usarlo sin confirmación del usuario.
- Tasa elevada de respuestas aceptadas erróneas (30,2% en el conjunto combinado), superior a la de Clef Flash (15,8%) y D1 3B (9,2%).
- Calibración deficiente fuera de los datos de calibración: error de calibración esperado de 0,13 en test frente a 0,001 en calibración, con confianza media de 0,59 y precisión de 0,47.
- Degradación con planes largos: la precisión cae del 61% en planes de 20 a 27 decisiones al 5% por encima de 46.
- Debilidad marcada en preguntas de listas de detalle (2,9% strict), donde SLM-SQL-1.5B obtiene 35,0%.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- No genera SQL: requiere la aplicación decisionmodel-text-to-sql para construir las opciones y compilar las decisiones a PostgreSQL.
- Los conjuntos de test no son públicos, lo que dificulta la reproducción independiente de los resultados.
- Chinook, aunque excluido del entrenamiento, es una base de datos de ejemplo ampliamente publicada y podría aparecer en el preentrenamiento del modelo base.
- Licencia lfm1.0 (license: other): deben revisarse las condiciones de uso comercial en el archivo LICENSE antes de un despliegue en producción.
- Riesgo de sesgos: no documentado en la información disponible.
- Riesgo de alucinación: el modelo no genera texto libre, pero puede seleccionar interpretaciones plausibles pero incorrectas, lo que se manifiesta como respuestas aceptadas erróneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Chulinz/d1-omni-600m-text2sql-decisions
- Modelo base LiquidAI/d1-omni-600M: https://huggingface.co/LiquidAI/d1-omni-600M
- Repositorio de la aplicación decisionmodel-text-to-sql: https://github.com/Chulinuwu/decisionmodel-text-to-sql
- Paper de SLM-SQL (arXiv:2507.22478): https://arxiv.org/abs/2507.22478
