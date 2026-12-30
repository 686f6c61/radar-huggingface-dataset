# Muapi/AI-Spicy-Video-Generator-API

## Resumen

Muapi/AI-Spicy-Video-Generator-API no es un modelo con pesos publicados, sino una guía de integración para una API REST alojada y de pago que da acceso a varias variantes "spicy" de modelos de generación de vídeo de terceros (Wan 3.0, Wan 2.2, Wan 2.7, Seedance 2, Seedance 2.5 y MiniMax H3). El repositorio lo mantiene Muapi, un servicio independiente que no es el proveedor oficial de ninguno de los modelos que expone.

La propuesta resuelve el problema de consumir modelos de text-to-video e image-to-video de alta gama sin desplegar infraestructura propia: basta una clave de API contra una URL base común (`https://api.muapi.ai/api/v1`) y un endpoint por variante. Las variantes "spicy" se describen como versiones de mayor contraste, movimiento más dramático y, en varios casos, audio nativo sincronizado, con resoluciones que van de 480p a 4K y duraciones de 2 a 30 segundos según el endpoint.

Su relevancia práctica es de tipo operativo más que de investigación: permite prototipar pipelines de vídeo generativo con precios por petición publicados y consultables en vivo, además de exponer los endpoints a través de MCP. Los pesos de los modelos subyacentes no están disponibles en este repositorio, por lo que no hay arquitectura, tamaño ni contexto que evaluar aquí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se publican pesos; el repositorio es una guía de integración de API alojada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no hay indicación de que sean modelos MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia gestionada por el proveedor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT (cubre únicamente el código de ejemplo; los modelos subyacentes tienen sus propias condiciones) |
| Formato de pesos | no disponible (el repositorio declara explícitamente que no contiene pesos) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura de los modelos subyacentes: la model card no describe tipo de red, número de parámetros, datos de entrenamiento, tokens vistos ni procesos de RLHF o DPO. Cada endpoint corresponde a un modelo de terceros distinto (Alibaba WAN en versiones 2.2, 2.7 y 3.0; ByteDance Seedance en versiones 2 y 2.5; MiniMax H3), pero la documentación proporcionada solo describe su comportamiento externo.

Los detalles técnicos que sí aparecen son de interfaz: parámetros de petición como `resolution` (480p, 720p, 1080p, 4k o 2k según el endpoint), `aspect_ratio` (de `adaptive` y `16:9` hasta `21:9` y `9:21`), `duration` (rangos de 2–30, 4–30 o 5–15 segundos según el modelo), `seed` para reproducibilidad, `enable_audio` para audio nativo, `thinking_mode` en Wan 3.0 Spicy, `high_bitrate` y `draft` en Seedance 2.5 Spicy, y `prompt-expansion` junto con generación guiada por audio en Wan 2.7 Spicy Image-to-Video.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en Wan 3.0 Spicy, Seedance 2 Spicy, Seedance 2.5 Spicy y MiniMax H3 Spicy.
- Generación de vídeo a partir de una imagen (image-to-video) en Wan 2.2 Spicy y Wan 2.7 Spicy.
- Audio nativo sincronizado con la imagen en varios endpoints (Wan 3.0 Spicy con `enable_audio` por defecto en `true`, Seedance 2 y 2.5 Spicy, MiniMax H3 Spicy).
- Resoluciones seleccionables: 480p, 720p, 1080p, 2K y 4K según el modelo.
- Relaciones de aspecto configurables: `adaptive`, `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `21:9` y `9:21`.
- Duraciones configurables por endpoint, con máximos de 30 segundos (Wan 3.0 y Seedance 2.5), 15 segundos (Seedance 2 y Wan 2.7) y 8 segundos (MiniMax H3).
- Modo de razonamiento opcional (`thinking_mode`) en Wan 3.0 Spicy.
- Control de reproducibilidad mediante `seed`, con rangos distintos según el endpoint.
- Generación en borrador (`draft` y `draft_request_id`) en Seedance 2.5 Spicy para iterar antes de renderizar en alta calidad.
- Expansión de prompt y generación guiada por audio en Wan 2.7 Spicy Image-to-Video.
- Acceso por REST API con una única clave y exposición mediante MCP.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión general ni otros idiomas distintos del inglés.

## Casos de uso

- Prototipado rápido de vídeo publicitario: generar clips de 5 segundos en 480p por 0,20–0,29 dólares según el endpoint permite validar conceptos creativos antes de invertir en renders a 1080p o 4K.
- Producción de contenido para redes sociales en vertical: los endpoints aceptan `9:16` y duraciones de 5 a 15 segundos, lo que encaja con formatos de historias y reels sin recortes posteriores.
- Animación de imágenes de producto: con Wan 2.2 Spicy Image-to-Video se convierte una foto fija en un clip de 5 a 8 segundos a 720p por 0,40–0,63 dólares, útil para fichas de comercio electrónico.
- Generación de vídeo con audio integrado: los endpoints de Seedance y MiniMax H3 sintetizan audio nativo sincronizado, lo que elimina la necesidad de una etapa separada de doblaje o musicalización en piezas cortas.
- Integración en agentes y asistentes: la exposición vía MCP permite que un agente solicite la generación de un clip como una acción más dentro de un flujo automatizado.
- Control de costes en pipelines por lotes: la consulta previa al endpoint `estimate-cost` permite calcular el gasto antes de lanzar un lote grande y elegir resolución y duración en función del presupuesto.
- Iteración creativa con borradores: el modo `draft` de Seedance 2.5 Spicy permite revisar composición y movimiento antes de pagar un render a 4K, que cuesta hasta 56,10 dólares por 30 segundos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye precios por petición y esquemas de parámetros, sin métricas de calidad, FVD, CLIP score ni comparativas cuantitativas entre endpoints.

## Requisitos de hardware

- VRAM para inferencia: no aplica en cliente; la inferencia se ejecuta en la infraestructura de Muapi y el usuario solo necesita conectividad HTTP.
- GPU recomendadas: no disponibles; no se especifica el hardware del proveedor.
- Ejecución en GPU de consumo: no procede, ya que no se distribuyen pesos.
- Opciones de despliegue: llamadas REST a `https://api.muapi.ai/api/v1` con una clave de API; también disponible como servidor MCP. No hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no existen pesos que cargar.
- Latencia y throughput: no disponibles. La documentación no indica tiempos de generación ni límites de concurrencia, aunque la duración del clip (hasta 30 segundos) condiciona previsiblemente el tiempo de respuesta.
- Coste por petición como restricción operativa: desde 0,20 dólares (Wan 2.2 Spicy Image-to-Video, 480p, 5 segundos) hasta 56,10 dólares (Seedance 2.5 Spicy, 4K, 30 segundos).

## Comparativa con modelos similares

| Aspecto | Muapi AI Spicy Video Generator API | Wan 3.0 Spicy (vía Muapi) | Seedance 2.5 Spicy (vía Muapi) | MiniMax H3 Spicy (vía Muapi) |
|---|---|---|---|---|
| Tipo de acceso | API REST alojada y MCP | Endpoint dentro de la misma API | Endpoint dentro de la misma API | Endpoint dentro de la misma API |
| Pesos públicos | No | No | No | No |
| Entrada | Texto o imagen según endpoint | Texto | Texto | Texto |
| Resolución máxima | 4K (Seedance 2 y 2.5) | 1080p | 4K | 2K |
| Duración máxima | 30 s | 30 s | 30 s | 8 s |
| Audio nativo | Sí, en varios endpoints | Sí (`enable_audio`) | Sí | Sí |
| Precio mínimo publicado | 0,20 USD (Wan 2.2 I2V, 480p, 5 s) | 0,275 USD (480p, 5 s) | 0,935 USD (480p, 5 s) | 0,29 USD (480p, 5 s) |
| Licencia | MIT solo para el código de ejemplo | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de comparativas con alternativas fuera del catálogo de Muapi.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar, inspeccionar ni ejecutar los modelos en local. Cualquier evaluación técnica de la arquitectura queda fuera del alcance de esta ficha.
- Muapi es un servicio independiente y no la API oficial de los creadores de los modelos (Alibaba, ByteDance, MiniMax); la disponibilidad y las condiciones dependen de un intermediario.
- La licencia MIT cubre únicamente el código de ejemplo. El uso comercial de los vídeos generados depende de los términos de Muapi y de los proveedores subyacentes, que no se detallan en la documentación disponible.
- Los precios son dinámicos: la propia model card advierte de que pueden cambiar y de que entradas como medios de referencia añaden coste, por lo que conviene consultar `estimate-cost` antes de ejecuciones grandes.
- El idioma declarado es únicamente inglés; no hay garantía de buen comportamiento de los prompts en castellano.
- Riesgo de alucinación y de artefactos visuales: no hay datos de evaluación de calidad, coherencia temporal ni fidelidad al prompt, de modo que la fiabilidad en producción no está cuantificada.
- Las variantes "spicy" están orientadas a alto contraste y movimiento dramático, lo que puede no ser adecuado para aplicaciones que requieran realismo sobrio o fidelidad documental.
- El repositorio no se ha actualizado desde su creación (0 descargas, 0 likes) y la información de benchmarks es inexistente.
- El contenido "spicy" puede conllevar restricciones de moderación o de política de contenido según el endpoint y el proveedor; no se documentan en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/AI-Spicy-Video-Generator-API
- Página del servicio en Muapi: https://muapi.ai/ai-spicy-video-generator
- Playground (Wan 3.0 Spicy Text to Video): https://muapi.ai/playground/wan3.0-spicy-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Spicy-AI-Video-Generator-API
- URL base de la API: https://api.muapi.ai/api/v1
- Consulta de coste estimado: POST https://api.muapi.ai/api/v1/models/wan3.0-spicy-text-to-video/estimate-cost
