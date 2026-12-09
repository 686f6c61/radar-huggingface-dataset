# drahmedhussein/madar-qwen2.5-0.5b-lora

## Resumen

Madar Dispatch AI es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por Ahmed Hussein Ali Mustafa (drahmedhussein) en el marco del programa formativo NTI "AI Ambassadors". El adaptador especializa un modelo causal de 0,5 mil millones de parametros para una tarea muy concreta: leer un mensaje de cliente en arabe egipcio y devolver exclusivamente un objeto JSON con tres claves (`queue`, `priority`, `sla`) que representan las reglas internas de enrutamiento de una empresa ficticia llamada "Madar".

El problema que resuelve es la clasificacion y el enrutamiento automatico de tickets de atencion al cliente cuando las reglas de negocio son propietarias y no aparecen en los datos de preentrenamiento del modelo base. Qwen2.5-0.5B-Instruct entiende arabe, pero desconoce codigos internos como `N4T`, `ZX-00` o `H7D`; el LoRA ensena esos mapeos y fuerza una salida JSON estricta. Se trata, por tanto, de una pieza de demostracion tecnica mas que de un modelo de produccion.

Es relevante ahora como ejemplo reproducible de especializacion de bajo coste: un adaptador de rango 16 sobre un modelo de 0,5B, entrenado con 111 ejemplos sinteticos y licencia Apache 2.0, ilustra como convertir un LLM general pequeno en un clasificador de dominio con formato de salida controlado. No obstante, el propio autor advierte que no es fiable para enrutamiento critico de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2.5) + adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | Arabe (dialecto egipcio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer causal decoder-only de 0,5B parametros con capacidad de seguir instrucciones y plantilla de chat propia. El entrenamiento utiliza LoRA con rango r=16, alpha=32, dropout de 0,05 y pesos del modelo base congelados. La mascara de perdida se aplica exclusivamente sobre el turno del asistente (los tokens de sistema y usuario se enmascaran con -100), de modo que el modelo aprende a generar el JSON y no a repetir el prompt.

Los datos de entrenamiento son un conjunto sintetico en formato chat (system/user/assistant) compuesto por 49 mensajes unicos de clientes en arabe egipcio que cubren cinco reglas de enrutamiento y tres casos de negacion. Doce mensajes se reservaron para test y los 37 restantes se reutilizaron tres veces cada uno con prefijos de cortesia aleatorios, generando 111 ejemplos de entrenamiento. Las reglas aprendidas incluyen: filtro Revo en mantenimiento rutinario (N4T/P2/24h), filtro Revo completamente parado (N4T/P1/2h), chispas, humo u olor a quemado (ZX-00/P0/15min), facturacion de Tilo (H7D/P2/24h) y cambios de datos de cuenta (REVIEW/P2/48h). Los casos de negacion se incluyeron para evitar que cualquier mensaje con la palabra "شرر" (chispas) se enrute a P0.

## Capacidades

- Clasificacion de tickets de soporte en arabe egipcio y asignacion de cola, prioridad y SLA segun reglas internas.
- Generacion de salida JSON estricta con las claves `queue`, `priority` y `sla`.
- Manejo de casos de negacion (por ejemplo, mensajes que mencionan chispas pero describen un problema distinto).
- Comprension de mensajes de cliente con prefijos de cortesia variables.
- Seguimiento de instrucciones mediante plantilla de chat de Qwen (rol system con instruccion de formato).
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio segun la informacion disponible.
- Capacidad multilingue limitada al arabe egipcio; no se declara soporte para otros idiomas.

## Casos de uso

- Demostracion educativa de fine-tuning con LoRA: el adaptador sirve como ejemplo reproducible en cursos y talleres para ensenar a especializar un LLM pequeno con PEFT y datos sinteticos.
- Enrutamiento de tickets en un prototipo de mesa de ayuda: el modelo clasifica mensajes de cliente y devuelve la cola y la prioridad para que las reglas de negocio deriven el ticket al equipo correspondiente.
- Extraccion de estructura JSON desde texto libre: util para pipelines que necesitan convertir lenguaje natural en un objeto con campos fijos antes de un procesamiento posterior.
- Prueba de concepto de clasificacion de urgencia: el modelo asigna P0, P1 o P2 y un SLA, lo que permite validar el diseno de un flujo de escalado antes de invertir en un modelo mayor.
- Evaluacion de robustez ante negaciones: los casos de negacion incluidos en el entrenamiento permiten estudiar como un modelo pequeno distingue entre mencion literal y significado real.
- Base para experimentos de destilacion o comparacion: al ser un adaptador ligero sobre un modelo de 0,5B, sirve como linea base para medir cuanto mejora un modelo mayor en la misma tarea.
- Integracion en un sistema mayor de atencion al cliente como componente de clasificacion, siempre con validacion del JSON y revision humana de los casos de alta prioridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que, en pruebas, el modelo fallo en varios mensajes de chispas u olor a quemado, enrutandolos a `N4T` en lugar de `ZX-00`, pero no se aportan metricas cuantitativas (precision, recall, F1) sobre el conjunto de test de 12 mensajes.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida al tratarse de un modelo de 0,5B; en fp16 aproximadamente 1 GB para los pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien puede ejecutarse en CPU para pruebas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers + peft (como muestra la model card), llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertirlo a GGUF, y vLLM o TGI si se fusiona el adaptador y se sirve el modelo resultante.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera baja latencia en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| madar-qwen2.5-0.5b-lora (este) | 0,5B + LoRA r=16 | no disponible | Enrutamiento de tickets en arabe egipcio | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | Generacion de texto general e instrucciones | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA de clasificacion | variable | variable | Clasificacion de dominio | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con un conjunto sintetico muy pequeno (37 plantillas unicas de mensaje), por lo que puede fallar ante formulaciones alejadas de los ejemplos de entrenamiento.
- Un modelo de 0,5B puede producir codigos incorrectos; en pruebas fallo en varios mensajes de chispas u olor a quemado, enrutandolos a `N4T` en lugar de `ZX-00`.
- No es fiable para enrutamiento critico de seguridad; las situaciones peligrosas (chispas, fuego) deben escalarse siempre a personas y la salida del modelo nunca debe ser la decision final.
- Todos los codigos, productos y reglas son sinteticos y ficticios, creados para un ejercicio formativo.
- Uso fuera de alcance: no es un chatbot de proposito general ni soporta idiomas distintos del arabe.
- En cualquier despliegue real se recomienda validar el JSON de salida, mantener revision humana para casos de alta prioridad y evaluar sobre un conjunto de datos real y mayor.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias del autor sobre fiabilidad limitan su uso en produccion sin salvaguardas adicionales.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/drahmedhussein/madar-qwen2.5-0.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Perfil del autor: https://huggingface.co/drahmedhussein
- Paper de referencia de LoRA (arxiv:1910.09700): https://arxiv.org/abs/1910.09700
