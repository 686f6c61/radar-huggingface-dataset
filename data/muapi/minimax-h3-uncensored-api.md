# Muapi/MiniMax-H3-Uncensored-API

## Resumen

MiniMax H3 Uncensored API es una integracion de guia y codigo de ejemplo para acceder, mediante una API REST alojada y de pago, al tier "Spicy" de MiniMax H3 que ofrece MuAPI: rutas de generacion de video de MiniMax H3 con moderacion de contenido relajada. El repositorio no contiene pesos del modelo: es una guia de integracion de un servicio de terceros, y MuAPI es un proveedor independiente, no la API oficial de MiniMax.

El modelo subyacente resuelve generacion de video a partir de texto, de una imagen inicial o de referencias multimodales (imagen, video y audio), con audio nativo en el resultado, en resoluciones de 480p, 768p y 2K, con duraciones de entre 3 y 15 segundos segun el endpoint. La relevancia practica esta en que expone una capacidad de video generativo con audio sin necesidad de desplegar infraestructura propia: basta una clave de API, con precios por peticion que van desde 0,174 USD.

La ficha describe la API y su contrato (endpoints, campos, precios y limites), no una arquitectura de pesos abiertos. Los datos de arquitectura, parametros y entrenamiento del modelo MiniMax H3 subyacente no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio alojado de generacion de video; no se publican detalles de arquitectura) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible (no es un modelo de texto conversacional) |
| Tipos de cuantizacion | no aplica (API alojada, sin pesos descargables) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (cubre unicamente el codigo de ejemplo; los pesos no se distribuyen) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

Especificaciones adicionales de la API:

| Parametro | Valor |
|---|---|
| URL base | `https://api.muapi.ai/api/v1` |
| Autenticacion | cabecera `x-api-key` |
| Endpoints | `/minimax-h3-text-to-video-spicy`, `/minimax-h3-image-to-video-spicy`, `/minimax-h3-reference-to-video-spicy` |
| Resoluciones | 480p, 768p, 2k |
| Duraciones | 3-15 s (image-to-video desde 3 s; text-to-video y reference-to-video desde 5 s) |
| Relaciones de aspecto | 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 (y `adaptive` en reference-to-video) |
| Audio | audio nativo en el video generado (estereo en image-to-video) |
| Precio minimo | 0,174 USD por peticion (image-to-video, 480p, 3 s) |
| Precio maximo listado | 1,288 USD por peticion (2k, 8 s) |
| Protocolos | REST API; etiqueta MCP |
| Inferencia en Hugging Face | no (inference: false) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo MiniMax H3 subyacente en la documentacion disponible: no se especifican tipo de red (transformer, difusion o hibrida), numero de parametros, tokens de entrenamiento ni proceso de ajuste (RLHF, DPO u otros). El repositorio documenta exclusivamente el contrato de la API alojada.

Lo que si se detalla es el comportamiento funcional del pipeline: generacion de video con audio nativo a partir de texto, animacion de una imagen inicial con guia opcional de fotograma final, y generacion condicionada por referencias (hasta tres audios de referencia, ademas de imagenes y videos de referencia). El tier "Spicy" se describe como una ruta con moderacion relajada, no como un modelo distinto con pesos propios, y el propio autor aclara que "uncensored" no implica uso sin restricciones.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio nativo.
- Generacion de video a partir de una imagen inicial (image-to-video), con guia opcional de ultimo fotograma (`last_image`).
- Generacion de video condicionada por referencias: imagenes, videos y hasta tres audios de referencia.
- Salida en tres resoluciones (480p, 768p, 2K) y seis relaciones de aspecto configurables.
- Duraciones de 3 a 15 segundos segun endpoint.
- Audio nativo generado junto al video (estereo en image-to-video).
- Control de semilla (`seed`) en image-to-video para reproducibilidad.
- Marca de agua AIGC opcional (`aigc_watermark`).
- Acceso mediante REST API con clave unica y soporte declarado de MCP.
- Estimacion de coste previa mediante el endpoint `estimate-cost`.
- No se documentan capacidades de texto conversacional, razonamiento, codigo ni tool calling.

## Casos de uso

- Prototipado rapido de clips publicitarios: generar piezas de 5 a 8 segundos en 16:9 o 9:16 con audio nativo a partir de un prompt, sin infraestructura de GPU, con coste por peticion de entre 0,29 y 1,288 USD segun resolucion.
- Animacion de storyboards: usar image-to-video con una ilustracion o fotograma clave y, opcionalmente, `last_image` para fijar el encuadre final, util en previsualizacion de secuencias antes de producir.
- Creacion de contenido para redes sociales en formato vertical: el campo `aspect_ratio` admite 9:16 y la duracion es configurable hasta 15 segundos, lo que encaja con clips cortos.
- Generacion de video con continuidad de personaje o estilo: el endpoint reference-to-video acepta imagenes de referencia para mantener coherencia visual entre planos.
- Sincronizacion con audio de referencia: reference-to-video admite hasta tres audios de referencia, aplicable a montajes musicales o doblaje donde el ritmo del audio condiciona la generacion.
- Integracion en pipelines automatizados: el patron submit-and-poll (`request_id` y consulta de resultado) permite encadenar generaciones desde un backend o un agente con MCP sin gestionar modelos.
- Control de costes en produccion: consultar `estimate-cost` antes de lotes grandes evita sorpresas, ya que las referencias multimedia pueden incrementar el precio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requiere hardware propio: el modelo se consume como API alojada; no hay pesos que descargar ni VRAM que aprovisionar.
- Cliente: cualquier maquina con acceso HTTPS y capacidad de enviar peticiones JSON; el ejemplo usa `curl` y un script Python (`generate.py`).
- GPU recomendadas: no aplica para el usuario final; la inferencia la ejecuta MuAPI.
- Cabe en GPU de consumo: no aplica (servicio remoto).
- Opciones de despliegue: REST API con clave; etiqueta MCP para integracion en clientes compatibles. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no se distribuyen pesos.
- Latencia y throughput: no disponibles; el flujo es asincrono (envio y consulta de resultado por `request_id`).

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones del modelo subyacente MiniMax H3, por lo que no es posible una comparativa cuantitativa fiable.

| Criterio | MiniMax H3 Uncensored API (MuAPI) | Alternativas de video generativo alojadas |
|---|---|---|
| Tipo de acceso | API REST de pago, sin pesos | No disponible en la informacion proporcionada |
| Parametros | no disponible | no disponible |
| Contexto / duracion | 3-15 s por clip | no disponible |
| Resoluciones | 480p, 768p, 2K | no disponible |
| Precio | 0,174-1,288 USD por peticion | no disponible |
| Licencia | MIT solo para el codigo de ejemplo | no disponible |
| Disponibilidad | MuAPI, con clave de API | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es un modelo descargable ni autoalojable; depende por completo de la disponibilidad y las condiciones de MuAPI.
- MuAPI es un servicio independiente, no la API oficial de MiniMax; el tier "Spicy" es una descripcion comercial, no un producto de MiniMax.
- "Uncensored" no significa sin restricciones: las peticiones pueden seguir siendo rechazadas por moderacion y el uso debe cumplir los terminos de MuAPI y la legislacion aplicable.
- Contenido solo para adultos (18+); prohibido cualquier contenido sexual con menores; prohibido representar personas reales en contenido sexual o usar su imagen sin consentimiento.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el servicio ni el modelo subyacente.
- Los precios pueden cambiar y las entradas de referencia multimedia pueden incrementar el coste; hay que consultar `estimate-cost` antes de ejecuciones grandes.
- Idioma declarado: solo ingles (`en`) en los metadatos; el comportamiento multilingue de los prompts no esta documentado.
- Riesgo de alucinacion visual y de incoherencia temporal en clips largos: no se publican metricas de calidad ni evaluaciones.
- Latencia, limites de tasa y politica de retencion de datos no estan documentados en la informacion disponible.
- El endpoint text-to-video acepta duraciones de hasta 15 s, pero la tabla de precios solo lista hasta 8 s; el coste de duraciones superiores no esta disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/MiniMax-H3-Uncensored-API
- Pagina del servicio (tier Spicy): https://muapi.ai/minimax-h3-spicy
- Playground text-to-video: https://muapi.ai/playground/minimax-h3-text-to-video-spicy
- Gestion de claves de API: https://muapi.ai/access-keys
- Script de ejemplo: `generate.py` (incluido en el repositorio)
