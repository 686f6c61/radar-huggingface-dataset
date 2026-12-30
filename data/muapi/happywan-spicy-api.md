# Muapi/HappyWan-Spicy-API

## Resumen

HappyWan Spicy API es un repositorio de integración de Muapi, un servicio independiente que expone mediante REST API los modelos de generación de vídeo HappyWan Spicy y HappyWan Prime Spicy, atribuidos a Alibaba en las etiquetas del autor. El repositorio no contiene pesos: actúa como guía de la API alojada y de pago, con ejemplos de llamadas, endpoints, campos de petición y precios por petición. Su relevancia radica en que permite acceder a generación de vídeo desde texto, imagen y vídeo con audio nativo sin desplegar infraestructura propia.

El pipeline declarado en Hugging Face es `text-to-video` y la inferencia no está habilitada en la plataforma (`inference: false`). Muapi no es la API oficial de Alibaba y la licencia MIT cubre únicamente el código de ejemplo. El precio mínimo publicado es de 0,2875 USD por petición en resolución 480p con 5 segundos de duración.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (servicio de API alojado; no se publica arquitectura del modelo subyacente) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; el campo `prompt` admite hasta 20000 caracteres |
| Tipos de cuantización | No disponible (no se distribuyen pesos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT, aplicable únicamente al código de ejemplo; el servicio es de pago y alojado |
| Formato de pesos | No disponible; el repositorio no contiene pesos |

## Arquitectura y entrenamiento

No se publica información sobre la arquitectura del modelo subyacente (familia transformer, difusión u otra), el número de parámetros, los datos de entrenamiento, el número de tokens ni el uso de técnicas de ajuste como RLHF o DPO. La información disponible describe únicamente la capa de servicio: una API REST con base URL `https://api.muapi.ai/api/v1`, autenticación mediante cabecera `x-api-key` y un flujo asíncrono en el que la petición devuelve un `request_id` que se consulta en `/predictions/REQUEST_ID/result`.

Los endpoints disponibles son `happywan-spicy-text-to-video`, `happywan-prime-spicy-text-to-video`, `happywan-spicy-extend`, `happywan-spicy-video-edit`, `happywan-prime-spicy-extend` y `happywan-spicy-image-to-video`. La variante Prime amplía las resoluciones hasta 4K y admite rango dinámico SDR y HDR. Se menciona soporte de MCP en las etiquetas del repositorio.

## Capacidades

- Generación de vídeo a partir de texto con clips de hasta 45 segundos y audio nativo, en resoluciones de 480p a 1080p (hasta 4K y HDR en la variante Prime).
- Generación de vídeo a partir de imagen: anima un primer fotograma y permite especificar un último fotograma opcional mediante `last_image`.
- Extensión de vídeo existente (`extend`): continúa un vídeo con segundos adicionales coherentes con la escena y el movimiento del original, a partir de `video_url`.
- Edición de vídeo guiada por texto (`video-edit`): cambia estilo, estación u objetos de un vídeo existente manteniendo la duración original.
- Control de formato y duración: relación de aspecto seleccionable entre `adaptive`, `21:9`, `16:9`, `4:3`, `1:1`, `3:4` y `9:16` (más `UHD` y `DCI` en Prime), y duración configurable con valor por defecto de 5 segundos.
- Audio nativo activable o desactivable mediante el campo `audio`, activado por defecto.
- Prompts extensos de hasta 20000 caracteres.
- Acceso programático mediante REST API y estimación de coste previa a la ejecución con el endpoint `estimate-cost`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del inglés.

## Casos de uso

- Publicidad y contenido para redes sociales: generación de clips verticales 9:16 o cuadrados 1:1 a partir de un prompt descriptivo, con audio nativo, para producir variantes rápidas de un mismo anuncio sin equipo de rodaje.
- Prototipado de guiones y storyboards: convertir descripciones de escena en clips de 5 segundos para validar el ritmo y la composición de una secuencia antes de la producción real.
- Animación de material fotográfico: usar `happywan-spicy-image-to-video` para animar una fotografía de producto o un fotograma clave, con la opción de fijar el último fotograma y controlar la transición.
- Ampliación de metraje existente: emplear `happywan-spicy-extend` para alargar un plano grabado añadiendo segundos coherentes con la escena, útil para cubrir huecos en montajes o generar transiciones más largas.
- Edición de vídeo sin regrabar: aplicar `happywan-spicy-video-edit` con una instrucción de texto para cambiar la estación del año, el estilo visual o un objeto concreto manteniendo la duración de la fuente.
- Generación de material en alta gama para cine o retail: la variante Prime con salida 4K y HDR permite producir planos de mayor calidad para pantallas grandes o escaparates digitales, a un coste de 3,1625 USD por petición en 4K y 5 segundos.
- Integración en pipelines automatizados: la API REST con autenticación por clave y el endpoint de estimación de coste permiten incorporar la generación de vídeo a flujos de contenido programados, con control previo del gasto por petición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de métricas de calidad de vídeo (FVD, CLIP score u otras), latencia ni throughput.

## Requisitos de hardware

- No se requiere hardware propio: el modelo se ejecuta en la infraestructura de Muapi y se consume como servicio alojado.
- VRAM estimada para inferencia local: no disponible, ya que no se distribuyen pesos ni se documenta el modelo subyacente.
- GPU recomendadas: no aplica para el uso previsto; no hay datos para inferencia local.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: acceso exclusivamente mediante REST API en `https://api.muapi.ai/api/v1`; no se ofrecen pesos en GGUF, safetensors ni formatos equivalentes, ni soporte documentado de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La API es asíncrona, con devolución de `request_id` y consulta posterior del resultado.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Resoluciones | Duración | Audio nativo | Licencia | Precio de referencia |
|---|---|---|---|---|---|---|
| HappyWan Spicy (vía Muapi) | API REST de pago, alojada | 480p, 720p, 1080p | Hasta 45 s | Sí (por defecto) | MIT solo para el código de ejemplo | 0,2875 USD (480p, 5 s) |
| HappyWan Prime Spicy (vía Muapi) | API REST de pago, alojada | Hasta 4K, SDR y HDR | Hasta 45 s | Sí (por defecto) | MIT solo para el código de ejemplo | 0,4312 USD (480p, 5 s); 3,1625 USD (4K, 5 s) |
| Otros modelos de vídeo texto-a-vídeo de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de terceros en la información proporcionada, por lo que no se puede establecer una comparación de calidad, parámetros o contexto frente a alternativas.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código del modelo: no es posible ejecutarlo en local ni auditarlo.
- Muapi es un servicio independiente y no la API oficial de Alibaba; la disponibilidad, el comportamiento y los precios dependen de un tercero.
- Licencia MIT aplicada solo al código de ejemplo; el uso del servicio implica un coste por petición y está sujeto a las condiciones de Muapi.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas como medios de referencia pueden incrementar el coste.
- Los precios publicados corresponden a 5 segundos de duración; duraciones mayores, hasta 45 segundos, no tienen tarifa desglosada en la documentación.
- Idioma soportado únicamente inglés según los metadatos; no se documenta rendimiento con prompts en castellano.
- Riesgo de alucinación visual y de incoherencias temporales no cuantificado: no hay benchmarks publicados.
- No se documentan sesgos, filtros de contenido ni políticas de moderación del servicio.
- No se especifican límites de tasa, tiempos máximos de espera ni garantías de nivel de servicio.
- Los campos `video_url` e `image_url` son obligatorios en los endpoints correspondientes, lo que exige alojar previamente los medios de entrada en una URL accesible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/HappyWan-Spicy-API
- Página del modelo en Muapi: https://muapi.ai/happywan-spicy
- Playground de texto a vídeo: https://muapi.ai/playground/happywan-spicy-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/HappyWan-API
