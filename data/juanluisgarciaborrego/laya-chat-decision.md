# juanluisgarciaborrego/laya-chat-decision

## Resumen
Laya Chat Decision es un modelo de clasificación conversacional desarrollado por juanluisgarciaborrego, un ajuste fino del modelo base convaiinnovations/laya-multilingual (basado en arquitectura mmBERT). Su función no es generar texto, sino decidir cuándo un asistente conversacional debe responder, esperar a recibir más mensajes o limitarse a reaccionar socialmente. Resuelve un problema práctico en sistemas de chat: las peticiones suelen llegar fragmentadas en varios mensajes y responder a cada fragmento interrumpe al usuario y provoca llamadas innecesarias al LLM principal.

El modelo clasifica el conjunto de mensajes pendientes junto con el historial reciente y devuelve una acción (WAIT, EXECUTE o ACKNOWLEDGE) más una reacción social independiente (saludo, gratitud, empatía, humor, etc.). Con 321,9 millones de parámetros y un límite de entrada de 768 tokens, está diseñado como una capa ligera de turno y despacho previa al modelo generativo, no como un moderador de contenido.

Es relevante porque aborda el control de turnos en asistentes en español con métricas declaradas altas (97,5% de acierto de acción en una prueba nueva) y una licencia Apache 2.0 permisiva, lo que facilita su integración en pipelines de producción sin coste de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT (encoder transformer), ajuste fino del modelo base convaiinnovations/laya-multilingual |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 768 tokens de entrada (límite declarado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (español) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de decisión de turno (WAIT / EXECUTE / ACKNOWLEDGE) + reacción social |
| Historial máximo | 10 turnos previos |
| Tamaño del repo | 0,7 GB |
| Librería | laya (versión 0.5.12) |

## Arquitectura y entrenamiento
El modelo parte de convaiinnovations/laya-multilingual, un encoder de la familia mmBERT, y se ajusta como clasificador de decisión de turno. La entrada se compone de los mensajes pendientes del usuario, el historial reciente (máximo 10 turnos con roles user, assistant y system) y un indicador opcional de adjunto pendiente. Un adaptador incluido en el repositorio (laya_chat_decision.py) normaliza el texto, serializa el estado y ajusta la entrada al límite de 768 tokens; la model card advierte explícitamente de que no debe pasarse texto libre directamente al agente ni alterarse el orden de las opciones.

El ajuste se realizó con datos derivados de OpenAssistant/oasst2 y de las plantillas es-ES de AmazonScience/massive. La evaluación final se hizo sobre una prueba nueva de 404 estados de chat en español y 207 familias de conversaciones, con casos no usados durante el entrenamiento ni la selección del modelo. El etiquetado se validó con dos pasadas ciegas que coincidieron en el 96,2% de los estados (kappa = 0,92). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Clasificación de decisión de turno en tres acciones: WAIT (seguir acumulando mensajes), EXECUTE (llamar al LLM o agente principal) y ACKNOWLEDGE (reaccionar sin invocar al LLM).
- Predicción de una reacción social independiente de la acción: GREETING, ATTENTION, ACKNOWLEDGEMENT, GRATITUDE, HUMOR, EMPATHY, CELEBRATION y NONE.
- Detección de mensajes incompletos o fragmentados ("como puedo" se clasifica como WAIT).
- Detección de peticiones completas que requieren ejecución ("cómo puedo cambiar la contraseña del router?" se clasifica como EXECUTE).
- Detección de mensajes sociales sin tarea pendiente ("perfecto, muchas gracias!" se clasifica como ACKNOWLEDGE con reacción GRATITUDE).
- Gestión de contexto conversacional: incorpora hasta 10 turnos previos con roles user, assistant y system.
- Soporte de estado de adjunto pendiente mediante el parámetro attachment_received (True, False o None).
- Salida con acción, reacción, emoji, probabilidades y latencia de inferencia.
- Capacidad monolingüe en español.
- No es un moderador de contenido ni un detector de seguridad, según advierte la model card.

## Casos de uso
- Atención al cliente automatizada en español: el modelo actúa como capa previa al LLM y decide si el usuario ha terminado de escribir su consulta. Evita respuestas prematuras a mensajes fragmentados como "hola" o "una pregunta", reduciendo llamadas innecesarias al modelo generativo.
- Asistentes conversacionales con interfaz de chat en tiempo real: integrado entre la entrada del usuario y el agente principal, permite acumular mensajes durante una petición multi-mensaje y disparar la ejecución solo cuando la petición está completa.
- Reducción de costes de inferencia: al clasificar mensajes sociales como ACKNOWLEDGE, la aplicación puede mostrar una reacción (emoji o mensaje breve) sin invocar al LLM principal, ahorrando tokens y latencia en conversaciones triviales.
- Bots de soporte técnico con adjuntos: el parámetro attachment_received permite mantener el estado WAIT mientras se espera que el usuario envíe una captura o un archivo, evitando respuestas prematuras.
- Sistemas de agentes multi-paso: la decisión EXECUTE sirve como señal para activar el razonamiento multi-paso del agente solo cuando la petición lo justifica, lo que ayuda a estructurar pipelines de agentes con control de turno explícito.
- Asistentes de voz o transcripción en español: en entornos donde la entrada llega por fragmentos (voz a texto por trozos), el modelo decide cuándo la transcripción acumulada constituye una petición completa.
- Investigación en interacción conversacional: el modelo y su contrato de entrada documentado permiten reproducir experimentos de end-of-turn detection y turn-taking en español con una licencia permisiva.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index de la model card son los siguientes:

| Métrica | Valor |
|---|---|
| Acierto de acción | 0,975 |
| Acierto conjunto (acción + reacción) | 0,965 |
| Macro-F1 de acción | 0,980 |

La model card detalla además la evaluación sobre una prueba nueva de 404 estados de chat en español (207 familias de conversaciones), con casos de OASST2 y MASSIVE es-ES no usados para entrenar ni seleccionar el modelo:

| Modelo | Conjunto de evaluación | Acierto conjunto [IC 95%] | Acierto de acción | Ejecuciones prematuras | Peticiones perdidas | Recall de EXECUTE |
|---|---|---:|---:|---:|---:|---:|
| Laya Multilingual, sin ajustar | Prueba real anterior (413 estados) | 19,4% [15,4–23,3] | 43,1% | 38,6% | 32 | 46,3% |
| Laya Chat Decision, ajustado | Prueba real nueva (404 estados) | 96,5% [94,6–98,2] | 97,5% | 4,6% (6/130) | 0 | 98,5% |

El autor advierte de que las métricas de ambas filas proceden de pruebas distintas y que la comparación no es controlada sobre el mismo conjunto. Las métricas del model-index figuran con verified: false.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321,9 millones de parámetros en precisión completa (fp32) se requieren aproximadamente 1,3 GB de pesos; en fp16 alrededor de 0,65 GB. El tamaño del repo es de 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para fp16 es suficiente; una RTX 3060, RTX 4060 o superior cubre el caso con holgura. Para despliegues de alto throughput, una A100 o H100 permitirían procesar muchos estados por segundo, aunque el modelo es pequeño para ese hardware.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660, RTX 2060, RTX 3060, RTX 4090, etc.), e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: la model card solo documenta el uso mediante la librería laya (versión 0.5.12) con torch, transformers 4.57.6, huggingface_hub 0.36.2 y safetensors, además de una demo Gradio local en demo/app.py. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la respuesta del modelo incluye la latencia de inferencia, pero no se publican cifras de referencia en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya Chat Decision | 321,9 M | 768 tokens de entrada, 10 turnos de historial | Clasificación de turno (WAIT/EXECUTE/ACKNOWLEDGE) + reacción social | apache-2.0 | Hugging Face, 0 descargas |
| Laya Multilingual (modelo base) | no disponible | no disponible | Modelo base multilingüe de convaiinnovations | no disponible | Hugging Face |
| Modelos de end-of-turn detection genéricos | no disponible | no disponible | Detección de fin de turno | varía | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa controlada. La única referencia numérica es el modelo base sin ajustar evaluado en una prueba anterior (19,4% de acierto conjunto), que no constituye una comparación directa.

## Limitaciones y advertencias

- Es una capa de turno y despacho, no un moderador de contenido ni un detector de seguridad; no debe usarse para filtrar contenido.
- El estado WAIT puede bloquear una respuesta indefinidamente si la aplicación no mantiene un temporizador propio; la model card recomienda explícitamente implementarlo.
- Solo soporta español; no hay evidencia de capacidades multilingües.
- El límite de entrada es de 768 tokens y el historial se recorta a los 10 últimos turnos, lo que puede perder contexto en conversaciones largas.
- Debe usarse el adaptador laya_chat_decision.py para normalizar y serializar la entrada; pasar texto libre directamente al agente Laya o alterar el orden de las opciones puede degradar las predicciones.
- Las métricas del model-index figuran como no verificadas (verified: false) y proceden de una prueba del propio autor.
- La comparación entre el modelo base y el ajustado no es controlada: se evaluaron en conjuntos distintos.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no hay validación independiente de la comunidad.
- No se publican datos sobre sesgos, riesgo de alucinación (limitado al ser un clasificador, pero pueden existir errores de clasificación), ni sobre el proceso de entrenamiento (tokens, composición exacta del dataset, RLHF/DPO).
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base convaiinnovations/laya-multilingual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/juanluisgarciaborrego/laya-chat-decision
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Dataset OpenAssistant/oasst2: https://huggingface.co/datasets/OpenAssistant/oasst2
- Dataset AmazonScience/massive: https://huggingface.co/datasets/AmazonScience/massive
- Demo Gradio incluida en el repositorio: carpeta demo/ del propio repo (ejecución local, sin Space alojado)
