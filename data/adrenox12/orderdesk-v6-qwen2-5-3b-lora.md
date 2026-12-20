# adrenox12/OrderDesk-v6-Qwen2.5-3B-LoRA

## Resumen

OrderDesk v6 es un adaptador LoRA sobre el modelo base Qwen2.5-3B-Instruct, desarrollado por el usuario adrenox12, disenado especificamente para clasificacion de intenciones en mensajes de atencion al cliente en ingles. El adaptador clasifica el ultimo mensaje del cliente en una de seis categorias: tracking, returns, policy, handoff, greetings y unsupported requests, permitiendo que una aplicacion de soporte enrute la conversacion y solicite informacion adicional como el numero de pedido.

El modelo resuelve un problema acotado de enrutamiento conversacional: dado un mensaje de soporte, determinar la intencion subyacente para activar el flujo adecuado. Con solo 409.600 parametros entrenables (rank 8, alpha 16) sobre las proyecciones query y value de las capas 28 a 35, el adaptador anade menos de 2 MB de pesos sobre el modelo base de 3.000 millones de parametros. Su relevancia practica radica en que demuestra un caso real de ajuste fino eficiente con PEFT sobre un modelo pequeno, desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre Qwen2.5-3B-Instruct (transformer decoder-only) |
| Parametros totales | 409.600 parametros entrenables en el adaptador (el base tiene aproximadamente 3.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No especificados en la ficha; el demo en navegador usa base en 4 bits (descarga de aproximadamente 1,74 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (no comercial, investigacion y evaluacion) |
| Formato de pesos | safetensors (PEFT/LoRA: adapter_model.safetensors y adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-3B-Instruct mediante LoRA con rango 8, alpha 16 y dropout 0.05, aplicado a las proyecciones query y value de las capas 28 a 35. El entrenamiento se realizo como continuacion del adaptador v4 usado en v5, sobre una GPU Colab T4, con AdamW durante tres epocas, tasa de aprendizaje 0,000045 y tamano de lote 12. La metrica de seleccion ponderaba el doble las dos clases de foco (handoff y unsupported) sobre el conjunto de desarrollo de v5; la epoca tres obtuvo la mejor puntuacion en esa metrica aunque la epoca dos tenia tres predicciones correctas mas en total.

Los datos de entrenamiento provienen del dataset Customer Support on Twitter y comprenden 2.140 ejemplos: 750 de handoff, 750 de unsupported y 160 de cada una de las cuatro clases restantes. Las reglas de entrenamiento combinaban senales de dominio y de accion. El proceso de inferencia puntua los siguientes tokens A a F para cada una de las seis intenciones, aplica temperatura 0,95 y recomienda aclaracion cuando la confianza es inferior a 0,45; las puntuaciones son relativas a las seis opciones.

## Capacidades

- Clasificacion de intenciones en seis clases: tracking, returns, policy, handoff, greetings y unsupported requests.
- Procesamiento de mensajes de atencion al cliente en ingles, con deteccion de solicitudes que requieren escalado a un agente humano.
- Recomendacion de aclaracion cuando la confianza de la prediccion es baja (umbral 0,45).
- Integracion en aplicaciones conversacionales que solicitan numero de pedido y consultan bases de datos tras la clasificacion.
- No realiza tool calling ni function calling por si mismo; el adaptador solo clasifica y la aplicacion anfitriona gestiona las acciones.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad nativa del adaptador.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales: no dispone de modo thinking, vision ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el adaptador clasifica el mensaje entrante en una de las seis intenciones y la aplicacion dirige la conversacion al flujo correspondiente (seguimiento de pedido, devolucion, consulta de politicas o escalado a humano).
- Atencion al cliente automatizada en comercio electronico: tras clasificar como tracking, la aplicacion solicita el numero de pedido y consulta el estado del envio; el modelo base Qwen2.5-3B-Instruct permite generar respuestas coherentes con el contexto.
- Deteccion de escalado a agente humano: la clase handoff permite identificar mensajes que requieren intervencion humana, reduciendo el tiempo de espera en casos complejos.
- Filtrado de solicitudes fuera de alcance: la clase unsupported permite rechazar o redirigir peticiones que el sistema no puede atender, evitando respuestas erroneas.
- Clasificacion previa en pipelines de analitica de soporte: etiquetar grandes volumenes de mensajes historicos para analizar distribucion de intenciones y priorizar mejoras en el producto.
- Prototipado rapido de asistentes conversacionales: al ser un adaptador de menos de 2 MB sobre un modelo de 3B, permite iterar sobre el enrutamiento sin reentrenar el modelo base.
- Evaluacion academica de tecnicas PEFT: caso de estudio reproducible de ajuste fino con LoRA sobre Qwen2.5-3B-Instruct con datos de soporte al cliente.

## Benchmarks y rendimiento

Los resultados publicados corresponden a una evaluacion sobre 500 mensajes retenidos (held-out):

| Medicion | Correctas | Tasa |
|---|---:|---:|
| Clasificador crudo anterior (v5) | 398/500 | 79,6% |
| Clasificador crudo v6 | 422/500 | 84,4% |
| Aplicacion anterior (v5) | 396/500 | 79,2% |
| Nuevos pesos con enrutamiento v5 | 414/500 | 82,8% |
| Aplicacion completa v6 | 426/500 | 85,2% |

Desglose por intencion (primeras respuestas correctas, v5 frente a v6):

| Intencion | Mensajes | v5 | v6 |
|---|---:|---:|---:|
| Handoff | 163 | 112 | 136 |
| Unsupported | 139 | 110 | 121 |
| Tracking | 65 | 54 | 50 |
| Returns | 53 | 42 | 41 |
| Greetings | 59 | 58 | 58 |
| Policy | 21 | 20 | 20 |

Las mejoras se concentran en handoff y unsupported; tracking pierde cuatro aciertos y returns uno. El autor senala que la escalada innecesaria sigue siendo un fallo frecuente y que estos resultados corresponden a la evaluacion original en Colab antes de correcciones posteriores de reglas; no estiman satisfaccion del cliente ni el rendimiento del demo alojado en navegador. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa aproximadamente 1,64 MB; el modelo base Qwen2.5-3B-Instruct requiere memoria adicional. En cuantizacion de 4 bits, el demo en navegador descarga aproximadamente 1,74 GB.
- GPU recomendadas: el entrenamiento se realizo en una Colab T4; para inferencia son suficientes GPUs consumer con 8 GB o mas de VRAM en cuantizacion de 4 bits.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con cuantizacion adecuada. En CPU en FP32 el script de inferencia requiere memoria suficiente para el modelo base completo.
- Opciones de despliegue: el repositorio incluye predict.py y requirements.txt para ejecucion local en Python; el adaptador es compatible con el ecosistema PEFT y puede cargarse sobre el modelo base en frameworks que soporten LoRA. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrderDesk v6 (LoRA sobre Qwen2.5-3B-Instruct) | 409.600 entrenables (base de aproximadamente 3B) | No disponible | 84,4% en clasificacion de 6 intenciones (500 mensajes) | Qwen Research License (no comercial) | Hugging Face, demo en navegador |
| Qwen2.5-3B-Instruct (base) | Aproximadamente 3B | No disponible | No disponible para esta tarea sin ajuste | Qwen Research License | Hugging Face |
| Clasificadores de intenciones basados en modelos encoder (p. ej. BERT) | Tipicamente 110M-340M | No disponible | No disponible en la informacion proporcionada | Variable segun modelo | Hugging Face |

No se dispone de datos comparativos directos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research License: uso restringido a investigacion y evaluacion no comercial; no permite uso comercial sin autorizacion adicional.
- Solo soporta ingles; mensajes en otros idiomas pueden clasificarse incorrectamente.
- Riesgo de alucinacion y etiquetado erroneo en solicitudes mixtas y mensajes de elogio, segun el propio autor.
- La escalada innecesaria (falsos positivos de handoff) sigue siendo un fallo frecuente.
- El adaptador no accede a registros de clientes ni ejecuta acciones; las predicciones deben tratarse como sugerencias y requieren autorizacion independiente, comprobaciones en base de datos y confirmacion explicita antes de cualquier escritura.
- La evaluacion uso etiquetas con asistencia de IA y revision de conflictos sin verificacion humana independiente; los resultados no estiman satisfaccion del cliente.
- El demo publico debe usarse con datos ficticios.
- La exposicion del modelo base a los datos de evaluacion durante el preentrenamiento es desconocida.
- Los resultados del demo en navegador (base en 4 bits) pueden diferir de los de precision completa.

## Enlaces

- Hugging Face: https://huggingface.co/adrenox12/OrderDesk-v6-Qwen2.5-3B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Demo en navegador: https://orderdesk-adrenox20.rounddonkey128.chatgpt.site/
- Dataset de origen: https://huggingface.co/datasets/abhip1710/twcs/tree/fd9caf0d5e4b7851b93d21b24cfed06df477a4b3
