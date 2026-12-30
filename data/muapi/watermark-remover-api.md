# Muapi/Watermark-Remover-API

## Resumen

Watermark Remover API es una ficha de integracion publicada en Hugging Face por Muapi que documenta el acceso, mediante una API REST alojada y de pago, a un servicio de eliminacion de marcas de agua en video. El repositorio no contiene pesos de modelo: es una guia de integracion con ejemplos de codigo, especificacion OpenAPI y configuracion de un servidor MCP remoto. El servicio subyacente se comercializa como "AI Video Watermark Remover" y procesa videos completos eliminando marcas como las de Sora 2, logotipos, subtitulos y texto no deseado.

La relevancia de esta entrada es practica: permite a desarrolladores descubrir e integrar la eliminacion de marcas de agua mediante una unica clave de API, con dos rutas disponibles (una general y otra especifica para marcas de Seedance 2.0 que utiliza inpainting con LaMa). No se dispone de informacion sobre la arquitectura del modelo subyacente, su tamano, su longitud de contexto ni sobre datos de entrenamiento.

Conviene senalar que Muapi es un servicio independiente y no la API oficial del creador del modelo. La licencia MIT declarada en el repositorio cubre unicamente el codigo de ejemplo, no el uso del servicio ni los resultados generados, que quedan sujetos a los terminos de Muapi y a la legislacion aplicable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | MIT (solo codigo de ejemplo; pesos no incluidos) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente ni sobre los datos de entrenamiento. La unica referencia tecnica concreta aparece en la documentacion del endpoint `seedance-2.0-watermark-remover`, que describe un pipeline de inpainting con LaMa AI: deteccion automatica de la region de la marca de agua, construccion de una mascara precisa mediante deteccion de bordes de Canny e inpaint cuadro a cuadro para obtener resultados sin artefactos. Del endpoint `video-watermark-remover` no se detalla el metodo interno.

El repositorio no entrena ni distribuye modelos: expone la integracion con un servicio alojado. No hay informacion sobre si el modelo usa RLHF, DPO u otra fase de alineacion, ni sobre el numero de tokens o la composicion del dataset, que en un pipeline de video no aplican en los mismos terminos que en un modelo de lenguaje.

## Capacidades

- Eliminacion de marcas de agua en video mediante el endpoint `video-watermark-remover`, orientado a marcas de Sora 2, logotipos, subtitulos y texto no deseado.
- Eliminacion de marcas de Seedance 2.0 mediante el endpoint `seedance-2.0-watermark-remover`, con inpainting LaMa y mascara generada por deteccion de bordes de Canny.
- Procesamiento de un video de entrada a partir de una URL (`video_url`), con devolucion asincrona via `request_id` y consulta de resultado.
- Soporte de multiples formatos de video segun la model card.
- Acceso mediante API REST con base `https://api.muapi.ai/api/v1` y autenticacion por clave `x-api-key`.
- Soporte de servidor MCP remoto en `https://api.muapi.ai/mcp` (HTTP con streaming y bearer token), usable desde Claude y Cursor.
- Estimacion de coste por peticion mediante el endpoint `estimate-cost`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling propio del modelo ni agentes.

## Casos de uso

- Limpieza de videos generados con Sora 2: subir la URL del clip al endpoint `video-watermark-remover` para retirar la marca del generador antes de publicarlo en un canal propio, siempre que la licencia del contenido y los terminos de uso aplicables lo permitan.
- Limpieza de clips generados con Seedance 2.0: usar el endpoint especifico con inpainting LaMa, que detecta la region y construye la mascara automaticamente, evitando trabajo manual de enmascarado.
- Preparacion de material de archivo para edicion: procesar lotes de videos de clientes que contienen logos o subtitulos heredados y entregar versiones limpias para montaje posterior.
- Automatizacion en pipelines de video: integrar la llamada REST en un flujo existente (envio, sondeo de `predictions/{id}/result`) para normalizar clips antes de la etapa de transcodificacion o publicacion.
- Uso asistido desde agentes: registrar el servidor MCP de Muapi en Claude o Cursor y solicitar por lenguaje natural la eliminacion de marcas sobre URLs de video, con la clave como bearer token.
- Prototipado con coste controlado: consultar `estimate-cost` antes de ejecuciones grandes para presupuestar y decidir entre el endpoint gratuito de Seedance 2.0 y el de pago general.
- Revision previa de material de terceros: comprobar y retirar texto superpuesto no deseado en clips recibidos antes de reutilizarlos internamente, teniendo en cuenta las restricciones legales sobre marcas de agua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no ofrece metricas de calidad, PSNR, SSIM ni tiempos de procesamiento. La unica referencia de rendimiento es cualitativa ("fast, efficient, processes with the highest quality"), sin cifras que la respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El servicio es alojado; el usuario no ejecuta el modelo.
- GPU recomendadas: no aplica en cliente. El computo se realiza en la infraestructura de Muapi.
- Cabe en GPU de consumo: no aplica, al tratarse de una API remota.
- Opciones de despliegue del modelo: no hay pesos disponibles, por lo que no es posible desplegarlo con vLLM, llama.cpp, Ollama ni TGI. El despliegue se limita a consumir la API REST o el servidor MCP.
- Latencia y throughput estimados: no disponibles. El flujo es asincrono (envio con `request_id` y sondeo del resultado), lo que implica una latencia dependiente de la duracion del video y de la cola del servicio.
- Requisitos en cliente: conectividad HTTPS, una clave `MUAPI_API_KEY` y saldo positivo en la cuenta para acceder a los endpoints.
- Dependencias del codigo de ejemplo: `generate.py` (Python), `mcp_config.json` y `openapi.json`, incluidos en el repositorio.

## Comparativa con modelos similares

| Aspecto | Muapi Watermark Remover API | Servicios self-hosted de inpainting (p. ej. LaMa) | Modelos generativos de video (p. ej. Sora 2) |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Funcion | Eliminacion de marcas de agua en video | Inpainting de imagenes o cuadros | Generacion de video con marca de agua |
| Licencia | MIT solo para el codigo de ejemplo | Variable segun modelo | Variable segun terminos del proveedor |
| Disponibilidad | API REST y MCP remoto, de pago (un endpoint gratuito temporal) | Ejecucion local con GPU | Servicios cerrados o API propia |

No se dispone de modelos comparables documentados en la informacion proporcionada con cifras de rendimiento o parametros que permitan una comparacion cuantitativa. La comparativa anterior es estructural, no de rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es un modelo descargable ni verificable localmente. La calidad depende por completo del servicio remoto de Muapi.
- Muapi es un servicio independiente y no la API oficial del creador del modelo; puede variar, encarecerse o dejar de ofrecerse sin aviso.
- El uso es de pago salvo el endpoint `seedance-2.0-watermark-remover`, marcado como gratuito por tiempo limitado y sujeto a saldo positivo. Los precios figuran en USD por peticion y pueden cambiar; los medios de referencia pueden anadir coste.
- La licencia MIT declarada cubre solo el codigo de ejemplo; los resultados del servicio quedan sujetos a los terminos de Muapi y a la legislacion aplicable.
- Eliminar marcas de agua puede infringir derechos de autor, terminos de uso de plataformas o normativa sobre indicaciones de contenido generado. La model card exige que las salidas cumplan los terminos de Muapi y la ley aplicable.
- Solo se declara soporte del idioma ingles en los metadatos, aunque la salida del servicio es video y no texto.
- No hay informacion sobre sesgos, tasa de alucinacion, limites de longitud o resolucion de video, ni sobre el comportamiento del pipeline en videos muy largos.
- El proceso es asincrono: cualquier integracion debe gestionar sondeo, reintentos y errores de la cola de predicciones.
- Las etiquetas de la model card mezclan "modelo" y "servicio"; para evaluacion tecnica no se debe asumir que exista una arquitectura publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Watermark-Remover-API
- Pagina del servicio en Muapi: https://muapi.ai/watermark-remover
- Playground: https://muapi.ai/playground/video-watermark-remover
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Watermark-Remover-API
- Base de la API REST: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
- Endpoint de estimacion de coste: https://api.muapi.ai/api/v1/models/video-watermark-remover/estimate-cost
