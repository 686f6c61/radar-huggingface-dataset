# Muapi/MiniMax-H3-API

## Resumen

MiniMax H3 API es un repositorio de integración publicado por Muapi que documenta el acceso, mediante una API REST alojada y de pago, al modelo de generación de vídeo MiniMax H3 desarrollado por MiniMax. El repositorio no contiene pesos del modelo: actúa como guía de integración para consumir los endpoints de Muapi, un servicio independiente que no es la API oficial de MiniMax.

El modelo cubre las modalidades texto a vídeo, imagen a vídeo y referencia a vídeo (prompt más imágenes, vídeos y audio de referencia), con generación de audio nativo en las variantes "open". Las salidas abarcan resoluciones de 480p, 768p y 2K, duraciones de 5 a 15 segundos y relaciones de aspecto entre 21:9 y 9:21, según el endpoint.

Su relevancia radica en el modelo de consumo: un único punto de acceso REST, con precios por petición desde 0,26 USD (480p, 5 segundos), un endpoint de estimación de coste y soporte declarado de MCP. La licencia MIT del repositorio cubre únicamente el código de ejemplo, no los pesos ni el servicio subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo propietario de MiniMax; el repositorio no aporta detalles de arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (servicio alojado; no se distribuyen pesos) |
| Idiomas soportados | Ingles (etiqueta de la model card: `en`) |
| Licencia | MIT (solo para el codigo de ejemplo del repositorio; el modelo y el servicio son propiedad de MiniMax y Muapi) |
| Formato de pesos | No disponible (sin pesos publicados; acceso via API REST) |

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura interna del modelo MiniMax H3: no hay datos sobre tipo de red (diffusion, transformer, híbrido), número de parámetros, datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO. El repositorio se limita a documentar la interfaz de la API.

Las características técnicas observables se sitúan en la capa de servicio: seis endpoints REST bajo la ruta base `https://api.muapi.ai/api/v1`, que cubren texto a vídeo, texto a vídeo "open" con audio nativo, imagen a vídeo, referencia a vídeo y sus variantes "open". Las variantes "open" admiten audio estéreo nativo, hasta 9 imágenes de referencia, 3 vídeos y 3 audios en el endpoint de referencia a vídeo, y resolución de 480p o 768p. Los endpoints estándar alcanzan 2K. Todos permiten prompt obligatorio, duración configurable entre 5 y 15 segundos y control de relación de aspecto; las variantes `open-text-to-video` y `open-image-to-video` admiten además un parámetro `seed` con valor por defecto -1. La generación de vídeo a partir de imagen admite imagen inicial y, opcionalmente, imagen final (`last_image_url`).

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con control de relación de aspecto y duración de 5 a 15 segundos.
- Generación de vídeo a partir de una imagen (image-to-video), con guía de fotograma final opcional.
- Generación de vídeo condicionada por referencias multimodales: hasta 9 imágenes, 3 vídeos y 3 audios de referencia.
- Audio nativo en las variantes "open", incluido audio estéreo en `minimax-h3-open-reference-to-video`.
- Resoluciones de salida de 480p y 768p en las variantes "open" y de 768p y 2K en las estándar.
- Relaciones de aspecto configurables: 21:9, 16:9, 4:3, 1:1, 3:4, 9:16 y, en las variantes open, también 9:21.
- Control de semilla (`seed`) en los endpoints `open-text-to-video` y `open-image-to-video`.
- Integración mediante API REST con una única clave y estimación de coste previa por endpoint (`estimate-cost`).
- Soporte declarado de MCP en las etiquetas del repositorio.
- Sin soporte documentado de tool calling, agentes, razonamiento multi-paso ni visión como entrada textual: el modelo es de generación de vídeo, no un LLM conversacional.

## Casos de uso

- Publicidad y marketing en redes sociales: generación de clips verticales 9:16 de 5 a 15 segundos a 768p con audio nativo, con coste por pieza desde 0,26 USD en 480p y control de semilla para reproducir variantes aprobadas.
- Animar material fotográfico de producto: enrutar imágenes de catálogo al endpoint `minimax-h3-image-to-video` con un prompt de movimiento y, opcionalmente, un fotograma final para cerrar el plano; la salida a 2K (0,70 USD por 5 segundos) encaja en piezas que requieren acabado de mayor resolución.
- Creación de vídeo con personajes y estilo consistentes: usar `minimax-h3-open-reference-to-video` o `minimax-h3-reference-to-video` con hasta 9 imágenes de referencia para mantener la apariencia de un personaje entre tomas, y añadir vídeo y audio de referencia para fijar movimiento y ambiente sonoro.
- Previsualización rápida de guiones antes de producir: generar borradores a 480p con `minimax-h3-open-text-to-video` (0,26 USD por 5 segundos) para validar planos y ritmo antes de lanzar la versión final a 2K.
- Sincronización con audio existente: en el endpoint de referencia a vídeo, pasar hasta 3 audios de referencia para condicionar el resultado a una pista previa, útil en prototipos de videoclips o piezas con locución ya grabada.
- Integración en pipelines de automatización con agentes: consumir los endpoints REST o vía MCP desde un orquestador y consultar `estimate-cost` antes de cada lote para presupuestar; útil en flujos que generan variaciones en masa controladas por coste.
- Producción de fondos animados y loops: combinar `seed` fija y duraciones cortas para repetir tomas deterministas que se reciclan en plantillas de vídeo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos cuantitativos publicados son los precios por petición, leídos del endpoint en vivo `estimate-cost` el 30 de diciembre de 2026:

| Endpoint | Opcion | Precio (USD) |
|---|---|---|
| `minimax-h3-text-to-video` | 768p, 5 s | 0,5 |
| `minimax-h3-text-to-video` | 2k, 5 s | 0,7 |
| `minimax-h3-text-to-video` | 2k, 8 s | 1,12 |
| `minimax-h3-open-text-to-video` | 480p, 5 s | 0,26 |
| `minimax-h3-open-text-to-video` | 768p, 5 s | 0,52 |
| `minimax-h3-open-text-to-video` | 768p, 8 s | 0,832 |
| `minimax-h3-image-to-video` | 768p, 5 s | 0,5 |
| `minimax-h3-image-to-video` | 2k, 8 s | 1,12 |
| `minimax-h3-reference-to-video` | 2k, 8 s | 1,12 |
| `minimax-h3-open-image-to-video` | 480p, 5 s | 0,26 |
| `minimax-h3-open-image-to-video` | 768p, 8 s | 0,832 |
| `minimax-h3-open-reference-to-video` | 480p, 5 s | 0,325 |
| `minimax-h3-open-reference-to-video` | 768p, 8 s | 1,04 |

## Requisitos de hardware

- VRAM para inferencia: no aplica en cliente. No se distribuyen pesos y el campo `inference: false` de la model card confirma que el modelo no se ejecuta localmente desde el repositorio.
- GPU recomendadas: no aplica; el cómputo se realiza en la infraestructura de Muapi.
- Ejecución en GPU de consumo: no es posible ejecutar el modelo desde este repositorio, ya que no contiene pesos.
- Opciones de despliegue: llamadas HTTP a `https://api.muapi.ai/api/v1` con una clave de API de Muapi; también acceso vía MCP según las etiquetas del repositorio. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI, al no existir artefactos de pesos.
- Latencia y throughput: no disponible. No se publican tiempos de respuesta ni límites de concurrencia; la obtención del resultado devuelto por cada endpoint no está detallada en la informacion disponible.
- Presupuesto: el coste por petición oscila entre 0,26 USD (480p, 5 s) y 1,12 USD (2K, 8 s) en los endpoints estándar, con incrementos por opciones y medios de referencia.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Parámetros | Contexto | Resolución / duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniMax H3 (vía Muapi) | API REST alojada de pago | No disponible | No disponible | 480p/768p/2K; 5-15 s; audio nativo en variantes open | MIT solo para código de ejemplo del repositorio | Repositorio de integración y API activa |
| MiniMax H3 (API oficial de MiniMax) | API oficial del desarrollador | No disponible | No disponible | No disponible en la informacion disponible | No disponible | No listada en los enlaces proporcionados |
| Alternativas de generación texto a vídeo | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La información proporcionada no incluye modelos comparables con datos verificables de parámetros, contexto o rendimiento; por tanto, no es posible completar una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no permite ejecución local, análisis de arquitectura ni evaluación offline del modelo.
- Muapi es un servicio independiente y no la API oficial de MiniMax; la disponibilidad, los precios y el contrato del servicio dependen de Muapi.
- Los precios indicados se leyeron el 30 de diciembre de 2026 a partir del endpoint `estimate-cost`, pueden cambiar y las opciones no listadas se cobran con sus valores por defecto; los medios de referencia pueden incrementar el coste.
- La licencia MIT cubre solo el código de ejemplo. No se indica la licencia de uso del modelo subyacente ni de las salidas generadas, por lo que el uso comercial de los vídeos producidos no está documentado en la información disponible.
- Idiomas: la model card declara únicamente inglés (`en`); no hay datos sobre el comportamiento con prompts en castellano.
- Riesgo de alucinación visual: al ser un modelo generativo de vídeo, el contenido puede desviarse del prompt, mostrar artefactos o incoherencias temporales; no hay métricas publicadas de fidelidad.
- Sin datos de benchmarks, latencias, capacidades máximas de concurrencia ni límites de tasa: la planificación en producción solo puede apoyarse en la estimación de coste.
- Duración máxima de 15 segundos por petición: no hay información sobre generación de clips más largos ni sobre encadenado de planos.
- Sin información sobre sesgos ni sobre contenido prohibido o filtros de moderación de la API.
- El endpoint `minimax-h3-reference-to-video` admite como máximo 3 audios de referencia y el `open` 9 imágenes, 3 vídeos y 3 audios; superar esos límites no está documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/MiniMax-H3-API
- Página del modelo en Muapi: https://muapi.ai/minimax-h3
- Playground de texto a vídeo: https://muapi.ai/playground/minimax-h3-text-to-video
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/MiniMax-H3-API
- Base de la API: https://api.muapi.ai/api/v1
