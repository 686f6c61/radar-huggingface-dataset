# Muapi/Gemini-4-Neon-API

## Resumen

Muapi/Gemini-4-Neon-API no es un modelo con pesos publicados, sino un repositorio de integración para acceder a Gemini 4 Neon, un modelo de Google, a través de la API REST alojada de MuAPI. El modelo, según la documentación del repositorio, está orientado a tareas complejas de programación, análisis e investigación, y se posiciona entre Gemini 4 Hydrogen y Gemini 4 Carbon dentro de la línea Gemini 4.

La propuesta diferencial de Gemini 4 Neon es su ventana de contexto de 1 millón de tokens y cuatro niveles de esfuerzo de razonamiento (`low`, `medium`, `high` y `xhigh`), además de aceptar entrada de texto e imagen con system prompt opcional. El acceso se factura por uso: 4,00 USD por millón de tokens de entrada y 20,00 USD por millón de tokens de salida.

El repositorio no contiene pesos del modelo ni código de inferencia local: solo incluye guías de integración, ejemplos en Python y configuración de MCP y OpenAPI. La licencia MIT declarada cubre únicamente el código de ejemplo, no el modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario de Google accedido vía API) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | no aplica (API alojada; sin pesos descargables) |
| Idiomas soportados | inglés (según metadatos del repositorio) |
| Licencia | MIT (cubre solo el código de ejemplo; el modelo es propietario de Google) |
| Formato de pesos | no disponible (no se publican pesos; acceso solo vía REST API) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la documentación disponible. El repositorio no describe el tipo de red, el número de parámetros, los datos de entrenamiento ni si hubo fases de RLHF o DPO. Tampoco se indican innovaciones técnicas de atención o decodificación.

La única información técnica operativa disponible se refiere a la interfaz de servicio: endpoint REST `POST /gemini-4-neon`, entrada multimodal (texto e imágenes mediante `image_url` y `image_urls`), system prompt opcional y control de esfuerzo de razonamiento con cuatro niveles (`low`, `medium`, `high`, `xhigh`, por defecto `high`). El flujo de llamada es asíncrono, con envío de petición y posterior consulta del resultado mediante `request_id`.

## Capacidades

- Generación de texto y tareas de razonamiento complejo, con niveles configurables de esfuerzo (`low` a `xhigh`).
- Programación, análisis y tareas de investigación, según la descripción del endpoint.
- Entrada multimodal de imágenes mediante `image_url` e `image_urls` (GEMINI_4_NEON acepta texto e imagen).
- System prompt configurable para fijar instrucciones de sistema.
- Acceso vía API REST con autenticación por clave (`x-api-key`).
- Integración con agentes y clientes mediante servidor MCP remoto (streamable HTTP con bearer token).
- Especificación OpenAPI incluida en el repositorio para generación de clientes.

## Casos de uso

- Asistencia en programación sobre repositorios grandes: la ventana de 1M tokens permite introducir código base extenso en una sola petición para tareas de refactorización, revisión o explicación, sin fragmentar manualmente el contexto.
- Investigación y análisis documental: con 1M tokens de contexto se pueden procesar informes, papers o transcripciones largas y formular preguntas específicas con el system prompt fijando el rol analítico.
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno extensas y permite ajustar el esfuerzo de razonamiento según la complejidad de la consulta.
- Análisis de imágenes con texto asociado: el endpoint acepta una o varias URLs de imagen junto a la petición, adecuado para extracción de información de capturas, gráficos o documentos escaneados.
- Integración en agentes vía MCP: el servidor MCP remoto permite conectar el modelo a entornos como Claude o Cursor para ejecutar flujos de trabajo con herramientas.
- Generación de código en pipelines de CI/CD: el acceso por REST API con clave permite integrar llamadas en scripts y automatizaciones de revisión o documentación.
- Prototipado rápido con niveles de razonamiento ajustables: para tareas sencillas se puede usar `low` y reducir coste y latencia, reservando `xhigh` para problemas complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo no se distribuye con pesos: no requiere VRAM ni GPU propia, ya que la inferencia se ejecuta en la infraestructura de MuAPI.
- Cualquier máquina con acceso a internet y capacidad para realizar peticiones HTTPS puede consumir la API.
- No requiere CUDA, descarga de modelos ni herramientas de despliegue local (no aplica vLLM, llama.cpp, Ollama o TGI).
- La dependencia operativa es la disponibilidad y los límites del servicio de MuAPI, no el hardware del usuario.
- Latencia y throughput: no disponibles; el flujo es asíncrono (envío de petición y consulta posterior del resultado), lo que añade al menos un ciclo de polling.
- Coste operativo relevante para planificación: 4,00 USD por millón de tokens de entrada y 20,00 USD por millón de tokens de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemini 4 Neon (vía Muapi) | no disponible | 1.000.000 tokens | no disponible | MIT (solo código de ejemplo); modelo propietario | API REST alojada (MuAPI) |
| Gemini 4 Hydrogen | no disponible | no disponible | no disponible | no disponible | no disponible |
| Gemini 4 Carbon | no disponible | no disponible | no disponible | no disponible | no disponible |

Los nombres Hydrogen y Carbon aparecen mencionados en la documentación del repositorio como modelos entre los que se posiciona Gemini 4 Neon, pero no se aportan especificaciones de ninguno de ellos. No hay otros modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo localmente ni auditarlo a nivel de arquitectura o datos de entrenamiento.
- MuAPI es un servicio independiente y no la API oficial de Google; la disponibilidad, el comportamiento y los precios pueden variar sin control del usuario.
- La licencia MIT declarada cubre únicamente el código de ejemplo del repositorio, no el modelo subyacente ni los términos del servicio de MuAPI.
- Los metadatos declaran únicamente inglés como idioma soportado; el rendimiento multilingüe no está documentado.
- La salida está sujeta a los términos de MuAPI y a la legislación aplicable, según indica la propia documentación.
- El flujo asíncrono (petición y polling de resultados) complica la integración en sistemas que requieran respuestas síncronas de baja latencia.
- El coste por token de salida es cinco veces superior al de entrada, lo que penaliza tareas de generación extensa.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluaciones de seguridad del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 30 de diciembre de 2026; su madurez y soporte no están verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Gemini-4-Neon-API
- Página del modelo en MuAPI: https://muapi.ai/gemini-4-neon
- Playground: https://muapi.ai/playground/gemini-4-neon
- Obtención de clave API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Gemini-4-Neon-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
