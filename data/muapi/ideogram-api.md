# Muapi/Ideogram-API

## Resumen

Muapi/Ideogram-API no es un modelo de pesos abiertos, sino un repositorio de integracion que documenta el acceso, a traves de la API REST alojada de MuAPI, a varios modelos de generacion de imagen de Ideogram: Ideogram 4.0 (texto a imagen), Ideogram v3 (texto a imagen), el modelo de referencia de personaje y V3 Reframe (outpainting y reencuadre). El repositorio no contiene pesos: incluye ejemplos de codigo, configuracion MCP y una especificacion OpenAPI para consumir los endpoints.

La propuesta es relevante para desarrolladores que quieren incorporar generacion y edicion de imagenes con buen renderizado de tipografia sin desplegar infraestructura de inferencia: basta una clave de API y una peticion HTTP. MuAPI es un servicio independiente y no la API oficial de Ideogram, y el precio por peticion va de 0,05 a 0,15 USD segun el endpoint.

La licencia MIT del repositorio cubre unicamente el codigo de ejemplo; el uso de los modelos subyacentes se rige por los terminos de MuAPI y de Ideogram. Toda la documentacion esta en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos propietarios de Ideogram accedidos via API REST; el repositorio solo contiene guia de integracion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE documentado) |
| Longitud de contexto | no disponible; limite de prompt de hasta 4000 caracteres en `ideogram-v4` |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | ingles (etiqueta `language: en`) |
| Licencia | MIT para el codigo de ejemplo del repositorio; terminos propios para el uso de la API alojada |
| Formato de pesos | no distribuidos (repositorio sin pesos; salida en imagenes PNG/JPEG generadas por la API, formato exacto no disponible) |

## Arquitectura y entrenamiento

No se publica informacion sobre la arquitectura interna de los modelos de Ideogram: la model card no indica tipo de red, numero de parametros, datos de entrenamiento, tokens consumidos ni si se aplico RLHF o DPO. El repositorio actua como capa de integracion sobre cuatro endpoints alojados en `https://api.muapi.ai/api/v1`:

| Endpoint | Funcion |
|---|---|
| `POST /ideogram-v4` | Texto a imagen con enfasis en tipografia legible y diseno grafico; resolucion 1K o 2K en cinco relaciones de aspecto (`1:1`, `4:3`, `3:4`, `16:9`, `9:16`) |
| `POST /ideogram-v3-t2i` | Texto a imagen con controles de velocidad (`Turbo`, `Balanced`, `Quality`), estilo (`Auto`, `General`, `Realistic`, `Design`) y 1 a 4 imagenes por peticion |
| `POST /ideogram-character` | Generacion con referencia de personaje a partir de una imagen, con estilos `Auto`, `Realistic` y `Fiction` |
| `POST /ideogram-v3-reframe` | Outpainting y reencuadre de una imagen existente hacia otra relacion de aspecto |

El acceso se realiza mediante clave en la cabecera `x-api-key`, con patron asincrono: se envia la peticion, se recibe un `request_id` y se consulta `GET /predictions/{REQUEST_ID}/result`. Tambien se expone un servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con bearer token).

## Capacidades

- Texto a imagen en resolucion 1K y 2K con cinco relaciones de aspecto.
- Renderizado de tipografia y texto dentro de la imagen, orientado a carteles, logotipos, packaging y diseno grafico.
- Generacion de escenas fotorrealistas y composiciones artisticas segun el estilo seleccionado.
- Generacion de 1 a 4 imagenes por peticion en los endpoints v3 y de referencia de personaje.
- Consistencia de personaje a partir de una unica imagen de referencia, reutilizable en escenas, poses y estilos distintos.
- Outpainting y reencuadre de imagenes a otras relaciones de aspecto conservando la coherencia visual.
- Control de velocidad de renderizado (`Turbo`, `Balanced`, `Quality`).
- Integracion mediante API REST, OpenAPI y servidor MCP para clientes compatibles (Claude, Cursor).
- Sin capacidades de vision de entrada generalizadas ni generacion de video o audio documentadas.

## Casos de uso

- Generacion de carteles y material de marketing con texto legible: el endpoint `ideogram-v4` admite prompts de hasta 4000 caracteres y resolucion 2K, lo que permite describir con detalle jerarquia tipografica, paleta y composicion sin retoques posteriores.
- Creacion de logotipos y packaging: el soporte de texto dentro de la imagen reduce la necesidad de componer tipografia en herramientas de diseno, adecuado para iteraciones rapidas de conceptos.
- Consistencia de personajes en narrativa visual: `ideogram-character` parte de un retrato de referencia y mantiene la identidad del personaje en multiples escenas, util para comics, storyboards o campanas serializadas.
- Adaptacion de formatos para redes y prensa: `ideogram-v3-reframe` reencuadra una imagen original a `9:16`, `16:9` o `4:3` mediante outpainting, evitando recortes destructivos al publicar en multiples canales.
- Automatizacion de pipelines de contenido: el patron submit-and-poll con `request_id` y el ejemplo `generate.py` permiten encadenar generaciones desde scripts o procesos CI/CD sin gestionar GPU.
- Agentes y asistentes conectados por MCP: el servidor en `https://api.muapi.ai/mcp` permite que clientes como Claude o Cursor invoquen la generacion de imagenes como herramienta durante una conversacion.
- Prototipado de concept art y mockups: `ideogram-v3-t2i` con estilos `Design` o `Realistic` y velocidad `Turbo` sirve para explorar variantes de bajo coste (0,05 USD por peticion) antes de invertir en renders de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU local: la inferencia se ejecuta en la infraestructura de MuAPI y el cliente solo necesita conectividad HTTP.
- VRAM estimada para inferencia local: no disponible (no se distribuyen pesos).
- GPU recomendadas: no aplica para el consumo de la API; no disponible para un supuesto despliegue propio.
- Opciones de despliegue: llamadas REST directas (`curl`, Python con submit-and-poll), cliente OpenAPI (`openapi.json`) y servidor MCP remoto (`https://api.muapi.ai/mcp`). No aplican vLLM, llama.cpp, Ollama ni TGI al no haber pesos.
- Latencia y throughput: no disponibles; el modelo de peticion asincrona con `request_id` sugiere procesamiento en cola del lado del servicio.
- Coste por peticion (leido del endpoint `estimate-cost` el 30 de diciembre de 2026): `ideogram-v4` 0,06 USD en 1K y 2K; `ideogram-v3-t2i` 0,05 USD; `ideogram-character` 0,15 USD; `ideogram-v3-reframe` 0,05 USD. Los precios pueden cambiar y las entradas con medios de referencia pueden incrementar el coste.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Parametros | Contexto / prompt | Licencia | Precio |
|---|---|---|---|---|---|
| Muapi/Ideogram-API | API REST y MCP alojada por MuAPI | no disponible | prompt de hasta 4000 caracteres (`ideogram-v4`) | MIT solo para el codigo de ejemplo | 0,05-0,15 USD por peticion |
| Ideogram API oficial | API del proveedor | no disponible | no disponible en la informacion disponible | terminos de Ideogram | no disponible |
| Modelos texto-a-imagen open source (por ejemplo, familias tipo Stable Diffusion o Flux) | pesos descargables y despliegue propio | no disponible en la informacion disponible | no disponible en la informacion disponible | licencias abiertas variables | coste de hardware propio |

La comparacion cuantitativa con alternativas no es posible con los datos proporcionados: no se publican parametros, contexto ni resultados de evaluacion de los modelos de Ideogram ni de los competidores en esta informacion.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditar su comportamiento.
- MuAPI es un servicio independiente y no la API oficial de Ideogram; la disponibilidad, los precios y los terminos dependen de un intermediario.
- La licencia MIT cubre unicamente el codigo de ejemplo; el uso de las imagenes generadas y del servicio se rige por los terminos de MuAPI y la legislacion aplicable.
- Los precios son dinamicos: la model card recomienda consultar `estimate-cost` antes de ejecuciones grandes, y las entradas con imagenes de referencia pueden encarecer la peticion.
- Idioma documentado: solo ingles; el comportamiento con prompts en castellano no esta documentado.
- Riesgo de alucinacion visual y de errores de tipografia no cuantificado: no hay benchmarks ni tasas de fallo publicadas.
- Sesgos de los modelos generativos subyacentes no documentados; no se especifican filtros de contenido ni politicas de moderacion.
- La generacion es asincrona: los flujos de produccion deben gestionar `request_id`, sondeo de resultados y posibles fallos de la cola.
- No se documentan limites de tasa, SLA ni retencion de datos; deben verificarse antes de un uso en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Ideogram-API
- Ideogram en MuAPI: https://muapi.ai/ideogram
- Playground (Ideogram v4): https://muapi.ai/playground/ideogram-v4
- Obtencion de clave de API: https://muapi.ai/access-keys
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Archivos del repositorio: `generate.py`, `mcp_config.json`, `openapi.json` (en la raiz del repositorio de Hugging Face)
