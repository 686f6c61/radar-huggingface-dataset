# Muapi/Qwen-Abliterated-API

## Resumen

Muapi/Qwen-Abliterated-API es un repositorio de integracion publicado por Muapi que documenta el acceso a una API REST alojada y de pago para distintos modelos Qwen "abliterated" (variantes de modelos Qwen de Alibaba modificadas para reducir el comportamiento de rechazo). El repositorio no contiene pesos: es una guia de uso con endpoints, esquema de peticiones, ejemplo en curl/Python y configuracion de un servidor MCP remoto.

La relevancia de este repositorio es practica: expone en una sola interfaz seis modelos de la familia Qwen con contextos de entre 32K y 524K tokens, algunos con entrada de imagen, modo de razonamiento extendido y soporte de tool calling (por ejemplo, la variante MoE de 35B con 3B activos). No es una API oficial de Alibaba, sino un servicio independiente operado por Muapi.

No hay informacion disponible sobre la arquitectura interna de cada variante, el proceso de entrenamiento, los datos de entrenamiento ni los resultados de benchmarks. El resto de esta ficha se limita a los datos del repositorio y marca explicitamente los apartados desconocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia Qwen; se describe un endpoint de tipo MoE, 35B totales / 3B activos) |
| Parametros totales | 32B (qwen-2-5-32b-abliterated), 27B (qwen-3-8-27b-abliterated, qwen-3-8-27b-obliterated, qwen-3-5-27b-queen-derestricted, qwen-3-5-27b-blossom-derestricted), 35B totales (qwen-4-35b-a3b-abliterated) |
| Parametros activos | 3B en qwen-4-35b-a3b-abliterated; no aplica en el resto |
| Longitud de contexto | 32K tokens en qwen-2-5-32b-abliterated; 524K tokens en qwen-3-8-27b-abliterated, qwen-3-8-27b-obliterated y qwen-4-35b-a3b-abliterated; 262K tokens en las dos variantes 3.5 de 27B; limite de salida `max_tokens` de 1 a 32768 en todos los endpoints |
| Tipos de cuantizacion | No disponible (servicio hospedado, sin pesos publicados) |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | MIT (cubre el codigo de ejemplo; no se aplica a los pesos, que no se distribuyen) |
| Formato de pesos | No disponible; el repositorio no contiene pesos |

## Arquitectura y entrenamiento

El repositorio no detalla la arquitectura de los modelos subyacentes. A partir de los nombres de los endpoints se infiere que se sirven variantes Qwen 2.5 de 32B, Qwen 3.8 de 27B (con y sin version "obliterated"), Qwen 3.5 de 27B (variantes "queen derestricted" y "blossom derestricted") y Qwen 4 de 35B en configuracion de mezcla de expertos con 3B parametros activos. Todas las variantes se presentan como versiones "abliterated" o "derestricted", es decir, con modificaciones orientadas a reducir el comportamiento de rechazo del modelo base.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre si la modificacion de abliteracion se aplico mediante cirugia de pesos, fine-tuning u otra tecnica. Tampoco se documenta la innovacion tecnica de decodificacion especulativa ni metodos de atencion lineal. Los unicos mecanismos funcionales documentados en la interfaz son la entrada de imagen (`image_url` en cuatro endpoints) y un modo de razonamiento extendido (`thinking`, desactivado por defecto, en los dos endpoints de Qwen 3.8 de 27B).

## Capacidades

- Generacion de texto a texto mediante API REST (`POST` al endpoint y consulta posterior del resultado por `request_id`).
- Contextos largos: hasta 524K tokens en los endpoints de Qwen 3.8 de 27B y Qwen 4 de 35B A3B, 262K en las variantes de Qwen 3.5 de 27B y 32K en el modelo Qwen 2.5 32B.
- Entrada de imagen (`image_url`) en `qwen-3-8-27b-abliterated`, `qwen-3-8-27b-obliterated`, `qwen-3-5-27b-queen-derestricted` y `qwen-3-5-27b-blossom-derestricted`.
- Modo de razonamiento extendido opcional (`thinking`, por defecto `false`) en los endpoints de Qwen 3.8 de 27B.
- Soporte de tool calling documentado explicitamente en `qwen-4-35b-a3b-abliterated`.
- Reduccion del comportamiento de rechazo en todas las variantes publicadas.
- Control de generacion mediante `prompt`, `system_prompt` y `max_tokens` (rango 1 a 32768).
- Integracion con agentes por MCP remoto sobre HTTP con streamable transport y token bearer (`https://api.muapi.ai/mcp`), con configuracion para Claude y Cursor.
- Unica lengua declarada: ingles.

## Casos de uso

- Procesamiento de documentos extensos: con 524K tokens de contexto en los endpoints de Qwen 3.8 y Qwen 4, se pueden pasar informes completos, libros de codigo fuente o expedientes y pedir resumenes o extraccion de datos en una sola llamada.
- Analisis de imagenes con instrucciones en texto: los cuatro endpoints que aceptan `image_url` permiten describir capturas, diagramas o documentos escaneados junto con preguntas en texto.
- Integracion en agentes LLM: el servidor MCP remoto y el soporte de tool calling en `qwen-4-35b-a3b-abliterated` permiten conectar el modelo a un cliente compatible con MCP (Claude, Cursor) y encadenar pasos de razonamiento con llamadas a herramientas.
- Razonamiento extendido bajo demanda: activando `thinking` en los endpoints de Qwen 3.8 de 27B se obtienen respuestas con razonamiento interno para tareas que requieren varios pasos, manteniendo el modo rapido por defecto en cargas sensibles a latencia.
- Pipelines de generacion en lote: la API asincrona con `request_id` y consulta posterior encaja en procesos donde se envian muchas peticiones y se recogen resultados mas tarde, como generacion de fichas o clasificacion masiva.
- Prototipado rapido sin infraestructura: el quickstart con una clave de API y un `curl` permite evaluar cualquiera de los seis modelos sin desplegar GPUs ni descargar pesos.
- Casos sujetos a moderacion laxa: las variantes abliterated reducen rechazos en dominios donde el modelo base se niega, util para investigacion de seguridad ofensiva o generacion de contenido creativo sin restricciones, siempre que el uso cumpla los terminos de Muapi y la legislacion aplicable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requieren GPUs localmente: el servicio es una API hospedada. El repositorio no publica requisitos de VRAM ni tamanos de cuantizacion.
- Para referencia sobre los modelos base, cada endpoint corresponde a modelos de entre 27B y 35B totales; con 3B activos en el endpoint MoE. No hay datos de cuantizacion ni de despliegue local en el repositorio.
- Cliente: cualquier entorno con acceso HTTPS y una clave de API de Muapi. No se documenta latencia ni throughput.
- Opciones de despliegue: llamadas REST desde `curl`, Python (`generate.py`) o el servidor MCP remoto (`https://api.muapi.ai/mcp`). No se ofrece vLLM, llama.cpp, Ollama ni TGI porque no hay pesos descargables.
- El esquema OpenAPI (`openapi.json`) y una configuracion de Cursor (`mcp_config.json`) estan disponibles en el repositorio.

## Comparativa con modelos similares

| Aspecto | Muapi/Qwen-Abliterated-API | Modelos Qwen oficiales (Alibaba) | Otras APIs hospedadas de modelos abliterated |
|---|---|---|---|
| Distribucion | API REST de pago, sin pesos | Pesos descargables en Hugging Face | API o pesos segun proveedor |
| Contexto | 32K a 524K segun endpoint | Segun la version de Qwen | No disponible |
| Modificacion de rechazo | Si (abliterated/derestricted) | No | Si |
| Licencia | MIT sobre el codigo de ejemplo; terminos de servicio de Muapi para el uso de la API | Licencia del modelo base | Variable |
| Soporte MCP | Si, servidor remoto | No documentado | No disponible |

No se dispone de modelos comparables documentados con datos de benchmarks o de rendimiento en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos: todo el acceso depende de un servicio de terceros (Muapi), no afiliado a Alibaba, con coste por uso y sujeto a sus terminos de servicio.
- Las variantes abliterated o derestricted reducen los rechazos, lo que implica un riesgo mayor de generar contenido danino, ilegal o inexacto. El propio autor indica que las salidas deben cumplir los terminos de Muapi y la legislacion aplicable.
- No hay informacion sobre sesgos, calidad de alineacion ni efectos secundarios de la abliteracion en tareas generales.
- Riesgo de alucinacion no evaluado: no se publican benchmarks ni evaluaciones de fiabilidad.
- Idioma declarado: solo ingles. No se garantiza el rendimiento en castellano u otros idiomas.
- No se documenta el intervalo de confianza, la disponibilidad del servicio ni politicas de retencion de datos de las peticiones.
- La licencia MIT solo cubre el codigo de ejemplo; no es una licencia de uso de los modelos ni de los resultados de la API.
- Los modelos se identifican por nombres de version (Qwen 2.5, 3.5, 3.8, 4) que no se detallan en el repositorio; no se puede verificar la correspondencia exacta con los releases de Alibaba.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Qwen-Abliterated-API
- Pagina del servicio en Muapi: https://muapi.ai/qwen-abliterated-api
- Playground: https://muapi.ai/playground/qwen-2-5-32b-abliterated
- Claves de API: https://muapi.ai/access-keys
- Base URL de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Directorio del repositorio (recursos referenciados en la model card): `generate.py`, `mcp_config.json`, `openapi.json` en https://huggingface.co/Muapi/Qwen-Abliterated-API/tree/main
