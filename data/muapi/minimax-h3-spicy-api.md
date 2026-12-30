# Muapi/MiniMax-H3-Spicy-API

## Resumen

MiniMax H3 Spicy API es un repositorio de integración de Muapi que documenta el acceso a la API REST alojada del modelo MiniMax H3 Spicy de MiniMax, orientado a generación de vídeo a partir de texto (text-to-video) e imagen (image-to-video), con audio nativo. Muapi es un servicio independiente y no la API oficial de MiniMax; el repositorio no contiene pesos del modelo, solo guía de uso y ejemplos de código bajo licencia MIT.

El modelo resuelve la generación de clips de vídeo de 3 a 15 segundos con audio estéreo nativo, resoluciones de 480p, 768p y 2K, y proporciones que van de 21:9 a 9:16. Se ofrece en varios niveles: MiniMax H3 Spicy, H3 Max Spicy y H3 Max Turbo Spicy, además de variantes reference-to-video que aceptan referencias de imagen, vídeo y audio opcional.

Es relevante por su modelo de consumo vía REST y MCP, con precios por petición desde 0,144 USD (480p, 5 s en Max Turbo) hasta 1,288 USD (2K, 8 s en Spicy estándar), y por permitir integración directa sin gestionar infraestructura de inferencia. No se dispone de datos sobre arquitectura de red, parámetros o contexto del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (API alojada, sin pesos distribuidos) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT (solo cubre el código de ejemplo; pesos y modelo no se distribuyen) |
| Formato de pesos | no disponible (sin pesos en el repositorio) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura del modelo subyacente (no se especifica si es transformer, difusión, híbrido u otro), ni sobre datos de entrenamiento, número de tokens, composición del dataset o métodos de alineación como RLHF o DPO. El repositorio es únicamente una guía de integración para una API alojada y de pago.

La única información técnica disponible se refiere a la interfaz de servicio: base URL `https://api.muapi.ai/api/v1`, seis endpoints POST bajo el prefijo `minimax-h3-*`, campos de petición (`prompt`, `aspect_ratio`, `resolution`, `duration`, `aigc_watermark`, `prompt_expansion_mode`, `seed`), y un endpoint `estimate-cost` para consultar precios en tiempo real.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio nativo.
- Generación de vídeo a partir de imagen (image-to-video) animando una imagen inicial, con guía opcional de fotograma final y audio estéreo nativo.
- Generación de vídeo a partir de referencias (reference-to-video): prompt más referencias de imagen, vídeo y audio opcional.
- Salida en resoluciones 480p, 768p y 2K según el endpoint.
- Duraciones configurables: 3 a 6 segundos en image-to-video; 5 a 8 segundos en text-to-video y reference-to-video estándar; 5 a 15 segundos en variantes Max y Max Turbo.
- Proporciones de aspecto: 21:9, 16:9, 4:3, 1:1, 3:4 y 9:16.
- Expansión de prompt configurable (`disabled`, `balanced`, `quality`) en la variante Max Spicy.
- Control de semilla (`seed`, por defecto -1) en la variante Max Spicy.
- Marca de agua AIGC opcional (`aigc_watermark`) en la variante estándar.
- Integración mediante REST API y MCP; soporte de facturación por petición vía `estimate-cost`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Publicidad y contenido para redes sociales verticales: generar clips de 5 a 8 s en 9:16 y 768p con audio desde un prompt, suficiente para anuncios de producto y stories.
- Animación de fotografías de producto: usar image-to-video con una imagen inicial y guía de fotograma final para transiciones controladas de 3 a 6 s en 480p o 768p.
- Prototipado rápido de guiones: generar variantes en 480p a bajo coste (0,29 USD por clip de 5 s en Spicy estándar) antes de producir en 2K.
- Creación de vídeo con audio nativo sin postproceso: los endpoints generan audio estéreo integrado, lo que evita pipelines de TTS y mezcla.
- Integración en flujos MCP: conectar el modelo a asistentes o agentes que invocan la API mediante MCP para producir vídeo bajo demanda.
- Generación con referencias de estilo: reference-to-video permite mantener consistencia visual usando imágenes y vídeo de referencia, útil en campañas con múltiples piezas.
- Automatización de costes en lotes: consultar `estimate-cost` antes de ejecutar lotes grandes y elegir resolución y duración según presupuesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se requiere hardware local: el modelo se ejecuta en la infraestructura de Muapi y se consume vía REST o MCP.
- VRAM estimada: no disponible (inferencia gestionada por el proveedor).
- GPU recomendadas: no disponible; no aplica al usuario final.
- Compatibilidad con GPU de consumo: no aplica, al no distribuirse pesos.
- Opciones de despliegue: cliente HTTP contra `https://api.muapi.ai/api/v1`, integración MCP, o el playground web de Muapi.
- Latencia y throughput: no disponibles.
- Coste por petición (USD, consultado el 30 de diciembre de 2026): desde 0,144 USD (Max Turbo, 480p, 5 s) hasta 1,288 USD (Spicy estándar, 2K, 8 s); en Max Spicy, 0,287 USD (480p, 5 s) a 1,38 USD (768p, 15 s).

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Resoluciones | Duración | Audio nativo | Licencia | Precio de referencia |
|---|---|---|---|---|---|---|
| MiniMax H3 Spicy (Muapi) | API REST/MCP de pago | 480p, 768p, 2K | 3-15 s según variante | Sí (estéreo) | MIT en código de ejemplo | desde 0,144 USD/petición |
| MiniMax H3 Max Spicy (Muapi) | API REST de pago | 480p, 768p | 5-15 s | Sí | MIT en código de ejemplo | desde 0,287 USD/petición |
| MiniMax H3 Max Turbo Spicy (Muapi) | API REST de pago | 480p, 768p | 5-15 s | Sí | MIT en código de ejemplo | desde 0,144 USD/petición |
| Otros modelos text-to-video | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos de terceros en la información proporcionada para una comparativa más amplia.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecución local, ajuste fino ni auditoría del modelo.
- Muapi es un servicio independiente y no la API oficial de MiniMax; la disponibilidad, latencia y calidad dependen de un tercero.
- La licencia MIT cubre únicamente el código de ejemplo, no el modelo ni el servicio.
- Los precios pueden cambiar y las entradas con medios de referencia pueden incrementar el coste; conviene consultar `estimate-cost` antes de lotes grandes.
- Idioma soportado únicamente inglés según los metadatos; el rendimiento con prompts en castellano no está documentado.
- Duración máxima limitada a 15 s en las variantes Max y Max Turbo, y a 8 s en las variantes estándar de text-to-video y reference-to-video.
- Resolución 2K no disponible en las variantes Max y Max Turbo (máximo 768p).
- Riesgo de sesgos y alucinaciones visuales no evaluado por no haber documentación técnica ni benchmarks.
- No se documentan garantías de uso comercial más allá de la licencia MIT del código de ejemplo; revisar los términos de servicio de Muapi y de MiniMax.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/MiniMax-H3-Spicy-API
- Página del modelo en Muapi: https://muapi.ai/minimax-h3-spicy
- Playground: https://muapi.ai/playground/minimax-h3-text-to-video-spicy
- Claves de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/MiniMax-H3-Spicy-API
- Endpoint de estimación de coste: https://api.muapi.ai/api/v1/models/minimax-h3-text-to-video-spicy/estimate-cost
