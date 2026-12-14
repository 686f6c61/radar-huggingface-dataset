# Myric/apex-quant-benchmarks

## Resumen

APEX quant benchmarks es un repositorio de resultados de evaluación, no un modelo de lenguaje. Lo publica el usuario Myric en Hugging Face y recoge las mediciones de una suite privada de 42 tareas de programación agéntica aplicada sobre modelos GGUF cuantizados por el mismo autor. Cada fila de la tabla corresponde a una ejecución completa de las cuatro suites, servida localmente mediante `llama-server` y conducida por el bucle real de uso de herramientas de OpenCode (bash, read, write, edit) contra el fichero `PROMPT.md` de cada tarea.

El interés del artefacto es metodológico: la corrección del código se verifica ejecutando `pytest test_solution.py` de forma limpia, sin confiar en el autoinforme del modelo, y la puntuación es de crédito parcial (fracción de ítems pytest superados, acumulada por suite). Las suites cubren un escalón algorítmico general de 25 tareas, 5 tareas de reparación y extensión de código existente, 9 tareas de frontera (regex, btree, SQL, CRDT, limitadores de tasa, transacciones) y 3 tareas de reparación multiarchivo al estilo SWE-bench.

La relevancia actual está en que el autor mide capacidad bajo un presupuesto de tiempo real sobre hardware concreto (NVIDIA GB10 con ~119 GiB de memoria unificada y una estación con RTX 4060 de 16 GB), y separa explícitamente los fallos por respuesta incorrecta de los "void" por timeout o truncamiento. Con 74 ejecuciones completas registradas, mediana de 1,8 h y p90 de 4,9 h por ejecución, el conjunto responde a la pregunta de despliegue local más que a la de capacidad abstracta. El repositorio no contiene pesos: ocupa 0,0 GB y los cuantizados viven en repositorios `Myric/*-APEX-GGUF` separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de benchmarks; los modelos evaluados son de tipo MoE y densos, según los tags, sin detalle por fila) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 262.144 tokens en las ejecuciones (contexto autodimensionado al mayor que cabe, con tope de 262.144) |
| Tipos de cuantizacion | GGUF (los modelos evaluados son cuantizaciones GGUF producidas por el autor; no se detallan los niveles concretos) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | no aplica (el repositorio no contiene pesos; los modelos evaluados se distribuyen en GGUF) |

## Arquitectura y entrenamiento

No aplica en sentido estricto: este repositorio documenta un arnés de evaluación, no un proceso de entrenamiento. La arquitectura relevante es la del banco de pruebas. Cada ejecución sirve el modelo GGUF a través de `llama-server` con `--parallel 1` para evitar la compartición de un pool KV entre peticiones concurrentes de OpenCode, con compactación de contexto desactivada, contexto autodimensionado hasta 262.144 tokens, tope de salida por familia por encima del peor caso de razonamiento, límite de 3.600 s de reloj por tarea y muestreo a la temperatura y top-p recomendados en la model card de cada modelo.

La suite se organiza en cuatro niveles: `opencode_tasks` (25 tareas de escalera algorítmica general: estructuras de datos, grafos, programación dinámica, streams), `opencode_tasks_hard` (5 tareas de corrección y extensión de una base de código existente), `opencode_tasks_frontier` (9 tareas de frontera: regex, btree, SQL, CRDT, limitadores de tasa, transacciones) y `opencode_tasks_tier4a` (3 tareas de reparación multiarchivo in situ, estilo SWE-bench). La calificación ejecuta el `pytest` propio de cada tarea de forma fresca y acumula crédito parcial por suite. El autor advierte que siete de las nueve tareas de frontera pueden alternar resultado entre repeticiones idénticas y que la dispersión de tokens dentro de un mismo brazo llega a dos dígitos porcentuales, por lo que la tabla muestra la mejor ejecución por fila y la columna de repeticiones da el rango total.

## Capacidades

- Evaluación de modelos GGUF en un bucle agéntico real con uso de herramientas (bash, read, write, edit) sobre codebases, no en completado único.
- Medición de corrección verificable mediante ejecución de pytest, con crédito parcial por ítem de test superado.
- Registro de tokens de salida por tarea válida (`Tok/task`), útil para comparar verbosidad a igualdad de puntuación.
- Tres métricas de rendimiento derivadas de los tiempos de `llama.cpp`: prefill (tokens de prompt por milisegundo), decode medida por el arnés (incluye tiempo de llamadas a herramientas) y eficiencia extremo a extremo (tokens de salida por segundo de reloj, incluyendo prefill, ejecución de herramientas, calificación pytest e inactividad).
- Separación explícita entre tareas falladas y tareas anuladas (timeout, truncamiento por tope de salida o falta de completado), con columna `Valid = 42 − void`.
- Ejecución sobre dos plataformas documentadas: NVIDIA GB10 (clase DGX Spark, ~119 GiB de memoria unificada) y una estación de 2013 con doble Xeon, 128 GB de DDR3 y una RTX 4060 de 16 GB.
- No incluye capacidades de visión, audio ni multilingüismo: el idioma declarado es únicamente inglés.

## Casos de uso

- Selección de cuantización GGUF para despliegue local: comparar, a igualdad de modelo base, qué nivel de cuantización mantiene la puntuación en las suites general y de frontera antes de comprometer memoria y velocidad en producción.
- Dimensionado de hardware para agentes de código: usar las columnas de prefill, decode y eficiencia para decidir si una GPU de consumo (RTX 4060 de 16 GB) o una plataforma de memoria unificada (GB10) cumple el presupuesto de latencia de un bucle agéntico real.
- Estimación de coste temporal por tarea: con mediana de 1,8 h y p90 de 4,9 h por ejecución completa de 42 tareas, permite presupuestar colas de evaluación continua o regeneraciones periódicas de un banco interno.
- Diagnóstico de modos de fallo por suite: identificar en qué escalón se cae un modelo (general, hard, frontier o tier4a) para orientar ajustes de prompt, de contexto o de política de herramientas en lugar de atribuir el fallo a capacidad bruta.
- Auditoría de verbosidad y coste de razonamiento: la columna `Tok/task` a igualdad de puntuación sirve para elegir entre dos modelos que saturan la suite el que genere menos tokens y, por tanto, menos tiempo de decode y menor coste por tarea.
- Validación de cambios en el arnés o en el servidor de inferencia: al fijar `--parallel 1`, compactación desactivada y contexto autodimensionado, el conjunto sirve como referencia reproducible para detectar regresiones al actualizar `llama.cpp` o el propio arnés.
- Evaluación de modelos pequeños en el límite de tiempo: la fila Spark-X2.5-4B en BF16, con 10 anulaciones y 14,5 h de ejecución, documenta el caso de un modelo que agota el presupuesto de 12 h y resulta inutilizable en esa plataforma, información directamente aplicable a decisiones de despliegue en el borde.

## Benchmarks y rendimiento

La información proporcionada incluye la estructura de la tabla de resultados y las métricas, pero no los valores numéricos por fila salvo los agregados de tiempo y los ejemplos citados en el texto. Se recogen aquí únicamente los datos explícitos:

| Metrica | Valor |
|---|---|
| Tareas por ejecución completa | 42 (25 general + 5 hard + 9 frontier + 3 tier4a) |
| Ejecuciones completas registradas | 74 |
| Duracion mediana por ejecucion (GB10) | 1,8 h |
| Duracion p90 por ejecucion (GB10) | 4,9 h |
| Duracion maxima observada | 14,5 h (Spark-X2.5-4B BF16, 10 anulaciones) |
| Presupuesto externo por ejecucion | 12 h |
| Limite de reloj por tarea | 3.600 s |
| Tope de contexto | 262.144 tokens |
| Reproducibilidad de tareas frontier | 7 de 9 pueden alternar resultado entre repeticiones idénticas |
| Dispersión de tokens intra-brazo | hasta dos dígitos porcentuales |
| Tasa decode corta vs. medida por el arnés | 41,5 vs. 35,0 (build APEX medida) |
| Ejemplo de fila citada | Spark-X2.6-4B: 39/42 bruto, 39/39 valido |

El autor subraya que una puntuación perfecta de 42/42 es el umbral de entrada para comparar, no un hallazgo, y que la medición útil está en qué suite abandona cada modelo y, una vez saturado el pass/fail, en los tokens de salida a igual puntuación. La calidad del código no queda capturada por este arnés.

## Requisitos de hardware

- VRAM estimada: no disponible por modelo en la información proporcionada; las ejecuciones se realizaron sobre memoria unificada de ~119 GiB (GB10) y sobre una RTX 4060 de 16 GB más 128 GB de DDR3 en el sistema Thor.
- GPU documentadas: NVIDIA GB10 (clase DGX Spark) y RTX 4060 de 16 GB. No se mencionan A100 ni H100 en las mediciones.
- Cabe en GPU de consumo: sí, al menos en una RTX 4060 de 16 GB para los modelos evaluados en esa plataforma, con la salvedad de que el sistema Thor recurre a memoria del sistema DDR3.
- Despliegue: `llama-server` de `llama.cpp` con `--parallel 1`, compactación de contexto desactivada y contexto autodimensionado hasta 262.144 tokens. El arnés cliente es OpenCode.
- Latencia y throughput: la tasa decode medida por el arnés en la build APEX es 35,0 frente a 41,5 de una medición de contexto corto con `llama-bench`, diferencia atribuida a la inclusión del tiempo de llamadas a herramientas y a las longitudes de contexto reales de la suite. El tiempo de reloj por ejecución completa es de 1,8 h de mediana y 4,9 h en el percentil 90 sobre GB10.

## Comparativa con modelos similares

No disponible. El repositorio es un informe de evaluación y no identifica de forma completa los modelos comparados ni sus especificaciones; la información proporcionada solo cita nominalmente la fila Spark-X2.6-4B y Spark-X2.5-4B en BF16, sin parámetros, contexto ni licencia de cada uno. Como referencia de categoría, el propio conjunto se posiciona frente a arneses de codificación agéntica como SWE-bench (mencionado por el estilo de las tareas tier4a), pero no se aportan cifras comparativas cruzadas.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos, no se puede desplegar y no debe citarse como si lo fuera. El tamaño del repositorio es 0,0 GB.
- El arnés es privado; la suite de 42 tareas no es reproducible externamente a partir de este repositorio, lo que limita la verificación independiente.
- La tabla muestra la mejor ejecución por fila, no la media; una fila con una sola repetición es un punto de datos, no un suelo de ruido.
- Siete de las nueve tareas de frontera pueden alternar resultado entre repeticiones idénticas, y la dispersión de tokens dentro de un brazo llega a dos dígitos porcentuales: las diferencias pequeñas entre filas no son concluyentes.
- Los tokens solo son comparables dentro de un mismo modelo, nunca entre modelos de escala distinta.
- Las anulaciones no son fallos ni evidencia de capacidad: un modelo que anula tareas de frontera no ha demostrado que pueda resolverlas bajo el presupuesto, y un 100 % de validez sobre un denominador reducido no equivale a un 42/42 limpio.
- El tiempo de reloj solo es comparable dentro de una misma máquina; las cifras de GB10 y Thor no son intercambiables.
- La medición refleja capacidad bajo el presupuesto de tiempo de esta GB10, no capacidad abstracta: un modelo más capaz pero más lento podría subir en hardware más rápido o con más presupuesto.
- La calidad del código no queda capturada por el arnés; solo la corrección frente a pytest.
- Idioma limitado al inglés en las tareas y en la documentación.
- Licencia Apache 2.0 sobre el contenido del repositorio; las licencias de los modelos evaluados son independientes y deben consultarse en cada repositorio `Myric/*-APEX-GGUF`.
- Riesgo de alucinación y sesgos de los modelos evaluados: no evaluados por este arnés.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Myric/apex-quant-benchmarks
- Repositorios de cuantizados: `Myric/*-APEX-GGUF` (referenciados en la tabla del repositorio; URL concreta no disponible)
- OpenCode (cliente del bucle agéntico): no disponible en la información proporcionada
- `llama.cpp` / `llama-server`: no disponible en la información proporcionada
- Paper, blog o demo adicionales: no disponible
