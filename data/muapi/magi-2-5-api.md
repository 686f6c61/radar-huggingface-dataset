# Muapi/Magi-2.5-API

## Resumen

Magi 2.5 es un modelo de generacion de video con audio nativo desarrollado por Sand AI, que se distribuye exclusivamente a traves de una API alojada y de pago operada por MuAPI. El repositorio Muapi/Magi-2.5-API no contiene pesos del modelo: es una guia de integracion que documenta los tres endpoints disponibles (texto a video, imagen a video y referencia a video), sus parametros y su estructura de precios.

El modelo genera clips de 4 a 30 segundos en resolucion 1080p con audio sincronizado, a un precio de 0,10 dolares por segundo de video de salida. Su principal diferenciador frente a Magi 2 es la capacidad de aceptar hasta 50 imagenes, 10 videos y 10 clips de audio como referencias simultaneas, lo que habilita flujos de generacion con consistencia de personajes, estilos y voces a partir de material multimedia de entrada.

Es relevante ahora porque la generacion de video con audio nativo mediante API elimina la infraestructura de GPU necesaria para modelos de difusion de video de gran tamano, y porque la exponibilidad del servicio mediante REST y MCP permite integrarlo directamente en agentes y pipelines de automatizacion de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT para el codigo de ejemplo del repositorio; la licencia del modelo no se especifica |
| Formato de pesos | No disponible: el repositorio no contiene pesos |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (transformer, difusion o hibrida), el numero de parametros, el volumen o composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. La model card unicamente declara el pipeline `text-to-video` y el tag `inference: false`, lo que confirma que la inferencia no se ejecuta localmente desde este repositorio.

La unica informacion tecnica disponible se refiere a las capacidades del endpoint: generacion a 1080p con audio nativo sincronizado, aceptacion de hasta 50 imagenes, 10 videos y 10 clips de audio como referencias, y soporte de relaciones de aspecto 16:9, 9:16, 1:1, 4:3, 3:4 y 21:9 (esta ultima no disponible en el modo imagen a video). En el modo referencia a video, las entradas se invocan en el prompt con identificadores como `@image_1` y `@image_2`.

## Capacidades

- Generacion de video a partir de texto en 1080p con audio sincronizado.
- Generacion de video a partir de una imagen (image to video), con soporte de imagen inicial y opcionalmente `last_image` para controlar el fotograma final.
- Generacion de video a partir de referencias multiples (reference to video): hasta 50 imagenes, 10 videos y 10 clips de audio, referenciables dentro del prompt.
- Audio nativo integrado en la generacion de video, activable o desactivable mediante el campo booleano `generate_audio`.
- Control de duracion entre 4 y 30 segundos en segundos enteros (5 segundos por defecto).
- Control de relacion de aspecto entre 16:9, 9:16, 1:1, 4:3, 3:4 y 21:9.
- Reproducibilidad controlada mediante parametro `seed`.
- Validacion de peticiones antes del cobro: prompts de 1 a 15.000 caracteres, duraciones de 4 a 30 segundos y videos de referencia de 2 a 30 segundos (30 segundos combinados).
- Integracion con servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con autenticacion bearer), compatible con clientes como Claude y Cursor.
- Soporte de tres endpoints REST diferenciados, con polling de resultados por `request_id`.

## Casos de uso

- Publicidad y contenido para redes sociales: generacion de clips verticales 9:16 de 4 a 10 segundos con audio integrado directamente desde un prompt, sin necesidad de producir un audio por separado. El coste de 0,50 a 1,00 dolares por pieza hace viable la generacion de variantes en A/B testing.
- Creacion de videos promocionales largos: los clips de hasta 30 segundos permiten cubrir piezas completas de producto o anuncios, con coste de 3,00 dolares por pieza y una sola llamada a la API.
- Consistencia de personajes en series de contenido: el endpoint de referencia a video con hasta 50 imagenes permite fijar el aspecto de un personaje recurrente y generar episodios sucesivos que mantengan identidad visual y de voz.
- Animacion de imagenes de archivo: el endpoint image to video permite animar fotografias o renders existentes con un prompt de movimiento de camara y accion, util para patrimonio audiovisual o catalogo de producto.
- Montaje semiautomatico con material de referencia: el modelo acepta hasta 10 videos y 10 clips de audio de entrada, lo que permite construir piezas que hereden estilo visual, ritmo y banda sonora de material de marca existente.
- Automatizacion de pipelines de contenido mediante agentes: la exposicion del servicio como servidor MCP y como API REST permite que un agente de IA lance generaciones, consulte resultados por `request_id` y encadene productos audiovisuales dentro de un flujo multi-paso.
- Evaluacion de conceptos creativos: los modos a 1080p con referencias multiples permiten producir mockups de alta resolucion de escenas o personajes antes de comprometer un rodaje, con coste trazable por segundo generado.
- Integracion en herramientas de edicion: el campo `seed` y la validacion de parametros permiten reproducir generaciones aprobadas y encajar la salida del modelo en flujos de postproduccion automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de calidad de video o audio (FVD, FAD, preferencia humana ni comparativas numericas con otros modelos de generacion de video).

## Requisitos de hardware

- VRAM para inferencia local: no aplicable. El repositorio no contiene pesos y la model card declara `inference: false`; el modelo solo esta disponible como API alojada.
- GPU recomendadas para servir el modelo: no disponibles, el servicio se operado por MuAPI como endpoint gestionado.
- Compatibilidad con GPU de consumo: no aplicable, la inferencia no se ejecuta en hardware del usuario.
- Opciones de despliegue: llamadas HTTPS al endpoint base `https://api.muapi.ai/api/v1`, cliente Python incluido en `examples/generate.py` (dependencia: `requests`) y servidor MCP remoto en `https://api.muapi.ai/mcp`.
- Hardware del cliente: cualquier maquina con acceso a red y una clave API; no requiere GPU ni VRAM.
- Latencia y throughput: no disponibles. No se documentan tiempos de generacion ni tasas de peticiones por minuto.
- Coste operativo: 0,10 dolares por segundo de video de salida; 5 s = 0,50 dolares, 10 s = 1,00 dolar, 30 s = 3,00 dolares; 0,07 dolares adicionales por cada segundo de video de referencia (10 s de clip con 8 s de referencia = 1,56 dolares). Las generaciones fallidas se reembolsan.

## Comparativa con modelos similares

| Modelo | Resolucion | Precio por segundo de salida | Imagenes de referencia | Videos de referencia | Audio de referencia | Misma clave API |
|---|---|---|---|---|---|---|
| Magi 2.5 (MuAPI) | 1080p | 0,10 USD | 50 | 10 | 10 | Si |
| Magi 2 (MuAPI) | 540p, 720p, 1080p | 0,03 / 0,06 / 0,08 USD | 10 | 5 | 5 | Si |

Magi 2.5 se posiciona frente a Magi 2 como la opcion de mayor calidad y mayor capacidad de referencia (5 veces mas imagenes, el doble de videos y audio), a cambio de un precio por segundo superior y de no ofrecer las resoluciones inferiores de 540p y 720p que si permiten los borradores economicos en Magi 2. No se dispone de datos de otros modelos comparables de generacion de video con audio nativo en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo: no es posible ejecutarlo en local ni auditar su arquitectura. La licencia MIT declarada cubre unicamente el codigo de ejemplo, no el modelo.
- No hay datos publicados sobre sesgos, calidad de generacion, latencia o tasa de fallos; cualquier evaluacion en produccion debe partir de una bateria de pruebas propia.
- El modelo solo declara soporte de ingles (`en`) en la model card, por lo que no hay evidencia de capacidad multilingue en prompts.
- La duracion minima es de 4 segundos y la maxima de 30, en segundos enteros; no se pueden generar clips mas cortos ni mas largos.
- Los videos de referencia estan limitados a 2-30 segundos cada uno y 30 segundos combinados, y se rechazan los archivos cuya duracion no pueda leerse.
- El coste es proporcional a la duracion de salida y al video de referencia, por lo que reintentos y prompts largos incrementan el gasto; las peticiones invalidas se rechazan antes del cobro y las generaciones fallidas se reembolsan, pero no hay garantia de calidad automatica.
- La relacion de aspecto 21:9 no esta disponible en el modo imagen a video.
- El uso de la API implica someterse a los terminos contractuales de MuAPI y a la legislacion aplicable, con obligaciones especificas sobre el contenido de salida.
- Requiere conexion permanente a un servicio de terceros y una clave API de pago; no existe camino de despliegue sin cuota de coste.
- No se publica informacion sobre arquitectura ni entrenamiento, lo que impide evaluar riesgos de reproduccion de sesgos del dataset.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Muapi/Magi-2.5-API
- Pagina de la API Magi 2.5: https://muapi.ai/magi-2.5
- Playground: https://muapi.ai/playground/magi-2.5-text-to-video
- Claves de API: https://muapi.ai/access-keys
- Documentacion de generacion de video: https://muapi.ai/docs/video-generation
- Guia en Python en GitHub: https://github.com/Anil-matcha/Magi-2.5-API
- Pagina de Magi 2: https://muapi.ai/magi-2
- Servidor MCP: https://api.muapi.ai/mcp
- URL base de la API REST: https://api.muapi.ai/api/v1
