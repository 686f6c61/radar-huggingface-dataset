# Muapi/Seed3D-3.0-API

## Resumen

Muapi/Seed3D-3.0-API es un repositorio de integracion, no un modelo descargable: recoge la documentacion de la API REST alojada que Muapi ofrece para invocar Seed3D 3.0, el modelo de generacion de mallas 3D a partir de imagenes desarrollado por ByteDance. El repositorio no contiene pesos; la licencia MIT declarada cubre unicamente el codigo de ejemplo, mientras que el servicio es de pago y gestionado por un tercero independiente de ByteDance.

El modelo resuelve la conversion de fotografias de un objeto (hasta seis vistas: frontal, trasera, izquierda, derecha, superior e inferior) en un modelo 3D texturizado con materiales PBR, con cinco niveles de calidad geometrica, texturas de 4K u 8K y siete formatos de exportacion (glb, obj, usd, usdz, fbx, 3mf, stl). Un segundo endpoint aplica texturas PBR a una malla GLB sin texturar a partir de fotos del mismo objeto.

Es relevante ahora porque expone un pipeline de image-to-3D de calidad de produccion mediante REST y MCP, sin necesidad de infraestructura GPU propia, con precios por peticion de 0,504 USD para image-to-3d y 0,288 USD para mesh-to-texture (tarifas consultadas el 30 de diciembre de 2026). Para desarrolladores que evaluan modelos, conviene distinguir este repositorio de una ficha de modelo: aqui la informacion disponible describe la interfaz de servicio, no la arquitectura interna de Seed3D 3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no describe la arquitectura interna de Seed3D 3.0) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de imagen a 3D; no aplica ventana de texto) |
| Tipos de cuantizacion | no disponible (servicio gestionado; no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo para el codigo de ejemplo; el servicio es de pago con terminos propios de Muapi) |
| Formato de pesos | no disponible (no hay pesos; salidas en glb, obj, usd, usdz, fbx, 3mf, stl) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura de Seed3D 3.0 en la documentacion disponible: ni tipo de red, ni numero de parametros, ni datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) ni innovaciones tecnicas del modelo. El repositorio se limita a documentar la API de inferencia gestionada por Muapi.

Lo que si se detalla es la interfaz de inferencia. El endpoint `POST /seed3d-3-0-image-to-3d` acepta hasta seis imagenes de referencia (`front_image_url` obligatoria; `back_image_url`, `left_image_url`, `right_image_url`, `top_image_url` y `bottom_image_url` opcionales), un parametro `geometry_quality` con cinco niveles (`low`, `medium`, `high`, `xhigh`, `ultra`, por defecto `medium`), `face_count`, `geometry_detail` (`micro` o `smooth`), `texture` (por defecto `true`), `texture_resolution` (`4k` u `8k`, por defecto `4k`) y `file_format` (por defecto `glb`). El endpoint `POST /seed3d-3-0-mesh-to-texture` recibe `mesh_url` y `front_image_url` (obligatorias) mas vistas opcionales, `texture_resolution`, `preserve_uv` (por defecto `false`) y `file_format`. La URL base es `https://api.muapi.ai/api/v1` y el flujo es asincrono: se envia la peticion, se obtiene un `request_id` y se consulta `GET /predictions/{request_id}/result`.

## Capacidades

- Generacion de modelos 3D texturizados a partir de fotografias de un objeto, con reconstruccion multi-vista de hasta seis angulos.
- Texturizado PBR de mallas GLB preexistentes a partir de fotos del mismo objeto, con opcion de preservar UV.
- Control de calidad geometrica en cinco niveles y ajuste de numero de caras (`face_count`) y detalle (`micro` o `smooth`).
- Texturas de alta resolucion (4K u 8K).
- Exportacion en siete formatos para flujos de renderizado, impresion 3D y motores graficos: glb, obj, usd, usdz, fbx, 3mf y stl (el endpoint de texturizado excluye stl).
- Integracion programatica mediante API REST con clave (`x-api-key`) y flujo asincrono de submit-and-poll.
- Integracion con agentes y asistentes mediante servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con bearer token), con configuracion documentada para Claude y Cursor.
- Especificacion OpenAPI disponible en el repositorio (`openapi.json`) para generacion de clientes.
- No dispone de capacidades de texto, razonamiento, codigo, matemáticas, vision general ni audio segun la informacion disponible.

## Casos de uso

- Catalogos de comercio electronico: convertir fotos de producto (frontal y trasera minimo, hasta seis vistas) en modelos GLB texturizados con PBR 4K para visores 3D web, gracias a `texture=true` y `texture_resolution=4k` por defecto.
- Prototipado de videojuegos y realidad aumentada: generacion rapida de assets con `geometry_quality` configurable (`low` para blockout o LODs, `ultra` para hero assets) y exportacion directa a `fbx` u `obj` compatible con Unreal, Unity o Blender.
- Impresion 3D: reconstruccion de piezas a partir de fotos y exportacion a `stl` o `3mf`, ajustando `face_count` y `geometry_detail` para obtener mallas manejables por laminadores.
- Realidad aumentada en iOS y USD Pipelines: el formato `usdz` permite flujos Quick Look y el formato `usd` integra los assets en pipelines de Omniverse o similares.
- Retexturizado de mallas existentes: el endpoint `mesh-to-texture` pinta materiales PBR sobre GLB sin textura usando fotos del objeto, con `preserve_uv=true` cuando la topologia UV original debe mantenerse en animaciones o rigs.
- Automatizacion agente-driven: registrar el servidor MCP de Muapi en Claude o Cursor permite que un agente genere modelos 3D bajo demanda dentro de un flujo de trabajo creativo, invocando las herramientas sin escribir codigo HTTP.
- Generacion por lotes: el patron submit-and-poll con `request_id` facilita encolar cientos de productos y recuperar resultados posteriormente, integrandose en pipelines de CI/CD de contenido 3D.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de calidad (Chamfer distance, PSNR de textura, FID u otras) ni comparaciones cuantitativas con otros modelos image-to-3D.

## Requisitos de hardware

- No requiere GPU local: la inferencia se ejecuta en la infraestructura gestionada de Muapi y se consume via REST o MCP.
- Los requisitos de hardware son del lado del cliente unicamente: conectividad HTTP, una clave de API y capacidad de almacenar los ficheros resultantes (mallas GLB, OBJ, USD, USDZ, FBX, 3MF o STL con texturas de 4K u 8K, cuyo tamano no se detalla).
- Opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI y similares): no disponibles, al no publicarse pesos.
- Latencia y throughput: no disponibles. La API es asincrona (submit-and-poll), por lo que las peticiones por lotes pueden paralelizarse, pero no se documentan tiempos por peticion.
- Coste por peticion como proxy de recursos: 0,504 USD en `image-to-3d` por defecto y 0,288 USD en `mesh-to-texture` por defecto, consultados via el endpoint `estimate-cost` el 30 de diciembre de 2026. Las opciones no por defecto y los medios de referencia pueden incrementar el precio.

## Comparativa con modelos similares

No hay datos de rendimiento ni especificaciones del modelo subyacente para comparar directamente con otros modelos image-to-3D de codigo abierto o comerciales. Comparativa estructural con alternativas de la misma categoria, segun disponibilidad publica:

| Modelo / servicio | Peso distribuido | Interfaz | Licencia / coste | Notas |
|---|---|---|---|---|
| Seed3D 3.0 via MuAPI (esta ficha) | No (servicio gestionado) | REST + MCP | MIT en codigo de ejemplo; 0,504 USD y 0,288 USD por peticion | Hasta 6 vistas, 5 niveles de calidad, texturas 4K/8K, 7 formatos |
| Modelos image-to-3D open source (p. ej. familia TripoSR, InstantMesh, Hunyuan3D) | Si, pesos descargables | Scripts y Gradio locales | Variable, mayoritariamente permisiva o de comunidad | No se dispone aqui de datos verificados de specs; consultar fichas individuales |
| APIs de terceros de image-to-3D | No | REST | De pago, tarifas variables | No disponible informacion comparable en la busqueda actual |

## Limitaciones y advertencias

- El repositorio no contiene pesos: para uso local o auditoria del modelo no es posible descargarlo desde esta ficha.
- Muapi es un servicio independiente y no la API oficial de ByteDance; los terminos, la disponibilidad y los precios los fija Muapi.
- Los precios indicados (0,504 USD y 0,288 USD) corresponden a la consulta del 30 de diciembre de 2026 y pueden cambiar; las opciones no por defecto y las imagenes de referencia pueden anadir coste. Verificar siempre con `estimate-cost` antes de ejecuciones grandes.
- La licencia MIT declarada cubre unicamente el codigo de ejemplo; el uso comercial del servicio queda sujeto a los terminos de Muapi y a la legislacion aplicable.
- Riesgo de reconstruccion deficiente en geometrias ocultas (zonas no cubiertas por las vistas disponibles), objetos transparentes o reflectantes, y escenas con oclusiones; el resultado depende de la calidad y cobertura de las fotos.
- La informacion disponible no documenta sesgos del modelo, politicas de moderacion de contenido, limites de tamano de imagen de entrada ni tasa de errores.
- El flujo es asincrono: los clientes deben gestionar `request_id`, reintentos y almacenamiento de resultados intermedios.
- Los idiomas soportados se listan como `en`; la API probablemente funciona con cualquiera, pero no hay documentacion al respecto.
- Las salidas deben cumplir los terminos de Muapi y la legislacion aplicable, especialmente en material potencialmente protegido por derechos de autor.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/Seed3D-3.0-API
- Seed3D 3.0 en MuAPI: https://muapi.ai/seed3d-3-0
- Playground: https://muapi.ai/playground/seed3d-3-0-image-to-3d
- Claves de API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP: https://api.muapi.ai/mcp
- Ficheros del repositorio: `generate.py`, `mcp_config.json`, `openapi.json`
