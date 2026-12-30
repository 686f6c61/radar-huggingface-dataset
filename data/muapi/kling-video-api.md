# Muapi/Kling-Video-API

## Resumen

Muapi/Kling-Video-API no es un modelo con pesos publicados, sino una guia de integracion para acceder mediante una API REST gestionada y de pago a los modelos de generacion de video texto-a-video de Kling AI (v2.5 Turbo Pro, v2.6 Pro, v3.0 Pro y v4.0). El repositorio lo mantiene Muapi, un servicio independiente que actua como intermediario con una sola clave de API y expone endpoints REST y un servidor MCP remoto. La licencia MIT del repositorio cubre unicamente el codigo de ejemplo, no los pesos ni el servicio.

El interes practico esta en que permite integrar generacion de video de alta gama (hasta 30 segundos, resolucion 4K y audio nativo en la variante v4.0) sin desplegar infraestructura de inferencia propia. El precio por peticion va desde 0,45 USD en el endpoint mas economico (`kling-v2.5-turbo-pro-t2v`, 5 segundos) hasta 16,47 USD en la configuracion maxima de `kling-4.0-text-to-video` (4K, 30 segundos).

No se publica informacion sobre arquitectura, numero de parametros, datos de entrenamiento ni resultados de benchmarks, ya que el modelo subyacente es propietario y solo se documenta su interfaz de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de Kling AI; el repositorio no contiene pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (servicio gestionado; sin pesos descargables) |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | MIT (solo cubre el codigo de ejemplo del repositorio; no los pesos ni el servicio de API) |
| Formato de pesos | no disponible (no hay pesos; acceso via API REST) |

Especificaciones de la interfaz de generacion, por endpoint:

| Endpoint | Duracion | Resolucion | Audio | Relacion de aspecto | Precio por peticion (USD) |
|---|---|---|---|---|---|
| `POST /kling-v3.0-pro-text-to-video` | 3-15 s (por defecto 5) | no disponible | por defecto true | 9:16, 16:9, 1:1 (defecto 16:9) | 0,48-0,96 (segun duracion mostrada: 3 s=0,48; 4 s=0,64; 5 s=0,80; 6 s=0,96) |
| `POST /kling-4.0-text-to-video` | 3-30 s (defecto 5) | 720p, 1080p, 4k (defecto 720p); SDR/HDR | audio nativo | 16:9, 9:16, 1:1, 21:9 | 0,785 (720p 5 s) hasta 16,47 (4K 30 s) |
| `POST /kling-v2.6-pro-t2v` | 5 o 10 s (defecto 5) | no disponible | por defecto true | 16:9, 9:16, 1:1 | 0,90 (5 s), 1,80 (10 s) |
| `POST /kling-v2.5-turbo-pro-t2v` | 5 o 10 s (defecto 5) | no disponible | no disponible | 1:1, 16:9, 9:16 (defecto 9:16) | 0,45 (5 s), 0,90 (10 s) |

## Arquitectura y entrenamiento

No disponible. El repositorio no publica datos sobre la arquitectura interna, el numero de parametros, el volumen o composicion de los datos de entrenamiento ni si se emplearon tecnicas de alineacion como RLHF o DPO, porque los modelos subyacentes son propietarios y se consumen como servicio.

Lo que si se documenta es la capa de integracion: una API REST con base en `https://api.muapi.ai/api/v1`, autenticacion mediante cabecera `x-api-key`, un patron asincrono de envio y sondeo (POST a `/predictions/{REQUEST_ID}/result`), un endpoint de estimacion de coste (`/models/{modelo}/estimate-cost`), un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y bearer token, y especificaciones OpenAPI incluida en el repositorio (`openapi.json`). Existen ejemplos de cliente en Python (`generate.py`) y configuracion para Cursor (`mcp_config.json`).

## Capacidades

- Generacion de video a partir de texto (text-to-video) en cuatro variantes de modelo segun calidad, duracion y coste.
- Clips de 3 a 30 segundos segun endpoint; hasta 15 segundos en v3.0 Pro, hasta 30 en v4.0, 10 en v2.6 Pro y v2.5 Turbo Pro.
- Audio nativo generado junto al video: parametro `generate_audio` en v3.0 Pro (por defecto true), `sound` en v2.6 Pro (por defecto true) y audio nativo indicado en v4.0.
- Control de relacion de aspecto: 1:1, 16:9, 9:16 y 21:9 (esta ultima solo en v4.0).
- Seleccion de resolucion en v4.0: 720p, 1080p y 4K, con rango dinamico SDR o HDR (HDR a 1080p y 4K).
- Prompts de hasta 8000 caracteres en v4.0.
- Consistencia de movimiento y fisica realista en escenas complejas segun la descripcion del endpoint v3.0 Pro.
- Integracion con agentes mediante MCP y llamadas REST desde aplicaciones, CI o flujos de automatizacion.
- No soporta tool calling del modelo en sentido LLM, vision ni razonamiento conversacional; la interfaz es generacion de video bajo demanda.

## Casos de uso

- Publicidad y contenido para redes sociales: generacion de clips verticales 9:16 de 5 a 10 segundos con audio nativo a partir de un prompt en texto, con coste por pieza controlado (desde 0,45 USD); adecuado por su rapidez de iteracion y precio predecible.
- Prototipado de escenas cinematograficas en preproduccion: el endpoint v3.0 Pro permite clips de hasta 15 segundos con movimiento de camara y coherencia fisica para validar planos antes de rodar.
- Generacion de fondos y secuencias para webs o apps interactivas: relaciones 1:1 y 16:9 permiten integrar clips en componentes web sin recortes.
- Contenido en alta resolucion para exhibicion o television: el endpoint v4.0 con 4K y HDR cubre requisitos de calidad de pantallas grandes en clips de hasta 30 segundos.
- Automatizacion de pipelines de contenido mediante MCP: agentes como Claude o Cursor pueden invocar la generacion de video desde una conversacion usando el servidor MCP remoto con bearer token.
- Generacion masiva por lotes con control de costes: el patron de sondeo asincrono (`request_id` + `/predictions/{id}/result`) y el endpoint `estimate-cost` permiten encolar producciones grandes y presupuestar antes de ejecutar.
- Creacion de videos fantasia o ciencia ficcion con iluminacion dramatica: el endpoint v2.6 Pro esta descrito para composiciones complejas y secuencias visualmente ricas, adecuado para contenidos narrativos breves.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El servicio es gestionado en la nube; no se ejecuta inferencia local.
- GPU recomendadas: no disponible. No hay pesos ni requisitos de inferencia locales documentados.
- Compatibilidad con GPU de consumo: no aplica, al no existir opcion local.
- Opciones de despliegue: acceso remoto via API REST (`https://api.muapi.ai/api/v1`) con cabecera `x-api-key`, y servidor MCP remoto (`https://api.muapi.ai/mcp`, streamable HTTP con bearer token). No se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El patron documentado es asincrono (envio y sondeo del resultado), sin cifras de tiempo de generacion.
- Requisitos del cliente: entorno con salida HTTP (curl o Python), y clave de API obtenida en `https://muapi.ai/access-keys`.

## Comparativa con modelos similares

| Aspecto | Muapi/Kling-Video-API | Generacion de video abierta con pesos (p. ej. familia Stable Video Diffusion, Wan, Mochi) | Otros servicios gestionados de video texto-a-video |
|---|---|---|---|
| Parametros | no disponible | disponibles en sus fichas | no disponibles |
| Contexto | no disponible | no disponible | no disponible |
| Resolucion maxima | 4K en v4.0 (HDR a 1080p y 4K) | no disponible en esta ficha | no disponible en esta ficha |
| Duracion maxima | 30 s (v4.0) | no disponible en esta ficha | no disponible en esta ficha |
| Audio nativo | si (v3.0 Pro, v4.0, v2.6 Pro) | no disponible en esta ficha | no disponible en esta ficha |
| Licencia | MIT solo para codigo de ejemplo; servicio de pago | segun cada modelo | segun cada proveedor |
| Ejecucion local | no | si | no |
| Precio | 0,45-16,47 USD por peticion segun endpoint y opciones | coste de GPU propia | no disponible en esta ficha |

No se dispone de datos verificados de benchmarks ni de parametros de los modelos comparables en la informacion proporcionada; la comparativa se limita a caracteristicas de interfaz y modelo de acceso.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar, inspeccionar, ajustar ni ejecutar el modelo localmente.
- Muapi es un servicio independiente y no la API oficial de Kling AI; la disponibilidad, latencia y estabilidad dependen de un tercero.
- Los precios son de pago por peticion y pueden cambiar; las entradas adicionales como medios de referencia pueden incrementar el coste. Conviene consultar `estimate-cost` antes de ejecuciones grandes.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el servicio ni los modelos subyacentes; el uso comercial del servicio se rige por los terminos de Muapi.
- Idiomas: los metadatos declaran solo ingles (`en`), por lo que la calidad de la generacion con prompts en otros idiomas no esta garantizada.
- No hay datos publicados de sesgos, tasas de alucinacion visual, fidelidad de la fisica ni evaluacion cualitativa reproducible.
- Las salidas deben cumplir los terminos de Muapi y la legislacion aplicable; no se documentan filtros de contenido especificos.
- El acceso requiere clave de API y conectividad; no se documenta modo offline ni integracion con frameworks de inferencia locales.
- La model card no especifica requisitos de formato de prompt mas alla de la longitud maxima de 8000 caracteres en v4.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Muapi/Kling-Video-API
- Producto Kling Video en Muapi: https://muapi.ai/kling-api
- Playground (Kling 3.0 Pro texto-a-video): https://muapi.ai/playground/kling-v3.0-pro-text-to-video
- Claves de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Kling-Video-API
- Servidor MCP: https://api.muapi.ai/mcp
- Base de la API REST: https://api.muapi.ai/api/v1
