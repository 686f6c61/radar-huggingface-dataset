# Muapi/GPT-Image-2.6-API

## Resumen

Muapi/GPT-Image-2.6-API no es un modelo de pesos abiertos, sino un repositorio de integración que documenta y ejemplifica el acceso, a través de la API REST alojada de MuAPI, a los modelos de generación de imágenes GPT Image 2.6 de OpenAI en sus dos variantes: Flare (la más rápida, orientada a iteración y maquetación) y Sunburst (orientada a trabajo visual detallado y consistencia entre ediciones).

El repositorio lo publica Muapi, un servicio independiente que no pertenece a OpenAI y que actúa como intermediario con una única clave de API. Ofrece cuatro endpoints: text-to-image e image-to-image para cada variante, con salidas de hasta 4K, fondos transparentes y GIF animados. El precio de referencia es de 0,03 dólares por petición en el escalón más bajo (1K, calidad low), hasta 0,865 dólares en el más alto (4K, calidad max en image-to-image).

Su relevancia práctica es que permite evaluar y prototipar las capacidades de GPT Image 2.6 sin lidiar con la facturación directa de OpenAI, aunque conviene tener claro que la licencia MIT del repositorio cubre únicamente el código de ejemplo, no los pesos ni el servicio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (servicio alojado; no se publican detalles del modelo subyacente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no hay pesos descargables) |
| Idiomas soportados | Inglés (`en`) según la model card |
| Licencia | MIT (solo para el código de ejemplo; no cubre pesos ni servicio) |
| Formato de pesos | No disponible; el repositorio no contiene pesos |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de GPT Image 2.6, el número de parámetros, la composición del dataset de entrenamiento ni si se aplicaron técnicas como RLHF o DPO. La model card únicamente describe la interfaz de acceso: cuatro endpoints REST (`/gpt-image-2.6-flare-text-to-image`, `/gpt-image-2.6-sunburst-text-to-image`, `/gpt-image-2.6-flare-image-to-image` y `/gpt-image-2.6-sunburst-image-to-image`) bajo la URL base `https://api.muapi.ai/api/v1`, con autenticación mediante clave y un endpoint adicional `estimate-cost` para consultar precios en tiempo real.

Las dos variantes se diferencian por su orientación: Flare está pensada para iteración rápida con mejores composiciones en pósters e imágenes de producto; Sunburst prioriza calidad y consistencia entre ediciones. Ambas admiten resoluciones de 1K, 2K y 4K, cinco niveles de calidad (low, medium, high, xhigh y max), control de relación de aspecto (16 opciones, desde 1:1 hasta 3:1 y sus inversas), fondo transparente u opaco, formatos PNG, JPEG, WebP y GIF, y parámetros de animación (`frame_count` con valores auto, 4, 9, 16, 25, 36 o 64 y `frame_duration_ms`). En modo image-to-image se pueden combinar hasta 16 imágenes de referencia.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) en dos variantes: Flare y Sunburst.
- Edición y combinación de imágenes (image-to-image) con hasta 16 referencias, indicando qué debe conservarse y qué debe cambiar.
- Salidas de hasta 4K de resolución en cinco niveles de calidad configurables.
- Fondos transparentes y opacos, útil para assets de diseño y producto.
- Generación de GIF animados con recuento de fotogramas y duración configurables.
- Control de relación de aspecto con 16 proporciones predefinidas.
- Acceso mediante API REST y soporte de MCP, según las etiquetas del repositorio.
- Consulta de precios previa mediante el endpoint `estimate-cost`.

## Casos de uso

- Prototipado rápido de assets gráficos: con Flare en 1K y calidad low cada petición cuesta 0,03 dólares, lo que permite generar decenas de variantes de un banner o icono antes de elegir una dirección y escalarla a 4K.
- Diseño de producto y ecommerce: Flare está orientada a imágenes de producto y pósters; con fondo transparente y relación de aspecto configurable se pueden producir recortes listos para catálogo.
- Edición de fotografías existentes con consistencia: Sunburst image-to-image admite hasta 16 referencias y permite describir qué conservar y qué cambiar, adecuado para retoques de campaña manteniendo la coherencia entre piezas.
- Creación de GIF animados para redes sociales: el parámetro `frame_count` admite desde 4 hasta 64 fotogramas con duración configurable, suficiente para animaciones cortas de anuncio.
- Integración en pipelines automatizados: la API REST con una sola clave y el endpoint de estimación de costes facilitan orquestar generación de imágenes desde scripts o flujos MCP.
- Maquetación de material impreso y cartelería: la relación de aspecto 2:1, 21:9 o 3:1 y la salida a 4K cubren formatos panorámicos habituales en vallas y escaparates.
- Evaluación comparativa de OpenAI frente a alternativas: al ser una API independiente, permite medir coste y latencia por petición sin contratar directamente con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en local; el servicio se ejecuta en la infraestructura de MuAPI y se consume por HTTP.
- GPU recomendadas: no procede; no hay inferencia local.
- Compatibilidad con GPU de consumo: irrelevante, ya que no se descargan pesos.
- Opciones de despliegue: cliente HTTP contra `https://api.muapi.ai/api/v1`, con soporte de MCP para integración en agentes; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; depende de la variante, la resolución y la calidad seleccionadas.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Pesos abiertos | Resolución máxima | Licencia | Precio de referencia |
|---|---|---|---|---|---|
| GPT Image 2.6 vía MuAPI (Flare/Sunburst) | API REST alojada | No | 4K | MIT solo en código de ejemplo | Desde 0,03 USD/petición |
| GPT Image 2.6 directo en OpenAI | API oficial de OpenAI | No | No disponible | No disponible | No disponible |
| DALL-E 3 (OpenAI) | API oficial de OpenAI | No | No disponible | No disponible | No disponible en la información proporcionada |
| Stable Diffusion XL | Pesos descargables (open source) | Sí | 1024 px nativa | CreativeML OpenRAIL++-M | Coste de cómputo propio |

*Nota: los datos de DALL-E 3 y Stable Diffusion XL se incluyen como referencia de categoría; la información detallada de alternativas no está disponible en la fuente.*

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin conexión al servicio de MuAPI no hay forma de ejecutar el modelo.
- MuAPI es un servicio independiente, no la API oficial de OpenAI; la disponibilidad, latencia y política de uso dependen de un tercero.
- La licencia MIT se aplica exclusivamente al código de ejemplo; el uso del servicio está sujeto a los términos de MuAPI y, previsiblemente, a los de OpenAI.
- Los precios indicados corresponden a la consulta del 30 de diciembre de 2026 y pueden cambiar; las entradas adicionales (como referencias en image-to-image) pueden encarecer la petición.
- Riesgo de alucinación visual y sesgos propios de los modelos generativos: no se documenta información sobre evaluación de sesgos ni sobre filtros de contenido.
- El soporte de idiomas está declarado únicamente en inglés, aunque los prompts de generación de imágenes suelen funcionar de forma multilingüe; no se garantiza.
- No se publican límites de tasa, tiempos de respuesta garantizados ni SLA.
- En producción conviene fijar un presupuesto máximo por petición consultando `estimate-cost` antes de ejecuciones masivas.

## Enlaces

- [Hugging Face: Muapi/GPT-Image-2.6-API](https://huggingface.co/Muapi/GPT-Image-2.6-API)
- [GPT Image 2.6 en MuAPI](https://muapi.ai/gpt-image-2.6)
- [Playground (Flare text-to-image)](https://muapi.ai/playground/gpt-image-2.6-flare-text-to-image)
- [Obtención de clave de API](https://muapi.ai/access-keys)
