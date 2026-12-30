# Muapi/Z-Image-API

## Resumen

Muapi/Z-Image-API es un repositorio de integración, no un modelo con pesos publicados. Documenta cómo invocar mediante REST la familia de modelos de generación de imágenes a partir de texto Z-Image de Alibaba, alojada por el proveedor independiente MuAPI bajo tarifa por petición. El repositorio expone tres endpoints: `z-image-p`, basado en Qubico/z-image; `z-image-base`, orientado a generación y edición con imagen de referencia; y `z-image-turbo`, optimizado para baja latencia.

El paquete resulta relevante porque permite acceder a Z-Image sin infraestructura propia ni descarga de pesos, con una clave de API y un contrato HTTP documentado, además de un servidor MCP remoto para integrarlo en asistentes como Claude o Cursor. El coste publicado por petición por defecto es de 0,004 USD en `z-image-p`, 0,013 USD en `z-image-base` y 0,007 USD en `z-image-turbo`, con volcado del 30 de diciembre de 2026.

No se publican en la model card datos sobre arquitectura interna, número de parámetros, contexto o método de entrenamiento de los modelos subyacentes. La licencia MIT que aparece en la ficha cubre únicamente el código de ejemplo, no los modelos ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente propietario/servido por API; el repositorio no incluye pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT para el código de ejemplo; pesos y servicio sujetos a los términos de MuAPI |
| Formato de pesos | no disponible; el repositorio no contiene pesos, solo guía de integración |

Datos de la API:

| Endpoint | Precio por petición (por defecto) | Campos principales |
|---|---|---|
| `POST /z-image-p` | 0,004 USD | `prompt` (obligatorio), `negative_prompt`, `width` (1024), `height` (1024), `seed` (-1), `flow_shift` (3.0), `batch_size` (1) |
| `POST /z-image-base` | 0,013 USD | `prompt` (obligatorio), `aspect_ratio` (`16:9`, `9:16`, `1:1`, `3:4`, `4:3`, `21:9`, `9:21`; por defecto `1:1`), `image_url`, `strength` (0–1; 0,6) |
| `POST /z-image-turbo` | 0,007 USD | `prompt` (obligatorio), `width` (256–1536; 1024), `height` (256–1536; 1024) |

URL base: `https://api.muapi.ai/api/v1`. Autenticación mediante cabecera `x-api-key`. Servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP, bearer token).

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura de los modelos Z-Image en la información disponible. La model card únicamente describe las variantes funcionales: `z-image-p` derivada de Qubico/z-image, `z-image-base` como modelo generalista de texto a imagen y `z-image-turbo` como variante de baja latencia.

Tampoco se indican datos de entrenamiento (volumen de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones técnicas internas. Los parámetros expuestos en la API, como `flow_shift`, `seed` y `strength` en modo imagen de referencia, son los únicos indicadores públicos del flujo de generación. El repositorio en sí no incluye código de inferencia ni pesos: solo guías de uso, `generate.py`, `openapi.json` y `mcp_config.json`.

## Capacidades

- Generación de imágenes a partir de texto en inglés (`text-to-image`), con resolución configurable entre 256 y 1536 píxeles por lado en `z-image-turbo` y 1024×1024 por defecto en `z-image-p`.
- Relación de aspecto configurable en `z-image-base` (`16:9`, `9:16`, `1:1`, `3:4`, `4:3`, `21:9`, `9:21`).
- Edición o variación guiada por imagen de referencia en `z-image-base` mediante `image_url` y `strength` (0–1).
- Prompt negativo y control de semilla en `z-image-p`.
- Generación por lotes (`batch_size`) en `z-image-p`.
- Variante de baja latencia (`z-image-turbo`) para exploración rápida de conceptos.
- Acceso programático por REST con patrón submit-and-poll (`request_id` y consulta de resultado).
- Integración con asistentes mediante MCP remoto (streamable HTTP, bearer token).
- No se documentan capacidades de vídeo, audio, tool calling del modelo ni razonamiento multi-paso propias del modelo; el MCP actúa como capa de integración externa.

## Casos de uso

- Prototipado rápido de ilustraciones: usar `z-image-turbo` con `width` y `height` ajustables para generar variantes de bajo coste (0,007 USD por petición) y validar direcciones visuales antes de lanzar lotes mayores.
- Generación de material de producto: `z-image-base` con `aspect_ratio` a `1:1` o `4:5`/`3:4` para fichas de catálogo; el coste de 0,013 USD por petición resulta adecuado para volúmenes medios con revisión humana posterior.
- Edición de imágenes existentes: `z-image-base` aceptando `image_url` y `strength` (0,6 por defecto) para variaciones controladas sobre una imagen de partida, útil en pruebas A/B de estilos.
- Integración en asistentes con MCP: registrar `https://api.muapi.ai/mcp` en Claude o Cursor para que el asistente genere imágenes bajo demanda sin que el desarrollador escriba el cliente HTTP.
- Generación determinista para documentación o tests: usar `seed` fijo en `z-image-p` con `flow_shift` controlado para reproducir resultados en pipelines de pruebas visuales.
- Exploración creativa por lotes: `z-image-p` con `batch_size` mayor que 1 y `negative_prompt` para filtrar artefactos indeseados a 0,004 USD por petición por defecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de calidad (FID, CLIP score, preferencias humanas) ni comparativas con otros modelos de texto a imagen.

## Requisitos de hardware

- No se requiere GPU local: la inferencia se ejecuta en los servidores de MuAPI y se accede por HTTP.
- Cualquier máquina con acceso a red y capacidad de ejecutar `curl` o el script `generate.py` sirve como cliente.
- Despliegue: cliente REST propio, script de ejemplo `generate.py` (Python, patrón submit-and-poll) o servidor MCP remoto para clientes compatibles (Claude, Cursor).
- No se publican latencias ni throughput por endpoint; solo se describe `z-image-turbo` como variante de baja latencia sin cifras concretas.
- Al no existir pesos públicos, no aplican opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar Z-Image con alternativas concretas en parámetros, contexto, benchmarks o licencia del modelo subyacente. La comparación se limita a las variantes internas del propio servicio:

| Variante | Precio por petición | Orientación |
|---|---|---|
| `z-image-p` | 0,004 USD | Basada en Qubico/z-image; control de semilla, prompt negativo y batch |
| `z-image-base` | 0,013 USD | Generalista; relaciones de aspecto configurables y edición con imagen de referencia |
| `z-image-turbo` | 0,007 USD | Baja latencia y rápida generación; resolución 256–1536 |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código de inferencia: es una guía de integración para un servicio de pago de terceros.
- MuAPI es un proveedor independiente, no la API oficial de Alibaba; los términos y la disponibilidad dependen de MuAPI.
- La licencia MIT cubre solo el código de ejemplo; el uso del servicio y de los resultados está sujeto a los términos de MuAPI y a la legislación aplicable.
- Los precios indicados son de una lectura del endpoint `estimate-cost` del 30 de diciembre de 2026 y pueden cambiar; las entradas con medios de referencia pueden incrementar el coste.
- El idioma declarado es únicamente inglés, por lo que pueden degradarse los resultados con prompts en castellano u otros idiomas.
- No se documentan sesgos, tasas de alucinación visual, límites de contenido ni políticas de moderación; conviene verificar los términos de uso antes de producción.
- `inference: false` en la model card: el repositorio no es ejecutable como modelo local.
- No se publican cifras de latencia ni de calidad, lo que impide estimar el rendimiento real en producción sin pruebas propias.
- Dependencia de una clave de API y de la disponibilidad del servicio de terceros; no hay ruta de autohospedaje documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Z-Image-API
- Z-Image en MuAPI: https://muapi.ai/z-image
- Playground: https://muapi.ai/playground/z-image-p
- Obtención de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Endpoint de estimación de coste: `POST https://api.muapi.ai/api/v1/models/z-image-p/estimate-cost`
- Archivos del repositorio: `generate.py`, `mcp_config.json`, `openapi.json`
