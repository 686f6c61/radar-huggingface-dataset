# Muapi/Flux-Kontext-API

## Resumen

Muapi/Flux-Kontext-API no es un modelo con pesos publicados, sino una guía de integración para consumir la familia Flux Kontext de Black Forest Labs a través de la API REST alojada de MuAPI. El repositorio de Hugging Face contiene únicamente código de ejemplo, configuración de MCP y documentación del contrato de la API; la licencia MIT cubre ese código, no los modelos subyacentes.

Flux Kontext es una familia de modelos de generación y edición de imágenes texto-a-imagen (t2i) e imagen-a-imagen (i2i) desarrollada por Black Forest Labs. MuAPI ofrece seis endpoints diferenciados por variante y tarea: flux-kontext-dev-t2i, flux-kontext-pro-t2i, flux-kontext-max-t2i, flux-kontext-dev-i2i, flux-kontext-max-i2i y flux-kontext-effects. El precio por petición va de 0,02 a 0,05 USD según el endpoint, lo que hace la integración relevante para equipos que quieren añadir generación y edición de imágenes sin desplegar infraestructura GPU propia.

La relevancia práctica está en la abstracción: una única clave de API da acceso a las tres variantes (dev, pro y max) y a rutas de transformación de imagen, además de un servidor MCP remoto para integrar la generación de imágenes en clientes de agentes compatibles con el protocolo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no incluye pesos ni detalles de la arquitectura de Flux Kontext) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia gestionada por MuAPI) |
| Idiomas soportados | Inglés (`en`) según los metadatos del repositorio |
| Licencia | MIT para el código de ejemplo; los modelos subyacentes y el servicio tienen sus propios términos |
| Formato de pesos | No aplica: el repositorio no contiene pesos; la API devuelve imágenes |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de Flux Kontext. Lo que se sabe por el contrato de la API es que existen tres niveles de calidad (dev, pro y max) y dos modalidades principales: texto-a-imagen, con generación desde un prompt y opcionalmente una imagen de referencia para guiar la pose o el estilo, e imagen-a-imagen, que transforma una o varias imágenes de entrada manteniendo la estructura o la pose mientras cambia estilo, apariencia o detalles.

Los endpoints de generación aceptan `prompt` obligatorio, `aspect_ratio` (valores como `1:1`, `16:9`, `9:16`, `4:3`, `3:4`, `21:9`, `16:21`; `16:21` solo en t2i) y `num_images` entre 1 y 4. Los endpoints i2i añaden `images_list`, y el endpoint de efectos exige además `image_url` y permite seleccionar un efecto concreto entre trece opciones (Age Progression, Background Change, Cartoonify, Color Correction, Expression Change, Face Enhancement, Hair Change, Object Removal, Professional Photo, Scene Composition, Style Transfer, Time of Day y Weather Effect). No hay información sobre datos de entrenamiento, número de tokens, uso de RLHF/DPO ni innovaciones técnicas.

## Capacidades

- Generación de imágenes a partir de texto con control de relación de aspecto y hasta cuatro imágenes por petición.
- Edición imagen-a-imagen guiada por prompt, manteniendo estructura o pose de la imagen original.
- Generación con imagen de referencia opcional para guiar pose o estilo.
- Efectos predefinidos sobre imagen y vídeo mediante el endpoint `flux-kontext-effects`, con trece transformaciones estilizadas o cinematográficas.
- Tres niveles de calidad: dev para creación consistente y controlada, pro para generación rápida con flexibilidad creativa, y max para resultados fotorrealistas o cinematográficos con alto nivel de detalle.
- Integración mediante API REST con clave `x-api-key`, patrón de envío y sondización (`predictions/{REQUEST_ID}/result`) y un endpoint de estimación de coste previa.
- Servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP streamable y autenticación por token bearer, utilizable desde Claude y Cursor.
- Especificación OpenAPI y archivo de configuración de MCP incluidos en el repositorio.
- Idioma de los prompts: inglés.

## Casos de uso

- Marketing y creatividad: generar variantes de una pieza visual a partir de un prompt y una relación de aspecto específica (por ejemplo `9:16` para historias o `16:9` para banners) mediante `flux-kontext-pro-t2i` a 0,03 USD por petición, sin infraestructura GPU propia.
- Edición de producto en ecommerce: usar `flux-kontext-dev-i2i` para cambiar el fondo, el estilo o los detalles de una foto de producto manteniendo la pose y la estructura mediante `images_list`, y obtener hasta cuatro variantes por llamada.
- Retoque y flujos foto-a-arte: emplear `flux-kontext-max-i2i` a 0,05 USD por petición para refinar bocetos, transformar fotografías en ilustración y conservar la composición original.
- Retratos y visuales editoriales de alta gama: usar `flux-kontext-max-t2i` para renders de producto pulidos o figuras humanas fotorrealistas, reservando la variante cara solo para las piezas finales.
- Automatización de efecto concreto en lotes: invocar `flux-kontext-effects` para aplicar de forma reproducible un efecto fijo (por ejemplo Background Change o Object Removal) sobre una lista de `image_url` sin variabilidad creativa del modelo.
- Integración en agentes y entornos de desarrollo: registrar el servidor MCP de MuAPI en Claude o Cursor para que un agente pueda lanzar generaciones o ediciones de imagen como una tool más dentro de un flujo de trabajo conversacional.
- Prototipado de piezas de concept art y diseño de personajes: `flux-kontext-pro-t2i` cubre escenarios de prompts estilizados y fantasía con coherencia del sujeto a un coste bajo por iteración.
- Control de presupuesto en producción: consultar `estimate-cost` antes de un lote grande, porque el precio indicado (0,02–0,05 USD) corresponde a opciones por defecto y los inputs adicionales como media de referencia pueden encarecer la petición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica hardware local: el servicio es una API gestionada por MuAPI y el repositorio no contiene pesos que se puedan ejecutar en GPU propia.
- Cliente: basta con conectividad HTTPS y una clave de API; no se requiere VRAM ni GPU.
- Despliegue: llamadas HTTP REST (`https://api.muapi.ai/api/v1`) o cliente MCP (`https://api.muapi.ai/mcp`); no se documenta soporte de vLLM, llama.cpp, Ollama o TGI porque no hay pesos que servir.
- Latencia y throughput: no disponibles en la información proporcionada; el patrón documentado es asíncrono (submit y poll a `predictions/{REQUEST_ID}/result`).
- Si se quisiera autoalojar la familia Flux Kontext, habría que recurrir a la distribución oficial de Black Forest Labs, fuera del alcance de este repositorio.

## Comparativa con modelos similares

| Modelo o servicio | Tipo de acceso | Niveles disponibles | Precio por petición | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MuAPI Flux Kontext API (este repositorio) | API REST y MCP gestionados | dev, pro, max y effects | 0,02–0,05 USD (por defecto) | Código MIT | Hugging Face (guía) y `muapi.ai` |
| Flux Kontext oficial de Black Forest Labs | Repositorio oficial del modelo | No detallado en este repositorio | No disponible | No disponible | No disponible en este repositorio |
| Otros proveedores de API de Flux | No detallado en este repositorio | No disponible | No disponible | No disponible | No disponible |

La comparación detallada con alternativas queda limitada a los datos de este repositorio, que no documenta ni el modelo base oficial ni otros proveedores.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: los parámetros, cuantizaciones y requisitos de hardware de Flux Kontext no se pueden derivar de él.
- MuAPI es un servicio independiente y no la API oficial de Black Forest Labs; el rendimiento, la disponibilidad y los términos dependen de ese tercero.
- La licencia MIT de la model card cubre únicamente el código de ejemplo del repositorio, no los modelos subyacentes ni los términos de uso de la API ni los derechos sobre las imágenes generadas.
- Los precios indicados son lecturas del endpoint `estimate-cost` del 30 de diciembre de 2026 con opciones por defecto; pueden cambiar y los inputs adicionales (como media de referencia) pueden encarecer la petición.
- El idioma declarado es solo inglés, por lo que los prompts en castellano no están oficialmente soportados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que no aporta evidencia externa de uso o de calidad.
- Los resultados se devuelven de forma asíncrona y deben consultarse con `request_id`; los flujos de producción deben gestionar reintentos, expiración y errores de la API.
- Los usos están sujetos a los términos de MuAPI y a la legislación aplicable, especialmente en lo relativo a contenido generado y derechos de imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Flux-Kontext-API
- Página de Flux Kontext en MuAPI: https://muapi.ai/flux-kontext
- Playground (dev t2i): https://muapi.ai/playground/flux-kontext-dev-t2i
- Obtención de clave de API: https://muapi.ai/access-keys
- Base de la API: https://api.muapi.ai/api/v1
- Servidor MCP: https://api.muapi.ai/mcp
- Archivos del repositorio: `generate.py`, `mcp_config.json`, `openapi.json`
