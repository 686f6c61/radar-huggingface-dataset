# Muapi/Muse-Image-2-API

## Resumen

Muse Image 2 API no es un modelo con pesos publicados, sino una guia de integracion para acceder al modelo de generacion de imagenes Muse Image 2 de Meta a traves de la API REST alojada de MuAPI, un servicio independiente que no es la API oficial de Meta. El repositorio de Hugging Face no contiene pesos: su licencia MIT cubre unicamente el codigo de ejemplo, y el acceso al modelo se realiza mediante peticiones HTTP a `https://api.muapi.ai/api/v1` con una clave de API.

El servicio expone dos rutas principales: `muse-image-2-text-to-image`, que genera imagenes de 1K o 2K a partir de un prompt de texto en diez proporciones de aspecto, y `muse-image-2-edit`, que aplica una instruccion de texto sobre hasta 10 imagenes de referencia para ediciones, composiciones y transformaciones de estilo. El precio publicado es de 0,012 USD por imagen tanto en 1K como en 2K.

Es relevante ahora porque permite evaluar y usar un modelo de imagen de Meta sin desplegar infraestructura propia: basta una clave y una llamada REST, con soporte adicional de servidor MCP remoto para integrarlo en agentes y clientes compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un MoE segun la informacion disponible) |
| Longitud de contexto | no disponible; prompt de hasta 15000 caracteres |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (cubre solo el codigo de ejemplo; no hay pesos) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo (tipo de red, parametros, datos de entrenamiento ni tecnicas de alineacion). El pipeline declarado es text-to-image, y el repositorio anade soporte conceptual de image-to-image a traves de la ruta de edicion. Se sabe que el modelo es propiedad de Meta y que MuAPI lo oferta por API, pero no se detallan detalles de entrenamiento ni innovaciones tecnicas.

Lo que si esta documentado es la interfaz: dos endpoints REST (`POST /muse-image-2-text-to-image` y `POST /muse-image-2-edit`), resoluciones 1K y 2K, diez proporciones de aspecto (`1:1`, `2:3`, `3:2`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16`, `16:9`, `21:9`), prompts de hasta 15000 caracteres y, en edicion, hasta 10 imagenes de referencia. El flujo es asincrono: la peticion devuelve un `request_id` que se consulta en `GET /predictions/REQUEST_ID/result`.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en resolucion 1K o 2K.
- Edicion de imagenes guiada por instrucciones de texto (image-to-image), con hasta 10 imagenes de referencia.
- Composicion y transformaciones de estilo sobre imagenes de entrada.
- Diez proporciones de aspecto configurables, desde `1:1` hasta `21:9`.
- Prompts largos de hasta 15000 caracteres.
- Integracion mediante REST API con autenticacion por clave (`x-api-key`).
- Soporte de servidor MCP remoto (`https://api.muapi.ai/mcp`, streamable HTTP con bearer token) para clientes como Claude o Cursor.
- Documentacion OpenAPI incluida en el repositorio (`openapi.json`).
- No se documenta soporte de vision analitica, audio, video, tool calling generico ni razonamiento multi-paso; el modelo es exclusivamente de generacion/edicion de imagen.

## Casos de uso

- Generacion de ilustraciones para producto: el endpoint text-to-image crea imagenes 1K o 2K en la proporcion de aspecto adecuada (por ejemplo `4:5` para redes o `16:9` para web) a 0,012 USD por peticion, lo que permite prototipar catalogos completos con coste predecible.
- Edicion y retoque de fotografia de e-commerce: la ruta de edicion acepta hasta 10 imagenes de referencia y una instruccion de texto, util para sustituir fondos, unificar estilos entre variantes de un mismo producto o cambiar iluminacion.
- Composicion de escenas publicitarias: combinar varias imagenes de referencia en un endpoint de edicion permite crear composiciones con multiples elementos (personaje, producto, entorno) sin herramientas de diseno.
- Integracion en pipelines de agentes: el servidor MCP remoto permite que un asistente con acceso a MCP solicite imagenes o ediciones como una accion mas, util en flujos automatizados de marketing o documentacion.
- Generacion de recursos visuales para prototipado web: una llamada REST simple permite obtener fondos, ilustraciones o thumbnails de manera programatica desde un script o CI, reduciendo el tiempo de creacion de maquetas.
- Automatizacion de marketing por lotes: con prompts de hasta 15000 caracteres se pueden describir escenas complejas y lanzar lotes controlados, consultando antes el coste en `estimate-cost` para presupuestar.
- Creacion de variantes de estilo para contenido editorial: a partir de una imagen de referencia, la edicion aplica transformaciones de estilo consistentes a 1K o 2K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU local: el modelo se ejecuta en la infraestructura de MuAPI y se consume por API REST.
- Infraestructura minima del cliente: cualquier maquina con acceso HTTPS y capacidad de hacer peticiones HTTP; no hay requisitos de VRAM.
- Adecuado para entornos sin GPU, funciones serverless, portatiles y CI/CD que solo lanzan llamadas HTTP.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI porque no hay pesos disponibles; el despliegue es via REST, MCP o cualquier cliente HTTP/SDK personalizado.
- Latencia y throughput: no disponibles; el flujo es asincrono (submit + poll de `request_id`), por lo que la latencia depende del servicio.
- Coste: 0,012 USD por imagen en 1K y en 2K en ambos endpoints (precio leido del endpoint `estimate-cost` el 30 de diciembre de 2026); opciones con media de entrada pueden anadir coste.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones internas para comparar con modelos alternativos; se indica no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Image 2 (via MuAPI) | no disponible | prompt de hasta 15000 caracteres | no disponible | MIT sobre codigo de ejemplo; servicio de pago de MuAPI | API REST y MCP |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion; los modelos generativos de imagen pueden reproducir sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion visual: propio de modelos de generacion de imagen; los prompts deben revisarse y las salidas validarse antes de uso publico.
- Idiomas: la ficha declara solo ingles (`en`); no hay garantias de buen rendimiento con prompts en otros idiomas.
- Licencia: la licencia MIT del repositorio cubre unicamente el codigo de ejemplo. Los terminos de uso del modelo, las salidas y la API de MuAPI se rigen por los terminos del servicio; las salidas deben cumplir dichos terminos y la legislacion aplicable.
- No es la API oficial de Meta: MuAPI es un servicio independiente; el precio de 0,012 USD puede cambiar y debe verificarse en `estimate-cost` antes de ejecuciones grandes.
- No hay pesos: es imposible desplegar el modelo en local, auditar el modelo o hacer ajuste fino (fine-tuning).
- Las entradas con imagenes de referencia pueden incrementar el coste.
- Dependencia de terceros: la disponibilidad, la latencia y la politica de datos dependen de MuAPI, no del usuario.
- El flujo asincrono (submit + polling de `request_id`) debe gestionarse con reintentos y control de errores en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/Muse-Image-2-API
- Producto en MuAPI: https://muapi.ai/muse-image-2
- Playground: https://muapi.ai/playground/muse-image-2-text-to-image
- Claves de API: https://muapi.ai/access-keys
- Script de ejemplo (submit and poll): `generate.py` en el repositorio
- Configuracion MCP para Cursor: `mcp_config.json` en el repositorio
- Especificacion OpenAPI: `openapi.json` en el repositorio
- Servidor MCP remoto: https://api.muapi.ai/mcp
