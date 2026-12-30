# Muapi/Tripo3D-API

## Resumen

Muapi/Tripo3D-API es un repositorio de integracion que documenta el acceso, a traves de la API REST alojada de MuAPI, al servicio Tripo3D de generacion de mallas 3D a partir de texto, imagenes o vistas multiples. No contiene pesos: el repositorio solo incluye codigo de ejemplo, configuracion MCP (Model Context Protocol) y especificaciones OpenAPI. MuAPI es un servicio independiente y no la API oficial de Tripo.

El modelo subyacente cubre dos familias de endpoints, `tripo3d-p1` y `tripo3d-h31`, con modalidades text-to-3D, image-to-3D y multiview-to-3D. Las mallas de salida se entregan en formato `.glb`, con texturizado opcional, materiales PBR, topologia de cuadrilateros y limites de caras configurables (entre 48 y 20 000 en la familia P1, y entre 1 000 y 2 000 000 en la familia H31).

Su relevancia para desarrolladores radica en la simplicidad de la integracion: una unica clave de API, precios por peticion documentados (desde 0,2 USD) y soporte de MCP para agentes basados en herramientas. Los detalles de arquitectura del generador 3D no estan disponibles en la informacion publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio alojado; no se publican pesos ni arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (prompt de texto con maximo de 1024 caracteres) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT (cubre solo el codigo de ejemplo; el acceso al servicio se rige por los terminos de MuAPI) |
| Formato de pesos | no disponible (no hay pesos; salida en `.glb`) |

## Arquitectura y entrenamiento

La informacion publicada no describe la arquitectura del modelo generador 3D (denominadas familias `p1` y `h31` en los endpoints). El servicio expone parametros de generacion como `face_limit`, `texture`, `texture_quality` (`standard` o `detailed`), `geometry_quality` (`standard` o `detailed`), `pbr`, `quad` y `auto_size`, ademas de semillas independientes para modelo, imagen y textura.

La integracion se realiza via HTTP POST a `https://api.muapi.ai/api/v1` con autenticacion por cabecera `x-api-key`, y existe un servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con bearer token) que permite invocar las rutas desde agentes. No hay datos publicados sobre volumenes de entrenamiento, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de mallas 3D texturizadas a partir de texto (endpoints `tripo3d-p1-text-to-3d` y `tripo3d-h31-text-to-3d`).
- Generacion de mallas 3D a partir de una imagen de referencia (`tripo3d-p1-image-to-3d` y `tripo3d-h31-image-to-3d`).
- Reconstruccion 3D desde 2 a 4 imagenes tomadas desde angulos distintos con consistencia multivista (`tripo3d-h31-multiview-to-3d`).
- Control de calidad de textura y geometria (`standard` o `detailed`) en la familia H31.
- Materiales PBR opcionales (`pbr`).
- Topologia de cuadrilateros opcional (`quad`) orientada a activos para motores de juego.
- Ajuste del numero de caras mediante `face_limit`.
- Prompt negativo en `tripo3d-h31-text-to-3d`.
- Salida en `.glb`, descrita en la documentacion como estanca en image-to-3D y apta para motores, AR e impresion 3D.
- Integracion con agentes mediante servidor MCP y descripcion OpenAPI.

## Casos de uso

- Prototipado rapido de activos 3D para videojuegos: dado un prompt o una imagen conceptual, `tripo3d-h31-image-to-3d` con `quad` y `pbr` permite obtener una malla lista para importar en el motor y ajustar la carga poligonal con `face_limit`.
- Reconstruccion de objetos fisicos para AR o impresion 3D: varias fotos de un objeto (entre 2 y 4) alimentan `tripo3d-h31-multiview-to-3d`, que aprovecha la consistencia multivista para obtener geometria mas fiable en objetos asimetricos.
- Catalogos de comercio electronico: convertir fotos de producto en modelos 3D visualizables en web mediante `tripo3d-h31-image-to-3d` con `texture_quality=detailed`.
- Automatizacion creativa con agentes: el servidor MCP de MuAPI permite invocar la generacion 3D desde un asistente que reciba una descripcion y devuelva un `.glb` como artefacto intermedio.
- Generacion por lotes de variaciones de activos: el control de `model_seed`, `image_seed` y `texture_seed` facilita reproducir o explorar variantes sobre un mismo diseno en pipelines de produccion.
- Documentacion tecnica y diseno de producto: generar representaciones 3D a partir de un texto breve (hasta 1024 caracteres) para revisar proporciones antes de fabricar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: la generacion se ejecuta en la infraestructura de MuAPI; no hay pesos que cargar localmente.
- No hay requisitos de VRAM ni GPU para el usuario; solo se necesita acceso de red a `https://api.muapi.ai/api/v1`.
- El despliegue local se limita al cliente HTTP (por ejemplo, `generate.py` con patron de envio y consulta) o al servidor MCP remoto configurado en el cliente.
- Latencia y rendimiento: no disponibles; la llamada devuelve un `request_id` que se consulta despues en `/predictions/{id}/result`.
- Coste por persona: entre 0,2 USD y 0,5 USD por peticion segun el endpoint consultado el 30 de diciembre de 2026; puede variar y aumentar con entradas adicionales.

## Comparativa con modelos similares

| Servicio o modelo | Modalidades | Pesos abiertos | Precio por peticion | MCP | Licencia del repositorio |
|---|---|---|---|---|---|
| Muapi/Tripo3D-API (`p1` y `h31`) | Texto, imagen y multivista a 3D | No | 0,2 a 0,5 USD (p1 y h31 segun endpoint) | Si, servidor remoto | MIT (codigo de ejemplo) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion publicada para compararlo con otros generadores de 3D abiertos o alojados.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo con acceso a sus parametros.
- MuAPI es un servicio independiente, no la API oficial de Tripo; el comportamiento y la disponibilidad dependen de terceros.
- El precio indicado es puntual (30 de diciembre de 2026) y puede cambiar; conviene consultar `estimate-cost` antes de lotes grandes.
- Los textos de entrada estan limitados a 1024 caracteres.
- El idioma soportado es unicamente ingles.
- La licencia MIT cubre solo el codigo de ejemplo; el uso de la API se rige por los terminos de MuAPI y la legislacion aplicable.
- No hay informacion publica sobre sesgos, riesgo de artefactos geometricos, limites de calidad ni contexto de entrenamiento.
- No se han publicado metricas de evaluacion para establecer la fidelidad geometrica o la calidad de texturas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Tripo3D-API
- Tripo3D en MuAPI: https://muapi.ai/tripo3d
- Playground: https://muapi.ai/playground/tripo3d-p1-text-to-3d
- Obtener clave API: https://muapi.ai/access-keys
- Servidor MCP: https://api.muapi.ai/mcp
- OpenAPI: `openapi.json` en el repositorio
- Configuracion de Cursor: `mcp_config.json` en el repositorio
- Script de ejemplo: `generate.py` en el repositorio
