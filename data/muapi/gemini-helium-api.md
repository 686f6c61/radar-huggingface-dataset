# Muapi/Gemini-Helium-API

## Resumen

Gemini Helium API es una integración de terceros que expone el modelo Gemini Helium de Google a través de la API REST alojada de MuAPI. El repositorio no contiene pesos del modelo: es una guía de integración para un servicio de pago gestionado por MuAPI, una empresa independiente que no constituye la API oficial de Google.

El modelo subyacente se orienta a generación de texto, programación, razonamiento, análisis de documentos y redacción cotidiana, con una ventana de contexto de 1 millón de tokens y soporte de entrada de texto e imagen. Su relevancia actual radica en que permite acceder a un modelo de contexto muy largo sin gestionar infraestructura de inferencia, mediante una clave de API y endpoints asíncronos con opción de streaming.

La tarifa declarada es de 1,50 USD por millón de tokens de entrada y 7,50 USD por millón de tokens de salida. La licencia MIT del repositorio cubre únicamente el código de ejemplo, no el acceso al modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (servicio gestionado; no se publica la arquitectura del modelo subyacente) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantización | no disponible (inferencia gestionada por el proveedor) |
| Idiomas soportados | inglés (etiqueta `en` en la model card) |
| Licencia | MIT (solo cubre el código de ejemplo del repositorio; el modelo es propietario y de pago) |
| Formato de pesos | no disponible; el repositorio no contiene pesos (`inference: false`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna, el número de parámetros, el volumen o la composición de los datos de entrenamiento, ni sobre procesos de alineación como RLHF o DPO. La model card solo indica que se trata de un modelo de Google Gemini ofrecido mediante API gestionada, con capacidad de recibir texto, imagen opcional y un mensaje de sistema, y con una ventana de contexto de 1 millón de tokens.

Tampoco se detallan innovaciones técnicas del modelo subyacente. A nivel de integración, lo destacable es la exposición mediante dos rutas: un endpoint asíncrono estándar (`POST /gemini-helium`) que devuelve un `request_id` para consultar el resultado y un endpoint de streaming en vivo (`POST /gemini-helium/stream`). Además, MuAPI ofrece un servidor MCP remoto sobre HTTP con autenticación por bearer token, junto con un `openapi.json` y un `mcp_config.json` para clientes como Cursor o Claude.

## Capacidades

- Generación de texto en inglés a partir de un prompt y un system prompt opcional.
- Programación y asistencia en tareas de código.
- Razonamiento y análisis de documentos largos, gracias a la ventana de 1 millón de tokens.
- Redacción cotidiana.
- Entrada multimodal limitada: acepta una imagen mediante `image_url` además del texto.
- Integración con agentes y herramientas mediante MCP remoto (streamable HTTP con bearer token).
- Procesamiento asíncrono con consulta de resultados por `request_id` y streaming en vivo.
- Capacidades multilingües: no disponibles; la model card solo declara inglés.

## Casos de uso

- Análisis de documentos extensos: con 1 millón de tokens de contexto se pueden enviar contratos, informes o bases de código completas en una sola llamada, evitando troceado y recuperación manual.
- Asistencia de programación en integración continua: el endpoint asíncrono permite lanzar revisiones de código o generación de tests desde pipelines, consultando el resultado por `request_id` sin bloquear el job.
- Atención al cliente con contexto largo: el modelo puede mantener conversaciones con historial extenso y un system prompt de marca, aunque la ventana de 1M tokens facilita incluir documentación de producto junto con el diálogo.
- Extracción y resumen de información de imágenes y texto combinados: al aceptar `image_url`, resulta adecuado para procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales.
- Integración en agentes locales vía MCP: añadir el servidor MCP de MuAPI a clientes como Claude o Cursor permite usar el modelo como herramienta desde un IDE o un agente sin escribir código de cliente HTTP.
- Generación de contenido y redacción asistida en inglés: el modelo cubre redacción cotidiana con streaming para interfaces interactivas.
- Prototipado de aplicaciones de IA sin infraestructura: un único bearer token da acceso al modelo, lo que reduce el tiempo de puesta en marcha cuando no se quiere desplegar inferencia propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia local: no aplica; el modelo se ofrece exclusivamente como API gestionada (`inference: false`) y no se distribuyen pesos.
- VRAM: no disponible, al no ser necesario ejecutar el modelo localmente.
- GPU recomendadas: ninguna; el cliente solo requiere conectividad HTTP al endpoint `https://api.muapi.ai/api/v1`.
- Despliegue en GPU de consumo: innecesario, ya que el cómputo ocurre en la infraestructura de MuAPI.
- Opciones de despliegue: llamadas REST (curl, Python con `generate.py`), streaming y servidor MCP remoto compatible con Claude y Cursor; no procede usar vLLM, llama.cpp, Ollama ni TGI al no haber pesos.
- Latencia y throughput: no disponibles; el patrón asíncrono con `request_id` implica que el tiempo de respuesta depende de la cola del proveedor.

## Comparativa con modelos similares

| Criterio | Gemini Helium API (MuAPI) | API oficial de Google Gemini | API de OpenAI (GPT) | API de Anthropic (Claude) |
|---|---|---|---|---|
| Tipo de producto | Servicio de terceros sobre modelo Gemini | Servicio oficial del fabricante | Servicio oficial del fabricante | Servicio oficial del fabricante |
| Contexto | 1M tokens | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| Pesos abiertos | No | No | No | No |
| Licencia | MIT solo para el código de ejemplo | Términos del proveedor | Términos del proveedor | Términos del proveedor |
| Multimodalidad | Texto e imagen | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |
| Integración MCP | Sí, servidor remoto | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

No hay en la información disponible datos de rendimiento ni número de parámetros que permitan comparar los modelos subyacentes; la comparativa se limita a los aspectos de acceso y licencia.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni código de inferencia: cualquier expectativa de ejecución local es incorrecta.
- MuAPI es un servicio independiente y no la API oficial de Google; esto implica riesgos de disponibilidad, cambios de precio, discontinuidad del servicio y diferencias de versión respecto al modelo original.
- Servicio de pago: 1,50 USD por millón de tokens de entrada y 7,50 USD por millón de tokens de salida; el coste puede dispararse con prompts inferiores a la ventana de 1M tokens.
- Licencia: la MIT solo ampara el código de ejemplo; el uso comercial del modelo se rige por los términos de MuAPI y de Google, no verificados en esta información.
- Idioma: la model card solo declara inglés, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: no se publican benchmarks, evaluaciones de fiabilidad ni tasas de alucinación.
- Sesgos y seguridad: no se documenta ningún análisis de sesgos, filtros de contenido ni política de moderación.
- Cumplimiento: la propia documentación advierte de que las salidas deben ajustarse a los términos de MuAPI y a la legislación aplicable; no se detallan controles de datos ni retención.
- Recomendación: evaluar con datos propios antes de llevar el servicio a producción, especialmente por la ausencia de benchmarks y de garantías de nivel de servicio.

## Enlaces

- Repositorio en Hugging Face: [https://huggingface.co/Muapi/Gemini-Helium-API](https://huggingface.co/Muapi/Gemini-Helium-API)
- Página del producto en MuAPI: [https://muapi.ai/gemini-helium](https://muapi.ai/gemini-helium)
- Playground: [https://muapi.ai/playground/gemini-helium](https://muapi.ai/playground/gemini-helium)
- Claves de API: [https://muapi.ai/access-keys](https://muapi.ai/access-keys)
- Servidor MCP: `https://api.muapi.ai/mcp`
- Base de la API: `https://api.muapi.ai/api/v1`
- Archivos del repositorio: `generate.py`, `mcp_config.json`, `openapi.json`
