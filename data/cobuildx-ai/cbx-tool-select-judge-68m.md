# CobuildX-AI/cbx-tool-select-judge-68M

## Resumen

cbx-tool-select-judge-68M es un modelo clasificador de 68,1 millones de parametros desarrollado por CobuildX-AI, disenado para evaluar si un agente de IA ha seleccionado correctamente las herramientas (tools) que debia invocar en respuesta al ultimo mensaje del usuario. Se construye sobre el encoder Ettin 68m de jhu-clsp, afinado con aproximadamente 52.000 pasos de agente etiquetados como correctos o incorrectos. El modelo devuelve una etiqueta binaria (`correct` o `wrong`) y una puntuacion de probabilidad, actuando como juez ligero de seleccion de herramientas.

Su relevancia radica en que ofrece una alternativa de bajo coste computacional frente a los jueces basados en modelos decoder de mayor tamano (0,8B y 2B del mismo autor) para tareas de evaluacion, registro y senal de recompensa en pipelines de agentes. Con 68M de parametros y una ventana de 2.048 tokens, puede ejecutarse en CPU con latencias de decenas de milisegundos, lo que lo hace adecuado para comprobaciones en linea o en lote donde un decoder judge resulta demasiado pesado.

El modelo no evalua los argumentos ni los resultados de las llamadas a herramientas, sino unicamente la eleccion de que herramientas se invocaron (o que no se invocara ninguna). Esta especializado en ingles y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder basado en ModernBERT (Ettin encoder 68m) |
| Parametros totales | 68.145.666 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo es compatible con text-embeddings-inference) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en el encoder Ettin 68m de jhu-clsp, una arquitectura ModernBERT de 68,1 millones de parametros, afinada para la tarea de clasificacion de seleccion de herramientas. La tarea es de tipo fill-mask / text-classification: dado un prompt fijo construido a partir de la lista de herramientas disponibles, la conversacion hasta el paso del agente y la lista de herramientas invocadas (`picked`), el modelo predice una etiqueta (`correct` o `wrong`) y una puntuacion de probabilidad de `correct`. El prompt incluye hasta 2.048 tokens; cuando excede ese limite, se descartan primero los turnos mas antiguos, luego se acortan las descripciones de herramientas y finalmente solo las herramientas invocadas conservan su descripcion.

El entrenamiento utilizo aproximadamente 52.000 pasos de agente etiquetados, con una proporcion cercana al 50% de ejemplos correctos e incorrectos. Los datos provienen de: el conjunto de entrenamiento de tool-select-judge v0.1 (ToolRM, When2Call y tool-call-efficiency, unos 25.000 pasos); unos 4.300 pasos donde un agente LLM respondio conversaciones de ToolACE, Hermes function-calling y escenarios API multi-paso inventados, conservando solo las respuestas incorrectas cuando un segundo LLM coincidia en que lo eran; unos 20.000 pasos en pares emparejados generados por reglas (herramienta innecesaria anadida, herramienta necesaria eliminada, prerrequisito omitido o herramienta intercambiada por una similar), validados por un comprobador LLM; y unas 5.400 copias de pasos de entrenamiento con herramientas no relacionadas anadidas a la lista para mejorar el rendimiento con listas largas. Un conjunto de validacion con conversaciones reservadas selecciono los hiperparametros de entrenamiento.

## Capacidades

- Clasificacion binaria de seleccion de herramientas: determina si el agente invoco exactamente las herramientas necesarias para el ultimo mensaje del usuario, o si correctamente no invoco ninguna.
- Deteccion de errores especificos: herramienta incorrecta, llamada omitida (cuando se necesitaba una), llamada innecesaria (cuando no se necesitaba ninguna) y herramienta intercambiada por otra similar.
- Puntuacion de probabilidad (`score`): probabilidad de que la seleccion sea correcta, con umbral 0,5 para la etiqueta `correct`.
- Procesamiento por lotes: metodo `judge_many` para evaluar listas de casos.
- Integracion con prompts preconstruidos: metodo `judge_prompt` para textos ya formateados.
- Soporte de conversaciones multi-turno con roles `user`, `assistant`, `assistant_tool_call` y `tool`.
- Manejo de listas de herramientas largas (hasta 39 herramientas en el conjunto de evaluacion TRBench-BFCL).
- No evalua argumentos ni resultados de las llamadas a herramientas; solo la eleccion de herramientas.

## Casos de uso

- Evaluacion de agentes en produccion: el modelo puede integrarse como comprobador ligero junto a un agente para registrar y auditar cada paso de seleccion de herramientas, detectando llamadas omitidas o innecesarias sin el coste de un juez decoder.
- Senal de recompensa en entrenamiento por refuerzo: al devolver una probabilidad de acierto, puede usarse como reward model en pipelines de RL para agentes, donde un decoder judge resulta demasiado pesado o lento.
- Filtrado de datos de entrenamiento: durante la generacion de conjuntos de datos de agentes, el modelo puede descartar automaticamente pasos con seleccion de herramientas incorrecta antes de incorporarlos al entrenamiento.
- Monitorizacion en tiempo real de agentes conversacionales: con latencias de unos 39 ms en CPU para textos cortos (119 tokens) y unos 993 ms para textos de 2.048 tokens, puede ejecutarse en linea para alertar de selecciones erroneas en atencion al cliente automatizada.
- Deteccion de llamadas innecesarias en agentes de bajo coste: el modelo identifica cuando el agente invoca una herramienta que no era necesaria (F1 de 0,75 en la etiqueta `wrong`), lo que permite optimizar costes de API y latencia en agentes que llaman a servicios externos.
- Validacion de pipelines de function calling en CI/CD: puede ejecutarse como test automatizado que verifica que un agente, ante un conjunto de conversaciones de referencia, selecciona las herramientas esperadas antes de desplegar cambios en el prompt o en el modelo del agente.
- Analisis de regresiones en cambios de prompt: al comparar las puntuaciones del juez antes y despues de modificar el prompt del agente, se detectan degradaciones en la seleccion de herramientas de forma cuantitativa.
- Clasificacion de trazas de agentes para depuracion: el modelo puede etiquetar grandes volumenes de trazas historicas para identificar patrones de error (por ejemplo, llamadas omitidas en ciertos tipos de consulta) y priorizar su revision.

## Benchmarks y rendimiento

El autor publica resultados en dos conjuntos de evaluacion. El "Tool-select test" contiene 3.904 pasos de agente juzgados, mitad correctos y mitad incorrectos, provenientes de las mismas fuentes que el entrenamiento pero de conversaciones no usadas en el. TRBench-BFCL contiene 1.910 pasos de agente de datos externos nunca vistos en entrenamiento, con listas de herramientas mas largas (hasta 39), llamadas paralelas y multi-turno; el autor advierte que este resultado es algo optimista porque se estudiaron sus errores para disenar parte de los datos de entrenamiento.

| Modelo | Tool-select test (accuracy) | TRBench-BFCL (accuracy) |
|---|---:|---:|
| cbx-tool-select-judge-68M (este modelo) | 0,938 | 0,760 |
| CobuildX-AI/tool-select-judge-0.8b (decoder judge) | 0,948 | 0,823 |
| CobuildX-AI/tool-select-judge-2b (decoder judge) | 0,956 | 0,837 |

Rendimiento por tipo de respuesta (este modelo, accuracy):

| Tipo de respuesta | Accuracy | Textos |
|---|---:|---:|
| Llamadas correctas | 0,81 | 955 |
| Llamadas necesarias mas una innecesaria | 0,59 | 116 |
| Algunas llamadas necesarias omitidas | 0,58 | 297 |
| Una de varias llamadas intercambiada por otra herramienta | 0,67 | 43 |
| Ninguna llamada hecha cuando se necesitaba una | 0,86 | 372 |
| Herramienta incorrecta | 0,65 | 127 |

F1 por etiqueta en TRBench-BFCL: `correct` 0,77; `wrong` 0,75.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 68,1M de parametros; en fp32 ocupa aproximadamente 0,27 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican GPU concretas; al ser un modelo de 68M, cualquier GPU consumer (por ejemplo, RTX 4090) o incluso CPU es suficiente. El autor reporta latencias en CPU (8 hilos, fp32): unos 39 ms para un texto corto de 119 tokens y unos 993 ms para un texto completo de 2.048 tokens.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Opciones de despliegue: transformers (libreria principal), text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible`), y el paquete propio `cbx_tool_judge` con la clase `ToolSelectJudge` (CPU o GPU).
- Latencia y throughput estimados: 39 ms (119 tokens) y 993 ms (2.048 tokens) en CPU con 8 hilos y fp32; no se publican datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool-select test (acc.) | TRBench-BFCL (acc.) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| cbx-tool-select-judge-68M | 68,1M | 2.048 tokens | 0,938 | 0,760 | Apache 2.0 | Hugging Face (CobuildX-AI) |
| CobuildX-AI/tool-select-judge-0.8b | 0,8B | No disponible | 0,948 | 0,823 | No disponible | Hugging Face (CobuildX-AI) |
| CobuildX-AI/tool-select-judge-2b | 2B | No disponible | 0,956 | 0,837 | No disponible | Hugging Face (CobuildX-AI) |

Los dos jueces decoder de CobuildX-AI son mas precisos, especialmente en TRBench-BFCL, pero con un coste computacional muchas veces mayor; el modelo de 68M esta pensado para comprobaciones donde la velocidad importa mas que la precision maxima.

## Limitaciones y advertencias

- Solo evalua la seleccion de herramientas (que herramientas se llamaron o que no se llamo ninguna), no los argumentos ni los resultados de las llamadas.
- Con varias llamadas en una misma respuesta es menos fiable: el accuracy cae a 0,59 cuando se anade una llamada innecesaria a las necesarias, y a 0,58 cuando se omiten algunas llamadas necesarias.
- Rechaza algunas respuestas correctas (falsos negativos), segun advierte el propio autor.
- El resultado en TRBench-BFCL es algo optimista porque se estudiaron sus errores para disenar parte de los datos de entrenamiento.
- Solo soporta ingles; no hay soporte multilingue declarado.
- Ventana de contexto limitada a 2.048 tokens, con descarte de turnos antiguos y acortamiento de descripciones cuando el prompt excede el limite, lo que puede perder informacion relevante en conversaciones largas.
- Riesgo de alucinacion en la clasificacion: al ser un clasificador, puede etiquetar incorrectamente pasos validos o invalidos; no se han publicado analisis de sesgos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor remite a la seccion "Intended use and disclaimer" de la model card antes de usar el modelo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-tool-select-judge-68M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Juez decoder 0.8b: https://huggingface.co/CobuildX-AI/tool-select-judge-0.8b
- Juez decoder 2b: https://huggingface.co/CobuildX-AI/tool-select-judge-2b
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
