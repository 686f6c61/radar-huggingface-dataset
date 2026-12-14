# exaflux/laya-decisions

## Resumen

laya-decisions es un modelo de decisión de tipo clasificador, no generativo, desarrollado por exaflux como fine-tune de convaiinnovations/laya-multilingual (una base mmBERT). Su función es responder preguntas cortas y acotadas sobre un mensaje de usuario, eligiendo entre un conjunto cerrado de opciones o devolviendo sí/no, sin producir texto libre. Se emplea como motor de enrutamiento local en la aplicación de escritorio Axon, que lo ejecuta en la máquina del propio usuario.

El modelo resuelve el problema de clasificar la intención de un mensaje dentro de un asistente conversacional: determinar qué habilidad solicita (presentación, artículo de revisión, informe, resumen, comparación o ninguna), si pide un listado de ficheros, si requiere crear un fichero, si es un seguimiento contestable con la respuesta previa o si necesita búsqueda, entre otras decisiones. Al ser un modelo pequeño (aproximadamente 322 millones de parámetros) y con licencia Apache 2.0, es adecuado para inferencia en local sin depender de servicios externos.

La relevancia actual radica en su enfoque: separar la decisión de enrutamiento del modelo generativo, usando un clasificador multilingüe compacto (diez idiomas) con ventana de 256 tokens. Está entrenado con la herramienta laya-train 0.6.0 y se carga mediante la librería laya 0.6.0 o su port en Rust (axon-laya).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT (base convaiinnovations/laya-multilingual), clasificador de decisión |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de, es, fr, hi, ja, zh, ta, te, kn |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura mmBERT de la base laya-multilingual y se ha afinado como clasificador de decisión multi-etiqueta: cada pregunta (skill, listing, deck, followup, file, report, change) se responde seleccionando entre opciones predefinidas o con un sí/no. Durante el entrenamiento se congeló la tabla de embeddings y se fijó el contexto en 256 tokens, de modo que el estado de entrada es el mensaje seguido del contexto contra el que se lee (el intercambio previo, los títulos de las diapositivas de una presentación o el nombre del documento abierto).

El conjunto de entrenamiento consta de 8.824 filas generadas a partir de plantillas en diez idiomas. No se menciona el uso de RLHF ni DPO, dado que no es un modelo generativo. Las preguntas sobre las que se entrenó están definidas literalmente en el fichero questions.json; una pregunta formulada de otra manera se considera no vista. La temperatura ajustada en la calibración devolvió 1.0, lo que indica que las probabilidades no se recalibraron.

## Capacidades

- Clasificación de intención de mensajes entre un conjunto cerrado de opciones (habilidad solicitada, petición de listado, cambio o nueva presentación, seguimiento, creación de fichero, informe, cambio sobre documento abierto).
- Respuesta sí/no a preguntas acotadas sobre el mensaje.
- Multilingüe en diez idiomas: inglés, alemán, español, francés, hindi, japonés, chino, tamil, telugu y kannada.
- Enrutamiento de decisiones para agentes y asistentes conversacionales, sin generación de texto.
- Integración con la librería laya 0.6.0 (laya.load) y con el port en Rust axon-laya.
- No soporta tool calling ni function calling en el sentido generativo; su salida es una decisión discreta.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Enrutamiento de habilidades en un asistente de escritorio: el modelo decide si el mensaje del usuario pide una presentación, un artículo de revisión, un informe, un resumen, una comparación o ninguna de ellas, permitiendo a la aplicación despachar la tarea al módulo adecuado sin invocar un modelo generativo grande.
- Detección de peticiones de listado de ficheros: clasifica si el usuario pide enumerar los ficheros del proyecto, lo que permite mostrar un listado en lugar de generar texto.
- Gestión de seguimientos conversacionales: determina si un mensaje de seguimiento puede responderse con la respuesta anterior o si requiere una nueva búsqueda, reduciendo llamadas innecesarias a servicios externos.
- Control de cambios sobre documentos abiertos: distingue si el mensaje pide modificar el documento abierto o simplemente pregunta sobre él, guiando la acción del editor.
- Creación de ficheros e informes bajo demanda: clasifica si el usuario solicita la creación de un fichero o la generación de un informe, activando el flujo correspondiente.
- Asistencia local sin conexión: al ejecutarse en la máquina del usuario con 322 millones de parámetros, permite clasificar mensajes en un portátil sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Filtrado previo en pipelines multilingües: con soporte para diez idiomas, puede clasificar intenciones en aplicaciones internacionales antes de derivar a modelos mayores.

## Benchmarks y rendimiento

Los resultados publicados son sobre conjuntos reservados (held-out) generados a partir de plantillas, no sobre datos escritos por personas; el autor indica que son provisionales.

| Pregunta | Resultado en held-out |
|---|---|
| skill (actuado con p ≥ 0,99) | 61/64 peticiones detectadas; 0/107 falsos positivos; mensajes nuevos en diez idiomas 19/20, 0/19; en conversación 10/10, 1/12 |
| listing | 17/19 |
| deck | 20/21 en los casos de intención de la app; 20/20 en otros cinco idiomas |
| followup | 16/16 |
| file | 34/35 |
| report | 20/20 |
| change | 26/26 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 322 millones de parámetros, en precisión fp32 ocuparía aproximadamente 1,3 GB de pesos; en fp16 o bf16 alrededor de 0,65 GB; en cuantización de 8 bits en torno a 0,35 GB. No se especifican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 2 GB de VRAM libre es suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en portátiles con GPU integrada moderada, y en CPU.
- Opciones de despliegue: la librería laya 0.6.0 (laya.load) y el port en Rust axon-laya son los mecanismos indicados por el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se basa en convaiinnovations/laya-multilingual (mmBERT-base), del que hereda arquitectura y licencia Apache 2.0, pero no se han facilitado métricas comparativas frente a otros clasificadores de intención.

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| laya-decisions | 321.908.998 | 256 tokens | Apache 2.0 | Clasificador de decisión, 10 idiomas |
| convaiinnovations/laya-multilingual | no disponible | no disponible | Apache 2.0 | Modelo base mmBERT |
| Alternativas de clasificación de intención | no disponible | no disponible | no disponible | No se han proporcionado datos |

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens: no es adecuado para juzgar si pasajes recuperados responden a una pregunta, tarea que requiere entre 500 y 3.700 tokens y para la que no fue entrenado.
- Las probabilidades no están recalibradas: la temperatura ajustada fue 1.0 y en los elementos de evaluación casi siempre supera 0,99; deben interpretarse como rangos cercanos a los umbrales, no como probabilidades calibradas.
- Las preguntas deben formularse exactamente como aparecen en questions.json; una formulación distinta se considera no vista y puede degradar la decisión.
- Las frases en idiomas distintos del inglés no han sido revisadas por hablantes nativos, por lo que la calidad multilingüe es provisional.
- Los resultados de evaluación proceden de conjuntos generados por plantillas; falta una evaluación con datos escritos por personas ajenas a las plantillas.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificación errónea en mensajes ambiguos o fuera de distribución.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial; deben consultarse los ficheros LICENSE y NOTICE del repositorio.
- Para producción, conviene validar el modelo con datos reales del dominio y considerar el umbral de decisión (p ≥ 0,99) como parámetro ajustable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exaflux/laya-decisions
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
