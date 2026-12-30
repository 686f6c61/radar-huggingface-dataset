# ambitionmagician/drbrentallenjensen-champion-base-tool-use-3b

## Resumen

Champion Tool Use 3B es un ajuste de SmolLM3-3B-Base de HuggingFaceTB, publicado por el investigador independiente Brent Allen Jensen (Radical Blueprinting Research) bajo el identificador `ambitionmagician/drbrentallenjensen-champion-base-tool-use-3b`. Está especializado en una tarea acotada: interpretar una petición del usuario, emitir una llamada a herramienta como JSON estricto dentro de etiquetas de tipo `tool_call` y responder después estrictamente a partir del resultado devuelto por la herramienta.

El artefacto distribuido es un único fichero GGUF cuantizado en Q4_K_M de 1,92 GB, lo que permite ejecutarlo completamente en local con Ollama o cualquier runner compatible con llama.cpp sin conexión a red. El autor informa de una mejora en un examen retenido de n=160 casos: la base pasa de 0,13125 a 0,5 tras el ajuste (delta +0,36875), con una tasa de JSON válido del 98,125 %.

Su relevancia práctica radica en el nicho: modelos de 3.000 millones de parámetros con soporte fiable de tool calling y despliegue offline en hardware modesto, útiles para agentes ligeros, automatizaciones locales y pipelines donde no es viable llamar a una API externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM3-3B-Base; no se detalla en la model card) |
| Parametros totales | 3.075.098.624 (3,075 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (formato GGUF); no se listan otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tamano del repositorio: 1,9 GB; quantizado Q4_K_M de 1,92 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste (fine-tuning) sobre `HuggingFaceTB/SmolLM3-3B-Base`, por lo que la arquitectura de red subyacente es la de SmolLM3-3B. La model card no documenta detalles de capas, mecanismos de atención, dimensiones del modelo ni datos de entrenamiento del ajuste (número de tokens, composición del dataset, uso de RLHF o DPO). Tampoco hay información sobre el proceso de cuantización más allá del resultado: un fichero GGUF Q4_K_M de 1,92 GB.

La innovación declarada es de tipo conductual más que arquitectónica: un formato de prompt explícito con marcadores tipo `|system|`, `|user|` y `|assistant|` que instruye al modelo a emitir llamadas a herramienta como JSON exacto dentro de etiquetas de tipo `tool_call`, no inventar resultados de herramienta, no ejecutar acciones destructivas y fundamentar la respuesta final en los datos devueltos. El autor publica una única métrica de evaluación propia denominada "held-out exam": base 0,13125 frente a ajustado 0,5 (delta +0,36875, n=160, tasa de JSON válido 98,125 %).

## Capacidades

- Generación de texto e interpretación de peticiones en inglés.
- Soporte de tool calling / function calling mediante salida JSON estructurada en etiquetas de tipo `tool_call`.
- Flujo de dos pasos: emisión de la llamada y respuesta posterior basada en el resultado de la herramienta.
- Integración en agentes simples con razonamiento multipaso acotado (el autor recomienda prompts y salidas de herramienta compactos).
- Capacidad multilingüe limitada: solo se declara inglés.
- Ejecución completamente offline en runners compatibles con llama.cpp y Ollama.
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito adicional.

## Casos de uso

- Atención al cliente local: el modelo cierra el ciclo petición, lookup a base de datos mediante llamada JSON y respuesta fundamentada en el resultado. Adecuado porque el host controla qué se ejecuta y el modelo solo emite la llamada.
- Automatización de consultas a APIs internas: el sistema intercepta el JSON de la etiqueta de tipo `tool_call`, ejecuta la petición HTTP y devuelve el resultado al modelo para redactar la respuesta en lenguaje natural.
- Asistentes de consulta meteorológica, de inventario o de estado de pedidos: dominios de herramienta única con salidas cortas, exactamente el escenario de tamaño de prompt que el autor recomienda.
- Prototipado de agentes offline en entornos air-gapped: al caber en 1,92 GB en GGUF Q4_K_M, se ejecuta sin conectividad en estaciones de trabajo modestas.
- Orquestación de herramientas de solo lectura en pipelines internos: el modelo puede encadenar la emisión de una llamada y la redacción de la respuesta final sin exponer datos a terceros.
- Enrutado ligero de peticiones a herramientas seleccionadas: clasificar la petición y emitir el nombre y argumentos de la herramienta adecuada como cálculo previo a una ejecución supervisada.
- Pruebas de humo de infraestructura de tool calling: validar muestreadores, plantillas de chat y runners compatibles con llama.cpp con un modelo de huella reducida antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica documentada por el autor es el "held-out exam" propio:

| Evaluacion | Modelo base | Modelo ajustado | Delta | n | JSON valido | Veredicto |
|---|---|---|---|---|---|---|
| Held-out exam (autor) | 0,13125 | 0,5 | +0,36875 | 160 | 0,98125 | PASS |

No hay datos de MMLU, HumanEval, GSM8K ni de comparativas contra otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: alrededor de 2 GB para el fichero GGUF Q4_K_M (1,92 GB) más la sobrecarga de contexto y el KV cache; el tamaño exacto depende de la ventana configurada, que no está documentada.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM, como una RTX 3050 8 GB, RTX 3060, RTX 4060, RTX 4090, o incluso en inferencia parcialmente en CPU.
- GPU de datacenter: no las necesita; A100 o H100 son enormemente sobredimensionadas para un modelo de 3B quantizado a Q4_K_M.
- Opciones de despliegue: Ollama (comando de lanzamiento publicado por el autor), llama.cpp y cualquier runner compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| ambitionmagician/drbrentallenjensen-champion-base-tool-use-3b | 3,075B | No disponible | Apache-2.0 | GGUF Q4_K_M publicado (308 descargas, 0 likes) | Ajuste de SmolLM3-3B-Base orientado a tool calling |
| HuggingFaceTB/SmolLM3-3B-Base | 3B | No disponible en la informacion | No disponible en la informacion | Modelo base en Hugging Face | Es el modelo de partida; el held-out exam del autor lo sitúa en 0,13125 frente a 0,5 del ajuste |
| Alternativas de tool calling de tamano similar | No disponible | No disponible | No disponible | No disponible | No hay datos en la información proporcionada para comparar directamente |

## Limitaciones y advertencias

- Solo inglés: el campo `language` del repositorio declara únicamente `en`.
- Tasa de JSON válido del 98,125 % en el examen del autor: aproximadamente 1 de cada 53 llamadas en ese conjunto no produjo JSON válido, por lo que el host debe validar y gestionar errores de parseo.
- Rendimiento absoluto bajo incluso tras el ajuste: puntuación de 0,5 sobre 1 en el examen del autor. El propio autor advierte que "es un modelo pequeño y puede equivocarse".
- Riesgo de alucinación: la model card instruye explícitamente no inventar resultados de herramienta y fundamentar la respuesta en los datos devueltos, señal de que el comportamiento puede desviarse si no se respeta el prompt.
- El modelo solo emite llamadas; la ejecución corresponde al código anfitrión. Cualquier acción destructiva debe quedar tras aprobación humana o una lista blanca estricta.
- Sin contexto máximo documentado: el límite efectivo de la ventana debe verificarse empíricamente antes de asignar contexto largo.
- Prompts y salidas de herramienta deben mantenerse compactos, según recomendación del autor.
- Antes de ponerlo en producción hay que verificar cualquier dato crítico y probarlo contra el entorno propio.
- El repositorio no presenta ningún "like" y solo 308 descargas: no hay validación de la comunidad ni resultados reproducidos por terceros.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales más allá de las condiciones estándar de la propia licencia, incluyendo obligaciones de conservación de avisos.
- El README promociona un enlace de Gumroad del autor para kits de pago; ese material no forma parte del artefacto Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/ambitionmagician/drbrentallenjensen-champion-base-tool-use-3b
- Ollama: https://ollama.com/ambitionmagician/drbrentallenjensen-champion-base-tool-use-3b
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Tienda del autor (material adicional de pago): https://drbrentallenjensen.gumroad.com
