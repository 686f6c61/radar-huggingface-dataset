# Muapi/OpenAI-API

## Resumen

`Muapi/OpenAI-API` no es un modelo de pesos abiertos, sino un repositorio de integracion que documenta como acceder a varios modelos de OpenAI (GPT 6.1 Sol, GPT 5.5, GPT 5 Mini, GPT Image 2 y Whisper) a traves de la API REST alojada del proveedor independiente MuAPI. El autor del repositorio es Muapi y el identificador de Hugging Face es `Muapi/OpenAI-API`. La model card declara explicitamente que el repositorio no contiene pesos y que MuAPI no es la API oficial de OpenAI.

El valor practico del repositorio es operativo: ofrece una unica clave de API y una URL base (`https://api.muapi.ai/api/v1`) para cubrir generacion de texto, razonamiento con esfuerzo configurable, busqueda web integrada, generacion de imagenes a partir de texto y transcripcion de audio a texto con salida en SRT o VTT. Tambien incluye un servidor MCP remoto (`https://api.muapi.ai/mcp`) para conectar los endpoints a clientes como Claude o Cursor, ademas de `openapi.json` y `mcp_config.json`.

Es relevante porque permite prototipar flujos multimodales sin gestionar cinco integraciones distintas, aunque el servicio tiene coste por uso y depende de terceros. No hay datos publicos sobre arquitectura, parametros ni longitud de contexto de los modelos subyacentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de integracion de API; no contiene pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica (inferencia remota mediante API) |
| Idiomas soportados | ingles (`en`) declarado en el repositorio |
| Licencia | MIT (segun la model card, cubre solo el codigo de ejemplo) |
| Formato de pesos | no aplica: el repositorio no contiene pesos |

## Arquitectura y entrenamiento

El repositorio no documenta arquitectura, datos de entrenamiento ni proceso de alineacion de ninguno de los modelos subyacentes. La model card indica `inference: false` en los metadatos y especifica que todo el procesamiento ocurre en los servidores de MuAPI, que actua como intermediario sobre los modelos de OpenAI.

Los endpoints disponibles son `POST /gpt-6-1-sol`, `POST /gpt-5-5`, `POST /gpt-5-mini`, `POST /gpt-image-2-text-to-image` y `POST /openai-whisper`. El flujo de uso es asincrono: se envia la peticion a la URL base con la cabecera `x-api-key`, se recibe un `request_id` y se consulta el resultado en `GET /predictions/REQUEST_ID/result`. El repositorio incluye un ejemplo en Python (`generate.py`) con logica de envio y sondeo, y una configuracion MCP remota mediante HTTP con token bearer.

## Capacidades

- Generacion de texto y razonamiento con control de esfuerzo mediante el campo `reasoning_effort` (`low`, `medium`, `high`, `xhigh`; por defecto `low`) en `gpt-6-1-sol` y `gpt-5-5`.
- Busqueda web integrada mediante `web_search_switch` (por defecto `false`) en `gpt-6-1-sol` y `gpt-5-5`.
- Entrada multimodal de texto e imagen: `image_url` e `image_urls` en los tres endpoints de texto. `gpt-5-5` admite ademas `file_url` para subida de ficheros.
- Prompt de sistema configurable con `system_prompt`.
- Generacion de imagenes a partir de texto con `gpt-image-2-text-to-image`: prompts de hasta 20.000 caracteres, relaciones de aspecto `auto`, `1:1`, `16:9`, `9:16`, `4:3` y `3:4`, resolucion `1K`, `2K` o `4K`, y calidad `low`, `medium` o `high`.
- Transcripcion de audio con `openai-whisper`: formatos de salida `json`, `text`, `srt`, `verbose_json` y `vtt`, con parametros `language`, `prompt` y `temperature` (0-1, por defecto 0.0).
- Generacion de prompts detallados para modelos de texto a imagen y texto a video con `gpt-5-mini`.
- Integracion con clientes mediante MCP (transporte HTTP con streamable HTTP y bearer token) y especificacion OpenAPI.
- No se documentan capacidades de tool calling, uso de agentes, vision general mas alla de imagenes de entrada ni soporte multilingue distinto del ingles.

## Casos de uso

- Prototipado de asistentes conversacionales: con una sola clave de API se puede exponer un endpoint de texto con busqueda web y esfuerzo de razonamiento ajustable, lo que simplifica pruebas comparativas entre variantes de GPT.
- Automatizacion de citas y notas: `openai-whisper` devuelve transcripciones con marcas de tiempo en SRT o VTT, lo que permite generar subtitulos y actas sin postprocesado adicional.
- Generacion de activos graficos: `gpt-image-2-text-to-image` acepta prompts extensos y resolucion hasta 4K, adecuado para maquetas, banners y fondos con proporciones fijas.
- Refinado de prompts para pipelines generativos: `gpt-5-mini` convierte ideas en texto en prompts estructurados para modelos de texto a imagen y video.
- Analisis de documentos e imagenes: `gpt-5-5` admite `image_url`, `image_urls` y `file_url`, lo que permite enviar capturas y ficheros junto a una pregunta y recibir una respuesta razonada.
- Integracion en agentes via MCP: el servidor remoto `https://api.muapi.ai/mcp` permite registrar los endpoints en Claude o Cursor y lanzar llamadas de texto, imagen o transcripcion desde el propio flujo del asistente.
- Evaluacion comparativa de modelos: el repositorio permite invocar distintas variantes con un mismo esquema de peticion, util para medir coste y calidad en pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica para inferencia local: el repositorio no contiene pesos y declara `inference: false`. Todo el computo se ejecuta en la infraestructura de MuAPI.
- No se requiere VRAM en el cliente; unicamente conectividad HTTPS hacia `https://api.muapi.ai`.
- No hay GPU recomendadas ni soporte documentado para vLLM, llama.cpp, Ollama o TGI, porque no hay ficheros de pesos que cargar.
- La latencia depende del endpoint y del esfuerzo de razonamiento; el flujo es asincrono con `request_id` y sondeo, por lo que la respuesta no es inmediata.
- No se documentan cifras de throughput ni latencia en la informacion disponible.
- Coste por uso publicado en la model card: `gpt-6-1-sol` a 2,00 USD por millon de tokens de entrada y 10,00 USD por millon de tokens de salida; `gpt-5-5` a 2,40 USD por millon de entrada y 16,00 USD por millon de salida. El resto de endpoints se factura segun la tarifa vigente de MuAPI.

## Comparativa con modelos similares

| Criterio | Muapi/OpenAI-API | API oficial de OpenAI | Modelo abierto autoalojado (por ejemplo, familia Llama) |
|---|---|---|---|
| Tipo de entrega | API REST gestionada por terceros | API REST oficial | Pesos descargables |
| Pesos publicados | no | no | si |
| Proveedor | MuAPI (independiente) | OpenAI | Comunidad o laboratorio |
| Licencia aplicable | MIT solo para el codigo de ejemplo | Terminos de servicio propietarios | Licencia del modelo |
| Control de datos | Depende de las politicas de MuAPI | Politicas de OpenAI | Control total del operador |
| Coste | Pago por uso con margen del intermediario | Pago por uso oficial | Coste de hardware y operacion |
| Hardware local | No aplica | No aplica | Requerido |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar, inspeccionar ni auditar los modelos subyacentes.
- MuAPI es un servicio independiente y no la API oficial de OpenAI; la disponibilidad, el comportamiento y los precios pueden diferir de la oferta oficial.
- La licencia MIT cubre unicamente el codigo de ejemplo; no concede derechos sobre los modelos servidos.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El idioma declarado en el repositorio es ingles (`en`); no hay garantia documentada de calidad en castellano.
- No se especifica la longitud de contexto de ningun endpoint, lo que impide planificar tareas de contexto largo.
- El flujo es asincrono con sondeo de `request_id`, por lo que no es adecuado para casos que exijan latencia muy baja sin capa adicional de gestion.
- Requiere clave de API y conexion a internet; los datos enviados, incluidas imagenes, ficheros y audio, se procesan en servidores de terceros, lo que debe evaluarse antes de usarlo con informacion sensible.
- El coste es por uso y puede crecer rapidamente con prompts largos y nivel de razonamiento `high` o `xhigh`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/OpenAI-API
- Pagina del servicio en MuAPI: https://muapi.ai/openai-api
- Playground: https://muapi.ai/playground/gpt-6-1-sol
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/OpenAI-API
- Servidor MCP remoto: https://api.muapi.ai/mcp
