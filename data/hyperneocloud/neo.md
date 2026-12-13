# hyperneocloud/NEO

## Resumen

NEO (Neural Expert Orchestrator) es un nombre comercial de servicio, no un modelo con pesos propios. El repositorio `hyperneocloud/NEO` contiene únicamente una model card: no incluye pesos, adaptadores ni artefactos entrenados. Según la propia tarjeta, NEO 1 corresponde al nombre de servicio que HYPERneocloud da a DeepSeek-V4-Flash-0731 servido a través de Cloudflare Workers AI, con el identificador upstream explícito `@cf/deepseek-ai/deepseek-v4-flash-0731`.

Esto implica que cualquier evaluación técnica real debe hacerse sobre el modelo upstream (DeepSeek-V4-Flash-0731), cuyas especificaciones de arquitectura, contexto y entrenamiento no aparecen en la información proporcionada. La tarjeta menciona una revisión pública de pesos upstream (`7872f01b1d1fe23eabc4c98b48bffcef5a386062`) con fines de trazabilidad, pero advierte explícitamente que no demuestra que el runtime gestionado de Cloudflare cargue exactamente ese commit de Hugging Face.

La relevancia de esta ficha es, por tanto, acotada: documenta un caso de capa de servicio sobre un modelo de terceros, con precios publicados (0,68 USD por millón de tokens de entrada y 1,88 USD por millón de salida) y una separación explícita entre el texto de respuesta final (`content`) y el razonamiento (`reasoning_content`). El estado del proyecto es pre-lanzamiento y varias verificaciones de producción permanecen sin confirmar según el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (corresponde al modelo upstream DeepSeek-V4-Flash-0731; no detallada en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (servicio gestionado; no se publican cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del upstream DeepSeek-V4-Flash-0731) |
| Formato de pesos | no disponible (no se distribuyen pesos; es un endpoint gestionado) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo upstream en los datos proporcionados. La model card de NEO no describe capas, tipo de atención, composición del dataset ni procesos de alineación (RLHF, DPO u otros). Tampoco se indica el número de tokens de entrenamiento.

El único detalle técnico relevante que aporta la tarjeta es de naturaleza de servicio: la API separa el texto de respuesta final en el campo `content` y el razonamiento en `reasoning_content`, y el streaming se almacena en búfer hasta completar la respuesta, fallando de forma cerrada ante límites de salida no verificados. Se menciona también una configuración anterior autoalojada basada en R1-Distill-Qwen-14B, descrita como línea prototipo y no como base de servicio actual de NEO 1, sin inferencia ni fallback automático hacia ella en esta release.

## Capacidades

- Generación de texto mediante un endpoint gestionado (pipeline `text-generation`).
- Razonamiento expuesto en un campo separado (`reasoning_content`), lo que permite a los clientes conservar la traza de razonamiento entre turnos.
- Soporte de tool calling a nivel de cliente: la tarjeta menciona que los clientes de herramientas pueden preservar el campo de razonamiento para turnos de seguimiento, y se han realizado pruebas de humo de bucles de herramientas en Workers AI.
- Compatibilidad con agentes: se documentan pruebas de bucle de herramientas y una tarjeta de agente (`agent-card.json`) en la infraestructura de HYPERneocloud.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio o modo thinking explícito: no disponibles en la información proporcionada.

## Casos de uso

- Integración en asistentes conversacionales multi-turno: el endpoint mantiene el razonamiento en un campo separado, lo que facilita conservar contexto de deliberación entre turnos sin exponerlo al usuario final, que solo ve `content`.
- Pipelines de agentes con herramientas: las pruebas de bucle de herramientas y la separación de campos permiten construir agentes que encadenan llamadas a funciones conservando la traza de razonamiento.
- Enrutamiento de tráfico mediante Workers AI: al estar servido en Cloudflare Workers AI, encaja en arquitecturas edge donde se quiere evitar gestionar infraestructura GPU propia.
- Prototipado rápido de aplicaciones de texto: el acceso vía API con precios publicados (0,68/1,88 USD por millón de tokens) permite estimar costes antes de comprometer infraestructura.
- Evaluación comparativa de proveedores: útil para equipos que quieren contrastar el comportamiento del modelo upstream a través de un proveedor gestionado frente a otras rutas de servicio.
- Integración en IDE o cliente de código (por ejemplo Cursor): la tarjeta menciona compatibilidad extremo a extremo con Cursor como pendiente de verificar, por lo que este caso debe tratarse como objetivo y no como capacidad confirmada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card advierte que las pruebas de humo privadas en Workers AI no constituyen un benchmark de capacidades.

## Requisitos de hardware

- VRAM estimada: no disponible (servicio gestionado; no se ejecuta localmente).
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no aplicable al servicio NEO 1; para autoalojamiento habría que recurrir al modelo upstream, cuyos requisitos no se detallan en la información.
- Opciones de despliegue: Cloudflare Workers AI mediante el identificador `@cf/deepseek-ai/deepseek-v4-flash-0731`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este servicio.
- Latencia y throughput: no disponibles. El streaming se almacena en búfer hasta completar la respuesta, lo que puede afectar a la percepción de latencia en tiempo real.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del upstream que permitan una comparación rigurosa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NEO 1 (servicio) | no disponible | no disponible | MIT | API gestionada (pre-lanzamiento) |
| DeepSeek-V4-Flash-0731 (upstream) | no disponible | no disponible | MIT | Pesos en Hugging Face |
| R1-Distill-Qwen-14B (prototipo previo) | 14B (por nombre) | no disponible | no disponible | Autoalojado (línea prototipo) |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni adaptadores: es una model card de un servicio, no un modelo descargable.
- La correspondencia exacta entre el commit upstream citado y lo que carga el runtime gestionado de Cloudflare no está demostrada según el propio autor.
- Estado pre-lanzamiento: claves de cliente, checkout y lanzamiento comercial sujetos a verificación; no se vende nada a través de la clave todavía.
- Una petición autenticada de producción a NEO y la compatibilidad extremo a extremo con Cursor permanecen sin verificar.
- El streaming con búfer hasta completar la respuesta puede degradar la experiencia en aplicaciones que esperan tokens incrementales.
- Las pruebas de humo no son un benchmark de capacidades; no deben usarse para inferir calidad del modelo.
- Sesgos, riesgo de alucinación y limitaciones idiomáticas: no disponibles en la información proporcionada.
- Licencia MIT heredada del upstream: se debe preservar la atribución y la licencia original en artefactos redistribuidos.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/hyperneocloud/NEO
- Modelo upstream: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Documentación de Cloudflare Workers AI: https://developers.cloudflare.com/workers-ai/models/deepseek-v4-flash-0731/
- Guía en texto plano: https://app.hyperneocloud.com/llms.txt
- Guía completa: https://app.hyperneocloud.com/llms-full.txt
- Cómo compran los agentes: https://app.hyperneocloud.com/how-agents-buy/
- OpenAPI: https://app.hyperneocloud.com/openapi.json
- Tarjeta de agente: https://app.hyperneocloud.com/.well-known/agent-card.json
- Tabla de precios: https://app.hyperneocloud.com/pricing-table/
- Lista pública de modelos: https://api.hyperneocloud.com/v1/models
- MCP de datos inmobiliarios: https://mcp.hyperneocloud.com/mcp
