# heartandkarma/sql-metric-auditor-1.5b-GGUF

## Resumen

sql-metric-auditor-1.5b es un modelo especializado de auditoría de correctitud de métricas SQL, desarrollado por el usuario heartandkarma y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un fine-tuning mediante LoRA del modelo base Qwen2.5-1.5B-Instruct, orientado a detectar un fallo silencioso muy común en entornos de business intelligence: consultas SQL que se ejecutan sin error y devuelven cifras, pero que calculan la métrica de forma incorrecta. El modelo recibe el DDL del almacén de datos, una nota de granularidad de la métrica, la pregunta de negocio y una consulta candidata, y devuelve JSON estricto identificando el defecto.

El modelo se centra en dos modos de fallo que explican buena parte de la deriva de métricas en producción: el fan-out por join (`join_fanout_double_count`), que multiplica filas de la tabla de hechos al unir una tabla hija por debajo de la granularidad, y la ausencia de filtro de ámbito o ventana temporal (`missing_required_scope_or_window_bug`), que agrega filas fuera del segmento solicitado. Es relevante porque aborda una tarea de clasificación estructurada muy concreta con un modelo pequeño que puede ejecutarse en CPU, lo que facilita su integración en pipelines de validación de analítica sin depender de infraestructura de GPU.

El modelo se distribuye en formato GGUF con dos cuantizaciones (Q4_K_M y Q8_0), es compatible con llama.cpp y Ollama, y está pensado exclusivamente para inglés. Su tamaño de 1.5B parámetros y su entrenamiento breve (207 pasos, 4,1 minutos en una A100) lo sitúan como una herramienta de nicho para equipos de analytics engineering más que como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-1.5B-Instruct), fine-tuning LoRA |
| Parametros totales | 1.5B (según nombre del modelo y base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos de la model card con `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (986 MB), Q8_0 (1647 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se fusionó a bf16 antes de cuantizar |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5, y se adapta mediante LoRA con fine-tuning supervisado durante 3 épocas sobre 1094 filas de entrenamiento con garantía de cero fuga (zero-leakage) respecto al conjunto de evaluación. El entrenamiento completo constó de 207 pasos, con una duración de 4,1 minutos en una única NVIDIA A100 y una pérdida final de 0,1574. Tras el entrenamiento, los pesos LoRA se fusionaron al modelo base en bf16 y posteriormente se cuantizaron a GGUF en dos variantes.

La tarea se formula como clasificación de texto estructurada: el prompt se construye con dos turnos de chat (system y user) y el turno de usuario incluye cinco campos fijos: `### Dialect`, `### Schema DDL`, `### Metric grain / cardinality`, `### Business question` y `### Candidate SQL`. La salida esperada es JSON estricto conforme al esquema SQLMetricBench v1.0 (JSON Schema 2020-12) incluido en el repositorio. La model card declara una fidelidad de cuantización Q4_K_M frente a f16 fusionado medida con llama.cpp real, aunque no se detallan los valores numéricos de esa comparación en el texto proporcionado.

## Capacidades

- Auditoría de correctitud de métricas SQL: clasifica una consulta candidata como correcta o defectuosa y, en caso de defecto, identifica el tipo.
- Detección de fan-out por join (`join_fanout_double_count`): identifica uniones con tablas hijas por debajo de la granularidad de la tabla de hechos que inflan agregados.
- Detección de ámbito o ventana faltante (`missing_required_scope_or_window_bug`): detecta la ausencia de filtros de tenant o de rango de fechas.
- Salida JSON estricta: la model card declara un 100% de JSON válido según esquema en el conjunto de evaluación.
- Soporte de dialectos SQL: el prompt incluye un campo de dialecto (el ejemplo usa PostgreSQL); no se especifica la lista completa de dialectos soportados.
- Ejecución en CPU mediante llama.cpp y Ollama, además de servidor compatible con la API de chat completions de OpenAI (`llama-server`).
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Validación previa a producción de consultas de BI: integrar el modelo en un paso de CI/CD que, ante cada nueva consulta de métrica, compruebe el DDL, la nota de granularidad y la pregunta de negocio, y bloquee el despliegue si el veredicto es defectuoso. Su formato JSON estricto facilita el parseo automático.
- Revisión de dashboards existentes: ejecutar el auditor sobre el catálogo de consultas de un almacén de datos para detectar métricas con fan-out por join o sin filtro de tenant, priorizando las correcciones por impacto.
- Guardrail en asistentes text-to-SQL: colocar el modelo como verificador posterior a la generación de una consulta por un LLM mayor, de modo que las consultas con defectos de granularidad o de ámbito se rechacen antes de ejecutarse.
- Auditoría de migraciones de dialecto: al traducir consultas entre motores SQL, comprobar que la semántica de agregación y los filtros de ventana se preservan, usando el campo de dialecto del prompt.
- Formación y revisión de analistas: generar pares de consultas correctas y defectuosas con su diagnóstico para materiales de formación sobre granularidad de métricas y fan-out.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con la cuantización Q4_K_M (986 MB), puede correr en servidores de integración continua o en estaciones de trabajo de analistas sin acelerador dedicado.
- Monitorización de calidad de datos en pipelines: usar el servidor compatible con la API de chat completions para incorporar la auditoría como servicio interno invocado por orquestadores de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente), sobre 200 filas retenidas de SQLMetricBench:

| Metrica | Modelo ajustado | Base Qwen2.5-1.5B-Instruct |
|---|---|---|
| Exact verdict accuracy (pass/fail) | 99,0% | 47,0% |
| Verdict macro-F1 | 0,9889 | 0,3652 |
| Defect-type accuracy (3 clases) | 99,0% | 0,0% |
| Defect-type macro-F1 | 0,9899 | 0,0000 |
| Falso "pass" en consultas defectuosas | 1,5% | 29,5% |
| JSON válido según esquema | 100,0% | no disponible |

No se han publicado en la información disponible resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; en GPU, la cuantización Q4_K_M (986 MB) y Q8_0 (1647 MB) dejan un consumo de memoria moderado, aunque la model card no publica cifras de VRAM medidas.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer con suficiente memoria libre para el archivo GGUF y el contexto de 4096 tokens debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en tarjetas con 4 GB o más de memoria, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (mediante Modelfile) y endpoints compatibles con la API de chat completions de OpenAI.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento (4,1 minutos en una A100), no métricas de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de auditoría de correctitud de métricas SQL en la documentación proporcionada. Como referencia del modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| sql-metric-auditor-1.5b | 1.5B | 4096 | Auditoría de métricas SQL | Apache-2.0 | GGUF |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | 32768 (según ficha del base) | Propósito general | Apache-2.0 | safetensors, GGUF |
| Alternativas especializadas en text-to-SQL | no disponible | no disponible | Generación de SQL | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización estrecha: el modelo solo cubre dos tipos de defecto (fan-out por join y ámbito/ventana faltante); no detecta otros errores de SQL como semántica incorrecta de agregados, errores de sintaxis o uniones erróneas no relacionadas con la granularidad.
- Idioma: solo inglés; las preguntas de negocio y notas de granularidad en otros idiomas pueden degradar el rendimiento.
- Contexto limitado: los ejemplos usan 4096 tokens; esquemas DDL y consultas largas pueden exceder la ventana y truncarse.
- Resultados no verificados: las métricas del 99% proceden del propio autor y del conjunto de evaluación del propio autor; no hay validación independiente ni comparación con benchmarks estándar.
- Riesgo de alucinación en la clasificación: aunque declara un 1,5% de falsos "pass" en consultas defectuosas, un falso positivo puede bloquear consultas correctas en un pipeline automatizado; conviene usar el modelo como señal, no como única barrera.
- Sesgos: no se documentan análisis de sesgo; al ser un fine-tuning sobre un dataset propio y pequeño (1094 filas), puede reflejar los sesgos de ese conjunto.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heartandkarma/sql-metric-auditor-1.5b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de evaluación: https://huggingface.co/datasets/heartandkarma/sql-metric-correctness-eval-200-sample
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
