# Katie792/ISOM5160-SOC-Desk

## Resumen

SOC Desk es un conjunto de tres clasificadores de texto en inglés, desarrollados por Katie792 (grupo 22 del curso ISOM5160 de la HKUST), pensados para asistir a un analista de un centro de operaciones de seguridad (SOC) en la revisión de descripciones breves de incidentes. Cada clasificador procesa el mismo texto de forma independiente: el primero predice el tipo de evento (Error, Hacking o Misuse), el segundo identifica el activo afectado (Media, Server o User Device) y el tercero ordena cuatro posibles áreas de investigación (Endpoint, Identity, Network y Configuration and access). El prototipo no ejecuta ninguna acción automática.

Técnicamente, el modelo es un fine-tuning parcial de dos encoders pequeños: `intfloat/e5-small-v2` para la tarea de evento y `sentence-transformers/all-MiniLM-L6-v2` para las tareas de activo y respuesta. Los checkpoints publicados contienen únicamente el último bloque Transformer ajustado y la cabeza de clasificación, no el modelo completo, por lo que requieren un loader propio que descargue el encoder base en una revisión fijada y verifique el SHA-256 de cada fichero. El proyecto se apoya en el dataset público VERIS incident classifications y en etiquetas derivadas de las reglas de detección de Elastic.

Su relevancia es limitada pero clara como caso de estudio educativo: demuestra cómo aplicar modelos de clasificación ligeros (decenas de millones de parámetros) a tareas de triaje de seguridad con datos proxy, y documenta de forma explícita sus métricas, sus reglas heurísticas y sus limitaciones, incluyendo la ausencia de validación en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (fine-tuning parcial del último bloque + cabeza de clasificación) |
| Parametros totales | No disponible (los checkpoints solo contienen el último bloque y la cabeza; el encoder base es E5-small-v2, ~33M, y all-MiniLM-L6-v2, ~22M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens por tarea (el loader acepta hasta 2.000 caracteres y marca truncamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoints parciales: `incident_type_tuned.safetensors`, `asset_type_tuned.safetensors`, `response_tuned.safetensors`) |

## Arquitectura y entrenamiento

El sistema combina dos encoders de frases de pequeño tamaño. La tarea de tipo de evento se ajusta sobre `intfloat/e5-small-v2` (epoch 3), mientras que las tareas de activo y de respuesta se ajustan sobre `sentence-transformers/all-MiniLM-L6-v2` (epoch 2 y seed 7, epoch 3, respectivamente). Cada tarea aplica masked mean pooling y normalización L2; solo el encoder de evento recibe el prefijo de consulta de E5. Los checkpoints publicados son parciales: contienen el último bloque Transformer y la cabeza de clasificación, y el loader descarga el encoder base en una revisión fijada y restaura las capas entrenadas. Por ello, un pipeline estándar de Transformers no puede cargarlos por sí solo.

Los datos de entrenamiento proceden de dos fuentes. Las tareas de evento y activo usan descripciones de VERIS incident classifications (`vibesecurityguy/veris-incident-classifications`); la tarea de respuesta usa etiquetas del proyecto derivadas de las reglas de detección de Elastic. Las dos fuentes describen casos distintos y las categorías de respuesta son proxies de las decisiones de un analista. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de RLHF o DPO. La tarea de evento usa softmax sobre tres clases; la de activo, softmax sobre tres clases; la de respuesta, cuatro sigmoid independientes.

## Capacidades

- Clasificación multi-etiqueta de descripciones breves de incidentes de seguridad en inglés.
- Predicción del tipo de evento: Error, Hacking o Misuse (softmax de tres clases).
- Identificación del activo afectado: Media, Server o User Device (softmax de tres clases), con una regla heurística externa `media-v1` que puede cambiar Server a Media cuando el texto identifica almacenamiento físico.
- Ranking de áreas de investigación: Endpoint, Identity, Network y Configuration and access (cuatro sigmoid independientes).
- Soporte de procesamiento por lotes en una misma sesión cargando los clasificadores una sola vez.
- No incluye tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Triaje inicial de alertas en un SOC: el modelo clasifica descripciones cortas de incidentes en tipo de evento y activo afectado, permitiendo priorizar la cola de revisión de un analista antes de la investigación manual.
- Enrutamiento de tickets de seguridad: las puntuaciones de respuesta (Endpoint, Identity, Network, Configuration and access) pueden usarse para asignar el caso al equipo o runbook correspondiente, siempre con revisión humana.
- Enriquecimiento de registros de incidentes: integrado en un pipeline que recibe descripciones anonimizadas, el modelo añade etiquetas estructuradas (tipo de evento, activo, áreas candidatas) a un sistema de ticketing o SIEM.
- Formación y simulación de analistas: el demo de Streamlit permite introducir alertas sintéticas y comparar la predicción del modelo con la evaluación del estudiante, sirviendo como herramienta docente.
- Validación de reglas heurísticas: la regla `media-v1` y su re-evaluación sobre 361 casos de activo ilustran cómo medir el efecto de una corrección basada en reglas frente al modelo base.
- Prototipado de clasificadores de seguridad con pocos recursos: al partir de encoders de ~22-33M de parámetros y checkpoints parciales, el sistema puede desplegarse en CPU para experimentos académicos o pruebas de concepto.
- Análisis de detecciones de Elastic: las etiquetas de respuesta derivadas de las reglas de detección permiten estudiar la correspondencia entre alertas y áreas de investigación sugeridas.

## Benchmarks y rendimiento

Evaluación sobre 30 alertas sintéticas:

| Medida | Resultado |
|---|---:|
| Etiqueta de evento correcta | 27/30 (90,0%) |
| Etiqueta de activo sin regla | 20/30 (66,7%) |
| Etiqueta de activo tras regla de almacenamiento | 28/30 (93,3%) |
| Respuesta mejor rankeada coincide con categoría de referencia | 21/30 (70,0%) |
| Al menos una coincidencia en respuestas visibles inicialmente | 22/30 (73,3%) |

En un test separado de 361 casos de activo, la puntuación fue 298/361 tanto con la regla como sin ella. La regla de almacenamiento se diseñó tras examinar los errores en las 30 alertas sintéticas y se re-evaluó sobre las mismas, por lo que la mejora observada no demuestra ganancia en incidentes nuevos. Las puntuaciones no están calibradas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los encoders base tienen ~22-33M de parámetros y los checkpoints parciales son aún más pequeños. Cabe holgadamente en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se requieren; cualquier GPU con unos pocos GB de VRAM es suficiente. No hay datos de latencia ni throughput publicados.
- Cabe en GPU consumer: sí, en cualquier modelo (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: el proyecto proporciona un loader propio (`predict.py`) y un demo de Streamlit; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el autor indica que un pipeline estándar de Transformers no puede cargar los checkpoints parciales por sí solo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SOC Desk (este modelo) | Encoders ~22-33M (checkpoints parciales) | 128 tokens | Clasificación multi-etiqueta de incidentes | No disponible | Hugging Face + demo Streamlit |
| intfloat/e5-small-v2 | ~33M | 512 tokens | Embeddings de texto | MIT (según el modelo base) | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | ~22M | 256 tokens | Embeddings de texto | Apache 2.0 (según el modelo base) | Hugging Face |

No se dispone de comparativas con otros clasificadores específicos de triaje de incidentes en la información proporcionada.

## Limitaciones y advertencias

- Las puntuaciones no están calibradas; el loader devuelve la categoría de respuesta mejor rankeada aunque su score sea inferior a 0,50.
- La regla `media-v1` se diseñó sobre los mismos 30 ejemplos sintéticos usados para evaluarla; no hay evidencia de mejora en incidentes nuevos (298/361 con y sin regla en el test separado).
- Las etiquetas cubren un rango limitado de incidentes y proceden de datos proxy (VERIS y reglas de Elastic), no de casos reales validados en producción.
- Solo admite inglés y descripciones breves (límite de 128 tokens por tarea; el loader acepta hasta 2.000 caracteres y marca truncamiento).
- Requiere anonimizar o usar descripciones sintéticas: el autor advierte de eliminar credenciales, nombres, números de cuenta e información confidencial.
- No hay validación en producción ni respaldo bancario; es un caso de estudio educativo y el analista debe revisar cada recomendación según la política de respuesta a incidentes.
- La licencia no está disponible, por lo que el uso comercial no está claramente autorizado.
- Los checkpoints son parciales y requieren el loader propio; no son cargables con un pipeline estándar de Transformers.
- Riesgo de alucinación y sesgos: no se documentan análisis específicos, pero al ser un clasificador entrenado con datos proxy y ejemplos sintéticos, los errores de clasificación son esperables en dominios no cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Katie792/ISOM5160-SOC-Desk
- Demo Streamlit: https://isom5160-project-soc-desk.streamlit.app/
- Código de la aplicación: https://github.com/Katie792/ISOM5160-Project-SOC-Desk/tree/e1e116e0eaa17905ae3189ef1aa6e71eb13f7fce
- Dataset VERIS incident classifications: https://huggingface.co/datasets/vibesecurityguy/veris-incident-classifications
- Reglas de detección de Elastic: https://github.com/elastic/detection-rules/tree/12d3035101cf1716ae900f196ccee4ac937b96c7/rules
- Modelo base E5-small-v2: https://huggingface.co/intfloat/e5-small-v2
- Modelo base all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
