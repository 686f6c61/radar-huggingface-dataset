# Muapi/MiMo-Abliterated-API

## Resumen

MiMo-Abliterated-API es un repositorio de integracion, no un modelo con pesos publicados. Contiene la documentacion para consumir mediante una clave unica la API REST alojada de MuAPI, que expone MiMo V2.6 Flash Abliterated: un modelo de la familia MiMo V2.6 Flash con ventana de contexto de 1 millon de tokens, entrada de imagen y soporte de tool calling, modificado mediante tecnicas de abliteracion para reducir el comportamiento de rechazo (refusals). El desarrollo del modelo base corresponde a su creador original, mientras que MuAPI opera como servicio independiente de alojamiento y facturacion por uso.

El repositorio resulta relevante para desarrolladores que quieran integrar un modelo de razonamiento rapido con contexto muy largo sin gestionar infraestructura de inferencia: basta con una clave API para realizar peticiones HTTP o conectarse desde clientes compatibles con MCP (Model Context Protocol). Se distribuye bajo licencia MIT, que cubre unicamente el codigo de ejemplo, y la informacion disponible en el repositorio no incluye tarjetas de modelo con pesos, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador con razonamiento (no se detallan detalles tecnicos adicionales) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | no disponible (servicio gestionado por API) |
| Idiomas soportados | Ingles (`en`) segun la model card; el resto no se detalla |
| Licencia | MIT (solo cubre el codigo de ejemplo; el servicio es de pago) |
| Formato de pesos | no aplica: el repositorio no contiene pesos; acceso mediante API REST |

## Arquitectura y entrenamiento

La informacion disponible indica que MiMo V2.6 Flash Abliterated pertenece a la familia MiMo V2.6 Flash y que es un modelo de razonamiento rapido, con contexto de 1M tokens, acepta imagenes como entrada y soporta tool calling. Sobre la arquitectura interna (por ejemplo, si es denso o MoE), la composicion del dataset de entrenamiento, el numero de tokens entrenados o si se empleo RLHF/DPO, no se proporcionan datos en el repositorio.

La modificacion especifica del modelo es la abliteracion, una tecnica de edicion de pesos o de direcciones de activacion orientada a reducir el comportamiento de rechazo del modelo. No se describe en la model card que metodo concreto de abliteracion se aplico, ni el impacto que tuvo en capacidades o alineamiento. Tampoco se detallan innovaciones como decodificacion especulativa o atencion lineal. El acceso se realiza exclusivamente a traves del endpoint `POST /mimo-v2-6-flash-abliterated` en `https://api.muapi.ai/api/v1`, con campos como `prompt`, `system_prompt`, `max_tokens` (1-32768) e `image_url`.

## Capacidades

- Generacion de texto en ingles mediante peticiones HTTP con un esquema submit-and-poll: se envia la peticion, se obtiene un `request_id` y se consulta `/predictions/{request_id}/result`.
- Razonamiento de rapida ejecucion, segun la descripcion del endpoint ("fast reasoning model"), aunque no se aportan metricas de latencia.
- Entrada multimodal: acepta imagenes a traves del campo `image_url`.
- Tool calling / function calling, segun la documentacion del endpoint.
- Contexto de hasta 1 millon de tokens, adecuado para documentos extensos y conversaciones largas.
- Reduccion del comportamiento de rechazo gracias a la abliteracion, lo que amplia el rango de solicitudes que el modelo responde sin negarse.
- Integracion con agentes mediante MCP: MuAPI expone un servidor MCP remoto en `https://api.muapi.ai/mcp` (HTTP streamable con token bearer), con configuracion para Claude y Cursor.
- Generacion de codigo y matematicas: no se documenta de forma especifica; las capacidades listadas solo mencionan razonamiento y generacion de texto.

## Casos de uso

- Atencion al cliente con contexto extenso: integrar el endpoint en un backend que envie el historial o la documentacion del cliente en `prompt` o `system_prompt`, aprovechando la ventana de 1M tokens para mantener el contexto completo de la conversacion sin resumir.
- Procesamiento de documentos largos con imagenes: al aceptar `image_url`, puede extraerse informacion de capturas, graficos o escaneos y responder preguntas sobre informes extensos en una sola llamada.
- Automatizacion de flujos agenticos: conectarse al servidor MCP remoto desde Claude o Cursor para que un agente invoque el modelo como herramienta dentro de pipelines multi-paso, usando el soporte de tool calling documentado.
- Prototipado rapido de aplicaciones: el codigo de ejemplo `generate.py` permite crear un wrapper en Python en pocas lineas para validar ideas sin desplegar infraestructura de GPU.
- Investigacion sobre alineamiento y refusals: evaluar empaticamente como la abliteracion afecta al comportamiento del modelo en escenarios controlados, comparando con la version no abliterada que se supone en la familia MiMo V2.6 Flash.
- Generacion de contenido sujeto a pocas restricciones: casos en los que el comportamiento de rechazo del modelo base resulta problematico (por ejemplo, contenido de ficcion o analisis sensible), asumiendo la responsabilidad del cumplimiento de los terminos de MuAPI y la legislacion aplicable.
- Integracion en asistentes de desarrollo con MCP: registrar el servidor `https://api.muapi.ai/mcp` en un cliente compatible para disponer de las rutas de MuAPI como herramientas del agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere hardware local: la inferencia se ejecuta en la infraestructura de MuAPI y se accede via API REST o MCP.
- No aplica VRAM, GPU recomendada ni opciones de despliegue como vLLM, llama.cpp, Ollama o TGI, ya que el repositorio no contiene pesos y la inferencia esta gestionada.
- Latencia y throughput: no disponibles. El esquema submit-and-poll implica al menos dos peticiones por generacion.
- Coste: facturacion por uso segun la tarifa publicada en `https://muapi.ai/mimo-abliterated-api`.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Contexto | Soporte multimodal / tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-Abliterated-API (MuAPI) | API REST y MCP | 1M tokens | Imagen de entrada y tool calling segun documentacion | MIT (codigo de ejemplo) | Servicio de pago |
| MiMo V2.6 Flash (base) | API oficial del creador | 1M tokens segun la descripcion del endpoint | no disponible en la informacion proporcionada | no disponible | no disponible en la informacion proporcionada |
| Otros modelos abliterados open source | Pesos descargables | Variable | Variable | no disponible | no disponible |

No se dispone de datos de rendimiento que permitan una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene pesos: si el servicio deja de ofrecerse, no hay forma de autoalojar la version exacta.
- La abliteracion puede degradar la calidad, la coherencia o el alineamiento del modelo en tareas sensibles; no hay evaluaciones publicadas que cuantifiquen ese impacto.
- La unica lengua declarada es el ingles (`en`); el comportamiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos, sin datos especificos de evaluacion.
- La licencia MIT cubre unicamente el codigo de ejemplo del repositorio; las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable.
- Es un servicio de terceros (MuAPI) y no la API oficial del creador del modelo; puede haber diferencias de versiones, precios o disponibilidad.
- El esquema submit-and-poll introduce latencia adicional frente a APIs sincronas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/MiMo-Abliterated-API
- Pagina del modelo en MuAPI: https://muapi.ai/mimo-abliterated-api
- Playground: https://muapi.ai/playground/mimo-v2-6-flash-abliterated
- Obtencion de clave API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base URL de la API: https://api.muapi.ai/api/v1
