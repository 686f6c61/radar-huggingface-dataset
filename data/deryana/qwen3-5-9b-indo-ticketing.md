# deryana/qwen3.5-9b-indo-ticketing

## Resumen

Qwen3.5-9b-indo-ticketing es un modelo de lenguaje especializado en la conversion de mensajes de trabajo en indonesio (formales, coloquiales, con jerga o faltas de ortografia) en tickets estructurados en JSON. Lo desarrolla el usuario deryana como un fine-tune LoRA sobre Qwen3.5-9B, empleando el dataset sintetico indo-enterprise-ticketing-sft (5.200 muestras de entrenamiento, 650 de validacion y 650 de test).

El problema que resuelve es la clasificacion y enrutado automatico de incidencias empresariales en indonesio: el modelo emite una decision (crear ticket o no), un intent, una descomposicion en work items con dominio propietario, tipo de tarea y prioridad, ademas de un nivel de confianza. Su relevancia actual radica en que los modelos generalistas rinden peor en este tipo de tarea con convenciones de etiquetado especificas y mensajes ruidosos: el autor reporta un 77,2 % de routing completo frente al 51,5-56,4 % de tres variantes de Gemini 2.5/3.x Flash-Lite en el mismo conjunto de prueba.

El repositorio (5,8 GB) incluye el modelo completo cuantizado a Q4_K_M en GGUF (5,24 GB), un Modelfile de Ollama, el system prompt obligatorio, el adaptador LoRA en 16 bits y las metricas de evaluacion. La licencia es Apache-2.0 y el unico idioma declarado es el indonesio (id).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r=16, alpha=16) sobre Qwen3.5-9B; arquitectura interna del base no disponible |
| Parametros totales | Nombre del modelo indica 9B (valor no verificado en la model card) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); adaptador LoRA en 16 bits (bf16) |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (modelo completo Q4_K_M) |

Otros datos del repositorio: tamano total de 5,8 GB; dataset de entrenamiento deryana/indo-enterprise-ticketing-sft; pipeline text-generation; etiquetas ticketing, routing, information-extraction, indonesian, conversational, endpoints_compatible; 382 descargas y 0 likes en el momento de la consulta; creado y actualizado el 2026-12-23.

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA en bf16 (rango 16, alpha 16) realizado con Unsloth sobre unsloth/Qwen3.5-9B. Se entreno durante 2 epocas (650 pasos) con batch efectivo de 16, learning rate 2e-4 con decaimiento cosine y calculo de loss unicamente sobre las respuestas del asistente. La mejor validation loss fue 0,2305. El entrenamiento se ejecuto en una NVIDIA L4 durante aproximadamente 6,7 horas.

Los datos proceden del dataset sintetico deryana/indo-enterprise-ticketing-sft: 5.200 muestras de entrenamiento, 650 de validacion y 650 de test. El modelo debe usarse en modo non-thinking y con un system prompt identico al archivo system_prompt.txt; la plantilla embebida en el GGUF esta bloqueada a ese modo. Si se usa el adaptador LoRA directamente, hay que invocar apply_chat_template(..., add_generation_prompt=True, enable_thinking=False). La model card no proporciona el numero de tokens de entrenamiento ni la composicion detallada del dataset, y no se documenta uso de RLHF o DPO.

## Capacidades

- Generacion de JSON estructurado a partir de un mensaje en indonesio, con campos decision, intent, confidence, status, summary y work_items.
- Descomposicion de un unico mensaje en multiples work items, cada uno con title, domain, task_type y priority.
- Clasificacion de intent y decision (por ejemplo, create_ticket) y enrutado a dominios propietarios y dominios de apoyo.
- Tolerancia a ruido en la entrada: la model card indica que se ha probado con mensajes con faltas de ortografia, mayusculas, cortesia o frases de inyeccion.
- Salida conversacional compatible con endpoints (etiqueta endpoints_compatible) para despliegue servido.
- Modo non-thinking obligatorio; no se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al indonesio segun el campo language de la model card.

## Casos de uso

- Mesa de ayuda de TI: el modelo recibe el mensaje del empleado y devuelve un ticket con dominio technical_support y tipo malfunction_report o service_request, listo para abrir en el sistema de tickets.
- Enrutado automatico de incidencias: con routing completo del 77,8 % en 16 bits sobre 650 muestras de test, puede preclasificar mensajes entrantes y enviar solo los de baja confianza a revision humana.
- Descomposicion de peticiones compuestas: mensajes como el del ejemplo (laptop lenta y solicitud de VPN para un empleado nuevo) se separan en dos work items con dominios y tipos distintos, evitando tickets que mezclen peticiones.
- Clasificacion de intencion en bandeja de entrada: el campo intent permite separar reportes de incidencia de solicitudes de servicio y otras intenciones definidas en el dataset.
- Extraccion de informacion estructurada: volcado de mensajes de canales de chat corporativos a JSON validado en servidor para analitica de carga por dominio y prioridad.
- Despliegue local en Ollama para equipos pequenos: con 14 tokens/s y 13,5 s de mediana por mensaje en una AMD Radeon RX 6600 (8 GB, Vulkan), un equipo con GPU de consumo puede procesar lotes moderados sin enviar datos a la nube.
- Validacion de prioridades en produccion: el campo priority (88,0 % de acierto en 16 bits sobre 650 muestras) puede usarse como propuesta inicial, con verificacion humana obligatoria de los casos critical.

## Benchmarks y rendimiento

Evaluacion del autor como porcentaje de coincidencia exacta con la clave de respuestas. Para campos de work item, todos los items de un mensaje deben ser correctos. "Routing completo" exige decision, intent y todos los dominios correctos.

| Campo | 16-bit (650 muestras) | 16-bit (38 muestras) | Q4_K_M (38 muestras) |
|---|---|---|---|
| JSON valido | 100,0 % | 100,0 % | 100,0 % |
| Decision | 98,0 % | 97,4 % | 97,4 % |
| Intent | 90,6 % | 89,5 % | 86,8 % |
| Numero de work items | 96,9 % | 97,4 % | 94,7 % |
| Domain | 85,1 % | 86,8 % | 86,8 % |
| Supporting domains | 90,9 % | 92,1 % | 89,5 % |
| Task type | 82,6 % | 76,3 % | 73,7 % |
| Prioridad | 88,0 % | 84,2 % | 81,6 % |
| Routing completo | 77,8 % | 76,3 % | 73,7 % |

Las dos ultimas columnas usan las mismas 38 muestras aleatorias de test; un acierto equivale a 2,6 %, por lo que la referencia principal es la columna de 650 muestras.

Stress test frente a Gemini en 196 mensajes (101 normales y 95 alterados con faltas de ortografia, mayusculas, cortesia o frases de inyeccion), con el mismo system prompt y la salida de Gemini restringida al mismo esquema JSON:

| Routing completo | Modelo | Gemini 2.5 Flash | Gemini 3.1 Flash-Lite | Gemini 3.5 Flash-Lite |
|---|---|---|---|---|
| Mensajes normales | 77,2 % | 51,5 % | 55,4 % | 56,4 % |
| Mensajes alterados | 76,8 % | 48,4 % | 54,7 % | 53,7 % |

El autor indica que la diferencia es estadisticamente significativa (McNemar p < 0,001) y que parte de la ventaja procede de que el modelo se entreno con las mismas convenciones de etiquetado que la clave de respuestas. La metodologia y los scripts estan en la carpeta benchmark/ del repositorio.

## Requisitos de hardware

- El archivo GGUF Q4_K_M ocupa 5,24 GB; el tamano total del repositorio es de 5,8 GB. Para cargar el GGUF completo con margen de contexto se recomienda una GPU de al menos 8 GB de VRAM.
- El autor midio con una AMD Radeon RX 6600 (8 GB, Vulkan) en Ollama: aproximadamente 14 tokens/s y una mediana de 13,5 s por mensaje tras cargar el modelo.
- El adaptador LoRA en 16 bits requiere cargar el modelo base unsloth/Qwen3.5-9B completo en bf16; el requisito de VRAM para esa configuracion no esta disponible. El entrenamiento se realizo en una NVIDIA L4.
- Opciones de despliegue documentadas: Ollama (con el archivo Modelfile incluido) y llama.cpp. La etiqueta endpoints_compatible sugiere compatibilidad con endpoints alojados, aunque no se detallan configuraciones de vLLM o TGI.
- No se proporcionan estimaciones de VRAM para cuantizaciones distintas de Q4_K_M ni para despliegues en A100 o H100.

## Comparativa con modelos similares

Comparacion en la tarea de routing sobre los 196 mensajes del stress test del autor (todos con el mismo system prompt y salida limitada al mismo esquema JSON):

| Modelo | Parametros | Contexto | Routing normal | Routing alterado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-9b-indo-ticketing (GGUF/LoRA) | 9B segun nombre (no verificado) | No disponible | 77,2 % | 76,8 % | Apache-2.0 | Hugging Face (382 descargas) |
| Gemini 2.5 Flash | No disponible | No disponible | 51,5 % | 48,4 % | Propietaria | API de Google |
| Gemini 3.1 Flash-Lite | No disponible | No disponible | 55,4 % | 54,7 % | Propietaria | API de Google |
| Gemini 3.5 Flash-Lite | No disponible | No disponible | 56,4 % | 53,7 % | Propietaria | API de Google |

No se han encontrado en la informacion disponible comparativas con otros modelos open source de tamano similar (por ejemplo, otros fine-tunes de 9B para ticketing en indonesio); esos datos no estan disponibles.

## Limitaciones y advertencias

- Los datos de entrenamiento y de test son sinteticos y provienen de la misma fuente; la precision sobre mensajes reales de empresa no se ha probado.
- Domain y task type son los campos mas debiles (85,1 % y 82,6 % en 16 bits sobre 650 muestras). La model card recomienda disponer de un mecanismo para que un operador corrija el ticket antes de procesarlo.
- El valor de confidence emitido por el modelo no es una probabilidad calibrada y no debe usarse como unico criterio de automatizacion.
- La lista de dominios, intents y campos esta fijada por el dataset; anadir categorias nuevas requiere reentrenar.
- Hay que validar el JSON en el lado del servidor antes de usarlo.
- La prioridad critical debe revisarse manualmente: en las pruebas, 2 de 25 mensajes que decian "tandai critical" se elevaron a critical.
- El modelo solo declara soporte de indonesio; el rendimiento en castellano u otros idiomas no esta documentado.
- Debe usarse en modo non-thinking y con el system prompt identico a system_prompt.txt; cualquier desviacion invalida las metricas reportadas.
- La licencia Apache-2.0 permite uso comercial, pero esta sujeta a las condiciones del modelo base Qwen3.5-9B.
- El tamano de 9B procede del nombre del modelo; el recuento de parametros del repositorio figura como no verificado.
- La comparativa frente a Gemini usa un conjunto pequeno de 196 mensajes y el autor reconoce que parte de la ventaja se debe a compartir convenciones de etiquetado con la clave de respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/deryana/qwen3.5-9b-indo-ticketing
- Dataset de entrenamiento: https://huggingface.co/datasets/deryana/indo-enterprise-ticketing-sft
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3.5-9B
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.5-9B
- Carpeta de benchmark del repositorio: https://huggingface.co/deryana/qwen3.5-9b-indo-ticketing/tree/main/benchmark
