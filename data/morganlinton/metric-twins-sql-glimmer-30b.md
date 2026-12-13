# morganlinton/metric-twins-sql-glimmer-30b

## Resumen

Metric Twins SQL Glimmer 30B es un adaptador LoRA de rango 64 desarrollado por morganlinton (con el equipo Halo) sobre el modelo base meta-models/Muse-Glimmer-30B, un transformer de 30.000 millones de parámetros. El adaptador está especializado en una tarea muy concreta: dado un esquema de SQLite y una pregunta sobre agentes de programación, generar una consulta SQL que implemente la métrica solicitada. Fue preparado para la White Circle Halo Competition, en la pista de post-entrenamiento de Meta.

El problema que aborda es la ambigüedad semántica en la definición de métricas: contar incidencias que pasaron a la primera y contar incidencias que acabaron pasando exigen filtros distintos, y una consulta SQL válida puede contar silenciosamente el identificador equivocado u omitir intentos fallidos. El adaptador se entrenó para traducir preguntas en lenguaje natural sobre métricas de agentes de código a consultas SQL correctas sobre un esquema dado.

Es relevante como ejemplo de post-entrenamiento de bajo coste: con solo 192 conversaciones de una pregunta, un único epoch y semilla 41, el adaptador mejora sustancialmente al modelo base en la tarea objetivo (de 4 a 14 pares resueltos sobre 24 retenidos), aunque empeora en tareas de enrutamiento y de respuesta libre. La licencia es Apache 2.0 y el repositorio ocupa 0,8 GB, lo que corresponde únicamente a los pesos del adaptador, no a los del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Muse-Glimmer-30B; rango 64 |
| Parámetros totales | no disponible (adaptador LoRA; base de 30B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base se evaluó con entradas de hasta 8.192 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 sobre el modelo base Muse-Glimmer-30B, fijado en la revisión `1297fd7dfeac4598948a5d15886968435c81c2b7`. Requiere los pesos del modelo base para funcionar; el repositorio solo contiene los pesos del adaptador. La inferencia se realiza con la plantilla de chat fijada y decodificación greedy, tal como aplica el script `competition/metric_twins/muse/predict.py` del repositorio de la competición.

El entrenamiento consistió en un único epoch sobre 192 conversaciones de una sola pregunta, con semilla 41. El autor indica que eligió entrenamiento ordinario (no emparejado) por su consistencia entre distintas formulaciones de desarrollo, y que emparejar preguntas en una misma conversación dio resultados mixtos según la semilla. No se mencionan datos de RLHF ni DPO; el ajuste es supervisado sobre datos sintéticos. Los logs de entrenamiento y evaluación son sintéticos, y el autor advierte explícitamente que el ejercicio no permite clasificar herramientas de programación reales.

## Capacidades

- Generación de consultas SQL a partir de un esquema de SQLite y una pregunta en lenguaje natural sobre métricas de agentes de programación.
- Distinción de filtros semánticos: p. ej., incidencias que pasaron a la primera frente a incidencias que acabaron pasando.
- Decodificación greedy determinista: las semillas 41, 42 y 43 produjeron predicciones idénticas.
- Trabajo en inglés (único idioma declarado).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de métricas de calidad de agentes de código: el adaptador traduce preguntas como "cuántas incidencias se resolvieron al primer intento" a una consulta SQL con el filtro correcto sobre el esquema proporcionado, lo que reduce el riesgo de contar el identificador equivocado.
- Construcción de paneles de evaluación internos: dado un esquema de base de datos de logs de agentes, el modelo genera las consultas que alimentan métricas de tasa de éxito, reintentos y fallos, que el llamador ejecuta por separado.
- Asistencia a analistas de datos: el analista aporta el esquema y la definición de la métrica en lenguaje natural, y el adaptador produce la consulta que luego se revisa y ejecuta en un entorno aislado de solo lectura.
- Validación de definiciones de métricas: al exigir que la consulta respete una definición concreta (p. ej., "pasó eventualmente" frente a "pasó a la primera"), sirve para contrastar interpretaciones divergentes antes de fijar un KPI.
- Automatización de consultas recurrentes en pipelines de evaluación: el adaptador puede integrarse como paso de generación de SQL en un pipeline que ejecute las consultas contra fixtures sintéticos con límites de recursos.
- Docencia y experimentación con PEFT: por su tamaño reducido (0,8 GB) y su receta reproducible (192 ejemplos, un epoch, semilla fija), es un caso práctico para estudiar el efecto del post-entrenamiento LoRA sobre un modelo de 30B.

## Benchmarks y rendimiento

| Evaluación | Base Glimmer | Adaptador |
|---|---|---|
| Pares de desarrollo originales (16) | 4 resueltos | 14 resueltos |
| Pares retenidos (24) | 4 resueltos | 14 resueltos |
| Respuestas ejecutables pero incorrectas (de 48) | 24 | 12 |
| Preguntas de enrutamiento con ejemplos (10 pares) | 9 resueltos | 5 resueltos |
| Peticiones modificadas hasta 8.192 tokens, respuesta libre (32) | 29 correctas | 13 correctas |
| ARC-Easy (32 preguntas) | 32 correctas | 32 correctas |

Notas: una nueva ejecución de entrenamiento con la misma semilla resolvió 11 pares; recargar el adaptador guardado reprodujo todas las predicciones SQL originales. En tres semillas de entrenamiento emparejadas, el entrenamiento emparejado ganó dos veces y empató una. Las semillas de evaluación greedy 41, 42 y 43 dieron predicciones idénticas. El autor advierte que son mediciones repetidas sobre un mismo cuestionario y que el chequeo con ARC-Easy no permite establecer paridad de razonamiento general.

## Requisitos de hardware

- El adaptador ocupa 0,8 GB, pero la inferencia requiere cargar el modelo base Muse-Glimmer-30B completo; la VRAM depende del base y de su cuantización, dato no disponible en la información proporcionada.
- GPU recomendadas: no disponible de forma específica; por el tamaño del base (30B) se necesitan GPU de数据中心 con suficiente memoria (A100, H100) o configuraciones multi-GPU, salvo que se cuantice el base.
- Viabilidad en GPU de consumo: no confirmada; un base de 30B en cuantización agresiva podría caber en GPUs de 24 GB, pero no hay datos publicados para este adaptador.
- Opciones de despliegue: PEFT con el script de predicción del repositorio de la competición (plantilla de chat fijada y decodificación greedy); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Metric Twins SQL Glimmer 30B (este) | Adaptador LoRA sobre base 30B | no disponible | SQL sobre esquema para métricas de agentes | Apache 2.0 | Hugging Face |
| Muse-Glimmer-30B (base) | 30B | no disponible | Propósito general | no disponible | Hugging Face |
| Alternativas especializadas en text-to-SQL | no disponible | no disponible | Generación de SQL | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la única comparación documentada es contra el propio modelo base.

## Limitaciones y advertencias

- Los logs de entrenamiento y evaluación son sintéticos; el ejercicio no permite clasificar herramientas de programación reales.
- Una consulta SQL válida puede contar silenciosamente el identificador equivocado u omitir intentos fallidos; es imprescindible revisar la definición de la métrica.
- Ejecutar el SQL generado solo en un entorno aislado de solo lectura con límites de recursos.
- Degradación en tareas fuera del dominio: en enrutamiento con ejemplos baja de 9/10 a 5/10, y en peticiones modificadas de hasta 8.192 tokens con respuesta libre baja de 29/32 a 13/32.
- Entrenado con solo 192 ejemplos y un epoch; los resultados varían según la semilla (11 frente a 14 pares resueltos en una repetición).
- Solo inglés; no se declaran otros idiomas.
- No se documentan sesgos específicos, pero al ser un ajuste sobre datos sintéticos de un dominio acotado, la generalización es limitada.
- Licencia Apache 2.0 para el adaptador; el uso comercial del modelo base depende de su propia licencia, no especificada aquí.
- No hay datos publicados de cuantización, latencia ni despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/morganlinton/metric-twins-sql-glimmer-30b
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B (referencia indicada en la model card)
- Repositorio de la competición (script de predicción `competition/metric_twins/muse/predict.py`): no disponible como URL en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada
