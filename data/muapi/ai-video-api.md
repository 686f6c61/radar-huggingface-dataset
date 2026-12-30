# Muapi/AI-Video-API

## Resumen

Muapi/AI-Video-API no es un modelo de IA, sino un repositorio de Hugging Face que actúa como guía de integración para acceder, mediante una única clave, a una API REST alojada y de pago de generación de vídeo a partir de texto (text-to-video). El repositorio no contiene pesos del modelo: todo el cómputo ocurre en los servidores de MuAPI, un servicio independiente que no es la API oficial de los fabricantes de los modelos subyacentes.

La API expone siete endpoints que enrutan a distintos modelos de vídeo: Seedance 2.5 y Seedance 2.0 Mini, Wan 3.0, Veo 3.1 de Google, FLUX 3 de Black Forest Labs, Vidu Q3 Pro y PixVerse V6. Los parámetros disponibles varían por endpoint, pero en general permiten seleccionar resolución (de 360p a 4K), duración (hasta 30 segundos en los modelos más capaces), relación de aspecto, semilla y audio sincronizado opcional. Los precios por petición oscilan entre 0,05 y 51 dólares según modelo, resolución y duración.

Es relevante ahora porque empaqueta varios generadores de vídeo de vanguardia bajo una interfaz REST uniforme y un único sistema de facturación, con soporte declarado para MCP, lo que facilita su integración en agentes y pipelines de automatización de contenido sin gestionar claves ni cuotas de cada proveedor por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (API agregadora de modelos de difusión de terceros; el repositorio no contiene pesos ni especifica arquitecturas) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se trata de un MoE propio) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (inferencia gestionada en servidor; no se exponen pesos) |
| Idiomas soportados | Inglés (`en`); es el idioma declarado para los prompts |
| Licencia | MIT para el código de ejemplo del repositorio; el uso de los modelos subyacentes se rige por los términos de MuAPI y de cada fabricante |
| Formato de pesos | No disponible (el repositorio no incluye pesos; acceso exclusivamente vía API REST) |

## Arquitectura y entrenamiento

El repositorio es una guía de integración, no un modelo entrenado por Muapi. Los modelos subyacentes (Seedance, Wan, Veo, FLUX 3, Vidu, PixVerse) pertenecen a terceros y de ellos únicamente se documenta su comportamiento a través de la API: resolución de salida, duración máxima, generación de audio sincronizado y control de relación de aspecto. No se publica información sobre arquitectura interna, número de parámetros, datos de entrenamiento, tokens consumidos ni métodos de alineación como RLHF o DPO.

La innovación práctica del repositorio es de capa de servicio: una base URL común (`https://api.muapi.ai/api/v1`), un endpoint de estimación de coste por modelo (`POST /models/{modelo}/estimate-cost`), campos de petición normalizados (por ejemplo `duration`, `aspect_ratio`, `seed`, `resolution`, `draft`) y soporte MCP para la integración de agentes.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) mediante siete modelos distintos según el endpoint elegido.
- Control de resolución de salida: desde 360p hasta 4K según el modelo (Seedance 2.5 admite 480p, 720p, 1080p y 4K; PixVerse V6 y Vidu Q3 Pro hasta 1080p).
- Control de duración variable: hasta 30 segundos en Seedance 2.5 y Wan 3.0; hasta 20 segundos en FLUX 3; hasta 15 segundos en PixVerse V6 y Seedance 2.0 Mini; episodios de 1 a 4 segundos en Vidu Q3 Pro.
- Relación de aspecto seleccionable en Seedance 2.5: `adaptive`, `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9` y `9:21`.
- Generación de audio sincronizado opcional en Wan 3.0, FLUX 3 y PixVerse V6.
- Control de semilla (`seed`, rango -1 a 4294967295) para reproducibilidad en Seedance 2.5.
- Modo borrador (`draft` y `draft_request_id`) y salida de alto bitrate (`high_bitrate`) en Seedance 2.5.
- Consumo mediante API REST con autenticación por clave y soporte declarado para MCP (invocación desde agentes).
- Estimación de costes por petición mediante endpoint dedicado.

## Casos de uso

- Automatización de contenido para redes sociales en formato vertical: usando `aspect_ratio: 9:16` y clips de unos segundos en Seedance 2.5 o PixVerse V6, se pueden generar piezas para Shorts, Reels o TikTok de forma programática desde un back end, por un coste de entre 0,165 y 1,70 dólares por clip según resolución.
- Publicidad y creatividades a alta resolución: Seedance 2.5 a 1080p o 4K y Veo 3.1 a 4K permiten producir tomas promocionales de hasta 30 segundos; el coste (4,25 a 51 dólares por petición) se concentra en las piezas finales mientras las variaciones se prueban en 480p o con modo borrador.
- Prototipado rápido de guiones: Vidu Q3 Pro con clips de 1 a 4 segundos a 360p cuesta entre 0,05 y 0,20 dólares, lo que permite iterar sobre una idea o storyboard con decenas de variantes a bajo coste antes de renderizar la versión definitiva.
- Generación de vídeo con sonido integrado: Wan 3.0, FLUX 3 y PixVerse V6 producen audio sincronizado en la misma generación, útil para vídeos explicativos, piezas con narración ambiental o prototipos de anuncios sin depender de un paso de doblaje posterior.
- Integración en agentes mediante MCP: al exponer los endpoints como herramientas, un agente puede decidir el modelo, la resolución y la duración según presupuesto y requisitos y lanzar la petición dentro de un flujo multi-paso (por ejemplo, redactar guion, generar clip, estimar coste y registrar el resultado).
- Flujos de alto volumen con Seedance 2.0 Mini: genera clips de 720p a 0,75 dólares (5 segundos) y 2,25 dólares (15 segundos), aproximadamente el doble de rápido que Seedance 2.0 Fast según la documentación, adecuado para cuentas con muchas publicaciones diarias.
- Generación de fundidos y planos de recurso para vídeo editorial: FLUX 3 a 1080p (2,10 dólares por 5 segundos) o Wan 3.0 a 720p (0,50 dólares por 5 segundos) permiten cubrir planos de relleno y transiciones en postproducción sin rodaje.
- Contabilización de costes en producción: el endpoint `estimate-cost` permite presupuestar antes de cada lote y evitar sorpresas por peticiones de 30 segundos a 4K, que en Seedance 2.5 alcanzan 51 dólares cada una.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La documentación del repositorio solo incluye comparaciones cualitativas declaradas por el autor (por ejemplo, que Seedance 2.0 Mini es aproximadamente 2 veces más rápido que Seedance 2.0 Fast), sin métricas cuantitativas de calidad como FVD, CLIP score, VBench ni latencias medidas.

## Requisitos de hardware

- VRAM estimada: no aplica. La inferencia se ejecuta en los servidores de MuAPI; el cliente solo necesita conectividad HTTPS.
- GPU recomendadas: no disponibles (no hay ejecución local).
- Ejecución en GPU de consumo: no aplica, ya que no se distribuyen pesos.
- Opciones de despliegue: consumo remoto mediante API REST (`https://api.muapi.ai/api/v1`) con una clave de MuAPI; soporte MCP para clientes de agentes; llamadas directas sobre HTTP/JSON. No es compatible con vLLM, llama.cpp, Ollama ni TGI porque no hay artefactos de modelo.
- Latencia y throughput estimados: no disponibles numéricamente. La única referencia del autor es que Seedance 2.0 Mini es aproximadamente el doble de rápida que Seedance 2.0 Fast. El coste por petición oscila entre 0,05 y 51 dólares según modelo, resolución y duración.

## Comparativa con modelos similares

| Modelo / servicio | Peso del repositorio | Resolución máxima | Duración máxima | Precio mínimo (5 s, baja res.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muapi/AI-Video-API (Seedance 2.5) | Guía de integración, sin pesos | 4K | 30 s | 0,85 USD (480p) | MIT (código) | API alojada de pago |
| Muapi/AI-Video-API (Veo 3.1) | Guía de integración, sin pesos | 4K | 8 s | 2,50 USD (720p) | MIT (código) | API alojada de pago |
| Muapi/AI-Video-API (FLUX 3) | Guía de integración, sin pesos | 1080p | 20 s | 1,25 USD (720p) | MIT (código) | API alojada de pago |
| Muapi/AI-Video-API (Seedance 2.0 Mini) | Guía de integración, sin pesos | 720p | 15 s | 0,75 USD (720p) | MIT (código) | API alojada de pago |
| Modelos comparables de código abierto (por ejemplo, Wan, cuando se descarga oficialmente) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con modelos de pesos abiertos no se puede completar con datos fiables: la información disponible no incluye especificaciones de modelos comparables fuera de este agregador, más allá de que varios de los endpoints enrutan a versiones alojadas de modelos como Wan o FLUX.

## Limitaciones y advertencias

- El repositorio no contiene pesos. Cualquier intento de descargarlo para inferencia local no funcionará: es una guía de integración para una API de pago.
- MuAPI es un servicio independiente, no la API oficial de los fabricantes de los modelos. La disponibilidad, calidad y términos de cada endpoint dependen de MuAPI y de los modelos subyacentes, no directamente del autor original.
- Licencia: la licencia MIT cubre únicamente el código de ejemplo del repositorio. El uso comercial de los vídeos generados, el derecho de explotación de las salidas y los términos de datos se rigen por los términos de MuAPI y de cada proveedor subyacente, no por la MIT.
- Los precios que figuran en la información corresponden a la lectura del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar. Los valores por defecto no listados, las entradas de referencia y los parámetros opcionales pueden añadir coste; conviene verificar antes de lanzar lotes grandes.
- Riesgo de sesgos y de contenido inapropiado: no se documenta filtrado de contenido, política de moderación ni comportamientos dañinos por modelo; los prompts son libres, lo que traslada la responsabilidad de moderación al cliente.
- Riesgo de alucinación contenido: no se publican métricas de fidelidad al prompt. Aunque el autor describe Vidu Q3 Pro como «prompt-faithful», se trata de una afirmación cualitativa sin benchmark publicado.
- Cobertura de idiomas: solo inglés (`en`); no se garantiza la calidad de la generación con prompts en castellano.
- Dependencia de servicios externos: la API tiene cuota, precio por petición y disponibilidad sujetas a un tercero; limita el uso en sistemas críticos sin plan B.
- Datos de rendimiento escasos: no hay latencias, throughput ni tasas de error documentadas; las afirmaciones de velocidad relativa de Seedance 2.0 Mini no se acompañan de números absolutos.
- Los resultados de la búsqueda web encontrados en esta consulta (comparativas entre YouTube Shorts y TikTok) no guardan relación con este repositorio y no se han usado como fuente.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Muapi/AI-Video-API
- Página del servicio en MuAPI: https://muapi.ai/ai-video-api
- Playground de ejemplo (Seedance 2.5 Text-to-Video): https://muapi.ai/playground/seedance-2.5-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/AI-Video-API
- Base URL de la API: https://api.muapi.ai/api/v1
- Endpoint de estimación de costes: https://api.muapi.ai/api/v1/models/seedance-2.5-text-to-video/estimate-cost
