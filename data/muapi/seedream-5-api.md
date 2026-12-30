# Muapi/Seedream-5-API

## Resumen

Muapi/Seedream-5-API no es un modelo de pesos abiertos, sino un repositorio de integración para acceder a Seedream 5.0 de ByteDance a través de la API REST alojada de MuAPI. El repositorio no contiene pesos del modelo: únicamente documenta endpoints, campos de petición, precios y ejemplos de código para invocar el servicio. MuAPI es un proveedor independiente y no la API oficial de ByteDance.

El servicio expone cuatro rutas: `seedream-5.0` y `seedream-5.0-edit` (variante Lite, hasta 4K) y `seedream-5.0-pro` y `seedream-5.0-pro-edit` (variante Pro, hasta 2K). Cubre generación texto-a-imagen y edición imagen-a-imagen con instrucciones en lenguaje natural, con precios por petición desde 0,0325 USD en Lite y desde 0,045 USD en Pro (1K).

Es relevante para equipos que necesitan generación y edición de imágenes de alta fidelidad sin infraestructura propia de GPU, con integración vía REST, MCP y OpenAPI. La licencia MIT del repositorio cubre solo el código de ejemplo, no el modelo ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de ByteDance; el repositorio solo documenta la API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (servicio alojado; no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo código de ejemplo; el modelo y el servicio tienen sus propios términos) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el número de parámetros, la composición del dataset de entrenamiento ni las técnicas de ajuste (RLHF, DPO u otras) de Seedream 5.0 en la información disponible. La model card describe únicamente capacidades funcionales: razonamiento visual avanzado, tipografía precisa, construcción de escenas complejas, generación consistente de personajes e integración de conocimiento en tiempo real para la variante Lite, y mayor fidelidad de renderizado, razonamiento visual más profundo y control tipográfico más fino en la variante Pro.

La variante Edit acepta una o más imágenes de referencia junto con una instrucción en lenguaje natural y está orientada a transferencia de estilo (anime, cyberpunk, fantasía), sustitución de fondos y modificación de objetos preservando iluminación, tonos de color y consistencia de personajes.

## Capacidades

- Generación texto-a-imagen de alta fidelidad (endpoint `seedream-5.0`).
- Edición imagen-a-imagen controlable mediante lenguaje natural (`seedream-5.0-edit`).
- Resolución de salida hasta 4K en Lite y hasta 2K en Pro.
- Relaciones de aspecto configurables: 1:1, 4:3, 3:4, 16:9, 9:16, 2:3, 3:2 y 21:9 (Lite); las mismas salvo 21:9 en Pro.
- Modos de calidad `basic` y `high` en Lite; resoluciones `1K` y `2K` en Pro.
- Razonamiento visual avanzado y tipografía precisa según la descripción del proveedor.
- Construcción de escenas complejas y generación consistente de personajes.
- Integración de conocimiento en tiempo real para visuales contextualmente relevantes (Lite).
- Acceso mediante API REST con clave, servidor MCP remoto (streamable HTTP, bearer token) y especificación OpenAPI.
- Sin soporte de tool calling, agentes ni capacidades de texto conversacional: el servicio es exclusivamente de generación y edición de imágenes.

## Casos de uso

- Generación de ilustraciones para marketing: llamar a `POST /seedream-5.0` con un prompt descriptivo y una relación de aspecto 16:9 para obtener banners y creatividades sin gestionar GPU propias.
- Edición de fotografías de producto: usar `seedream-5.0-edit` con la imagen original y una instrucción para sustituir el fondo o modificar objetos manteniendo la iluminación y los tonos de color.
- Transferencia de estilo artístico: aplicar estilos anime, cyberpunk o fantasía sobre imágenes de referencia con la variante Edit, útil en flujos de previsualización creativa.
- Generación de personajes consistentes para narrativa o videojuegos: la descripción del proveedor destaca la generación consistente de personajes y la composición de escenas complejas, adecuada para series de ilustraciones con continuidad.
- Integración en asistentes y agentes vía MCP: registrar el servidor MCP de MuAPI en clientes compatibles (por ejemplo, Claude o Cursor) para generar imágenes bajo demanda desde un flujo conversacional.
- Automatización de pipelines creativos: encadenar la API REST con scripts en Python (el repositorio incluye `generate.py` con patrón submit-and-poll) para producir lotes de imágenes en CI o tareas programadas.
- Maquetación con texto en imagen: la tipografía precisa descrita por el proveedor permite generar carteles y piezas con texto legible, aunque conviene validar resultados en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se requiere hardware local: el servicio es una API alojada por MuAPI.
- Cualquier máquina con acceso a internet y una clave de API puede invocar los endpoints mediante HTTP.
- No hay requisitos de VRAM, GPU recomendadas ni opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI) porque no se distribuyen pesos.
- La latencia y el throughput dependen del servicio de MuAPI y no se han publicado cifras en la información disponible; el patrón de uso es asíncrono (submit y posterior consulta de resultado por `request_id`).
- Coste por petición: Lite a 0,0325 USD (calidad basic y high); Pro a 0,045 USD (1K) y 0,09 USD (2K). Los precios pueden cambiar y las entradas adicionales como medios de referencia pueden incrementar el coste.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Resolución | Precio por petición | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seedream 5.0 Lite (vía MuAPI) | API REST alojada | hasta 4K | 0,0325 USD | MIT en código de ejemplo; servicio con términos propios | MuAPI |
| Seedream 5.0 Pro (vía MuAPI) | API REST alojada | hasta 2K | 0,045 USD (1K) / 0,09 USD (2K) | MIT en código de ejemplo; servicio con términos propios | MuAPI |
| Otros modelos texto-a-imagen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo; no es posible ejecutarlo localmente ni auditarlo.
- MuAPI es un servicio independiente, no la API oficial de ByteDance; la disponibilidad y los precios dependen de un tercero.
- La licencia MIT cubre únicamente el código de ejemplo, no el modelo ni el uso del servicio; las salidas deben cumplir los términos de MuAPI y la legislación aplicable.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas de referencia pueden añadir coste.
- Idioma declarado: solo inglés (`en`); no hay información sobre el comportamiento con prompts en otros idiomas.
- No hay datos publicados sobre sesgos, tasa de alucinación visual, fidelidad de tipografía medida ni rendimiento en benchmarks.
- La variante Pro no admite la relación de aspecto 21:9, a diferencia de Lite.
- No se especifican límites de tasa, tiempos máximos de espera ni política de retención de datos en la información disponible; conviene revisar los términos del servicio antes de un uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedream-5-API
- Seedream 5.0 en MuAPI: https://muapi.ai/seedream
- Playground: https://muapi.ai/playground/seedream-5.0
- Obtención de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seedream-5-Pro-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base URL de la API: https://api.muapi.ai/api/v1
