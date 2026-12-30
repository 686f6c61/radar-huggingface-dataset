# Muapi/MAI-Image-2.7-API

## Resumen

MAI-Image-2.7-API es un repositorio de integración que documenta el acceso a MAI Image 2.7, un modelo de generación y edición de imágenes de Microsoft, a través de la API REST alojada de MuAPI. No contiene pesos del modelo: es una guía de integración de un servicio de pago operado por un tercero independiente de Microsoft. El repositorio expone endpoints para generación texto-a-imagen y edición de imágenes con instrucciones en lenguaje natural, disponibles en dos niveles: MAI Image 2.7 estándar y MAI Image 2.7 Flash, este último más rápido y económico.

La propuesta resulta relevante para desarrolladores que necesitan evaluar o integrar generación de imágenes sin gestionar infraestructura de GPU: basta una clave de API para invocar los endpoints, con soporte de hasta 5 imágenes de referencia en tareas de edición, tamaños de 1K y 2K, fondos transparentes y salida en PNG, JPEG o WebP. El precio por petición indicado en la documentación es de 0,035 USD para el nivel estándar y 0,01 USD para Flash, tanto a 1K como a 2K, según la consulta al endpoint `estimate-cost` realizada el 30 de diciembre de 2026.

La arquitectura, el tamaño de parámetros y el contexto del modelo subyacente no se especifican en la información proporcionada; el repositorio se limita a la capa de API, la tarifa y los campos de entrada/salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo alojado, accesible solo vía API) |
| Parametros totales | No disponible |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible (prompt de hasta 32000 caracteres en la API) |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (solo el código de ejemplo; el modelo subyacente es propietario y se accede por API de pago) |
| Formato de pesos | No aplica: el repositorio no contiene pesos, solo guía de integración |

Especificaciones de la API expuesta:

| Endpoint | Función | Precio (USD/petición) |
|---|---|---|
| `POST /mai-image-2.7-text-to-image` | Texto a imagen, 1K/2K | 0,035 |
| `POST /mai-image-2.7-flash-text-to-image` | Texto a imagen (tier Flash) | 0,01 |
| `POST /mai-image-2.7-image-edit` | Edición con hasta 5 imágenes de referencia | 0,035 |
| `POST /mai-image-2.7-flash-image-edit` | Edición (tier Flash) | 0,01 |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura ni del proceso de entrenamiento del modelo MAI Image 2.7 en la información disponible. El repositorio documenta únicamente la interfaz: entrada de prompts de hasta 32000 caracteres, relación de aspecto configurable (por defecto 1:1), resolución 1K o 2K (y tamaños personalizados de hasta aproximadamente 4 megapíxeles según la descripción de los endpoints), fondo opaco o transparente, formatos de salida PNG, JPEG y WebP, y una lista de hasta 5 imágenes de referencia para las operaciones de edición.

La única innovación operativa destacada en la documentación es la exposición de dos niveles de servicio (estándar y Flash) con los mismos parámetros de entrada, lo que permite elegir entre calidad máxima y coste/latencia reducidos. El acceso se ofrece también mediante un servidor MCP remoto en `https://api.muapi.ai/mcp` (HTTP con streaming y token bearer), que facilita la integración con asistentes de código como Claude y Cursor.

## Capacidades

- Generación de imágenes a partir de texto con buena adherencia al prompt y texto legible dentro de la imagen (según la descripción del repositorio).
- Edición de imágenes mediante instrucciones en lenguaje natural.
- Combinación de hasta 5 imágenes de referencia en una sola petición de edición.
- Resoluciones de 1K y 2K, además de tamaños personalizados de hasta aproximadamente 4 megapíxeles.
- Fondos transparentes, útil para activos de diseño y composición.
- Salida en PNG, JPEG y WebP.
- Soporte de prompts largos de hasta 32000 caracteres.
- Acceso programático mediante REST API y servidor MCP remoto.
- No se documentan capacidades de visión de entrada más allá de la edición con imágenes de referencia, ni tool calling, agentes o modos de razonamiento (no disponibles).

## Casos de uso

- Generación automatizada de ilustraciones para contenidos editoriales: el endpoint texto-a-imagen con soporte de prompts de hasta 32000 caracteres permite describir escenas detalladas y obtener activos en 1K/2K con coste fijo por petición (0,01–0,035 USD), adecuado para pipelines de publicación con volumen medio.
- Edición de producto con fondos transparentes: la opción `background: transparent` y la salida en PNG permiten generar recortes de producto listos para catálogo o e-commerce sin postprocesado manual.
- Composición de múltiples referencias: el endpoint de edición admite hasta 5 imágenes de referencia, útil para combinar vistas de un mismo objeto o mezclar elementos de varios estilos en una única llamada.
- Prototipado de interfaces con un asistente MCP: al registrar el servidor MCP en Claude o Cursor, un desarrollador puede solicitar mockups o iconos directamente desde el entorno de código, agilizando la exploración visual.
- Generación de banners y material promocional con texto integrado: la capacidad documentada de renderizar texto legible dentro de la imagen reduce la necesidad de edición tipográfica posterior en piezas simples.
- Integración en flujos de automatización de marketing: mediante llamadas REST desde scripts o herramientas de orquestación (como n8n o cron jobs), se pueden generar variantes de creatividades a partir de plantillas de prompt, con estimación de coste previa mediante `estimate-cost`.
- Tier Flash para pruebas de concepto y borradores: el nivel Flash (0,01 USD) permite iterar sobre prompts antes de gastar en el nivel estándar, manteniendo los mismos parámetros de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Tampoco se documentan métricas de latencia ni throughput; únicamente se indica que el tier Flash es "más rápido" que el estándar, sin cifras concretas.

## Requisitos de hardware

- No aplica de forma directa: el modelo se consume como API alojada, de modo que no se necesita VRAM local ni GPU para la inferencia.
- Requisitos del cliente: únicamente conectividad HTTPS a `https://api.muapi.ai/api/v1`, una clave de API (`MUAPI_API_KEY`) y el envío de JSON; el patrón documentado es envío de la petición y consulta posterior del resultado mediante `request_id` (submit-and-poll), con ejemplo en `generate.py`.
- Despliegue: no hay opciones de despliegue local (vLLM, llama.cpp, Ollama o TGI no son aplicables porque no se distribuyen pesos).
- Alternativa de integración: servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP, token bearer), con configuración para Claude y Cursor.
- Latencia y throughput: no disponibles; el modelo de submit-and-poll sugiere procesamiento asíncrono, pero no se publican tiempos ni límites de peticiones por minuto.

## Comparativa con modelos similares

No disponible: no se incluye en la información proporcionada ningún conjunto de datos ni comparativa con modelos alternativos de generación de imágenes (por ejemplo, otros modelos texto-a-imagen accesibles por API), y no se dispone de métricas del modelo subyacente para establecer una comparación rigurosa.

Únicamente puede señalarse la diferencia interna entre los dos tiers ofrecidos:

| Tier | Endpoints | Precio 1K/2K | Nota |
|---|---|---|---|
| MAI Image 2.7 | texto-a-imagen y edición | 0,035 USD | Nivel estándar, mayor calidad |
| MAI Image 2.7 Flash | texto-a-imagen y edición | 0,01 USD | Más rápido y económico, mismos parámetros |

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: es una guía de integración para un servicio de pago operado por MuAPI, un tercero independiente de Microsoft, no la API oficial de Microsoft.
- La licencia MIT se aplica únicamente al código de ejemplo del repositorio; no se concede licencia alguna sobre el modelo subyacente, cuyo uso queda sujeto a los términos de MuAPI y a la normativa aplicable.
- Los precios indicados (0,035 USD estándar, 0,01 USD Flash) corresponden a la consulta al endpoint `estimate-cost` del 30 de diciembre de 2026 y pueden cambiar; las entradas adicionales, como medios de referencia, pueden incrementar el coste. Conviene verificar antes de ejecuciones masivas.
- No se documentan sesgos, tasas de alucinación ni límites de contenido; al tratarse de generación de imágenes, existe el riesgo habitual de texto renderizado incorrecto o artefactos, aunque la documentación afirma buen manejo de texto en imagen sin aportar pruebas independientes.
- Suposición de idioma: las etiquetas e información del repositorio indican soporte únicamente de inglés; no se garantiza la calidad de prompts en castellano.
- No se publican detalles de arquitectura, entrenamiento, revisión de seguridad ni límites de cuota, lo que dificulta evaluar riesgos en producción.
- El patrón de resultados asíncrono (submit-and-poll) implica gestión de `request_id` y reintentos en el código cliente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/MAI-Image-2.7-API
- MAI Image 2.7 en MuAPI: https://muapi.ai/mai-image
- Playground (texto a imagen): https://muapi.ai/playground/mai-image-2.7-text-to-image
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/MAI-Image-2.7-API
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
