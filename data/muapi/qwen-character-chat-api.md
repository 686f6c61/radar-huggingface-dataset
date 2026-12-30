# Muapi/Qwen-Character-Chat-API

## Resumen

Muapi/Qwen-Character-Chat-API es un repositorio de integracion, no un conjunto de pesos: documenta el acceso a una API REST alojada y de pago operada por MuAPI que expone dos ajustes finos comunitarios derivados de Qwen 3.8 de 27B de parametros, denominados Qwen 3.8 27B Fable y Qwen 3.8 27B Queen. Ambos estan orientados a escritura creativa, chat de personajes y ficcion interactiva, con una ventana de contexto declarada de 524.000 tokens y soporte de entrada de imagen.

El interes practico del repositorio es que ofrece una via de acceso gestionada (una clave, dos endpoints y un servidor MCP remoto) a modelos de 27B con contexto muy largo sin necesidad de infraestructura GPU propia. La contraparte es que no hay pesos descargables, no hay datos de entrenamiento ni de evaluacion publicados en la informacion disponible, y MuAPI es un servicio independiente que no constituye la API oficial de Alibaba. La licencia MIT declarada cubre unicamente el codigo de ejemplo del repositorio.

Para un desarrollador o investigador, la ficha debe leerse como una evaluacion de un servicio de inferencia gestionada, no de un modelo abierto descargable. Las cifras de arquitectura, cuantizacion y rendimiento no estan disponibles en la informacion proporcionada y se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.8 (familia de modelos de Alibaba); arquitectura interna detallada no disponible |
| Parametros totales | 27B (ambos endpoints, segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 524K tokens (524.000) |
| Tipos de cuantizacion | no disponible (servicio gestionado; no se expone el formato de pesos) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | MIT (cubre solo el codigo de ejemplo; el servicio es de pago) |
| Formato de pesos | No aplica: el repositorio no contiene pesos. Acceso via API REST y MCP |

## Arquitectura y entrenamiento

La model card indica que ambos modelos son ajustes finos comunitarios basados en Qwen 3.8 de 27B, especializados en escritura creativa, chat de personajes y ficcion interactiva, y senala explicitamente que no son modelos "abliterated". El endpoint de Fable se describe como orientado a narracion de formato largo. No se proporciona informacion sobre la arquitectura interna del transformer, el numero de capas, el mecanismo de atencion, la composicion del dataset de ajuste fino ni sobre el uso de RLHF, DPO o tecnicas equivalentes. Tampoco hay datos sobre la longitud efectiva de entrenamiento que justifique el contexto declarado de 524K tokens.

La innovacion tecnica relevante a efectos de integracion es el envoltorio de servicio: MuAPI expone la generacion mediante un patron asincrono de envio y consulta, con campos de entrada acotados a `prompt`, `system_prompt`, `max_tokens` (rango 1-32768) e `image_url`. Ademas de la API REST, ofrece un servidor MCP remoto sobre HTTP con streaming y autenticacion por token bearer, lo que permite conectar los modelos a clientes compatibles con MCP como Claude o Cursor.

## Capacidades

- Generacion de texto en ingles, orientada a prosa creativa y narrativa de formato largo.
- Chat de personajes con personalidad definida a traves de `system_prompt`.
- Ficcion interactiva de multiples turnos, apoyada en la ventana de contexto de 524K tokens.
- Entrada de imagen mediante el campo `image_url` (capacidad multimodal de entrada).
- Control de la longitud de salida hasta 32.768 tokens por peticion.
- Acceso programatico mediante API REST asincrona con `request_id` y endpoint de resultados.
- Integracion con clientes de agentes a traves del servidor MCP remoto de MuAPI.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.
- No se documenta modo de razonamiento extendido ni capacidades de audio.

## Casos de uso

- Prototipado de chat de personajes: definir el personaje en `system_prompt` y enviar el `prompt` del usuario a `POST /qwen-3-8-27b-fable` o `POST /qwen-3-8-27b-queen`; es el escenario para el que los modelos se declaran ajustados y permite validar el comportamiento sin desplegar GPU.
- Ficcion interactiva de formato largo: con 524K tokens de contexto se puede mantener en la peticion el grueso de una novela o una partida de rol prolongada, reduciendo la necesidad de resumir el historial entre turnos.
- Generacion de contenido editorial asistida: escritura y continuacion de relatos, guiones o dialogos, con el control de longitud de hasta 32.768 tokens de salida para capitulos completos.
- Narracion a partir de imagenes: usando `image_url` se puede pedir una descripcion o una escena narrativa coherente con una imagen dada, util en prototipos de aplicaciones de storytelling visual.
- Integracion con agentes y asistentes de escritorio basados en MCP: registrar `https://api.muapi.ai/mcp` con transporte HTTP y autenticacion bearer permite que un cliente compatible invoque la generacion como una herramienta mas.
- Evaluacion comparativa de estilos de fine-tune: al exponer dos variantes (Fable y Queen) con la misma interfaz de campos, se pueden lanzar batallas A/B sobre los mismos prompts y conjuntos de `system_prompt` para elegir la que mejor encaja en un producto.
- Pipelines de demo y pruebas de concepto: el codigo de ejemplo `generate.py` implementa el patron de envio y consulta, reutilizable como base para integrar la generacion en un backend sin gestionar servidores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye puntuaciones de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM para inferencia local: no aplica en el uso previsto, ya que el repositorio no contiene pesos y la inferencia se realiza en el servicio alojado de MuAPI.
- Como referencia orientativa del modelo base (27B), la ejecucion local exigiria del orden de 54-60 GB en precision de 16 bits y aproximadamente 16-18 GB con cuantizacion de 4 bits; estas cifras son estimaciones genericas para un modelo denso de 27B, no datos confirmados en la informacion proporcionada.
- GPU recomendadas para un despliegue propio equivalente: A100 80 GB, H100 o dos GPU consumer de 24 GB en configuracion tensor paralelo; no confirmado por el autor.
- Cabe en GPU consumer de 24 GB solo si se dispusiera de pesos cuantizados, lo que la informacion disponible no ofrece.
- Opciones de despliegue: API REST gestionada (`https://api.muapi.ai/api/v1`) y servidor MCP remoto (`https://api.muapi.ai/mcp`, HTTP con streaming, bearer token). No se ofrece soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El patron asincrono con `request_id` y consulta posterior de resultados sugiere encolado y respuesta diferida, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Acceso | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen 3.8 27B Fable (MuAPI) | 27B | 524K tokens | API REST de pago + MCP | MIT solo para el codigo de ejemplo | Fine-tune comunitario orientado a narrativa larga; entrada de imagen |
| Qwen 3.8 27B Queen (MuAPI) | 27B | 524K tokens | API REST de pago + MCP | MIT solo para el codigo de ejemplo | Mismo origen; orientado a chat de personajes y ficcion interactiva |
| Modelos Qwen 3.8 oficiales de Alibaba | no disponible en la informacion | no disponible | Pesos oficiales y APIs propias | no disponible en la informacion | Alternativa a considerar si se requiere la version oficial y no un fine-tune de terceros |
| Otros fine-tunes comunitarios de chat de personajes | no disponible en la informacion | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada para una comparacion cuantitativa |

No se dispone de datos de rendimiento de ninguna de las alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros declarados, contexto, forma de acceso y licencia.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar el modelo, auditar el ajuste fino ni reproducir la inferencia en local.
- MuAPI es un servicio independiente y no la API oficial de Alibaba; la disponibilidad, el precio y la continuidad de los endpoints dependen del tercero.
- La licencia MIT declarada cubre unicamente el codigo de ejemplo, no los modelos ni los resultados: los terminos de uso y la facturacion son los de MuAPI.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad de los ajustes fino.
- El unico idioma declarado es el ingles; el comportamiento en castellano no esta documentado ni respaldado por la model card.
- El contexto de 524K tokens es una declaracion del proveedor sin evidencia de entrenamiento publicada; conviene verificarlo empiricamente antes de construir flujos que dependan de esa longitud.
- El consumo es por uso y requiere clave: no es adecuado para despliegues sin coste recurrente ni para entornos cerrados sin salida a internet.
- El acceso por MCP exige transporte HTTP con streaming y token bearer; clientes sin soporte MCP tendran que usar la API REST.
- `max_tokens` esta limitado a 32.768 por peticion, muy por debajo de la ventana de contexto declarada, lo que condiciona la generacion de documentos largos en una sola llamada.
- No se documenta soporte de tool calling ni de razonamiento multi-paso, por lo que no conviene asumir comportamiento de agente fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muapi/Qwen-Character-Chat-API
- Qwen Character Chat en MuAPI: https://muapi.ai/qwen-character-chat-api
- Playground: https://muapi.ai/playground/qwen-3-8-27b-fable
- Obtencion de clave API: https://muapi.ai/access-keys
- Base de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
