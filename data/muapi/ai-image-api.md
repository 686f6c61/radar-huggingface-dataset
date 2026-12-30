# Muapi/AI-Image-API

## Resumen

Muapi/AI-Image-API no es un modelo de IA, sino un repositorio de integracion que documenta una API REST alojada y de pago ofrecida por MuAPI para generar imagenes a partir de texto. El repositorio no contiene pesos de ningun modelo: actua como guia de uso y punto de entrada para desarrolladores que quieren llamar a modelos de imagen de terceros (GPT Image 2, Nano Banana Pro, Seedream 5.0 Pro, Midjourney V8, Imagen 4 Ultra, Z-Image Turbo, Flux-2-Klein-4B Turbo y Flux Schnell) mediante una unica clave de API y un formato de peticion homogeneo.

La propuesta de valor es la agregacion: MuAPI expone un endpoint por modelo bajo una base URL comun (`https://api.muapi.ai/api/v1`), con esquemas de campos documentados y un endpoint `estimate-cost` para consultar el precio antes de lanzar una ejecucion. Los precios publicados van desde 0,003 USD por peticion en Flux Schnell hasta 0,15 USD en GPT Image 2 a 4K y calidad alta. MuAPI es un servicio independiente y no la API oficial de los fabricantes de los modelos.

Es relevante en la practica porque permite comparar y orquestar varios generadores de imagen de alta gama sin integrar ocho SDK distintos, y porque incluye soporte de MCP entre sus etiquetas, lo que facilita conectarlo como herramienta en flujos basados en agentes. El codigo de ejemplo del repositorio se publica bajo licencia MIT; las condiciones de uso de los modelos subyacentes dependen de MuAPI y de los proveedores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de integracion de API; no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (prompts de hasta 20.000 caracteres en `gpt-image-2-text-to-image`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el codigo de ejemplo; el servicio es de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no define una arquitectura de red neuronal ni publica datos de entrenamiento. Lo que describe es una capa de API REST con base URL `https://api.muapi.ai/api/v1`, autenticacion mediante una unica clave y un endpoint `POST` por modelo. Los modelos subyacentes son propiedad de terceros y se acceden de forma remota, sin descarga de pesos (`inference: false` en los metadatos del repositorio).

Los endpoints documentados son `POST /gpt-image-2-text-to-image`, `POST /nano-banana-pro`, `POST /seedream-5.0-pro`, `POST /midjourney-v8`, `POST /google-imagen4-ultra`, `POST /z-image-turbo`, `POST /flux-2-klein-4b-turbo` y `POST /flux-schnell-image`. Existe ademas un endpoint de estimacion de coste por modelo, por ejemplo `POST /models/gpt-image-2-text-to-image/estimate-cost`, que devuelve el precio segun las opciones de resolucion y calidad. La parametrizacion comun incluye `prompt` (obligatorio) y `aspect_ratio`; segun el endpoint se anaden `resolution`, `quality`, `image_url`, `stylize`, `chaos`, `weird`, `negative_prompt` y `seed`.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante ocho modelos distintos accesibles por endpoint.
- Prompts largos de hasta 20.000 caracteres en `gpt-image-2-text-to-image`, orientados a instrucciones detalladas.
- Control de relacion de aspecto con valores especificos por modelo (`1:1`, `16:9`, `9:16`, `4:3`, `3:4`, `3:2`, `2:3`, `5:4`, `4:5`, `21:9`, `auto`).
- Seleccion de resolucion de salida: 1K, 2K y 4K segun el endpoint (Seedream 5.0 Pro llega a 2K; GPT Image 2, Nano Banana Pro y Flux-2-Klein-4B Turbo admiten hasta 4K en los casos documentados).
- Control de calidad de generacion (`low`, `medium`, `high`) en `gpt-image-2-text-to-image`.
- Generacion por lotes en Midjourney V8: cuatro imagenes por ejecucion.
- Guiado por imagen de referencia (`image_url`) en `midjourney-v8`.
- Ajustes esteticos especificos de Midjourney: `stylize` (0-1000), `chaos` (0-100), `weird` (0-3000), `seed` y `negative_prompt`.
- Consulta previa de coste mediante el endpoint `estimate-cost`.
- Integracion mediante REST API con clave unica y etiqueta `mcp` para su uso en flujos de agentes (sin detalle adicional en la documentacion proporcionada).

## Casos de uso

- Prototipado rapido de conceptos visuales: usar `flux-schnell-image` (0,003 USD por peticion) o `z-image-turbo` (0,007 USD) para generar decenas de variantes de una idea antes de comprometerse con un modelo mas caro; la baja latencia descrita para estos endpoints los hace adecuados para exploracion iterativa.
- Produccion de material fotografico de alta calidad: `google-imagen4-ultra` (0,06 USD) o `gpt-image-2-text-to-image` a 4K y calidad alta (0,15 USD) para piezas publicitarias o editoriales donde el realismo y el detalle textural son el criterio principal.
- Generacion de tipografia y composiciones complejas: `seedream-5.0-pro` (0,045 USD en 1K, 0,09 USD en 2K) y `gpt-image-2-text-to-image` con prompts de hasta 20.000 caracteres para piezas que requieren control de texto en imagen y coherencia entre varios personajes.
- Herramienta en un agente conversacional: exponer los endpoints como herramientas MCP para que un asistente genere imagenes bajo demanda a partir de la conversacion, eligiendo el modelo segun la calidad requerida y consultando `estimate-cost` antes de ejecutar.
- Tuberia de generacion con control estetico: `midjourney-v8` con `stylize`, `chaos`, `weird`, `seed` y `negative_prompt` para explorar estilos o fijar semillas y reproducir resultados en una campana; devuelve cuatro imagenes por ejecucion (0,10 USD).
- Control de costes en aplicaciones de pago por uso: integrar la llamada a `estimate-cost` en la logica de negocio para presupuestar cada peticion antes de enviarla, con precios que varian entre 0,003 y 0,18 USD segun modelo, resolucion y calidad.
- Enrutado dinamico entre modelos: usar el mismo esquema (`prompt` + `aspect_ratio`) para seleccionar en tiempo de ejecucion el modelo mas barato que cumpla los requisitos de resolucion, lo que simplifica el cambio de proveedor sin reescribir el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU local: la inferencia se ejecuta en los servidores de MuAPI (`inference: false` y "no model weights" en el repositorio).
- El cliente solo necesita conectividad HTTPS hacia `https://api.muapi.ai/api/v1` y una clave de API, por lo que puede ejecutarse desde portatiles, contenedores o funciones serverless sin acelerador.
- No hay requisitos de VRAM, GPU recomendada ni capacidad de consumer GPU aplicables al consumidor de la API.
- Opciones de despliegue: cualquier cliente HTTP (`curl`, Python `requests`, etc.); el repositorio ofrece ejemplos con `curl`. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI, que no aplican a una API remota.
- Latencia y throughput: no disponibles. El repositorio si describe cualitativamente varios modelos como de baja latencia (`flux-schnell-image`, `flux-2-klein-4b-turbo`, `z-image-turbo`), pero no publica cifras.
- Coste por ejecucion: de 0,003 USD (`flux-schnell-image`) a 0,18 USD (`nano-banana-pro` a 4k); la opcion mas cara documentada es `gpt-image-2-text-to-image` a 4K y calidad alta con 0,15 USD.

## Comparativa con modelos similares

| Servicio / ruta | Coste por peticion | Resolucion maxima documentada | Aspect ratios documentados | Licencia del codigo | Disponibilidad |
|---|---|---|---|---|---|
| Muapi/AI-Image-API (agregador, 8 endpoints) | 0,003 a 0,18 USD | 4K (varios endpoints) | de 4 a 10 ratios segun modelo | MIT (ejemplos) | Repositorio en Hugging Face, API de pago |
| MuAPI `flux-schnell-image` | 0,003 USD | no disponible | no disponible | MIT (ejemplos) | Dentro de MuAPI |
| MuAPI `flux-2-klein-4b-turbo` | 0,0104 USD | no disponible | no disponible | MIT (ejemplos) | Dentro de MuAPI |
| MuAPI `gpt-image-2-text-to-image` | 0,025 a 0,15 USD | 4K | `auto`, `1:1`, `16:9`, `9:16`, `4:3`, `3:4` | MIT (ejemplos) | Dentro de MuAPI |

No se dispone de datos de calidad, benchmarks ni condiciones de licencia de los modelos subyacentes en la informacion proporcionada, por lo que la comparativa se limita a precio, resolucion y opciones de la API.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo de modelo: no es posible descargarlo y ejecutarlo en local; todas las generaciones dependen de la disponibilidad y los cambios de MuAPI.
- MuAPI es un servicio independiente y no la API oficial de los fabricantes de los modelos anunciados; no se garantiza paridad con las APIs oficiales.
- Licencia: la MIT cubre solo el codigo de ejemplo. El uso del servicio esta sujeto a los terminos de MuAPI y de los proveedores originales, no documentados en el repositorio.
- Los precios son de pago por peticion y pueden cambiar; el propio autor advierte de que las entradas como medios de referencia pueden incrementar el coste y recomienda consultar `estimate-cost` antes de ejecuciones grandes.
- Los precios listados se leyeron del endpoint en vivo el 30 de diciembre de 2026 y las opciones no listadas se muestran con sus valores por defecto.
- El campo `language` del repositorio es `en`; no se documenta soporte multilingue de los prompts.
- No se publican benchmarks, latencias ni tasas de exito, por lo que la calidad real de cada endpoint no puede verificarse con datos de la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 30 de diciembre de 2026: no hay historial de uso que respalde la estabilidad del servicio.
- No se documentan politicas de moderacion, sesgos ni riesgos de alucinacion visual de los modelos subyacentes.
- Los campos aceptados varian por endpoint; una peticion que use opciones de un modelo en otro puede fallar, por lo que conviene validar el esquema en tiempo de ejecucion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/AI-Image-API
- AI Image en MuAPI: https://muapi.ai/ai-image-api
- Playground: https://muapi.ai/playground/gpt-image-2-text-to-image
- Claves de API: https://muapi.ai/access-keys
