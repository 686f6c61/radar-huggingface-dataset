# Muapi/Ovi-API

## Resumen

Ovi-API no es un modelo con pesos publicados, sino una guia de integracion para acceder a Ovi, un modelo de generacion de video y audio sincronizados, a traves de la API REST alojada de MuAPI. MuAPI es un servicio independiente y no el creador oficial del modelo. El repositorio de Hugging Face no contiene pesos: solo documenta los endpoints, los campos de peticion, los precios y un ejemplo en Python para enviar y consultar trabajos.

El modelo subyacente (Ovi) es un sistema unificado de generacion audiovisual que produce clips cortos de unos 5 segundos a 540p, tanto a partir de texto como a partir de una imagen mas un prompt descriptivo. Incluye sincronizacion labial, efectos de sonido de fondo y dialogo, lo que lo hace relevante para prototipado rapido de contenido audiovisual sin desplegar infraestructura propia de generacion de video.

El acceso se ofrece por peticion a 0,2 USD por defecto en ambos endpoints (`ovi-text-to-video` y `ovi-image-to-video`), con autenticacion mediante clave de API y soporte de un servidor MCP remoto para integrarlo en agentes y asistentes de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (servicio alojado, sin pesos) |
| Idiomas soportados | en |
| Licencia | MIT (cubre solo el codigo de ejemplo; el servicio es de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente, el numero de parametros, los datos de entrenamiento ni si se emplearon tecnicas como RLHF o DPO. La model card describe unicamente el comportamiento funcional: generacion de video con audio sincronizado a unos 5 segundos y 540p de resolucion, con soporte de entrada de texto o de imagen mas texto, sincronizacion labial, dialogo y efectos de sonido.

Lo que si esta documentado es la capa de integracion: una API REST con base `https://api.muapi.ai/api/v1`, dos endpoints (`POST /ovi-text-to-video` y `POST /ovi-image-to-video`), un mecanismo de envio y consulta por `request_id`, un endpoint de estimacion de coste (`POST /models/ovi-text-to-video/estimate-cost`) y un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y token bearer.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio sincronizado.
- Generacion de video a partir de una imagen y un prompt (image-to-video).
- Sincronizacion labial y soporte de dialogo en el clip generado.
- Audio de fondo y efectos de sonido generados junto al video.
- Duracion tipica de unos 5 segundos por clip.
- Resolucion de salida de 540p.
- Relacion de aspecto configurable en text-to-video: 9:16 o 16:9 (por defecto 16:9).
- Integracion mediante API REST con clave de API.
- Integracion con agentes mediante servidor MCP remoto.
- Idioma de los prompts: ingles.

## Casos de uso

- Prototipado de anuncios y piezas cortas: generar clips de unos 5 segundos a 540p con audio y dialogo a partir de una descripcion de escena, util para validar conceptos creativos antes de producir con herramientas profesionales.
- Animacion de imagenes de producto: usar `ovi-image-to-video` con una foto estatica y un prompt para obtener un clip con movimiento y sonido ambiental, adecuado para fichas de producto o redes sociales.
- Contenido vertical para redes: el parametro `aspect_ratio` permite fijar 9:16 y obtener directamente piezas para formatos verticales sin recorte posterior.
- Generacion de clips con locucion: la sincronizacion labial y el soporte de dialogo permiten crear escenas con personajes hablando, util para demostraciones o storyboards narrados.
- Integracion en agentes y asistentes: el servidor MCP remoto (`https://api.muapi.ai/mcp`) permite que un agente de codigo o un asistente con soporte MCP invoque la generacion de video como una herramienta mas.
- Pipelines automatizados de contenido: el patron de envio por `request_id` y consulta de resultado encaja en trabajos por lotes o en un pipeline de CI que genere material de demo bajo demanda.
- Estimacion de costes antes de ejecuciones grandes: el endpoint `estimate-cost` permite calcular el gasto por peticion antes de lanzar un lote, algo relevante a 0,2 USD por peticion por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica para inferencia local: el modelo se consume como servicio alojado y el repositorio no contiene pesos.
- No se requiere VRAM ni GPU en el cliente; basta con conectividad HTTPS al endpoint `https://api.muapi.ai/api/v1`.
- No hay opciones de despliegue local documentadas (ni vLLM, ni llama.cpp, ni Ollama, ni TGI) porque no se distribuyen pesos.
- La latencia y el throughput dependen del servicio: la API funciona por envio y consulta asincrona mediante `request_id`, y no se publican cifras de tiempo por clip.
- El coste de referencia es de 0,2 USD por peticion por defecto en ambos endpoints, con posibilidad de que las opciones adicionales o los medios de referencia incrementen el precio.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables ni datos de rendimiento frente a alternativas de generacion de video con audio.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: es una guia de integracion de una API de pago operada por MuAPI, un servicio independiente y no la API oficial del creador del modelo.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso del servicio esta sujeto a los terminos de MuAPI y a la legislacion aplicable.
- Los clips son cortos (tipicamente unos 5 segundos) y de 540p, lo que limita la calidad y duracion para usos de produccion.
- Solo se declara soporte de ingles en los prompts y en el dialogo.
- Los precios pueden cambiar y las entradas como medios de referencia pueden incrementar el coste; conviene consultar `estimate-cost` antes de ejecuciones grandes.
- El servicio depende de terceros: no hay garantia de disponibilidad, latencia ni reproducibilidad de resultados documentada.
- No se publica informacion sobre sesgos, riesgo de alucinacion visual o limitaciones de contenido del modelo subyacente.
- El acceso requiere clave de API y no se documenta un tier gratuito.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Ovi-API
- Ovi en MuAPI: https://muapi.ai/ovi
- Playground de Ovi text-to-video: https://muapi.ai/playground/ovi-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
