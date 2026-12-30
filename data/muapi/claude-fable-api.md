# Muapi/Claude-Fable-API

## Resumen

Muapi/Claude-Fable-API es un repositorio de integración alojado en Hugging Face que actúa como guía de acceso a la API REST de MuAPI para invocar los modelos Claude Fable 5, 5.1 y 5.2 de Anthropic. No contiene pesos del modelo: es documentación y código de ejemplo para consumir un servicio alojado de pago a través de una clave propia de MuAPI, un proveedor independiente que no pertenece a Anthropic.

El repositorio expone tres endpoints (`/claude-fable-5`, `/claude-fable-5-1` y `/claude-fable-5-2`), con variantes síncronas asíncronas y de streaming mediante SSE, además de un servidor MCP remoto para integrar los modelos en flujos de agentes. El modelo Claude Fable 5.2, sucesor del 5.1, declara una ventana de contexto de 1 millón de tokens y soporte de entradas de texto e imagen, orientado a programación agéntica de largo horizonte, investigación multietapa y análisis de documentos, hojas de cálculo y presentaciones.

Su relevancia actual es principalmente práctica: sirve como punto de entrada documentado para desarrolladores que quieren evaluar o integrar Claude Fable en pipelines propios sin gestionar pesos ni infraestructura, con facturación por tokens (8 USD/M de entrada y 40 USD/M de salida en 5.2; 10 USD/M y 50 USD/M en 5.1). La licencia MIT declarada cubre únicamente el código de ejemplo, no los modelos ni el servicio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1 M tokens en Claude Fable 5.1 y 5.2 (no disponible en 5) |
| Tipos de cuantizacion | no aplica: servicio alojado, sin pesos distribuidos |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (solo para el codigo de ejemplo) |
| Formato de pesos | no aplica: no se distribuyen pesos (API REST alojada) |

## Arquitectura y entrenamiento

El repositorio no describe arquitectura, datos de entrenamiento, número de tokens, composición del dataset ni procesos de alineación como RLHF o DPO. La model card únicamente indica el pipeline `text-generation`, el tag `inference: false` y que el acceso se realiza mediante una API REST alojada. No hay información sobre innovaciones técnicas del modelo subyacente como decodificación especulativa, atención lineal u otras.

Los únicos detalles funcionales documentados se refieren a la capa de servicio: endpoints asíncronos con devolución de `request_id` y consulta posterior a `/predictions/{id}/result`, enrutado de streaming por SSE en rutas terminadas en `/stream`, campos de petición (`prompt` obligatorio; `image_url`, `image_urls` y `system_prompt` opcionales según el endpoint) y un servidor MCP remoto en `https://api.muapi.ai/mcp` con transporte streamable HTTP y autenticación por bearer token. Claude Fable 5.1 declara un modo de pensamiento extendido adaptativo siempre activado, en la línea de las etiquetas think de otros proveedores, pero sin más detalle técnico.

## Capacidades

- Generación de texto en línea con el pipeline declarado `text-generation`.
- Razonamiento avanzado y generación creativa (declarado para Claude Fable 5).
- Modo de pensamiento extendido adaptativo siempre activado en Claude Fable 5.1.
- Programación agéntica de largo horizonte en 5.1 y 5.2.
- Investigación multietapa y descomposición de tareas en 5.1 y 5.2.
- Análisis de documentos, hojas de cálculo y presentaciones en 5.1 y 5.2.
- Entrada multimodal de texto e imagen mediante `image_url` y `image_urls`; la imagen múltiple solo aparece documentada para el endpoint `claude-fable-5`.
- System prompt configurable por petición.
- Integración mediante MCP remoto (streamable HTTP) y configuración para Cursor.
- Capacidad de streaming de respuesta mediante Server-Sent Events.
- Idiomas: inglés como único idioma declarado en los metadatos del repositorio.

## Casos de uso

- Generación asistida de código en pipelines de CI/CD: usando el endpoint de streaming con `system_prompt` persistente, se pueden delegar revisiones automáticas y generación de parches; el contexto de 1 M tokens en la versión 5.2 permite incluir repositorios completos en la petición.
- Investigación técnica multietapa: el modelo descompone consultas largas en fases con memoria explícita, adecuado para tareas que requieren reunir y sintetizar información en varias vueltas sin perder contexto.
- Análisis de documentos extensos: informes, contratos o expedientes que superan la ventana de modelos convencionales se procesan en una sola llamada en 5.2, reduciendo la fragmentación en la extracción de datos.
- Extracción de datos de hojas de cálculo y presentaciones: la versión 5.2 está documentada para procesar directamente estos formatos, lo que simplifica tareas de inteligencia financiera y reporting interno.
- Agentes autónomos orquestados por MCP: el servidor MCP remoto de MuAPI permite conectar la herramienta a clientes como Cursor o Claude Desktop con un solo comando, útil para asistentes de desarrollo que consultan modelos externos.
- Diagnóstico de imágenes en soporte técnico: la entrada por `image_url` en 5 y 5.1 permite clasificar capturas de error o interfaces de usuario y devolver instrucciones accionables en una sola petición.
- Prototipado rápido y pruebas A/B de prompts: los endpoints síncronos con `request_id` encajan en colas de trabajo batch que necesitan reanudar la consulta sin bloquear la conexión.
- Evaluación comparada de versiones: al convivir 5, 5.1 y 5.2 tras la misma API y autenticación, se pueden medir coste y latencia para cada uno con el mismo código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica para el modelo en sí: es una API alojada y el consumidor no ejecuta la inferencia.
- Cliente con conectividad TLS a `https://api.muapi.ai`; no requiere GPU.
- GPU recomendadas: no disponible.
- Cabida en GPU consumidoras: no aplica.
- Opciones de despliegue: consumo directo por HTTP con `curl`, Python (`generate.py`) o cualquier cliente HTTP; integración con clientes MCP compatibles.
- Latencia y throughput: no disponible; el patrón documentado es submit-and-poll y streaming por SSE, cuyo rendimiento efectivo depende del servicio de MuAPI.

## Comparativa con modelos similares

| Modelo | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| Claude Fable 5.2 (via MuAPI) | 1 M tokens | texto e imagen | MIT solo para el codigo de ejemplo | API de pago en MuAPI |
| Claude Fable 5.1 (via MuAPI) | 1 M tokens | texto e imagen | MIT solo para el codigo de ejemplo | API de pago en MuAPI (10/50 USD por M) |
| Claude Fable 5 (via MuAPI) | no disponible | texto e imagen | MIT solo para el codigo de ejemplo | API de pago en MuAPI (8/40 USD por M) |
| API oficial de Anthropic | no disponible | no disponible | servicio comercial | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: cualquier expectativa de descarga local o ejecución offline queda descartada.
- MuAPI es un proveedor independiente y no la API oficial de Anthropic; el contrato de servicio, la disponibilidad y la gobernanza no son equivalentes a los del proveedor original.
- La licencia MIT se aplica solo al código de ejemplo; no cubre el uso de los modelos Claude Fable ni reemplaza los términos comerciales del servicio.
- El coste por uso es elevado para procesos intensivos: 8–40 USD por millón de tokens en 5 y 5.2, y 10–50 USD por millón en 5.1.
- El repositorio declara únicamente el inglés como idioma soportado; no hay evidencia documentada de calidad multilingüe en español.
- No hay benchmarks ni evaluaciones de seguridad publicados en la información disponible; la fiabilidad en producción debe medirse con pruebas propias.
- El repositorio presenta 0 descargas y 0 likes, creado el 30 de diciembre de 2026 y actualizado apenas tres segundos después, lo que indica ausencia de validación comunitaria.
- Las salidas están sujetas a los términos de MuAPI y a la legislación aplicable; no hay declaración sobre filtros de contenido en esta ficha.
- La modalidad `image_urls` (varias imágenes) solo figura documentada para el endpoint `claude-fable-5`, no para 5.1 ni 5.2.
- No hay información sobre regiones de servicio, retención de datos, logging ni cumplimiento normativo aplicable a los datos enviados a la API.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Claude-Fable-API
- Claude Fable en MuAPI: https://muapi.ai/claude-fable
- Playground: https://muapi.ai/playground/claude-fable-5
- Obtener API key: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Claude-Fable-5-2-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Base URL de la API: https://api.muapi.ai/api/v1
