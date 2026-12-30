# Muapi/Claude-Sonnet-API

## Resumen

Muapi/Claude-Sonnet-API no es un modelo de pesos abiertos, sino un repositorio de integración que documenta cómo invocar los modelos Claude Sonnet de Anthropic a través de la API REST alojada de MuAPI. MuAPI es un servicio independiente y no la API oficial de Anthropic; el repositorio no contiene pesos y la licencia MIT cubre únicamente el código de ejemplo, no el modelo subyacente.

El repositorio expone cinco rutas (`claude-sonnet-5`, `claude-sonnet-4-5`, `claude-sonnet-4-6`, `claude-sonnet-5-5` y `claude-sonnet-5-6`), accesibles en modalidad asíncrona o mediante streaming SSE, con soporte de entradas de texto e imagen, `system_prompt` y, según la ruta, una o varias URLs de imagen. Los precios publicados oscilan entre 1,80 y 3,00 USD por millón de tokens de entrada y entre 9,00 y 15,00 USD por millón de tokens de salida, y las versiones 4.6 y 5.6 declaran una ventana de contexto de hasta 1M de tokens.

Resulta de interés para desarrolladores que quieran consumir capacidades de Claude Sonnet desde un único punto de integración con clave de MuAPI, incluyendo acceso mediante servidor MCP remoto, sin desplegar infraestructura propia ni gestionar pesos quantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (depende del modelo subyacente de Anthropic; el repositorio no declara arquitectura) |
| Parametros totales | no disponible (el repositorio no aloja pesos) |
| Parametros activos | no disponible (no se indica si los modelos son MoE) |
| Longitud de contexto | hasta 1M de tokens en `claude-sonnet-4-6` y `claude-sonnet-5-6`; no disponible para el resto de rutas |
| Tipos de cuantizacion | no disponible (servicio alojado; no se ofrecen pesos cuantizados) |
| Idiomas soportados | inglés (según la model card) |
| Licencia | MIT para el código de ejemplo; el acceso a los modelos se rige por los términos de MuAPI y de Anthropic |
| Formato de pesos | no aplica; inferencia exclusivamente vía API REST remota |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura de los modelos subyacentes ni datos de entrenamiento, número de tokens, composición del dataset, técnicas de alineamiento como RLHF o DPO, ni innovaciones de decodificación. La información disponible se limita a las características de la integración: rutas REST con modalidad asíncrona mediante `request_id` y sondeo de resultados, endpoints de streaming vía SSE, campos de petición (`prompt` obligatorio, `system_prompt` y `image_url` o `image_urls` opcionales según la ruta) y un servidor MCP remoto en `https://api.muapi.ai/mcp` sobre HTTP con bearer token.

Según la model card, `claude-sonnet-5` y `claude-sonnet-4-6` soportan entrada de imagen y texto; `claude-sonnet-4-6` incorpora funcionalidad nativa de computer use; y `claude-sonnet-5-6` utiliza un mecanismo de razonamiento adaptativo siempre activo. Todos los detalles sobre cómo se implementan estas capacidades internamente no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en inglés mediante una API REST con clave única de MuAPI.
- Entrada multimodal de texto e imagen en todas las rutas listadas (`claude-sonnet-5`, `4-5`, `4-6`, `5-5`, `5-6`).
- Razonamiento complejo y análisis lógico, según la descripción de las rutas `4-5` y `4-6`.
- Generación de código en producción y flujos de trabajo agénticos en `claude-sonnet-5-5` y `claude-sonnet-5-6`.
- Computer use nativo en `claude-sonnet-4-6`.
- Razonamiento adaptativo siempre activo en `claude-sonnet-5-6`.
- Ejecución asíncrona con sondeo de resultados (`/predictions/{ID}/result`) o streaming en tiempo real vía SSE (`/stream`).
- Integración con agentes mediante el servidor MCP remoto de MuAPI (transporte HTTP, autenticación con bearer token), compatible con Claude Code y Cursor.
- No se documentan soporte explícito de tool calling, function calling ni capacidades de audio en la información proporcionada.

## Casos de uso

- Generación de código asistida: usar `claude-sonnet-4-5` o `claude-sonnet-5-6` con streaming para completar funciones y revisar fragmentos en editors o asistentes de programación, aprovechando las descripciones de la model card sobre generación de código y flujos agénticos.
- Análisis de capturas y documentos visuales: enviar `image_url` o `image_urls` junto con el `prompt` para extraer información de imágenes o diagramas en aplicaciones de soporte técnico, con contexto extendido en las rutas de 1M de tokens.
- Automatización de escritorio y flujos UI: emplear `claude-sonnet-4-6` por su función de computer use nativo en agentes que manejan interfaces gráficas de forma programática.
- Pipelines de conocimiento y documentación: usar las rutas con ventana de 1M de tokens para resumir y consultar repositorios extensos o corpus documentales de gran tamaño en una sola petición.
- Integración de agentes vía MCP: conectar Claude Code o Cursor al servidor MCP remoto de MuAPI para que el agente invoque los endpoints como herramientas sin implementar el cliente REST manualmente.
- Prototipado rápido en un único punto de integración: usar la API de MuAPI para comparar versiones (Sonnet 4.5, 4.6, 5, 5.5, 5.6) cambiando el nombre del endpoint y proporcionalmente el coste por token, sin gestionar claves de Anthropic ni despliegues propios.
- Atención al cliente con modelos asíncronos: aprovechar la modalidad `request_id` y el sondeo de resultados para gestionar cargas por lotes en escenarios donde no se requiere respuesta interactiva inmediata.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ninguno local: la inferencia se ejecuta en infraestructura de MuAPI mediante API REST; el cliente solo necesita conectividad HTTPS con `https://api.muapi.ai/api/v1` y una clave de API (`MUAPI_API_KEY`).
- No hay requisitos de VRAM, GPU ni cuantizaciones que documentar, porque no se distribuyen pesos.
- Opciones de despliegue: ninguna de peso abierto (vLLM, llama.cpp, Ollama o TGI no aplican); en su lugar, integración directa con la API REST de MuAPI con `curl` o el script Python `generate.py`, y despliegue de agentes mediante el servidor MCP remoto sobre HTTP.
- Latencia y throughput: no disponibles en la información proporcionada. Los endpoints de streaming SSE pueden reducir la latencia percibida de primera respuesta, pero no se publican cifras concretas.
- Dependencia de costes y cuota: el acceso es de pago por uso (1,80–3,00 USD/M de entrada y 9,00–15,00 USD/M de salida según la ruta), por lo que la planificación depende del presupuesto y no de hardware.

## Comparativa con modelos similares

| Aspecto | Muapi/Claude-Sonnet-API | API oficial de Anthropic | Modelos abiertos de tamaño similar |
|---|---|---|---|
| Naturaleza | Repositorio de integración con API REST de terceros | API directa del fabricante | Pesos descargables |
| Modelos ofrecidos | Rutas de Claude Sonnet 5, 4.5, 4.6, 5.5 y 5.6 | Familia Claude Sonnet actual de Anthropic | no disponible |
| Pesos | No incluidos | No incluidos | Sí |
| Licencia | MIT solo para código de ejemplo; términos de MuAPI para el uso | Términos de Anthropic | Variable según modelo |
| Precio por token | 1,80–3,00 USD/M entrada; 9,00–15,00 USD/M salida | no disponible en la información proporcionada | No aplica (coste de infraestructura) |
| Contexto | Hasta 1M en las rutas 4.6 y 5.6; no disponible en el resto | no disponible | no disponible |
| Integración MCP | Sí (servidor remoto en MuAPI) | no disponible | no disponible |
| Rendimiento (benchmarks) | no disponible | no disponible | no disponible |

Comparación literal con modelos abiertos concretos: no disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: cualquier expectativa de ejecución local o de cuantización no es aplicable.
- MuAPI es un servicio independiente y no la API oficial de Anthropic; la disponibilidad, los precios y los modelos expuestos pueden diferir de la oferta oficial y están sujetos a los términos de MuAPI.
- La licencia MIT del repositorio cubre únicamente el código y los archivos de ejemplo (`generate.py`, `openapi.json`, `mcp_config.json`); el uso de los modelos está sujeto a las condiciones de MuAPI y, en última instancia, de Anthropic.
- Idiomas: la model card solo declara inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación: aplicable a cualquier modelo de lenguaje generativo; no se proporcionan medidas ni mitigaciones en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Modelos identificados como `claude-sonnet-5`, `5-5` y `5-6` figuran en la card de MuAPI sin referencias públicas de soporte en la información disponible; conviene validar su disponibilidad real y su correspondencia con versiones oficiales antes de depender de ellos en producción.
- Contexto de 1M de tokens declarado solo para las rutas 4.6 y 5.6; el resto de rutas no especifica longitud de contexto.
- Enrutado de peticiones: la modalidad asíncrona exige conservar el `request_id` y sondear `/predictions/{ID}/result`; no se documentan tiempos máximos de retención de resultados ni políticas de reintento.
- Costes: los precios por token varían entre rutas y versiones; un uso intensivo puede incrementar notablemente el gasto.
- Cumplimiento: la propia card advierte de que las salidas deben cumplir los términos de MuAPI y la legislación aplicable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Claude-Sonnet-API
- Página del servicio en MuAPI: https://muapi.ai/claude-sonnet
- Playground: https://muapi.ai/playground/claude-sonnet-5
- Obtención de clave de API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Script de ejemplo Python: `generate.py` (referenciado en el repositorio)
- Configuración MCP para Cursor: `mcp_config.json` (referenciado en el repositorio)
- Especificación OpenAPI: `openapi.json` (referenciado en el repositorio)
