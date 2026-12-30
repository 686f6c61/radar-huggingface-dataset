# Muapi/FLUX-API

## Resumen

Muapi/FLUX-API no es un modelo de pesos abiertos, sino un repositorio de integracion que documenta el acceso mediante API REST alojada a los modelos de generacion de imagenes FLUX de Black Forest Labs, comercializados por MuAPI como servicio de terceros. El repositorio no contiene pesos: incluye guias de uso, ejemplos de codigo (MIT) y la especificacion de seis endpoints: `flux-krea-dev`, `flux-dev-image`, `flux-schnell-image`, `flux-pulid`, `flux-redux` y `flux_dev_lora_image`.

La propuesta de valor es el acceso gestionado con una unica clave API a variantes de FLUX para texto a imagen, imagen a imagen, consistencia de identidad facial (PuLID), reimaginacion de imagenes (Redux) y generacion con LoRA personalizados, con precios por peticion desde 0,003 USD (Schnell) hasta 0,04 USD (PuLID). Es relevante para equipos que necesitan generar imagenes en produccion sin aprovisionar GPU ni gestionar pesos.

Al tratarse de una capa de servicio y no de un modelo descargable, los datos de arquitectura, parametros y entrenamiento de los modelos subyacentes no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la documentacion no describe la arquitectura de los modelos FLUX subyacentes) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (interfaz de prompt textual; no se especifica limite de tokens) |
| Tipos de cuantizacion | No disponible (servicio alojado, sin pesos descargables) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (solo cubre el codigo de ejemplo del repositorio; no los modelos FLUX ni el servicio) |
| Formato de pesos | No disponible (el repositorio no contiene pesos; acceso via API REST) |

## Arquitectura y entrenamiento

El repositorio es una guia de integracion para una API REST alojada en `https://api.muapi.ai/api/v1`, con autenticacion por cabecera `x-api-key` y un flujo asincrono de envio (`POST` al endpoint) y consulta por `request_id` (`GET /predictions/REQUEST_ID/result`). Se incluye un servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con token bearer) para integrar la generacion de imagenes en agentes compatibles, ademas de un archivo `openapi.json` y un `mcp_config.json` para Cursor.

La documentacion atribuye los modelos subyacentes a Black Forest Labs: Flux Krea Dev (desarrollado con Krea AI, orientado a fotorrealismo y textura natural), Flux Dev (texto a imagen de alta calidad), Flux Schnell (generacion rapida para iteracion), Flux PuLID (consistencia facial con imagen de referencia sin fine-tuning), Flux Redux (transformacion preservando estructura y sujeto) y una ruta con LoRA personalizados. No se proporcionan datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO, y MuAPI se declara servicio independiente, no la API oficial de Black Forest Labs.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) con control de proporcion de aspecto (`1:1`, `16:9`, `9:16`, `4:3`, `3:4`, `3:2`, `2:3`, `21:9`, `9:21`) y de dimensiones (por defecto 1024x1024 en las rutas Dev y Schnell).
- Generacion de 1 a 4 imagenes por peticion en las rutas Krea Dev, Dev, Schnell, Redux y LoRA.
- Imagen a imagen con transferencia de estilo y reinterpretacion preservando estructura (`flux-redux`), con `prompt` e `image_url` obligatorios.
- Consistencia de identidad facial sin fine-tuning (`flux-pulid`) a partir de una imagen de referencia.
- Generacion con LoRA personalizados (`flux_dev_lora_image`) para personajes, estilos o marcas consistentes.
- Integracion en agentes mediante MCP remoto y en aplicaciones mediante REST; opcion `sync` para respuesta sincrona en Dev, Schnell y LoRA.
- Endpoint de estimacion de coste (`POST /models/flux-krea-dev/estimate-cost`) para calculo previo de gasto.
- No se documentan capacidades de texto generativo, voz, video ni tool calling fuera del protocolo MCP del servicio.

## Casos de uso

- Generacion de creatividades publicitarias en lote: llamadas a `flux-dev-image` o `flux-krea-dev` con hasta 4 imagenes por peticion y proporciones definidas por canal (9:16 para stories, 16:9 para cabeceras), con coste predecible de 0,015 USD por peticion y sin infraestructura GPU propia.
- Prototipado rapido de conceptos de UI: `flux-schnell-image` a 0,003 USD por peticion permite iterar decenas de variantes de una idea en fase de diseno antes de fijar una direccion visual.
- Fotografia de producto fotorrealista: `flux-krea-dev` esta orientado a evitar artefactos tipicos de imagen sintetica como piel plastica, iluminacion sobreexpuesta o texturas artificiales, adecuado para catalogos donde importan materiales y luz natural.
- Consistencia de personajes para narrativa o videojuegos: `flux-pulid` mantiene la identidad del sujeto a partir de una imagen de referencia sin entrenar un modelo propio, util para storyboards o avatares en distintos estilos.
- Reestilizado y mejora de material existente: `flux-redux` admite subir una imagen y un prompt para transferir estilo, dar acabado cinematografico o cambiar el estado de animo conservando la composicion original.
- Identidad de marca consistente: `flux_dev_lora_image` permite aplicar un LoRA propio a un estilo o marca registrada, manteniendo coherencia visual entre campanas a 0,015 USD por peticion.
- Automatizacion dentro de agentes: la integracion MCP (`claude mcp add` o configuracion de Cursor) deja disponible la generacion de imagenes como herramienta de un asistente con una sola clave y sin escribir clientes HTTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La documentacion solo aporta precios por peticion (Schnell 0,003 USD; Redux 0,01 USD; Krea Dev, Dev y LoRA 0,015 USD; PuLID 0,04 USD), leidos del endpoint `estimate-cost` el 30 de diciembre de 2026, y ninguna metrica de calidad como FID, CLIP score o win rate frente a otros modelos.

## Requisitos de hardware

- VRAM para inferencia: no aplica en cliente, ya que el servicio se consume por API REST o MCP sin descargar pesos.
- GPU recomendadas: no disponibles; el hardware de inferencia lo gestiona MuAPI.
- Cabida en GPU de consumo: no aplica al integrador. El equipo del desarrollador solo necesita conectividad HTTP y una clave API.
- Opciones de despliegue: cliente HTTP (`curl`, libreria de Python con el patron submit-and-poll de `generate.py`), servidor MCP remoto en `https://api.muapi.ai/mcp` y integracion en Cursor mediante `mcp_config.json`. No hay despliegue local con vLLM, llama.cpp, Ollama ni TGI porque no se distribuyen pesos.
- Latencia y throughput estimados: no disponibles. El flujo por defecto es asincrono (envio y consulta posterior por `request_id`); la opcion `sync` existe en Dev, Schnell y LoRA pero no se documenta su latencia.

## Comparativa con modelos similares

| Aspecto | Muapi/FLUX-API | FLUX (Black Forest Labs, pesos abiertos) | Otros servicios de imagen por API |
|---|---|---|---|
| Tipo | API REST gestionada por terceros | Pesos descargables y despliegue propio | APIs gestionadas de terceros |
| Parametros | No disponible | No disponible en esta informacion | No disponible |
| Contexto / prompt | Interfaz de prompt, limite no especificado | Segun la version del modelo | Segun el proveedor |
| Precio | Desde 0,003 USD por peticion (Schnell) | Coste de GPU en infraestructura propia | No disponible en esta informacion |
| Licencia | MIT solo para el codigo de ejemplo | No disponible en esta informacion | Depende del proveedor |
| Disponibilidad | Publica con clave API | Repositorios de modelos, no verificados aqui | Mercado de servicios gestionados |
| Confirmacion oficial | No es la API oficial de Black Forest Labs | Fuente original de los modelos | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: la etiqueta `inference: false` indica que no se puede ejecutar como modelo desde Hugging Face y no hay posibilidad de despliegue local ni de auditoria del modelo subyacente.
- La licencia MIT cubre unicamente el codigo de ejemplo. Las condiciones de uso de los modelos FLUX y del servicio MuAPI son independientes y no se detallan en la informacion disponible; cualquier uso comercial debe revisarse antes de produccion.
- MuAPI es un servicio independiente y no la API oficial de Black Forest Labs: puede haber desviaciones en versiones de modelo, limites de uso o calidad de salida respecto al proveedor original.
- Los precios pueden cambiar y las entradas con medios de referencia anaden coste; conviene consultar `estimate-cost` antes de ejecuciones grandes.
- El soporte de idioma declarado es solo ingles (`en`); no hay informacion sobre el rendimiento de los prompts en castellano.
- Uso en produccion de identidad facial: `flux-pulid` incorpora la cara de una persona desde una imagen de referencia; su uso exige consentimiento, cumplimiento de la legislacion aplicable y las condiciones de MuAPI, con riesgo de suplantacion si se aplica a terceros.
- No hay datos de sesgos, alucinacion visual ni evaluacion de calidad independiente para las variantes servidas; la caracterizacion de Flux Krea Dev como fotorealista es una afirmacion del proveedor, sin metricas publicadas.
- No se documentan SLA, limites de tasa, retencion de datos ni ubicacion de los servidores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/FLUX-API
- FLUX en MuAPI: https://muapi.ai/flux
- Playground (Flux Krea Dev): https://muapi.ai/playground/flux-krea-dev
- Claves API: https://muapi.ai/access-keys
- Base de la API REST: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
