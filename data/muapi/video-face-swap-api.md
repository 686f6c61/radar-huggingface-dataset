# Muapi/Video-Face-Swap-API

## Resumen

Muapi/Video-Face-Swap-API no es un modelo de IA en sentido estricto, sino un repositorio de integracion que documenta el acceso a un servicio alojado de intercambio de caras en video (video face swap) mediante la API REST de MuAPI. El autor, Muapi, es un proveedor independiente y no el creador oficial del modelo subyacente. El repositorio no contiene pesos: es una guia de integracion para una API de pago con una unica clave. El pipeline declarado en Hugging Face es `video-to-video` y la licencia MIT cubre unicamente el codigo de ejemplo. La relevancia actual radica en que expone un endpoint unico (`POST /ai-video-face-swap`) con soporte de llamadas via REST, OpenAPI y un servidor MCP remoto, lo que facilita integrar intercambio de caras en video en flujos de trabajo automatizados y agentes. Al no publicarse arquitectura, tamano ni ventana de contexto, ninguno de esos parametros esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT (solo codigo de ejemplo; la API es de pago) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente, los datos de entrenamiento, el numero de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La model card describe la API como capaz de transferir expresiones, mantener consistencia de iluminacion y realizar mezcla suave fotograma a fotograma, pero no detalla el metodo tecnico empleado. Tampoco se indica si el modelo es una red generativa, un modelo de difusion por video o un sistema hibrido.

El unico componente tecnico documentado es la interfaz de integracion: un endpoint REST (`POST /ai-video-face-swap`) con los campos `image_url` (obligatorio), `video_url` (obligatorio), `target_gender` (`All`, `Female`, `Male`; por defecto `All`) y `target_index` (0 a 10; por defecto `0`). El flujo es asincrono: se envia la peticion, se obtiene un `request_id` y se consulta `GET /predictions/REQUEST_ID/result`. Existe un endpoint `estimate-cost` para consultar el precio antes de lanzar ejecuciones grandes.

## Capacidades

- Intercambio de caras en video (video face swap) a partir de una imagen de referencia y un video de entrada.
- Transferencia de expresiones y consistencia de iluminacion segun la descripcion del autor.
- Mezcla suave fotograma a fotograma (frame-by-frame blending).
- Seleccion del objetivo por genero (`All`, `Female`, `Male`) y por indice (`target_index` de 0 a 10), lo que permite elegir que cara del video sustituir.
- Consumo como API REST con autenticacion por cabecera `x-api-key`.
- Soporte de MCP remoto (streamable HTTP con bearer token), integrable en clientes como Claude o Cursor.
- Documentacion OpenAPI disponible en el repositorio.
- Sin capacidades de generacion de texto, razonamiento, codigo ni tool calling declaradas.

## Casos de uso

- Efectos especiales en postproduccion de video: se envia la cara del actor de doble y el plano rodado para sustituir el rostro en la escena, apoyandose en el control de `target_gender` y `target_index` para elegir la cara correcta en planos con varios personajes.
- Creacion de contenido para redes sociales: generacion de videos personalizados con el rostro del usuario a partir de una foto y una plantilla de video, delegando la inferencia en la API alojada sin gestionar GPUs.
- Prototipado de avatares y doblaje visual: sincronizar el rostro de un actor con un video de doblaje en otro idioma manteniendo la expresividad, siempre que las condiciones legales y de consentimiento lo permitan.
- Automatizacion de pipelines creativos con agentes: el servidor MCP en `https://api.muapi.ai/mcp` permite que un agente invoque el endpoint de face swap como una herramienta mas dentro de un flujo multi-paso de generacion de video.
- Aplicaciones de entretenimiento y filtros: integracion del endpoint en una app web o movil que envia un `image_url` y un `video_url` y consulta el `request_id` hasta obtener el resultado, sin infraestructura de inferencia propia.
- Pruebas de concepto y evaluacion de calidad: uso del playground de MuAPI y del endpoint `estimate-cost` para medir coste y calidad antes de comprometerse con un volumen de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica para inferencia local: el servicio esta alojado y el repositorio no contiene pesos.
- No se requiere VRAM ni GPU en el cliente; unicamente conexion a `https://api.muapi.ai/api/v1` y una clave de API.
- No cabe plantear despliegue en GPU de consumo, vLLM, llama.cpp, Ollama ni TGI porque no hay modelo descargable.
- La latencia y el throughput dependen del servicio remoto y de la duracion del video; no se han publicado valores.
- Para entornos autonomos cerrados, el codigo de ejemplo (`generate.py`, `openapi.json`, `mcp_config.json`) se ejecuta en cualquier maquina con Python o con un cliente MCP, pero siempre contra la API de pago.

## Comparativa con modelos similares

| Modelo / servicio | Tipo de repositorio | Pesos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muapi/Video-Face-Swap-API | Guia de integracion de API alojada | No contiene | no disponible | MIT (codigo de ejemplo) | API de pago via MuAPI |
| Modelos open source de face swap en video (por ejemplo, repositorios de intercambio de caras en HF) | Modelo descargable | Si | no disponible | Variable | Gratuita con recursos propios |
| Otras APIs comerciales de video face swap | Servicio alojado | No | no disponible | Comercial | Pago por uso |

No se dispone de datos comparativos de rendimiento ni de arquitectura de estos servicios en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible ejecutar el modelo en local ni auditarlo.
- MuAPI es un servicio independiente y no la API oficial del creador del modelo; la calidad y el mantenimiento dependen del tercero.
- La licencia MIT cubre solo el codigo de ejemplo; el uso de la API esta sujeto a los terminos de MuAPI y a la legislacion aplicable.
- El intercambio de caras en video plantea riesgos legales (derecho de imagen, suplantacion, contenido no consentido); los resultados deben respetar los terminos y la ley.
- Los precios pueden cambiar y ciertos inputs, como el material de referencia, pueden incrementar el coste; conviene consultar `estimate-cost` antes de ejecuciones grandes.
- Solo se declara idioma ingles (`en`); no hay informacion sobre soporte multilingue.
- No hay datos sobre sesgos, tasa de alucinacion ni fiabilidad en condiciones reales de produccion.
- No se publican benchmarks, latencias ni limites de longitud de video o tamano de fichero.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Video-Face-Swap-API
- Pagina del servicio en MuAPI: https://muapi.ai/playground/ai-video-face-swap
- Playground: https://muapi.ai/playground/ai-video-face-swap
- Obtener clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Video-Face-Swap-API
- Endpoint base de la API: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
