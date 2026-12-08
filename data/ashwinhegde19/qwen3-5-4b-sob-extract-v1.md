# ashwinhegde19/qwen3.5-4b-sob-extract-v1

## Resumen

`qwen3.5-4b-sob-extract-v1` es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario ashwinhegde19. Su proposito concreto es la extraccion de informacion estructurada: recibe un contexto largo (documentos, salida de OCR, transcripciones), una pregunta y un JSON Schema, y devuelve un objeto JSON que cumple estrictamente dicho esquema. El modelo esta entrenado y evaluado sobre el Structured Output Benchmark (SOB) de InterfazeAI.

Se trata de un modelo decoder-only de tipo causal con arquitectura hibrida Gated DeltaNet, aproximadamente 4.200 millones de parametros en bf16, solo texto. Hereda la ventana de contexto de 262K tokens del modelo base, aunque los ejemplos de entrenamiento no superaron los 32K tokens. El ajuste LoRA (r=64) fue fusionado en los pesos base, por lo que el repositorio contiene un modelo bf16 listo para servir con vLLM o Transformers.

Su relevancia radica en que aborda un problema muy especifico de produccion —la generacion de JSON fiable y fiel al contexto— con metricas declaradas muy altas en tasa de JSON valido (0,998) y cobertura de estructura (0,991), manteniendo una precision de valores del 0,855. No esta pensado para chat abierto, razonamiento general ni generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only causal LM, hibrida Gated DeltaNet (segun model card) |
| Parametros totales | 4.205.751.296 (aprox. 4,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262K tokens heredados del base; entrenamiento hasta ~32K |
| Tipos de cuantizacion | No disponible (repo en bf16; el base admite cuantizaciones habituales, no confirmado para este ajuste) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado bf16) + adaptador LoRA en `lora_adapter/checkpoint-1226/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer causal decoder-only con arquitectura hibrida Gated DeltaNet segun la model card. Sobre esa base se aplico un ajuste fino supervisado (SFT) con LoRA de rango 64, cuyos pesos fueron posteriormente fusionados en el modelo base. El resultado es un unico checkpoint bf16 sin adaptadores separados, aunque el repositorio conserva el adaptador junto con estado de optimizador, scheduler y RNG para reanudar entrenamiento.

Todos los datos de entrenamiento proceden del dataset interfaze-ai/sob. El modelo se entrena y evalua con el formato de prompt propio de SOB: un system prompt fijo, seguido del contexto, la pregunta y el esquema JSON. La model card indica que el modo de razonamiento (thinking) esta desactivado por defecto mediante la plantilla de chat (`enable_thinking=false` salvo que se active explicitamente). No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; la informacion disponible solo confirma SFT con LoRA.

## Capacidades

- Extraccion de valores desde texto largo hacia JSON conforme a un JSON Schema proporcionado por el llamante.
- Generacion de JSON estricto: sin markdown, sin texto adicional, sin prefijos ni sufijos, segun las reglas del system prompt de SOB.
- Manejo de campos desconocidos devolviendo `null` en lugar de inventar valores (faithfulness).
- Cumplimiento de tipos de datos y campos requeridos del esquema (type safety y structure coverage).
- Procesamiento de contextos largos (documentos, OCR, transcripciones) gracias a la ventana heredada de 262K tokens.
- Modo thinking desactivado por defecto; no orientado a razonamiento abierto ni a chat conversacional general.
- Capacidades multilingues limitadas al ingles segun la model card.
- No dispone de capacidades de vision, audio ni tool calling declaradas.

## Casos de uso

- Extraccion de datos de facturas y documentos financieros: dado el texto de una factura (o su OCR) y un esquema con campos como emisor, CIF, importe y fecha, el modelo devuelve el JSON poblado, con `null` cuando un campo no aparece en el contexto.
- Procesamiento de transcripciones de reuniones: a partir de una transcripcion larga y un esquema de acciones, decisiones y responsables, se obtiene una estructura JSON lista para insertar en un CRM o gestor de tareas.
- Enriquecimiento de registros en pipelines ETL: el modelo actua como paso de normalizacion que transforma texto libre en filas estructuradas conformes a un esquema fijo, con alta tasa de JSON valido (0,998) que reduce reintentos en produccion.
- Extraccion de entidades de contratos legales: con contexto de hasta decenas de miles de tokens, se pueden procesar clausulas extensas y extraer partes, fechas, importes y condiciones a un esquema predefinido.
- Digitalizacion de formularios y documentos escaneados: combinado con un motor de OCR, convierte la salida textual en campos estructurados, usando `null` para campos ausentes y evitando alucinaciones segun la metrica de faithfulness (0,901).
- Automatizacion de ingestion de curriculos: dado el texto de un CV y un esquema de candidato (nombre, experiencia, formacion, habilidades), se genera el JSON para alimentar un ATS.
- Servicio interno de extraccion via API compatible con OpenAI: desplegado con vLLM y `--served-model-name`, se expone como endpoint que recibe contexto, pregunta y esquema, integrándose en flujos existentes sin cambios de cliente.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de texto de SOB (5.000 registros), ejecutados con el runner y `evaluate.py` de InterfazeAI/sob (commit da785a8). Metricas ponderadas por dificultad; `verified: false`.

| Metrica | Valor |
|---|---|
| Overall (text only, weighted) | 0,899 |
| Value accuracy (weighted) | 0,855 |
| Faithfulness (weighted) | 0,901 |
| JSON pass rate (weighted) | 0,998 |
| Path recall (weighted) | 0,991 |
| Structure coverage (weighted) | 0,991 |
| Type safety (weighted) | 0,998 |
| Perfect response rate (weighted) | 0,561 |

Nota de correccion del 8 de diciembre de 2026 recogida en la model card: SOB repite algunos registros entre splits, por lo que 13 de los 5.000 registros de test y 35 de los 500 de validacion estaban tambien en los datos de entrenamiento. Sin ellos, la precision de valores en test es 0,854 en lugar de 0,855. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8,5-9 GB solo para pesos (4,2B parametros x 2 bytes), mas overhead de KV cache y activaciones; con contexto largo la KV cache crece de forma significativa.
- Para servir con contexto completo de 262K tokens se requiere memoria adicional considerable; la model card sugiere `--max-model-len 65536` como punto de partida razonable.
- GPU recomendadas: A100 (40/80 GB) o H100 para contextos muy largos y mayor throughput; L40S o RTX 6000 Ada como alternativas de 48 GB.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 para contextos moderados; en GPUs de 16 GB seria necesario cuantizar, aunque no se documentan cuantizaciones oficiales para este ajuste.
- Despliegue recomendado: vLLM 0.34 o superior con Transformers 5.x (la model card advierte de problemas con versiones anteriores). Compatible con endpoints estilo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-4b-sob-extract-v1 | ~4,2B | 262K (entrenado ~32K) | Extraccion JSON segun esquema (SOB) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4,2B | 262K | LM general, chat, razonamiento | Apache-2.0 | Hugging Face |
| Alternativas especializadas en structured output de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion directa con otros ajustes especificos de structured output no esta disponible en la informacion proporcionada. Frente al modelo base, este ajuste sacrifica capacidades generales de chat y razonamiento a cambio de mayor fiabilidad en la generacion de JSON conforme a esquema.

## Limitaciones y advertencias

- El modelo solo esta ajustado para extraccion JSON en formato SOB; no es adecuado para chat abierto, razonamiento general ni generacion de codigo.
- Idioma limitado al ingles segun la model card; el rendimiento en castellano u otros idiomas no esta evaluado.
- Riesgo de alucinacion mitigado pero no eliminado: la precision de valores es 0,855 y la tasa de respuesta perfecta solo 0,561, lo que implica que una parte relevante de respuestas contiene algun error aunque el JSON sea valido.
- Contaminacion parcial reconocida por el autor: 13 registros de test y 35 de validacion estaban en entrenamiento; las metricas corregidas apenas cambian (0,854 frente a 0,855 en value accuracy), pero conviene tenerlo en cuenta al interpretar los resultados.
- Las metricas declaradas no estan verificadas (`verified: false`); proceden del propio autor.
- Requiere versiones recientes de vLLM (0.34+) y Transformers (5.x); versiones anteriores pueden fallar segun la model card.
- El modo thinking esta desactivado por defecto; activarlo no forma parte del entrenamiento y puede degradar la adherencia al formato JSON.
- Aunque la licencia es Apache-2.0 y permite uso comercial, se recomienda validar el comportamiento en el dominio propio antes de desplegar en produccion, dado el caracter especifico del ajuste.
- El repositorio ocupa 10 GB (modelo fusionado bf16 mas adaptador y estados de entrenamiento), lo que puede ser relevante para almacenamiento y distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwinhegde19/qwen3.5-4b-sob-extract-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Repositorio de entrenamiento y evaluacion del autor: https://github.com/Ashwinhegde19/qwen3.5-4b-sob-extract
- Runner y evaluacion de SOB (InterfazeAI): https://github.com/InterfazeAI/sob
