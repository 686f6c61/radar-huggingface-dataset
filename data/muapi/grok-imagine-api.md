# Muapi/Grok-Imagine-API

## Resumen

Grok-Imagine-API es un repositorio de Hugging Face que no contiene pesos de modelo, sino una guia de integracion para acceder a Grok Imagine, el modelo de generacion de imagen y video de xAI, a traves de la API REST alojada de MuAPI. MuAPI es un servicio independiente que actua como intermediario: ofrece una unica clave de API para llamar a los endpoints de Grok Imagine sin necesidad de gestionar infraestructura propia.

El repositorio cubre cuatro endpoints: generacion de imagen a partir de texto, edicion de imagen con instrucciones en lenguaje natural, generacion de video a partir de texto y animacion de imagenes fijas a video. Los videos generados tienen una duracion de entre 6 y 30 segundos, con resoluciones de 480p o 720p y audio ambiental sincronizado. El precio por peticion parte de 0,05 USD para imagen y de 0,15 USD para video en 480p y 6 segundos.

La relevancia de este repositorio es practica: documenta el contrato de la API, los campos de entrada, la estructura de precios y la integracion mediante MCP (Model Context Protocol) para agentes y asistentes de codigo. La licencia MIT cubre unicamente el codigo de ejemplo, no los pesos ni el modelo subyacente, que son propiedad de xAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo alojado, no se publican detalles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo codigo de ejemplo; el modelo es propietario de xAI) |
| Formato de pesos | no disponible (no se distribuyen pesos; acceso via API REST) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo Grok Imagine en la documentacion disponible. El repositorio indica explicitamente que no contiene pesos y que se trata de una guia de integracion para una API alojada y de pago operada por MuAPI, un servicio independiente de la API oficial de xAI.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La unica informacion tecnica disponible se refiere a la interfaz de la API: cuatro endpoints REST, campos de entrada documentados, rangos de duracion y resolucion para video, y soporte de MCP mediante transporte HTTP con token bearer.

## Capacidades

- Generacion de imagen a partir de texto: produce 6 imagenes por peticion con relaciones de aspecto configurables (9:16, 16:9, 2:3, 3:2, 1:1).
- Edicion de imagen a partir de texto: transforma una imagen existente siguiendo instrucciones en lenguaje natural, preservando estructura, perspectiva e iluminacion.
- Generacion de video a partir de texto: clips cinematograficos de 6 a 30 segundos con movimiento fluido, iluminacion expresiva y audio ambiental.
- Animacion de imagen a video: convierte imagenes fijas en videos de 6 a 30 segundos con audio ambiental sincronizado.
- Modos de generacion de video: `fun`, `normal` y `spicy`.
- Resoluciones de video: 480p y 720p.
- Integracion mediante MCP: servidor remoto en `https://api.muapi.ai/mcp` con transporte HTTP y autenticacion bearer, compatible con clientes como Claude y Cursor.
- API REST con patron submit-and-poll: se envia la peticion y se consulta el resultado mediante `request_id`.
- Endpoint de estimacion de coste en vivo (`estimate-cost`).
- Soporte de imagenes de referencia mediante el campo `images_list`.

## Casos de uso

- Generacion rapida de concept art para produccion audiovisual: el endpoint de texto a imagen devuelve 6 imagenes por 0,05 USD, lo que permite explorar variaciones de una escena o personaje con coste marginal bajo antes de comprometerse con un diseno final.
- Edicion de imagenes en flujos de marketing: el endpoint de imagen a imagen permite sustituir objetos o evolucionar entornos manteniendo la perspectiva y la iluminacion originales, util para adaptar creatividades a distintos mercados sin rehacer la fotografia.
- Creacion de clips publicitarios cortos: el endpoint de texto a video genera clips de 6 a 30 segundos en 720p con audio ambiental, adecuado para anuncios de redes sociales donde el coste por pieza (0,30 USD en 720p y 6 segundos) es inferior al de un pipeline tradicional.
- Animacion de fotografias de producto: el endpoint de imagen a video convierte una imagen fija en un video con movimiento fluido, util para fichas de producto o catalogos interactivos.
- Integracion en agentes conversacionales mediante MCP: el servidor MCP permite que un asistente de codigo o un agente invoque la generacion de imagen o video como una herramienta mas, sin escribir codigo de integracion especifico.
- Prototipado de storyboards: un equipo de guion puede generar secuencias de video de 6 segundos por escena para validar ritmo y encuadre antes de rodar, con un coste predecible por plano.
- Automatizacion de contenido para redes: el patron submit-and-poll y el endpoint de estimacion de coste permiten construir pipelines batch que generan variantes de imagen y video con control de gasto previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere hardware propio: el modelo se ejecuta en la infraestructura de MuAPI y se accede mediante API REST.
- No hay requisitos de VRAM, GPU ni cuantizacion aplicables al usuario final.
- El cliente solo necesita conectividad HTTP y una clave de API (`MUAPI_API_KEY`).
- Opciones de despliegue: llamadas REST directas con `curl` o Python (script `generate.py` incluido), o integracion mediante el servidor MCP remoto en `https://api.muapi.ai/mcp`.
- Latencia y throughput: no disponibles. El patron es asincrono (submit-and-poll mediante `request_id`), por lo que la latencia depende de la cola del servicio.
- Coste por peticion: 0,05 USD para imagen (texto a imagen e imagen a imagen); 0,15 USD para video en 480p y 6 segundos; 0,75 USD en 480p y 30 segundos; 0,30 USD en 720p y 6 segundos; 1,50 USD en 720p y 30 segundos.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Duracion de video | Resoluciones | Precio de referencia | Licencia |
|---|---|---|---|---|---|
| Grok Imagine (via MuAPI) | API REST alojada | 6-30 s | 480p, 720p | Desde 0,05 USD (imagen) / 0,15 USD (video) | MIT solo para codigo de ejemplo; modelo propietario |
| API oficial de xAI | API oficial | no disponible | no disponible | no disponible | propietaria |
| Otros modelos texto a video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa tecnica con alternativas concretas. La unica comparacion documentada es la distincion entre la API de MuAPI y la API oficial de xAI, que el propio repositorio senala como servicios distintos.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo.
- MuAPI es un servicio independiente y no la API oficial de xAI; la disponibilidad y los precios pueden cambiar sin aviso.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden variar; las entradas como medios de referencia pueden incrementar el coste.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el modelo subyacente ni los resultados generados.
- Las salidas deben cumplir los terminos de MuAPI y la legislacion aplicable.
- Idioma soportado: unicamente ingles (`en`).
- No hay informacion publicada sobre sesgos, tasa de alucinacion, limites de contexto ni restricciones de uso comercial del modelo subyacente.
- El modo `spicy` sugiere contenido potencialmente sensible; no se documentan las restricciones asociadas.
- No se publican benchmarks ni metricas de calidad objetivas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Grok-Imagine-API
- Grok Imagine en MuAPI: https://muapi.ai/grok-imagine
- Playground: https://muapi.ai/playground/grok-imagine-text-to-image
- Obtener clave de API: https://muapi.ai/access-keys
- Servidor MCP: https://api.muapi.ai/mcp
- Script de ejemplo: `generate.py` (en el repositorio)
- Configuracion de Cursor: `mcp_config.json` (en el repositorio)
- Especificacion OpenAPI: `openapi.json` (en el repositorio)
