# Muapi/Seedance-2-API

## Resumen

Muapi/Seedance-2-API no es un modelo de pesos abiertos, sino una guia de integracion para acceder mediante API REST alojada y de pago a Seedance 2.0, el modelo multimodal de generacion de video de ByteDance. El repositorio de Hugging Face no contiene pesos: su licencia MIT cubre unicamente el codigo de ejemplo y la documentacion de los endpoints. MuAPI es un servicio independiente y no la API oficial de ByteDance.

La propuesta resulta relevante porque expone cinco endpoints diferenciados (texto a video, imagen a video, Omni Reference con consistencia visual y dos variantes Mini de bajo coste) con precios por peticion que van desde 0,4 USD hasta 20,25 USD segun resolucion (480p a 4K), calidad y duracion (5 a 15 segundos). Incluye control de camara avanzado, sincronizacion nativa audio-video y soporte de hasta 9 imagenes, 3 clips de video y 3 clips de audio como referencias.

Al tratarse de una integracion de API y no de un modelo descargable, los datos de arquitectura, parametros y entrenamiento no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de ByteDance, acceso solo via API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el codigo de ejemplo y la documentacion; el modelo es propietario) |
| Formato de pesos | no disponible (no se publican pesos; acceso mediante REST API) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento de Seedance 2.0 en la informacion disponible. La model card unicamente describe capacidades funcionales: generacion de video multimodal con control de camara avanzado, sincronizacion nativa entre audio y video, y salida de alta resolucion.

El repositorio documenta la capa de integracion: una API REST con base URL `https://api.muapi.ai/api/v1`, cinco endpoints (`seedance-v2.0-t2v`, `seedance-v2.0-i2v`, `seedance-2.0-omni-reference`, `seedance-2-mini-text-to-video`, `seedance-2-mini-image-to-video`), un endpoint de estimacion de coste (`estimate-cost`) y soporte de MCP. El endpoint Omni Reference permite referenciar medios con sintaxis `@image1`, `@video1` y `@audio1` en el prompt para mantener identidad de personaje, estilo y continuidad de escena.

## Capacidades

- Generacion de video a partir de texto (text-to-video) en relaciones de aspecto 16:9, 9:16, 4:3 y 3:4, con 16:9 por defecto.
- Generacion de video a partir de imagen (image-to-video).
- Omni Reference: consistencia visual usando hasta 9 imagenes, 3 clips de video y 3 clips de audio como referencias, con sintaxis `@image1`, `@video1`, `@audio1`.
- Control de camara avanzado.
- Sincronizacion nativa audio-video.
- Salida en 480p, 720p, 1080p y 4K (la disponibilidad de resoluciones depende del endpoint).
- Duraciones de 5, 10 o 15 segundos segun endpoint.
- Variantes Mini optimizadas para velocidad (aproximadamente 2x mas rapidas que Seedance 2.0 Fast) y coste reducido.
- Integracion via REST API con clave unica y soporte de MCP.
- Idioma de prompt documentado: ingles.

## Casos de uso

- Prototipado rapido de anuncios: con `seedance-2-mini-text-to-video` en 480p y 5 segundos (0,4 USD por peticion) se pueden generar decenas de variantes creativas de un spot antes de comprometer presupuesto en resoluciones mayores.
- Contenido vertical para redes sociales: el endpoint t2v acepta relacion de aspecto 9:16, lo que permite generar clips directamente en formato movil sin recortes posteriores.
- Animacion de material fotografico: `seedance-v2.0-i2v` convierte imagenes fijas (productos, ilustraciones, fotogramas) en clips de hasta 15 segundos, util para catalogos de producto o presentaciones.
- Produccion con continuidad de personaje: `seedance-2.0-omni-reference` admite hasta 9 imagenes y 3 clips de video de referencia, lo que permite mantener la identidad de un personaje y la coherencia de estilo entre planos de una misma pieza.
- Generacion de video con audio sincronizado: la sincronizacion nativa audio-video elimina la necesidad de un pipeline posterior de doblaje o montaje sonoro en piezas cortas.
- Iteracion en pipelines de CI/CD de contenido: la API REST con endpoint `estimate-cost` permite automatizar estimaciones de coste y generacion por lotes desde scripts o agentes MCP antes de lanzar campanas.
- Previsualizacion de alta resolucion para clientes: el endpoint Omni Reference llega hasta 4K (6,75 USD por 5 segundos en calidad alta), adecuado para entregables finales tras validar el concepto en 480p o 720p.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU local: la inferencia se ejecuta en la infraestructura de MuAPI y se accede mediante API REST.
- No se distribuyen pesos, por lo que no aplica despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Cliente minimo: cualquier entorno con acceso HTTPS y capacidad de enviar peticiones JSON (curl, Python, Node.js). El repositorio incluye ejemplos en GitHub.
- Latencia y throughput: no disponibles en la informacion proporcionada; las variantes Mini se describen como aproximadamente 2x mas rapidas que Seedance 2.0 Fast.
- Coste por peticion como sustituto del coste de hardware: desde 0,4 USD (Mini, 480p, 5 s) hasta 20,25 USD (Omni Reference, 4K, calidad alta, 15 s).

## Comparativa con modelos similares

| Modelo | Acceso | Resoluciones | Duracion | Precio por peticion | Licencia |
|---|---|---|---|---|---|
| Seedance 2.0 via MuAPI | API REST de pago | 480p a 4K | 5 a 15 s | 0,4 a 20,25 USD | MIT (solo codigo de ejemplo) |
| Seedance 2.0 Mini via MuAPI | API REST de pago | 480p, 720p | 5 a 15 s | 0,4 a 2,25 USD | MIT (solo codigo de ejemplo) |
| Otros modelos text-to-video | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo localmente ni auditarlo.
- MuAPI es un servicio independiente, no la API oficial de ByteDance; la disponibilidad y los precios pueden cambiar sin aviso.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y las entradas adicionales (como medios de referencia) pueden incrementar el coste; conviene consultar antes de ejecuciones grandes.
- Idioma documentado unicamente en ingles (`en`); el comportamiento con prompts en castellano no esta verificado.
- La licencia MIT cubre solo el codigo de ejemplo, no el modelo ni el servicio.
- No hay informacion sobre sesgos, tasas de alucinacion visual, limites de uso comercial del modelo subyacente ni condiciones de servicio de MuAPI en la informacion disponible.
- Dependencia total de un proveedor externo: sin conectividad o sin clave de API no hay generacion posible.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/Seedance-2-API
- Seedance 2.0 en MuAPI: https://muapi.ai/seedance-2
- Playground: https://muapi.ai/playground/seedance-v2.0-t2v
- Obtener clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seedance-2-API
