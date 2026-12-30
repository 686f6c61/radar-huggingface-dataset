# Muapi/Magi-Spicy-API

## Resumen

Magi Spicy API es una integracion alojada que expone los modelos de generacion de video de Sand AI (Magi 2 Spicy) a traves de la API REST de MuAPI. No es un modelo descargable: el repositorio de Hugging Face no contiene pesos, sino una guia de integracion, ejemplos de codigo y la documentacion de los endpoints disponibles. MuAPI es un servicio independiente y no la API oficial de Sand AI.

El modelo subyacente genera video con audio sincronizado (dialogo, efectos de sonido y musica) a partir de texto, de una imagen inicial o de un conjunto de referencias multimedia, con duraciones de entre 4 y 30 segundos y resoluciones de 540p, 720p o 1080p. Se comercializa como una variante de "moderacion relajada" de Magi 2 Spicy, lo que amplia el rango de prompts aceptados respecto a la version estandar.

Su relevancia practica radica en el acceso mediante una sola clave a tres rutas (text-to-video, image-to-video y reference-to-video), un servidor MCP remoto para integrarlo en agentes (Claude, Cursor) y un precio por peticion que empieza en 0,1875 USD para clips de 540p y 5 segundos. La licencia MIT del repositorio cubre unicamente el codigo de ejemplo, no los pesos ni el uso del servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de video de Sand AI; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (prompt de hasta 8000 caracteres; duracion de clip de 4 a 30 segundos) |
| Tipos de cuantizacion | no disponible (servicio alojado, sin pesos distribuidos) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (solo codigo de ejemplo; el servicio alojado se rige por los terminos de MuAPI) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente (familia Magi 2 Spicy de Sand AI) en la documentacion disponible. El pipeline declarado en Hugging Face es text-to-video, y las capacidades documentadas incluyen generacion conjunta de video y audio sincronizado, consistencia guiada por imagen final opcional y condicionamiento multimodal mediante hasta 10 imagenes, 5 videos y 5 clips de audio de referencia.

Tampoco se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La unica indicacion tecnica relevante es que la variante "Spicy" opera con una moderacion relajada, lo que afecta al filtrado de prompts pero no se describe en terminos de cambios de arquitectura o de entrenamiento.

## Capacidades

- Generacion de video text-to-video con audio sincronizado (dialogo, efectos de sonido y musica).
- Generacion de video image-to-video a partir de una imagen inicial, con guia opcional de fotograma final (`last_image`).
- Generacion de video reference-to-video condicionada por hasta 10 imagenes, 5 videos y 5 clips de audio de referencia.
- Control de formato: relaciones de aspecto 16:9, 9:16, 1:1, 4:3, 3:4 y 21:9.
- Salida en 540p, 720p y 1080p, con duraciones de 4 a 30 segundos.
- Prompts de hasta 8000 caracteres.
- Reproducibilidad mediante semilla (`seed`, rango 0-2147483647).
- Control de audio mediante el parametro `generate_audio` (activo por defecto).
- Integracion con agentes mediante servidor MCP remoto sobre HTTP con token bearer.
- Documento OpenAPI (`openapi.json`) para generacion de clientes.
- No se documentan capacidades de tool calling generico ni razonamiento multi-paso; se trata de un endpoint generativo de video, no de un LLM.

## Casos de uso

- Produccion de anuncios cortos para redes sociales: un clip vertical 9:16 de 5 a 15 segundos en 1080p con audio generado se obtiene con una unica peticion, lo que permite iterar rapidamente sobre variantes de prompt a 0,5 USD por clip.
- Prototipado de storyboards animados: usar image-to-video con `last_image` para interpolar entre dos fotogramas clave definidos por el equipo de arte y validar el ritmo de una escena antes de animarla en produccion.
- Creacion de contenido con personajes consistentes: reference-to-video admite hasta 10 imagenes y 5 videos de referencia, lo que permite mantener la apariencia de un personaje en una serie de clips de 4 a 30 segundos.
- Doblaje y sonorizacion rapida: `generate_audio` activo por defecto genera dialogo, efectos y musica alineados con la imagen, util para maquetas de spots o piezas explicativas sin pasar por un estudio de sonido.
- Integracion en flujos agenticos: el servidor MCP remoto (`https://api.muapi.ai/mcp`) permite que un asistente como Claude o un agente en Cursor solicite clips sobre la marcha como paso intermedio de un pipeline creativo.
- Generacion de clips de producto a partir de una fotografia de catalogo: image-to-video anima la imagen con una peticion de 720p y 5 segundos por 0,375 USD, adecuado para fichas de ecommerce con video corto.
- Exploracion creativa con paneles de variantes: fijar una semilla y variar solo el prompt permite comparar resultados de forma controlada para seleccion de conceptos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en local: no disponible. El repositorio no contiene pesos y MuAPI expone unicamente un servicio alojado (`inference: false` en la model card).
- VRAM y GPU recomendadas: no aplica, al no haber opcion de despliegue propio documentada.
- Opciones de despliegue: llamadas HTTP a `https://api.muapi.ai/api/v1` con cabecera `x-api-key`, o servidor MCP remoto en `https://api.muapi.ai/mcp` con autenticacion bearer.
- Latencia y throughput: no disponibles en la documentacion; el patron recomendado es asincrono, con envio de la peticion, obtencion de `request_id` y sondeo posterior del endpoint `/predictions/REQUEST_ID/result`.
- Coste por peticion (indicado por el autor, datos del 30 de diciembre de 2026): 540p/5 s a 0,1875 USD; 540p/30 s a 1,125 USD; 720p/5 s a 0,375 USD; 720p/30 s a 2,25 USD; 1080p/5 s a 0,5 USD; 1080p/30 s a 3 USD. Las medias de referencia pueden incrementar el coste; existe un endpoint `estimate-cost` para consultar el precio antes de una tanda.

## Comparativa con modelos similares

| Criterio | Magi Spicy (via MuAPI) | Alternativas de la misma categoria |
|---|---|---|
| Tipo de acceso | API REST alojada y MCP | no disponible en la informacion proporcionada |
| Modalidades | texto, imagen y referencias multimedia a video con audio | no disponible |
| Duracion maxima | 30 segundos | no disponible |
| Resolucion maxima | 1080p | no disponible |
| Licencia | MIT en el codigo de ejemplo; servicio sujeto a terminos de MuAPI | no disponible |
| Pesos descargables | no | no disponible |

No se dispone en la informacion proporcionada de datos comparables de otros modelos de texto-a-video para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible la ejecucion local ni la auditoria del modelo.
- MuAPI es un servicio independiente y no la API oficial de Sand AI; la disponibilidad y la SLA dependen de un tercero.
- La licencia MIT cubre unicamente el codigo de ejemplo, no el modelo ni el uso comercial del servicio subyacente, que se rige por los terminos de MuAPI y la legislacion aplicable.
- La variante "Spicy" aplica una moderacion relajada: los resultados pueden no ser aptos para distribucion comercial o para audiencias sensibles, y el usuario es responsable del cumplimiento legal del contenido generado.
- Idioma limitado a ingles segun los metadatos del repositorio.
- Se trata de un modelo gen<er>ador de video, no de un LLM: no hay soporte documentado de razonamiento, tool calling generico ni conversacion multi-turno.
- Riesgo de fosilizacion de sesgos y de alucinacion visual: no se publican detalles sobre los datos de entrenamiento ni evaluaciones de sesgo.
- El precio por peticion no es fijo: las opciones no listadas se facturan a los valores por defecto y las entradas de referencia pueden anadir coste; conviene consultar `estimate-cost` antes de ejecuciones grandes.
- La informacion en la model card corresponde a una instantanea del 30 de diciembre de 2026; los precios y los parametros aceptados pueden cambiar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Magi-Spicy-API
- Pagina del modelo en MuAPI: https://muapi.ai/magi-spicy
- Playground: https://muapi.ai/playground/magi-2-spicy-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Magi-Spicy-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Documento OpenAPI: `openapi.json` (incluido en el repositorio)
- Configuracion de MCP para Cursor: `mcp_config.json` (incluido en el repositorio)
- Script de ejemplo en Python: `generate.py` (incluido en el repositorio)
