# Muapi/FLUX.2-API

## Resumen

Muapi/FLUX.2-API es un repositorio de integración, no un modelo con pesos descargables. Documenta cómo invocar los modelos de generación de imagen FLUX.2 de Black Forest Labs a través de la API REST alojada de MuAPI, un servicio independiente que actúa como intermediario comercial. El repositorio expone cinco endpoints: `flux-2-pro`, `flux-2-pro-edit`, `flux-2-dev`, `flux-2-flex` y `flux-2-klein-9b`, con precios por petición que van desde 0,0104 USD hasta 0,15 USD según el modelo y la resolución.

La relevancia de esta ficha radica en que permite evaluar rápidamente el acceso gestionado a FLUX.2 sin necesidad de infraestructura propia: basta una clave de API para generar imágenes a partir de texto o editar imágenes existentes. El repositorio incluye ejemplos en Python, configuración para MCP (Model Context Protocol) y una especificación OpenAPI, lo que facilita la integración en agentes y pipelines. La licencia MIT del repositorio cubre únicamente el código de ejemplo, no los modelos subyacentes ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusión texto-a-imagen; detalles internos no publicados en la información proporcionada) |
| Parametros totales | No disponible (la variante klein-9b sugiere 9B, sin confirmación oficial en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica a modelos de difusión de imagen) |
| Tipos de cuantizacion | No disponible (servicio alojado, sin control sobre cuantización) |
| Idiomas soportados | Inglés (prompts en inglés según la model card) |
| Licencia | MIT (solo para el código de ejemplo del repositorio; los modelos FLUX.2 y el servicio MuAPI tienen sus propios términos) |
| Formato de pesos | No disponible (el repositorio no contiene pesos; acceso exclusivamente vía API REST) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de los modelos FLUX.2 en la documentación proporcionada. La model card describe únicamente el servicio de API y sus endpoints, sin detallar el tipo de red (difusión, transformer de difusión, etc.), el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste como RLHF o DPO. Tampoco se mencionan innovaciones técnicas concretas como decodificación especulativa o mecanismos de atención lineal.

Lo único verificable es la naturaleza del servicio: MuAPI ofrece acceso gestionado a los modelos FLUX.2 de Black Forest Labs mediante una API REST con autenticación por clave (`x-api-key`). El flujo es asíncrono: se envía una petición POST, se recibe un `request_id` y se consulta el resultado mediante un endpoint de polling. También se ofrece un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte HTTP y autenticación bearer.

## Capacidades

- Generación de imagen texto-a-imagen con cinco variantes de modelo: `flux-2-pro`, `flux-2-dev`, `flux-2-flex` y `flux-2-klein-9b`.
- Edición de imagen (image-to-image) mediante `flux-2-pro-edit`, que permite reemplazar objetos, alterar materiales, ajustar elementos ambientales y aplicar transformaciones estilísticas preservando iluminación, estilo y composición.
- Control de relación de aspecto: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`, `3:2`, `2:3` y, en klein-9b, también `21:9` y `9:21`.
- Control de resolución: `1k` y `2k` en los endpoints pro, pro-edit y flex; dimensiones libres de 256 a 1536 píxeles en `flux-2-dev`.
- Soporte de prompts en inglés.
- Integración mediante REST API, Python (script `generate.py` con patrón submit-and-poll), MCP y especificación OpenAPI.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Generación de concept art y visuales publicitarios: `flux-2-pro` está orientado a composiciones complejas, iluminación cinematográfica y renderizado de calidad profesional, adecuado para equipos que necesitan visuales de alta fidelidad sin entrenar modelos propios.
- Edición de imágenes en producción: `flux-2-pro-edit` permite sustituir objetos o materiales en una fotografía manteniendo la iluminación y composición originales, útil para catálogos de producto y campañas donde hay que iterar sobre imágenes existentes.
- Ideación rápida y storyboarding: `flux-2-dev` con dimensiones libres entre 256 y 1536 píxeles y coste de 0,015 USD por petición encaja en flujos de exploración visual donde se generan muchas variantes de bajo coste.
- Generación de escenas fantásticas y de ciencia ficción: `flux-2-flex` está descrito para conceptos surrealistas, entornos fantásticos y estructuras de ciencia ficción con alta adherencia al prompt, aunque a un coste superior (0,09 USD en 1k, 0,15 USD en 2k).
- Ilustraciones pulidas y visuales de producto con presupuesto ajustado: `flux-2-klein-9b` equilibra detalle y velocidad a 0,0104 USD por petición, apropiado para mascotas de marca, ilustraciones y escenas cotidianas.
- Integración en agentes mediante MCP: el servidor MCP remoto permite que asistentes como Claude o Cursor invoquen la generación de imágenes como una herramienta más, habilitando flujos donde un agente decide cuándo crear o editar una imagen.
- Automatización de pipelines de contenido: el patrón submit-and-poll con `request_id` y el endpoint `estimate-cost` permiten construir jobs por lotes con control de coste previo antes de lanzar ejecuciones grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se requiere hardware propio: la inferencia se ejecuta en la infraestructura de MuAPI y se accede mediante API REST.
- No aplica VRAM estimada, GPU recomendadas ni comprobación de si cabe en GPU de consumo, ya que no hay pesos descargables.
- Opciones de despliegue: cliente HTTP (curl, requests), script Python `generate.py`, servidor MCP remoto (`https://api.muapi.ai/mcp`) y clientes compatibles con OpenAPI.
- Latencia y throughput: no disponibles. El flujo es asíncrono (submit y polling de `request_id`), por lo que la latencia depende de la cola del servicio y no se documenta un valor concreto.
- Coste por petición como métrica operativa: desde 0,0104 USD (`flux-2-klein-9b`) hasta 0,15 USD (`flux-2-flex` en 2k). Los precios pueden cambiar y las entradas de referencia pueden añadir coste; se recomienda consultar `estimate-cost` antes de ejecuciones grandes.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos alternativos comparables (parámetros, contexto, rendimiento o licencia de otras APIs de generación de imagen).

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una guía de integración de una API de pago y alojada. No es posible ejecución local ni auditoría del modelo.
- MuAPI es un servicio independiente y no la API oficial de Black Forest Labs; la disponibilidad, los precios y el comportamiento dependen de un tercero.
- La licencia MIT cubre únicamente el código de ejemplo del repositorio, no los modelos FLUX.2 ni los términos de uso del servicio MuAPI.
- Los precios son dinámicos: la model card indica que pueden cambiar y que las entradas de referencia pueden incrementar el coste.
- Los prompts se documentan en inglés; no se garantiza el rendimiento con otros idiomas.
- No se documentan sesgos, tasas de alucinación visual ni evaluaciones de calidad objetivas en la información disponible.
- Las salidas deben cumplir los términos de MuAPI y la legislación aplicable; no se detallan restricciones específicas de uso comercial de las imágenes generadas.
- Los endpoints `flux-2-pro`, `flux-2-pro-edit` y `flux-2-flex` aceptan solo relaciones de aspecto predefinidas; `flux-2-dev` permite dimensiones libres pero con un rango limitado (256-1536).
- No hay información sobre límites de tasa, cuotas, tiempos máximos de espera ni políticas de retención de datos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/FLUX.2-API
- FLUX.2 en MuAPI: https://muapi.ai/flux-2
- Playground: https://muapi.ai/playground/flux-2-pro
- Obtención de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base URL de la API: https://api.muapi.ai/api/v1
- Archivos del repositorio mencionados en la model card: `generate.py`, `mcp_config.json`, `openapi.json` (disponibles en el repositorio de Hugging Face)
