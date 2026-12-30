# Muapi/Seedance-2.6-API

## Resumen

Seedance 2.6 API no es un modelo de pesos abiertos, sino una guía de integración para acceder al modelo de generación de vídeo Seedance 2.6 de ByteDance a través de la API REST alojada de MuAPI, un servicio independiente y no oficial. El repositorio de Hugging Face no contiene ficheros de pesos: la licencia MIT declarada cubre únicamente el código de ejemplo, mientras que el acceso al modelo se factura por petición.

El modelo resuelve generación de vídeo a partir de texto e imagen con audio sincronizado nativo, con clips de 4 a 30 segundos en resoluciones de 480p, 720p, 1080p y 4K. La familia expone seis endpoints: text-to-video, Flash text-to-video, image-to-video, first-last-frame, reference-to-video (hasta 30 imágenes, 10 vídeos y 10 audios de referencia) y Flash image-to-video.

Es relevante ahora por la combinación de duración máxima, resolución 4K y audio nativo en un único servicio gestionado, con precios desde 0,36 USD por petición en el tier Flash a 480p y 5 segundos. No se dispone de información sobre arquitectura, tamaño de parámetros ni ventana de contexto, porque el modelo no se distribuye para ejecución local.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modalidad texto/imagen a vídeo) |
| Tipos de cuantizacion | no disponible (inferencia gestionada, sin pesos publicados) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el código de ejemplo; el acceso al modelo es de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna de Seedance 2.6 (tipo de modelo, número de parámetros, diseño del módulo de audio o del codificador de imagen). La documentación disponible solo describe la interfaz de inferencia gestionada.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni sobre técnicas de ajuste como RLHF o DPO. La única información operativa es que la generación incluye filtrado estándar de seguridad de contenido y que se ofrecen parámetros de control como `seed`, `generate_audio`, `high_bitrate`, `aspect_ratio` y duración entre 4 y 30 segundos.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio sincronizado nativo.
- Generación de vídeo a partir de una imagen (image-to-video), respetando la relación de aspecto de la imagen de entrada.
- Transiciones entre un fotograma inicial y uno final (first-last-frame) en clips de 4 a 30 segundos.
- Generación guiada por referencias (reference-to-video): hasta 30 imágenes, 10 vídeos y 10 clips de audio, referenciados en el prompt con `@Image1`, `@Video1` y `@Audio1`.
- Control de duración (4-30 s), resolución (480p en Flash, hasta 4K en los tiers estándar), relación de aspecto (16:9, 9:16, 1:1, 4:3, 3:4, 21:9) y semilla.
- Interfaz REST con base `https://api.muapi.ai/api/v1` y soporte de MCP según las etiquetas del repositorio.
- Prompts de hasta 50 000 caracteres.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Publicidad y contenido para redes sociales en formato vertical u horizontal: generación de clips de hasta 30 segundos en 1080p o 4K a partir de un prompt, con audio nativo, para prototipar campañas antes de producción.
- Prototipado de guiones y storyboards: el endpoint first-last-frame permite validar transiciones entre dos fotogramas clave concretos sin grabar nada.
- Vídeo a partir de producto fotografiado: image-to-video anima una foto de catálogo manteniendo su relación de aspecto, útil para fichas de e-commerce y demos de producto.
- Consistencia de personajes o estilo: reference-to-video con hasta 30 imágenes, 10 vídeos y 10 audios de referencia permite mantener identidad visual y sonora entre planos.
- Generación rápida y económica de borradores: el tier Flash a 480p y 5 segundos cuesta 0,36 USD por petición, adecuado para explorar variantes antes de renderizar en 4K.
- Integración en pipelines automatizados: la API REST y el soporte MCP permiten invocar la generación desde flujos de trabajo de agentes o herramientas internas, consultando el coste antes de lotes grandes con `estimate-cost`.
- Doblaje y ambientación: al generar audio sincronizado nativo, se pueden producir clips con sonido sin una fase separada de mezcla para prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia local no disponible: el repositorio no contiene pesos y la model card indica `inference: false`. Todo el cómputo se ejecuta en la infraestructura de MuAPI.
- No se requiere VRAM en el cliente; solo conectividad HTTPS hacia `https://api.muapi.ai/api/v1`.
- No hay GPU recomendadas ni opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI) aplicables, al tratarse de un servicio gestionado.
- Latencia y throughput no disponibles; la documentación no publica tiempos de generación.
- El coste por petición es el parámetro operativo relevante: desde 0,36 USD (Flash, 480p, 5 s) hasta 41,04 USD (4K, 30 s) en los endpoints estándar, según la tabla de precios del 30 de diciembre de 2026.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Duración máxima | Resoluciones | Audio nativo | Precio de referencia | Licencia |
|---|---|---|---|---|---|---|
| Seedance 2.6 vía MuAPI | API REST de pago | 30 s | 480p a 4K | Sí | Desde 0,36 USD/petición | MIT (solo código de ejemplo) |
| Seedance 2.5 (tier citado en la model card) | API REST de pago | No disponible | No disponible | No disponible | No disponible | No disponible |
| Otras alternativas de text-to-video | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona que el endpoint text-to-video estándar corresponde al tier rápido y de bajo coste de Seedance 2.5, pero no aporta datos comparativos de rendimiento frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo.
- MuAPI es un servicio independiente y no la API oficial de ByteDance; la disponibilidad, los precios y el comportamiento pueden cambiar sin aviso.
- La licencia MIT cubre únicamente el código de ejemplo, no el modelo ni el servicio; el uso del modelo está sujeto a las condiciones comerciales de MuAPI.
- Los precios están sujetos a cambios y las entradas de referencia (imágenes, vídeos, audio) pueden incrementar el coste; se recomienda consultar `estimate-cost` antes de lotes grandes.
- Todas las generaciones pasan por filtrado estándar de seguridad de contenido, lo que puede bloquear prompts legítimos.
- El idioma declarado es únicamente inglés (`en`).
- No hay información pública sobre sesgos, tasa de alucinación visual, fidelidad temporal ni métricas de calidad objetivas.
- Riesgo de dependencia de proveedor: la integración queda ligada a la API de MuAPI y a la disponibilidad del modelo Seedance 2.6 en su plataforma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-2.6-API
- Página del modelo en MuAPI: https://muapi.ai/seedance-2.6
- Playground: https://muapi.ai/playground/seedance-2.6-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seedance-2.6-API
