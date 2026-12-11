# JobOpportunitiesAPI/joa-small

## Resumen

JOA Small es un adaptador LoRA de extracción de información construido sobre el modelo base IBM Granite 4.2 3B. Lo desarrolla Job Opportunities API (JOA), una empresa independiente que comercializa acceso mediante API a datos de ofertas de empleo. El modelo resuelve un problema muy concreto: recibe el texto de una oferta de trabajo y devuelve un JSON con 11 campos estructurados (título, empresa, ubicación, moneda y rango salarial, periodicidad, seniority, tipo de trabajo remoto, fecha de publicación y si el anunciante es una agencia de colocación). Deja vacío cualquier campo que la oferta no declare explícitamente.

La relevancia del modelo está en su enfoque de eficiencia: con solo 3.000 millones de parámetros y un adaptador de rango 16, supera en su tarea específica a modelos mucho mayores. En el conjunto de evaluación propio (250 ofertas reales, 11 campos) obtiene una puntuación de 93,3 frente a 64,5 del Granite 4.2 3B sin ajustar y 89,2 del Qwen3.5 27B que se usó como generador de datos de entrenamiento. Además, responde en una mediana de 117 tokens de salida, frente a los 4.411 del modelo base, lo que lo hace apto para procesamiento masivo de ofertas.

El modelo se publica como adaptador LoRA (pesos en safetensors) bajo la JOA Model License, que permite uso comercial con atribución visible. No es un asistente general ni soporta agentes con herramientas: está diseñado para recibir el texto ya preparado y devolver la extracción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base IBM Granite 4.2 3B) con adaptador LoRA de rango 16 |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Granite 4.2 3B) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el adaptador puede combinarse con el base) |
| Idiomas soportados | no disponible (la model card no especifica idiomas; las ofertas de entrenamiento provienen de JOA) |
| Licencia | JOA Model License (uso comercial permitido con atribución visible y enlace); modelo base Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA); requiere el modelo base ibm-granite/granite-4.2-3b |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre IBM Granite 4.2 3B, un transformer decoder-only de 3.000 millones de parámetros. El adaptador se entrenó durante una época con 80.000 ejemplos de entrenamiento. Los datos de entrenamiento son ofertas de empleo recopiladas por JOA, cuyos campos fueron extraídos por Qwen/Qwen3.5-27B (licencia Apache 2.0) y se conservaron únicamente cuando estaban fundamentados en el texto de la oferta (por ejemplo, un título o salario que aparece literalmente en el anuncio). Se excluyeron las 250 ofertas del conjunto de evaluación (arena) y las 250 del conjunto de verificación.

El entrenamiento se realizó en el supercomputador EuroHPC Discoverer+ en Bulgaria, con GPUs NVIDIA H200, a través de una asignación de acceso AI Factories Playground (proyecto EHPC-AIF-2026PG01-1124). No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre pares entrada-salida generados por un modelo mayor. La innovación principal no es arquitectónica sino de eficiencia: un adaptador pequeño sobre un base compacto logra una precisión superior a modelos mucho mayores en una tarea de extracción acotada, con una salida muy corta (mediana de 117 tokens) que reduce coste y latencia.

## Capacidades

- Extracción de 11 campos estructurados en JSON a partir del texto de una oferta de empleo: título, empresa, ubicación, moneda salarial, salario mínimo, salario máximo, periodicidad salarial, seniority, tipo de trabajo remoto, fecha de publicación y si el anunciante es una agencia de colocación.
- Devuelve campos vacíos cuando la oferta no declara el dato, en lugar de inventarlo.
- Respuesta directa sin traza de razonamiento larga (mediana de 117 tokens de salida).
- Procesamiento de una oferta por invocación; no está diseñado para conversaciones multi-turno ni para razonamiento multi-paso.
- No soporta tool calling ni function calling: en la prueba con herramientas obtuvo F1 0,520 y solo 54 de 100 respuestas fueron parseables.
- No es un asistente general: su alcance es la extracción de ofertas de empleo.
- Capacidades multilingües: no disponibles (la model card no las documenta).

## Casos de uso

- Ingesta masiva de ofertas de empleo en un pipeline de datos: el modelo procesa el texto almacenado de cada oferta y devuelve JSON listo para base de datos, con una mediana de 117 tokens de salida que permite alto throughput en GPUs modestas.
- Normalización de salarios en agregadores: extrae moneda, mínimo, máximo y periodicidad para construir comparativas salariales entre ofertas y regiones, dejando vacío lo no declarado.
- Clasificación de anunciantes: identifica si una oferta la publica una agencia de colocación, útil para filtrar duplicados o separar ofertas directas de intermediarios.
- Detección de modalidad de trabajo: extrae el tipo de trabajo remoto y la ubicación para alimentar buscadores con filtros de teletrabajo y geografía.
- Enriquecimiento de catálogos de empleo: añade seniority, fecha de publicación y empresa a registros incompletos, con la ventaja de que el modelo no rellena campos ausentes.
- Despliegue en hardware de consumo: la prueba en una NVIDIA GTX 1070 procesó 100 ofertas con F1 0,888 a unos 7 segundos por oferta, lo que permite ejecutar la extracción en local sin infraestructura cloud.
- Preprocesamiento para modelos mayores: usar JOA Small como primer paso barato de estructuración y reservar modelos grandes para tareas de razonamiento o validación.

## Benchmarks y rendimiento

Arena de extracción (250 ofertas reales, 11 campos, dos modelos juez, bootstrap emparejado; evaluado el 2 de octubre de 2026):

| Modelo | Puntuación (regla A) | Rango 95% | Puesto de 84 | Mediana de tokens de salida |
|---|---|---|---|---|
| JOA Small | 93,3 | 92,2–94,4 | 1 | 117 |
| Granite-4.2-3b sin ajustar | 64,5 | 59,7–69,0 | 71 | 4.411 |
| Qwen/Qwen3.5-27B (generador de datos) | 89,2 | 86,9–91,4 | 4 | 2.946 |

Puntuación por campo (regla A): título 99, empresa 96, ubicación 89, moneda salarial 93, salario mínimo 94, salario máximo 93, periodicidad salarial 96, seniority 86, tipo remoto 92, fecha de publicación 89, agencia 96.

Conjunto de verificación (250 ofertas recientes, verificadas dos veces por Claude Opus contra la página en vivo y el flujo de solicitud; coincidencia exacta en las ofertas abiertas que los tres modelos respondieron; n = 213): Granite-4.2-3b sin ajustar 72,3%, JOA Small 84,9%, Qwen3.5-27B 86,3%.

Prueba en tarjeta gráfica de consumo (4–5 de octubre de 2026, 100 ofertas de JOA, entrada más rica con la página y datos estructurados, referencias de Claude Opus): F1 0,888 (rango 95% 0,85–0,92), unos 7 segundos por oferta en una NVIDIA GTX 1070.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un base de 3.000 millones de parámetros, la inferencia en precisión completa requiere del orden de 6–7 GB y en cuantización de 4 bits aproximadamente 2–3 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: NVIDIA H200 para entrenamiento (según la model card); para inferencia, cualquier GPU con suficiente VRAM para el base de 3B.
- Cabe en GPU de consumo: sí; se documenta una prueba funcional en una NVIDIA GTX 1070 con unos 7 segundos por oferta.
- Opciones de despliegue: no se especifican en la model card; al publicarse como adaptador LoRA sobre Granite 4.2 3B, requiere cargar el base y aplicar el adaptador (por ejemplo, con las librerías de Hugging Face Transformers y PEFT). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 7 segundos por oferta en una GTX 1070 con entrada enriquecida; no se publican cifras de throughput en GPUs de datacenter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Puntuación arena (regla A) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JOA Small | 3.000 M (base) + LoRA r16 | no disponible | 93,3 | JOA Model License (comercial con atribución) | Pesos en Hugging Face |
| Granite-4.2-3b sin ajustar | 3.000 M | no disponible | 64,5 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-27B | 27.000 M | no disponible | 89,2 | Apache 2.0 | Hugging Face |

La comparación se limita a los tres modelos evaluados en la arena del autor; no se dispone de datos de otros extractores de ofertas de empleo comparables.

## Limitaciones y advertencias

- El modelo lee el texto almacenado por JOA, no la página en vivo. Ese texto suele ser el cuerpo de la descripción; la cabecera de la página, donde a menudo están el título, la ubicación y la fecha, puede faltar. Un campo ausente en la entrada no puede extraerse.
- No puede detectar que una oferta se ha cerrado: en el conjunto de verificación marcó algunas ofertas muertas como abiertas, porque el texto almacenado no contiene señal de cierre. JOA comprueba la vigencia por separado.
- No puede operar como agente con herramientas: con herramientas en lugar de entrada preparada obtuvo F1 0,520 y solo 54 de 100 respuestas fueron parseables. Hay que darle el texto; no pedirle que lo obtenga.
- Las respuestas de referencia provienen de un modelo y los jueces también son modelos; los dos jueces, la referencia verificada y los rangos de confianza reducen el riesgo, pero no lo eliminan.
- Es un modelo de una sola tarea (extracción de ofertas de empleo), no un asistente general.
- La licencia exige atribución visible ("Built with JOA Small by Job Opportunities API") con enlace en documentación, página de producto o interfaz, y en la model card de cualquier derivado; además, hay que conservar la licencia Apache 2.0 del modelo base y no implicar respaldo de IBM ni de JOA.
- No se documentan sesgos conocidos ni cobertura de idiomas; las ofertas de entrenamiento provienen de la colección de JOA, lo que puede limitar la generalización a otras fuentes o formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobOpportunitiesAPI/joa-small
- Modelo base IBM Granite 4.2 3B: https://huggingface.co/ibm-granite/granite-4.2-3b
- Dataset de la arena de extracción: https://huggingface.co/datasets/JobOpportunitiesAPI/joa-extraction-arena
- Sitio de Job Opportunities API: https://jobopportunitiesapi.org
- Licencia del modelo: LICENSE.md en el repositorio de Hugging Face
- Contacto general: hello@jobopportunitiesapi.org
- Contacto legal: luca@tzekos.eu
