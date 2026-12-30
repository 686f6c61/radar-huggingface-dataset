# Muapi/AI-Photo-Effects-API

## Resumen

Muapi/AI-Photo-Effects-API no es un modelo de inteligencia artificial, sino un repositorio de integración que documenta el acceso a una API REST de pago gestionada por MuAPI para aplicar efectos fotográficos mediante transformaciones de imagen a imagen. El repositorio no contiene pesos del modelo; recoge ejemplos de código, definiciones de endpoints y la configuración para cliente MCP.

La API expone tres rutas: `image-effects` (efectos visuales, gradación de color y filtros cinematográficos), `nano-banana-effects` (transformaciones estilizadas, caricaturas, estilos 3D y looks virales) y `flux-kontext-effects` (transformaciones estilizadas sobre imagen, con control de prompt). Los precios publicados son 0,03 USD por petición en las dos primeras rutas y 0,04 USD en la tercera, con fecha de lectura del 30 de diciembre de 2026.

Es relevante porque ofrece acceso programático a pipelines de edición de imagen generativa sin necesidad de desplegar infraestructura de GPU propia, con autenticación mediante clave, endpoint de estimación de coste y servidor MCP remoto para agentes basados en herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (API gestionada; no se publica la arquitectura subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT (la licencia cubre únicamente el código de ejemplo; el servicio es de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura de los modelos subyacentes que ejecuta la API. El repositorio actúa como capa de integración sobre tres servicios de transformación de imagen: `image-effects`, `nano-banana-effects` y `flux-kontext-effects`. Los nombres de las dos últimas rutas sugieren el uso de modelos generativos de imagen, pero no se documenta si son transformers de difusión, modelos de imagen a imagen con atención multimodal ni ningún otro detalle técnico.

Tampoco se publican datos de entrenamiento, número de tokens, composición del dataset, ni si hubo procesos de RLHF o DPO. La documentación se limita a la interfaz HTTP: campos de entrada (`image_url` obligatorio y `name` opcional en todas las rutas; `prompt` obligatorio y `aspect_ratio` opcional en `flux-kontext-effects`), valores aceptados para cada parámetro `name` y el flujo de envío y consulta por `request_id`.

## Capacidades

- Generación y edición de imagen a partir de una URL de imagen de entrada (`image_url`).
- Efectos preset en `image-effects`: 19 opciones documentadas, entre ellas `Acryclic Ornaments`, `Advanced Photography`, `American Comic Style`, `Angel Figurine`, `Blurry Selfie`, `Cyberpunk`, `Felt 3D Polaroid`, `Glass Ball`, `Lofi Pixel Character` y `Landscape Mini World`, con `Angel Figurine` como valor por defecto.
- Efectos creativos en `nano-banana-effects`: 17 opciones documentadas, como `3D Figurine`, `16bit Game Character`, décadas (`1920s Decade`, `1950s Decade`, `1970s Decade`, `1980s Decade`), `Action Figure`, `American Gothic Art` y reinterpretaciones de obras y monumentos (`Mona Lisa Art`, `Vincent Van Gogh Art`, `Eiffel Tower Landmark`, `Great Wall of China Landmark`, `Statue of Liberty Landmark`, `Taj Mahal Landmark`).
- Control de proporción de aspecto en `nano-banana-effects`: `Auto`, `1:1`, `3:4`, `4:3`, `9:16`, `16:9`, `3:2`, `2:3`, `5:4`, `4:5` y `21:9`.
- Efectos guiados por prompt en `flux-kontext-effects`: 13 opciones documentadas, entre ellas `Age Progression`, `Background Change`, `Cartoonify`, `Color Correction`, `Expression Change`, `Face Enhancement`, `Hair Change`, `Object Removal`, `Professional Photo`, `Scene Composition`, `Style Transfer`, `Time of Day` y `Weather Effect`.
- Flujo asíncrono por `request_id`: el envío devuelve un identificador que se consulta posteriormente en `/predictions/REQUEST_ID/result`.
- Endpoint de estimación de coste (`/models/image-effects/estimate-cost`).
- Integración con agentes mediante servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con token bearer).
- Definición OpenAPI disponible en el repositorio (`openapi.json`).

## Casos de uso

- Generación de variantes estilizadas para marketing: a partir de una imagen de producto se aplica un preset como `Professional Photo` o `Scene Composition` para obtener versiones listas para redes sociales sin levantar un pipeline de difusión propio.
- Automatización de avatares para comunidades y videojuegos: el preset `3D Figurine` o `16bit Game Character` de `nano-banana-effects` convierte una selfie en un avatar con proporción controlada (`1:1`, `9:16`, etc.).
- Restauración y mejora de retratos en aplicaciones de consumo: `Face Enhancement`, `Hair Change` y `Color Correction` en `flux-kontext-effects` permiten a una app móvil ofrecer retoque avanzado mediante una única llamada HTTP.
- Eliminación de objetos en fotografías de forma programática: la opción `Object Removal` con un prompt descriptivo permite construir un editor web que borre elementos no deseados sin modelos locales.
- Integración en agentes conversacionales: el servidor MCP remoto permite que un asistente basado en herramientas invoque efectos fotográficos directamente, por ejemplo al pedir "aplica estilo cyberpunk a esta foto".
- Prototipado rápido de filtros para apps de edición: el coste de 0,03-0,04 USD por petición y el endpoint de estimación permiten calcular presupuestos antes de escalar a producción.
- Bots de Telegram o Discord que transforman imágenes enviadas por usuarios en décadas retro (`1950s Decade`, `1980s Decade`) o estilos artísticos, usando el flujo de envío y polling por `request_id`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de calidad de imagen (FID, CLIP score, LPIPS) ni comparativas con otros servicios de edición.

## Requisitos de hardware

- No se requiere hardware local: los modelos subyacentes se ejecutan en la infraestructura de MuAPI.
- La inferencia local está desactivada (`inference: false` en los metadatos del repositorio).
- Para el cliente basta con conectividad HTTP al dominio `api.muapi.ai` y la clave `MUAPI_API_KEY`.
- Opciones de despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el cliente puede integrarse como llamada REST convencional o como cliente MCP (compatible con Claude Desktop y Cursor, según la configuración documentada).
- Latencia y throughput: no disponibles. El carácter asíncrono del flujo (`request_id` + polling) indica que los tiempos de respuesta exceden el de una petición HTTP síncrona típica, pero no se publican cifras.
- Coste operativo estimado: 0,03 USD por petición en `image-effects` y `nano-banana-effects`, y 0,04 USD en `flux-kontext-effects`, según el endpoint `estimate-cost` consultado el 30 de diciembre de 2026; las referencias multimedia de entrada pueden incrementar el coste.

## Comparativa con modelos similares

| Aspecto | Muapi/AI-Photo-Effects-API | Edición local con modelos de difusión (p. ej. FLUX Kontext, SDXL) |
|---|---|---|
| Tipo de producto | API REST gestionada de pago con cliente MCP | Modelo con pesos descargables y ejecución local |
| Pesos disponibles | No | Sí (según licencia) |
| Coste | 0,03-0,04 USD por petición | Coste de GPU o cómputo local; sin pago por petición |
| Idioma documentado | en | depende del modelo |
| Licencia | MIT para el código de ejemplo; servicio propietario | variable (MIT, Apache 2.0, licencias comerciales) |
| Infraestructura necesaria | ninguna en cliente | GPU con VRAM suficiente (no especificada aquí) |
| Integración con agentes | MCP remoto out-of-the-box | requiere orquestación propia |
| Rendimiento cuantitativo | no publicado | depende del modelo y la métrica |

No se han localizado comparativas oficiales con otros servicios de edición fotográfica similares en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo; no es posible ejecutar los efectos localmente ni auditar los modelos subyactes.
- MuAPI es un servicio independiente y no la API oficial del creador del modelo; los términos y la disponibilidad pueden cambiar sin aviso.
- Los precios mostrados (0,03 y 0,04 USD) son una lectura del 30 de diciembre de 2026; los costes pueden variar y las referencias multimedia pueden añadir cargos no reflejados.
- La licencia MIT cubre únicamente el código de ejemplo, no el servicio ni los modelos subyacentes.
- El idioma documentado es inglés; no hay garantías de soporte multilingüe en los parámetros.
- Uso de imágenes de terceros: los resultados deben cumplir los términos de MuAPI y la legislación aplicable, especialmente en materia de derechos de imagen y propiedad intelectual.
- No se han publicado resultados de benchmarks ni evaluaciones de sesgos o tasas de alucinación visual.
- La lista de valores admitidos para `name` es cerrada; no se documenta un parámetro de prompt libre en `image-effects` ni en `nano-banana-effects`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/AI-Photo-Effects-API
- Página del servicio: https://muapi.ai/ai-photo-effects-api
- Playground: https://muapi.ai/playground/image-effects
- Obtención de clave API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/AI-Photo-Effects-API
