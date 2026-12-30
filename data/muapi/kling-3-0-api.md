# Muapi/Kling-3.0-API

## Resumen

Muapi/Kling-3.0-API no es un modelo de pesos abiertos, sino una guia de integracion para acceder mediante API REST al modelo de generacion de video Kling 3.0 de Kling AI, comercializado por el agregador independiente MuAPI. El repositorio de Hugging Face no contiene pesos: su licencia MIT cubre unicamente el codigo de ejemplo, y el uso del modelo subyacente se factura por peticion.

La API expone cuatro endpoints: texto a video e imagen a video en dos niveles de calidad (Standard y Pro). Los endpoints aceptan prompts en ingles, relaciones de aspecto 16:9, 9:16 y 1:1, duraciones de 3 a 15 segundos y generacion de audio activada por defecto. El precio publicado va de 0,36 a 0,96 USD por peticion segun duracion y nivel.

Es relevante ahora porque permite integrar generacion de video de alta calidad en pipelines de produccion sin infraestructura GPU propia, con soporte para MCP (streamable HTTP) y una especificacion OpenAPI, lo que facilita su uso desde agentes y entornos de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario servido via API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT (solo codigo de ejemplo; el modelo es propietario) |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura, datos de entrenamiento ni proceso de alineacion en la informacion disponible. Se trata de un modelo propietario de Kling AI al que MuAPI expone mediante API REST.

Lo unico documentado es la interfaz: endpoints `POST /kling-v3.0-standard-text-to-video`, `POST /kling-v3.0-standard-image-to-video`, `POST /kling-v3.0-pro-text-to-video` y `POST /kling-v3.0-pro-image-to-video`, con base URL `https://api.muapi.ai/api/v1`. El flujo es asincrono: se envia la peticion, se recibe un `request_id` y se consulta el resultado en `/predictions/REQUEST_ID/result`. El nivel Pro se describe como capaz de escenas complejas, fisica realista y movimiento de camara natural con mayor consistencia temporal que versiones anteriores.

## Capacidades

- Generacion de video a partir de texto (text-to-video) en niveles Standard y Pro.
- Generacion de video a partir de una imagen (image-to-video), con soporte opcional de `last_image` para interpolar entre dos fotogramas.
- Generacion de audio integrada, activada por defecto (`generate_audio`).
- Relaciones de aspecto configurables: 16:9, 9:16 y 1:1.
- Duraciones de 3 a 15 segundos (por defecto 5).
- Prompts en ingles.
- Integracion mediante REST API con autenticacion por cabecera `x-api-key`.
- Consumo desde agentes mediante servidor MCP remoto (streamable HTTP, bearer token).
- Consulta de coste previo mediante el endpoint `estimate-cost`.

## Casos de uso

- Generacion de clips publicitarios cortos: el endpoint Pro text-to-video produce videos de hasta 15 segundos con movimiento de camara y fisica realista, adecuado para anuncios en redes sociales en formato 9:16 o 1:1.
- Animacion de fotografias de producto: image-to-video anima una imagen fija con consistencia temporal y preserva la estructura e iluminacion original, util para fichas de ecommerce.
- Creacion de contenido para redes sociales a bajo coste: el nivel Standard a 0,36 USD por un clip de 3 segundos permite iterar prompts sin infraestructura GPU.
- Prototipado rapido de escenas cinematograficas: la duracion configurable hasta 15 segundos y las relaciones de aspecto multiples permiten validar storyboards antes de una produccion mayor.
- Interpolacion de fotogramas clave: el campo `last_image` de los endpoints image-to-video permite generar transiciones entre dos imagenes, util para animaticos y efectos de morphing.
- Automatizacion desde agentes: el servidor MCP en `https://api.muapi.ai/mcp` permite que un agente (Claude, Cursor) solicite videos como parte de un flujo de trabajo multi-paso sin escribir codigo de integracion.
- Generacion de video con audio sincronizado: `generate_audio` activado por defecto simplifica la produccion de clips con sonido sin una etapa de postproduccion separada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere GPU local: la inferencia se ejecuta en la infraestructura de MuAPI y se accede por HTTP.
- Cliente minimo: cualquier entorno con conexion a internet y capacidad de hacer peticiones HTTP (curl, Python `requests`, etc.).
- No cabe en GPU de consumo porque no hay pesos que ejecutar localmente.
- Despliegue: llamadas REST a `https://api.muapi.ai/api/v1` o conexion MCP a `https://api.muapi.ai/mcp`.
- Latencia y throughput: no disponibles; el flujo es asincrono con sondeo de `request_id`.
- Coste por peticion: 0,36 a 0,72 USD en Standard y 0,48 a 0,96 USD en Pro para duraciones de 3 a 6 segundos (precios leidos el 30 de diciembre de 2026; las duraciones mayores no aparecen en la tabla de precios publicada).

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Duracion maxima | Audio | Precio | Licencia |
|---|---|---|---|---|---|
| Kling 3.0 via MuAPI | API REST gestionada | 15 s | Si (por defecto) | 0,36-0,96 USD/peticion | MIT (solo codigo); modelo propietario |
| Kling 3.0 API oficial de Kling AI | API del proveedor | no disponible | no disponible | no disponible | propietaria |
| Otros generadores texto-a-video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la informacion proporcionada, por lo que la comparativa se limita a la modalidad de acceso y al precio publicado.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo.
- MuAPI es un servicio independiente y no la API oficial de Kling AI; la disponibilidad y los precios pueden cambiar sin aviso.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el modelo subyacente ni los videos generados, que quedan sujetos a los terminos de MuAPI y a la legislacion aplicable.
- Los prompts solo se documentan en ingles.
- Los precios publicados solo cubren duraciones de 3 a 6 segundos; para duraciones de 7 a 15 segundos hay que consultar `estimate-cost`, y las entradas con medios de referencia pueden incrementar el coste.
- El flujo es asincrono con sondeo, lo que anade latencia frente a una llamada sincrona.
- No hay informacion sobre sesgos, tasas de alucinacion visual ni calidad medida con benchmarks.
- El modelo es propietario: no hay transparencia sobre datos de entrenamiento ni sobre el proceso de alineacion.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/Kling-3.0-API
- Kling 3.0 en MuAPI: https://muapi.ai/kling-3
- Playground: https://muapi.ai/playground/kling-v3.0-standard-text-to-video
- Claves de API: https://muapi.ai/access-keys
- Servidor MCP: https://api.muapi.ai/mcp
- Base URL de la API: https://api.muapi.ai/api/v1
