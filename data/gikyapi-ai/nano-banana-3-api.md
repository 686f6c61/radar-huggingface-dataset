# gikyapi-ai/nano-banana-3-api

## Resumen

`gikyapi-ai/nano-banana-3-api` no es un modelo con pesos abiertos, sino una tarjeta de integracion de una API alojada: expone el modelo propietario `nano-banana-3` de generacion de imagenes a partir de texto a traves del servicio Giky API. El repositorio proporciona un quickstart en Python sin dependencias, ejemplos de llamada al endpoint `POST https://gikyapi.com/v1/tasks` y enlaces a demos y utilidades del ecosistema del proveedor (ComfyUI, Open WebUI y un servidor MCP accesible por HTTP).

El modelo subyacente pertenece a la categoria text-to-image y se ofrece con facturacion por uso: 0,028572 USD por imagen, creditos prepago desde 5 USD, 20 creditos de registro gratuitos y sin cargo en ejecuciones fallidas. El repositorio esta publicado por la cuenta `gikyapi-ai`, tiene licencia MIT sobre el codigo de integracion y no registra descargas ni likes en el momento de redactar esta ficha.

Su relevancia practica es la de un punto de acceso gestionado a generacion de imagenes con soporte de MCP, util para integrar generacion visual en agentes y flujos automatizados sin desplegar infraestructura de GPU. No hay informacion publica sobre la arquitectura interna, el tamano de parametros ni los datos de entrenamiento del modelo propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo propietario accesible solo via API) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | No disponible |
| Licencia | MIT (repositorio y codigo de integracion; el modelo subyacente es un servicio propietario de pago) |
| Formato de pesos | No aplica: sin pesos publicados; acceso mediante API HTTP y servidor MCP remoto |

## Arquitectura y entrenamiento

No se ha publicado informacion tecnica sobre la arquitectura del modelo `nano-banana-3`: la tarjeta no describe si se trata de un difusion transformer, un modelo de flujo o un LM autoregresivo multimodal, ni detalla el numero de parametros, la resolucion nativa de salida, el numero de pasos de muestreo o el tipo de encoder de texto.

Tampoco hay datos sobre el corpus de entrenamiento, el volumen de imagenes o pares imagen-texto utilizados, la composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineacion. Lo unico documentado es la interfaz de servicio: endpoint `https://gikyapi.com/v1/tasks` con cabecera `Authorization: Bearer` e `Idempotency-Key` por solicitud, campo `model: "nano-banana-3"` y un objeto `input` con la clave `prompt`. Se ofrece ademas un MCP HTTP streamable en `https://gikyapi.com/mcp`.

## Capacidades

- Generacion de imagenes a partir de texto (`pipeline_tag: text-to-image`), con el prompt como unica entrada documentada en la tarjeta.
- Integracion mediante API REST con identificador de idempotencia por peticion, pensado para reintentos seguros en produccion.
- Soporte de Model Context Protocol (MCP) sobre HTTP streamable, lo que permite conectar la generacion de imagenes a agentes y clientes compatibles con MCP.
- Integracion con ComfyUI mediante nodos propios (`comfyui-gikyapi`) y con Open WebUI mediante una herramienta dedicada (`open-webui-gikyapi`).
- Quickstart en Python basado en `requests`, sin dependencias adicionales.
- Demo interactiva publica en Hugging Face Spaces (`nano-banana-3-image-studio`).
- Edicion de imagen, control de estilo, inpainting, resolucion de salida o soporte multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de ilustraciones para blogs y fichas tecnicas: una llamada al endpoint con el prompt descriptivo devuelve la imagen, y el coste de 0,028572 USD por imagen permite generar lotes de portadas para articulos sin contratar GPU.
- Automatizacion de tienda online: generacion de imagenes de producto a partir de descripciones textuales introducidas por el catalogo, usando `Idempotency-Key` para evitar duplicados cuando el proceso de carga reintenta.
- Agentes con capacidad visual via MCP: registrar `https://gikyapi.com/mcp` como servidor MCP de un agente permite que este invoque la generacion de imagenes en un paso intermedio de una tarea multi-paso (por ejemplo, redactar una entrada y solicitar su ilustracion).
- Pipelines de contenido en ComfyUI: los nodos `comfyui-gikyapi` permiten insertar el nodo de Giky en un grafo mayor que combine generacion, reescalado y postprocesado, manteniendo el resto de etapas en local.
- Asistentes conversacionales en Open WebUI: la herramienta `open-webui-gikyapi` habilita que un asistente de chat autohospedado responda con imagenes generadas cuando el usuario lo solicita.
- Generacion de material para campanas y pruebas de concepto: al admitir creditos prepago desde 5 USD y 20 creditos gratuitos de registro, resulta adecuado para validar un flujo creativo completo antes de comprometer presupuesto.
- Generacion por lotes para datasets de imagen sintetica: el coste lineal por imagen y la ausencia de cargo en ejecuciones fallidas facilitan estimar el presupuesto de lotes concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM local para inferencia: no aplica. El modelo solo se consume como API alojada; no hay pesos descargables ni requisito de GPU en el cliente.
- GPU del lado cliente: ninguna. El quickstart documentado solo precisa Python con la biblioteca `requests` (o cualquier cliente HTTP).
- GPU del proveedor: no disponible; no se documenta la infraestructura de inferencia ni el hardware que atiende las peticiones.
- Despliegue y herramientas: llamadas HTTP a `https://gikyapi.com/v1/tasks`, servidor remoto MCP en `https://gikyapi.com/mcp`, nodos para ComfyUI, herramienta para Open WebUI y demo en Hugging Face Spaces. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico parametro operativo indicado es un timeout de 30 segundos en el ejemplo de cliente.
- Coste por inferencia: 0,028572 USD por imagen; sin cargo en ejecuciones fallidas.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Parametros | Contexto | Precio | Licencia | Estado |
|---|---|---|---|---|---|---|
| nano-banana-3 (Giky API) | API gestionada + MCP | No disponible | No disponible | 0,028572 USD/imagen | MIT en el repositorio de integracion; modelo propietario | Operativo (0 descargas, 0 likes en HF) |
| Alternativas text-to-image con pesos abiertos (p. ej. familia Stable Diffusion / FLUX) | Pesos descargables y autodespliegue | No disponible en esta busqueda | No disponible en esta busqueda | Coste de GPU propia | Licencias especificas de cada modelo | No verificadas en esta busqueda |

No se dispone de datos de rendimiento comparativo ni de otras APIs equivalentes de generacion de imagen dentro de la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- No existe version de pesos abiertos: cualquier evaluacion tecnica del modelo (arquitectura, comportamiento, sesgos) queda limitada a caja negra via API y a lo que el proveedor publique.
- El repositorio no documenta sesgos conocidos, politica de contenido, filtros de seguridad ni moderacion de prompts; conviene validarlo antes de usarlo en produccion con usuarios finales.
- La tarjeta no indica la resolucion de salida, el numero de imagenes por peticion ni el formato de imagen devuelto, datos necesarios para dimensionar pipelines.
- Riesgo de dependencia del proveedor y del precio por imagen: el coste de 0,028572 USD/imagen puede variar, y el modelo se llama por nombre `nano-banana-3` en un endpoint de terceros.
- La licencia MIT declarada en la parte superior de la model card cubre el contenido del repositorio segun las etiquetas de Hugging Face, pero no atribuye derechos sobre el modelo propietario ni garantiza condiciones de uso comercial del servicio; hay que revisar los terminos de Giky API.
- El repositorio tiene 0 descargas y 0 likes, sin trayectoria de uso verificable; la idoneidad operativa del endpoint no esta contrastada por terceros en la informacion disponible.
- No se documenta cumplimiento normativo (GDPR, residencia de datos, retencion de prompts e imagenes), algo relevante si se envian datos personales en los prompts.
- El ejemplo de cliente usa un timeout de 30 s; con peticiones fallidas no hay cargo, pero no se detalla el comportamiento de reintentos ni la duracion maxima de una tarea asincrona.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gikyapi-ai/nano-banana-3-api
- Demo interactiva (Hugging Face Spaces): https://huggingface.co/spaces/gikyapi-ai/nano-banana-3-image-studio
- Especificaciones y playground del modelo: https://gikyapi.com/models/nano-banana-3/
- Precios de los modelos disponibles: https://gikyapi.com/pricing/
- Documentacion del servidor MCP: https://gikyapi.com/docs/mcp/
- Endpoint MCP alojado: https://gikyapi.com/mcp
- Organizacion en GitHub: https://github.com/GikyAPI
- Cookbook de prompts de imagen: https://github.com/GikyAPI/awesome-nano-banana-3-prompts
- Cookbook de prompts de video: https://github.com/GikyAPI/awesome-seedance-2.5-prompts
- Herramienta para Open WebUI: https://github.com/GikyAPI/open-webui-gikyapi
- Nodos para ComfyUI: https://github.com/GikyAPI/comfyui-gikyapi
