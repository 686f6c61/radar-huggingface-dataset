# Muapi/HappyWan-Uncensored-API

## Resumen

HappyWan Uncensored API es el repositorio de integración de MuAPI para el nivel "Spicy" de la familia HappyWan, un conjunto de endpoints REST alojados que generan y editan vídeo a partir de texto, imágenes o vídeos de referencia. MuAPI es un servicio independiente y no la API oficial de Alibaba; el término "Uncensored" describe un nivel con moderación de contenido relajada, no un producto de Alibaba ni una ausencia total de restricciones.

Este repositorio no contiene pesos del modelo: es una guía de integración para una API de pago servida en la nube, con precios en dólares por petición calculados mediante el endpoint `estimate-cost`. Incluye variantes Spicy y Prime Spicy con generación de audio nativo, resoluciones de 480p a 1080p (y hasta 4K en Prime), clips de hasta 45 segundos, extensión de vídeo, edición guiada por instrucciones de texto y generación guiada por hasta 10 imágenes, 5 vídeos y 5 archivos de audio de referencia.

Es relevante ahora porque documenta una alternativa de vídeo generativo accesible sin infraestructura propia, con integración REST y soporte declarado de MCP, aunque con fuertes caveats de contenido (solo adultos) y de licencia (MIT aplicado únicamente al código de ejemplo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (servicio de API alojado; el repositorio no publica arquitectura del modelo) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (límite de prompt: 20.000 caracteres) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (cubre únicamente el código de ejemplo del repositorio) |
| Formato de pesos | No disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo subyacente. El repositorio documenta exclusivamente la capa de servicio: endpoints REST bajo `https://api.muapi.ai/api/v1`, campos de petición, resolución, duración, relación de aspecto, audio y precios. Se mencionan dos variantes de servicio, HappyWan Spicy y HappyWan Prime Spicy; esta última añade salida 4K con SDR y HDR.

Tampoco se publican datos sobre el entrenamiento (número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO) ni innovaciones técnicas concretas del generador. Cualquier afirmación sobre la arquitectura o el proceso de entrenamiento sería especulativa y no está respaldada por la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con duración de hasta 45 segundos y audio nativo.
- Generación de vídeo a partir de una imagen (image-to-video), con opción de fijar un último fotograma.
- Extensión de vídeo existente (extend), continuando escena y movimiento con nuevos segundos.
- Edición de vídeo guiada por instrucción de texto (cambio de estilo, estación u objetos), manteniendo la duración original.
- Generación guiada por referencias (reference-to-video) con hasta 10 imágenes, 5 vídeos y 5 archivos de audio, citables en el prompt como `Image1`, `Video1` o `Audio1`.
- Resoluciones de 480p a 1080p en las variantes Spicy y de 480p a 4K (SDR y HDR) en Prime Spicy.
- Soporte de distintas relaciones de aspecto (`adaptive`, `21:9`, `16:9`, `4:3`, entre otras).
- Integración mediante API REST con clave única y soporte declarado de MCP (Model Context Protocol).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos "thinking".

## Casos de uso

- Prototipado rápido de vídeo publicitario: generar clips de 5 segundos en 480p por 0,2875 dólares permite iterar promociones y conceptos creativos a bajo coste antes de pasar a resoluciones mayores.
- Creación de contenido de vídeo para redes sociales: los endpoints text-to-video e image-to-video generan clips verticales (21:9, 16:9, 4:3) con audio nativo, útiles para publicaciones de formato corto.
- Extensión de piezas de archivo: el endpoint `extend` continúa un vídeo existente manteniendo escena y movimiento, útil para alargar material rodado sin regrabar.
- Edición de postproducción ligera: `video-edit` cambia estilo, estación u objetos mediante instrucción textual conservando la duración original, lo que reduce trabajo de retoque en campañas estacionales.
- Generación condicionada por referencias de marca: `reference-to-video` permite combinar imágenes, vídeos y audio de referencia (hasta 10, 5 y 5 respectivamente) para mantener consistencia visual y sonora en series de piezas.
- Flujos automatizados vía MCP: la integración con MCP permite conectar los endpoints a asistentes y pipelines de producción creativa, orquestando solicitudes desde una herramienta basada en agentes.
- Manejo de costes previo a escala: el endpoint `estimate-cost` permite presupuestar por resolución y duración antes de lanzar lotes grandes, relevante en producción con cientos de peticiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia local: no aplicable. El servicio es una API alojada; no se distribuyen pesos ni se documentan requisitos de GPU para ejecutar el modelo.
- Cliente: cualquier entorno capaz de realizar peticiones HTTPS a `https://api.muapi.ai/api/v1` con una clave de API.
- Opciones de despliegue: no hay vLLM, llama.cpp, Ollama ni TGI para este servicio; el consumo es mediante REST o MCP.
- Latencia y throughput: no disponibles en la información proporcionada.
- Coste por petición (referencia, 5 segundos): 0,2875 dólares en 480p, 0,575 en 720p y 1,15 en 1080p para Spicy; 0,4312, 0,8625, 1,725 y 3,1625 en 4K para Prime Spicy.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables, por lo que la comparación se limita a modalidad de acceso y precio documentado.

| Modelo | Tipo de acceso | Resolución máxima | Duración máxima | Licencia / coste | Disponibilidad |
|---|---|---|---|---|---|
| HappyWan Uncensored API (MuAPI) | API REST/MCP alojada y de pago | 1080p (Spicy), 4K (Prime Spicy) | 45 s | MIT solo para el código de ejemplo; desde 0,2875 USD/petición | Disponible vía MuAPI |
| Alternativas text-to-video | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo para adultos (18+). El servicio prohíbe contenido sexual con menores y el uso de la imagen de personas reales sin consentimiento.
- "Uncensored" no significa ausencia de moderación: las peticiones pueden ser rechazadas por el sistema de moderación.
- El repositorio no contiene pesos; no es posible inspeccionar, auditar ni autoalojar el modelo.
- Licencia MIT aplicada únicamente al código de ejemplo; el uso del servicio se rige por los términos de MuAPI y la legislación aplicable.
- MuAPI es un servicio independiente y no la API oficial de Alibaba; la marca "HappyWan" en el nombre del servicio no implica respaldo del fabricante original.
- Los precios pueden cambiar y las entradas como medios de referencia pueden incrementar el coste; se recomienda consultar `estimate-cost` antes de ejecuciones grandes.
- Idioma soportado limitado a inglés según los metadatos del repositorio.
- No hay información sobre sesgos, riesgo de alucinación visual, consistencia temporal ni evaluación cualitativa de la salida.
- El repositorio figura con 0 descargas y 0 likes y fue creado y actualizado el mismo día (31 de diciembre de 2026), por lo que no existe histórico de uso ni validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/HappyWan-Uncensored-API
- Página del servicio HappyWan Spicy en MuAPI: https://muapi.ai/happywan-spicy
- Playground text-to-video: https://muapi.ai/playground/happywan-spicy-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/HappyWan-API
