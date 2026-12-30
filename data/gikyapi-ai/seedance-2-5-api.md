# gikyapi-ai/seedance-2.5-api

## Resumen

`gikyapi-ai/seedance-2.5-api` no es un modelo con pesos publicados, sino una tarjeta de integracion y guia de inicio rapido (quickstart) para consumir el modelo de generacion de video a partir de texto `seedance-2-5` a traves de la API de pago gestionada por Giky API. El repositorio lo mantiene la organizacion `gikyapi-ai` y esta etiquetado con el pipeline `text-to-video`, la licencia MIT y etiquetas relacionadas con MCP (Model Context Protocol) y API.

El problema que resuelve es el de ofrecer un punto de entrada reproducible —sin dependencias externas, solo la libreria estandar de Python y `requests`— para invocar el endpoint `https://gikyapi.com/v1/tasks` con el identificador de modelo `seedance-2-5`, gestionando autenticacion mediante clave Bearer y cabecera `Idempotency-Key` para evitar ejecuciones duplicadas. Es relevante porque documenta un modelo de facturacion pay-as-you-go (0,2439 USD por segundo generado, creditos prepago desde 5 USD, 20 creditos gratuitos de registro y 0,00 USD en ejecuciones fallidas) y porque expone un servidor MCP alojado en `https://gikyapi.com/mcp`.

No hay informacion sobre arquitectura interna, numero de parametros, longitud de contexto, datos de entrenamiento ni cuantizaciones del modelo subyacente: la tarjeta se limita a la capa de integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la tarjeta solo describe la capa de API de un modelo text-to-video denominado `seedance-2-5`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible; el acceso es mediante API REST gestionada, no mediante pesos descargables |

Datos adicionales de la integracion:

| Parametro | Valor |
|---|---|
| Identificador de modelo en API | `seedance-2-5` |
| Pipeline declarado | `text-to-video` |
| Endpoint de tareas | `https://gikyapi.com/v1/tasks` |
| Autenticacion | Cabecera `Authorization: Bearer <GIKY_API_KEY>` |
| Control de duplicados | Cabecera `Idempotency-Key` (UUID por peticion) |
| Servidor MCP (Streamable HTTP) | `https://gikyapi.com/mcp` |
| Precio | 0,2439 USD por segundo generado |
| Facturacion | Creditos prepago desde 5 USD; 20 creditos gratuitos al registro; 0,00 USD en ejecuciones fallidas |
| Repositorio | https://huggingface.co/gikyapi-ai/seedance-2.5-api |
| Fecha de creacion / actualizacion | 2026-12-30 |

## Arquitectura y entrenamiento

No disponible. La tarjeta no describe la arquitectura del modelo `seedance-2-5` (tipo de red, mecanismo de difusion o transformer de video, resolucion de salida, duracion maxima del clip) ni los datos de entrenamiento, el numero de tokens o ejemplos, ni si hubo fases de ajuste con preferencias humanas.

La unica informacion tecnica del repositorio corresponde a la interfaz de integracion: una peticion POST JSON con los campos `model` e `input.prompt` dirigida a `https://gikyapi.com/v1/tasks`, un tiempo de espera sugerido de 30 segundos en el ejemplo y el uso de `Idempotency-Key`. Se menciona ademas un servidor MCP alojado sobre Streamable HTTP para invocar el modelo desde clientes compatibles con ese protocolo.

## Capacidades

- Generacion de video a partir de texto (`pipeline_tag: text-to-video`) invocando el modelo `seedance-2-5` a traves de API gestionada.
- Ejecucion asincrona de tareas mediante un endpoint de tareas (`/v1/tasks`) con proteccion frente a peticiones duplicadas.
- Integracion con clientes compatibles con MCP mediante el servidor Streamable HTTP en `https://gikyapi.com/mcp`.
- Acceso desde codigo Python sin dependencias adicionales al ejemplo minimo (`requests`).
- Integracion en entornos de automatizacion de generacion de video: la tarjeta enlaza nodos de ComfyUI y una herramienta para Open WebUI.
- No se documentan otras capacidades (idiomas, resolucion, duracion, control de movimiento, edicion de imagen a video) en la informacion disponible.

## Casos de uso

- Prototipado rapido de generacion de video a partir de texto: el quickstart permite enviar un prompt y obtener una tarea en un script de pocas lineas, adecuado para validar ideas sin montar infraestructura de GPU.
- Integracion en aplicaciones web o backend con facturacion variable: el endpoint de tareas con `Idempotency-Key` facilita reintentos seguros y el modelo de creditos prepago permite acotar el gasto por segundo generado (0,2439 USD).
- Automatizacion de flujos creativos en ComfyUI: los nodos oficiales de Giky API permiten encadenar la generacion de video con otros nodos del pipeline de imagen y video.
- Asistentes y agentes conversacionales con MCP: el servidor MCP alojado permite que asistentes compatibles invoquen la generacion de video como una herramienta mas.
- Generacion de material de marketing o redes sociales a demanda: el pago por segundo generado encaja con picos puntuales de produccion y con la exoneracion de cobro en ejecuciones fallidas.
- Evaluacion comparativa de proveedores: la tarjeta se enlaza con una catalogo de 55+ modelos y su tarifa, util para comparar coste por segundo frente a otras APIs de video antes de decidir.
- Experimentacion docente o de investigacion: los 20 creditos gratuitos de registro permiten pruebas iniciales sin coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere GPU local: el modelo se consume como servicio gestionado en `https://gikyapi.com/v1/tasks`.
- VRAM estimada para inferencia: no disponible (no se distribuyen pesos).
- GPU recomendadas: no aplica para el cliente; el calculo ocurre en la infraestructura del proveedor.
- Opciones de despliegue local: no disponibles; no hay pesos en formatos safetensors, GGUF ni similares. La integracion se realiza por cliente HTTP, servidor MCP, nodos de ComfyUI o herramienta de Open WebUI.
- Latencia y throughput: no disponibles; la tarjeta solo prescribe un `timeout` de 30 segundos en el ejemplo de la peticion inicial de creacion de tarea.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento, parametros ni contexto de `seedance-2-5` ni de alternativas con los que comparar. La unica referencia comparativa es que el catalogo del proveedor incluye mas de 55 modelos con tarifas publicadas en `https://gikyapi.com/pricing/`.

## Limitaciones y advertencias

- La licencia MIT se aplica al contenido del repositorio (el codigo de ejemplo y la documentacion), no necesariamente a los pesos o al servicio: los terminos de uso del modelo subyacente `seedance-2-5` no se detallan en la tarjeta.
- No se publican pesos, arquitectura, parametros tres parametros ni datos de entrenamiento, por lo que el modelo no es auditable ni desplegable en local.
- El servicio depende de un proveedor externo (Giky API): la disponibilidad, el precio por segundo y el catalogo de modelos pueden cambiar sin aviso en este repositorio.
- El ejemplo no incluye gestion del ciclo de vida de la tarea (consulta de estado, descarga del video, cancelacion), por lo que un uso en produccion requiere implementar esas fases.
- El costo se acumula por segundo de video generado; conviene fijar limites de gasto y usar `Idempotency-Key` para evitar duplicados.
- No hay informacion sobre sesgos, idiomas soportados, resolucion maxima, duracion maxima ni politicas de contenido del modelo subyacente.
- Riesgo de alucinacion y de artefactos visuales en la generacion de video: no cuantificable con la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin historial de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gikyapi-ai/seedance-2.5-api
- Demo interactiva (Space): https://huggingface.co/spaces/gikyapi-ai/seedance-2.5-video-studio
- Ficha y playground del modelo: https://gikyapi.com/models/seedance-2-5/
- Precios del catalogo: https://gikyapi.com/pricing/
- Documentacion MCP: https://gikyapi.com/docs/mcp/
- Servidor MCP (Streamable HTTP): https://gikyapi.com/mcp
- Organizacion en GitHub: https://github.com/GikyAPI
- Recetario de prompts de video: https://github.com/GikyAPI/awesome-seedance-2.5-prompts
- Recetario de prompts de imagen: https://github.com/GikyAPI/awesome-nano-banana-3-prompts
- Herramienta para Open WebUI: https://github.com/GikyAPI/open-webui-gikyapi
- Nodos de ComfyUI: https://github.com/GikyAPI/comfyui-gikyapi
