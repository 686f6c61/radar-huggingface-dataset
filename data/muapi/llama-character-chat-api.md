# Muapi/Llama-Character-Chat-API

## Resumen

Muapi/Llama-Character-Chat-API no es un modelo de pesos abiertos, sino un repositorio de integración que documenta el acceso a una API REST alojada y de pago de Muapi. El servicio expone seis puntos de enlace de generación de texto orientados a escritura creativa, chat de personajes y ficción interactiva: MythoMax 13B, Wayfarer 70B, Magnum v4 72B, Nevoria R1 70B, Stheno 8B v3.2 y Anubis 70B v1.1, todos fine-tunes comunitarios basados en la familia Llama. El repositorio no contiene pesos de ningún modelo y la licencia MIT declarada cubre únicamente el código de ejemplo.

Es relevante como caso de integración de endpoints de texto mediante clave única, incluyendo un servidor MCP remoto (transporte HTTP con streamable HTTP y token bearer) y especificación OpenAPI, lo que permite conectar el servicio a clientes compatibles con MCP como Claude o Cursor. La API es independiente del fabricante de los modelos originales y factura por uso.

El contexto de los modelos servidos varía entre 4K tokens (MythoMax 13B), 16K (Magnum v4 72B y Stheno 8B v3.2) y 32K (Wayfarer 70B, Nevoria R1 70B y Anubis 70B v1.1). Los únicos idiomas declarados en los metadatos son el inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los modelos servidos son fine-tunes comunitarios de la familia Llama; arquitectura interna no documentada en la informacion disponible) |
| Parametros totales | 8B, 13B, 70B y 72B segun el endpoint (stheno-8b-v3-2, mythomax-13b, wayfarer-70b, nevoria-r1-70b, anubis-70b-v1-1, magnum-v4-72b) |
| Parametros activos | no disponible (no se indica que ninguno sea MoE) |
| Longitud de contexto | 4K tokens (MythoMax 13B); 16K tokens (Magnum v4 72B, Stheno 8B v3.2); 32K tokens (Wayfarer 70B, Nevoria R1 70B, Anubis 70B v1.1) |
| Tipos de cuantizacion | no disponible (servicio gestionado; no se expone la cuantizacion utilizada) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (cubre unicamente el codigo de ejemplo segun la model card; los pesos no se distribuyen) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura de los modelos servidos más allá de su origen: fine-tunes comunitarios basados en Llama 2 (MythoMax 13B), Llama 3 (Stheno 8B v3.2) y Llama 3.3 (Wayfarer 70B y Nevoria R1 70B), más un fine-tune comunitario de 70B (Anubis) y otro de 72B (Magnum v4). La model card indica que todos están ajustados para escritura creativa, chat de personajes y ficción interactiva, y que ninguno está "abliterated" (no se ha eliminado la capa de rechazo mediante abliteration).

No hay datos de tokens de entrenamiento, composición del dataset, ni método de alineación (RLHF/DPO) para ninguno de los modelos. Tampoco se documenta ninguna innovación técnica a nivel de arquitectura o decodificación. El único detalle operativo documentado es el tamaño de ventana de contexto de cada endpoint.

## Capacidades

- Generación de texto con orientación a escritura creativa, chat de personajes y ficción interactiva.
- Prompt de sistema opcional (`system_prompt`) en todos los endpoints para configurar el personaje o las instrucciones.
- Control de longitud de salida con `max_tokens` en el rango 1–32768 en todos los endpoints.
- Ejecución asíncrona: la llamada devuelve un `request_id` y el resultado se obtiene mediante un endpoint de sondeo (`/predictions/{REQUEST_ID}/result`).
- Integración mediante REST con autenticación por cabecera `x-api-key`.
- Integración mediante servidor MCP remoto en `https://api.muapi.ai/mcp` con autenticación bearer.
- Estilo de narración de aventuras y juegos de texto (orientación específica de Wayfarer 70B).
- Figuras de mayor calidad de prosa (orientación específica de Magnum v4 72B).
- No consta soporte de tool calling nativo, agentes, visión, audio ni capacidades multimodales en la información disponible.

## Casos de uso

- Chat de personajes para productos de entretenimiento: el endpoint Stheno 8B v3.2 ofrece 16K tokens de contexto con un modelo de 8B, suficiente para mantener conversation multi-turno con memoria del personaje a un coste de inferencia bajo; se enviaría el historial en `prompt` y el perfil del personaje en `system_prompt`.
- Ficción interactiva y libros-juego: Wayfarer 70B y Nevoria R1 70B disponen de 32K tokens de contexto, lo que permite incluir el estado del mundo, el inventario y la historia previa sin truncar; el prompt incluiría el estado actual de la partida como bloques estructurados.
- Generación de prosa y borradores narrativos encadenados: Magnum v4 72B está orientado a calidad de prosa con ventana de 16K, adecuado para redactar capítulos o relatos a partir de un esquema y un `system_prompt` de estilo.
- Prototipado rápido de personajes conversacionales: la API REST con clave única y sondeo de resultados permite integrar un chat funcional en horas, sin gestionar infraestructura de GPU.
- Integración en asistentes basados en MCP: el servidor MCP remoto permite exponer estos endpoints como herramientas a clientes compatibles (por ejemplo, configurando `claude mcp add --transport http`), útil para escritores que trabajan desde herramientas de línea de comandos o IDE.
- Generación por lotes de diálogos de guion o videojuego: el control de `max_tokens` hasta 32768 y la ejecución asíncrona permiten lanzar múltiples solicitudes en paralelo y recoger los resultados mediante sondeo, usando Stheno 8B para volúmenes altos y Wayfarer 70B para escenas de mayor relevancia.
- Sistema de turnos para narrativa colaborativa en pruebas de usuario: con MythoMax 13B (4K) para interacciones cortas y bajo coste, o con Nevoria R1 70B (32K) cuando la continuidad exige contexto largo.
- Nota: los endpoints están orientados a escritura creativa; para tareas técnicas (código, matemáticas, razonamiento formal) no hay evidencia de idoneidad en la documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra métrica para ninguno de los seis endpoints.

## Requisitos de hardware

- No se requiere hardware local: el servicio es una API alojada de pago, facturada por uso (`Pricing: billed by usage`, sin tarifas publicadas en la información disponible).
- VRAM local: no aplica al consumo vía API. Como referencia hipotética para autoalojar los modelos servidos: 8B en FP16 requiere unos 16 GB; 13B unos 26 GB; 70B y 72B en FP16 superan ampliamente los 140 GB y requerirían múltiples GPU o cuantización agresiva, aunque no se documenta la cuantización usada por Muapi.
- GPU locales recomendadas si se replicase un modelo equivalente: A100 40/80 GB o H100 para 70B/72B; RTX 4090 (24 GB) únicamente para el 8B en cuantización de 8 bits o inferior y el 13B en cuantización de 4 bits.
- Despliegue: cliente HTTP (curl, Python), OpenAPI disponible en `openapi.json` y servidor MCP remoto. No se documentan opciones de despliegue local como vLLM, llama.cpp, Ollama o TGI, ya que no hay pesos publicados.
- Latencia y throughput: no disponibles (servicio asíncrono con sondeo; no se publican tiempos).

## Comparativa con modelos similares

Los propios endpoints compiten entre sí por tamaño y ventana de contexto; se comparan los tres principales:

| Endpoint | Parametros | Contexto | Base | Uso previsto | Licencia de los modelos subyacentes |
|---|---|---|---|---|---|
| Wayfarer 70B | 70B | 32K | Llama 3.3 | Aventura y juegos de texto | no disponible |
| Nevoria R1 70B | 70B | 32K | Llama 3.3 (merge) | Escritura creativa y chat de personajes | no disponible |
| Anubis 70B v1.1 | 70B | 32K | Llama | Escritura creativa y chat de personajes | no disponible |
| Magnum v4 72B | 72B | 16K | no disponible | Prosa de calidad | no disponible |
| MythoMax 13B | 13B | 4K | Llama 2 | Escritura creativa y chat de personajes | no disponible |
| Stheno 8B v3.2 | 8B | 16K | Llama 3 | Escritura creativa y chat de personajes | no disponible |

Comparación con alternativas de la misma categoría (modelos de rol y escritura creativa): no disponible. La documentación no incluye métricas de rendimiento que permitan comparar frente a otros modelos de chat de personajes, y no se dispone de información sobre modelos externos en la búsqueda realizada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar ni autoalojar los modelos; el uso depende de un servicio de pago externo sujeto a los términos de Muapi.
- La licencia MIT del repositorio cubre solo el código de ejemplo, no los modelos servidos ni su uso.
- Muapi es un servicio independiente y no la API oficial del fabricante original de los modelos (`inference: false` en los metadatos y aviso explícito en la model card).
- Idiomas: solo inglés (`en`) según los metadatos; no se garantiza calidad en castellano u otros idiomas.
- Contexto limitado a 4K tokens en MythoMax 13B, insuficiente para diálogos largos con historial extenso; 16K en Magnum v4 72B y Stheno 8B v3.2; 32K en el resto.
- Riesgo de alucinación inherente a la generación de texto abierta; no hay documentación sobre filtrado de contenidos ni guardarraíles del servicio.
- El límite `max_tokens` documentado es 1–32768 en todos los endpoints, incluso cuando la ventana de contexto del modelo es de 4K o 16K, lo que puede provocar truncamiento si se supera el contexto real.
- No se especifican cuantizaciones ni latencias del servicio, por lo que no se puede planificar el rendimiento de producción con datos duros.
- No hay datos sobre sesgos, contenidos sensibles o restricciones de contenido más allá de la indicación de que los modelos no son "abliterated".
- No se documenta la clase de servicio (SLA, límites de tasa) en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Llama-Character-Chat-API
- Página de la API: https://muapi.ai/llama-character-chat-api
- Playground: https://muapi.ai/playground/mythomax-13b
- Claves de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Código de ejemplo: `generate.py`, `mcp_config.json`, `openapi.json` (dentro del repositorio)
