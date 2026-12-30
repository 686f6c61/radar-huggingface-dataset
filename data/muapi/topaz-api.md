# Muapi/Topaz-API

## Resumen

Muapi/Topaz-API es un repositorio de integracion, no un modelo con pesos publicados. Documenta el acceso mediante API REST alojada a la familia de modelos de mejora y reescalado de imagen y video de Topaz Labs (Topaz Image Upscale, Bloom, Precision, Wonder/Recover y Video Upscaler), comercializados a traves del servicio independiente MuAPI. El repositorio no contiene checkpoints ni configuraciones de inferencia local: es una guia de endpoints, parametros y precios.

El problema que resuelve es el acceso programatico a superresolucion de alta calidad (aumento de resolucion, nitidez, restauracion de textura, reduccion de ruido y reconstruccion generativa de detalle) sin necesidad de desplegar infraestructura GPU propia. Es relevante para equipos que necesitan incorporar upscaling en pipelines de produccion mediante una unica clave de API, con opciones de modelo precision, creativo y generativo, y con soporte de MCP para agentes.

La informacion disponible no incluye datos de arquitectura, numero de parametros, longitud de contexto ni cuantizacion: al tratarse de una API cerrada, esos datos no son publicos. Los precios listados van de 0,075 USD por peticion (topaz-image-upscale) a 0,34 USD por peticion (topaz-upscale-image-creative), con estimacion de coste en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (API alojada; no se publica arquitectura de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (relevante solo para prompt opcional de hasta 1024 caracteres en el endpoint generativo) |
| Tipos de cuantizacion | no disponible (inferencia remota; no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (cubre unicamente el codigo de ejemplo del repositorio) |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

Endpoints documentados en la API (base `https://api.muapi.ai/api/v1`):

| Endpoint | Funcion | Precio por peticion (30/12/2026) |
|---|---|---|
| `POST /topaz-image-upscale` | Upscaling de imagen con superresolucion; factores 1, 2, 4 y 8 | 0,075 USD |
| `POST /topaz-upscale-image-creative` | Upscaling con detalle generativo plausible; hasta 4x | 0,34 USD |
| `POST /topaz-upscale-image-precision` | Upscaling fiel con modelos Standard/High Fidelity/CGI/Text Refine/Faces | 0,11 USD |
| `POST /topaz-upscale-image-generative` | Upscaling con modelos Wonder/Recover, reconstruccion de detalle fino | 0,11 USD |
| `POST /topaz-video-upscale` | Upscaling de video; factores 1, 2 y 4 | no disponible |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura de los modelos subyacentes de Topaz Labs. El repositorio es una capa de integracion REST sobre una API alojada y de pago cuyo backend pertenece a Topaz Labs y se comercializa mediante MuAPI, un servicio independiente que no es la API oficial de Topaz Labs. No hay datos publicados sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineamiento (RLHF/DPO) ni innovaciones como decodificacion especulativa o atencion lineal.

Lo unico documentado tecnicamente son las variantes de modelo expuestas y sus parametros de control: en el endpoint creativo, modelos `Bloom 2`, `Bloom` y `Bloom Realism` con `creativity` (1-9), `color_preservation` y `autoprompt`; en precision, `Standard V2`, `High Fidelity V3`, `High Fidelity V2`, `Low Resolution V2`, `CGI`, `Text Refine` y `Faces` con `subject_detection`, `face_enhancement` y controles de `sharpen`, `denoise`, `fix_compression` y `strength`; en generativo, `Wonder 3.5`, `Wonder 3`, `Wonder 2`, `Wonder`, `Recover 3`, `Standard MAX`, `Redefine`, `Recovery V2` y `Recovery`, con `creativity` (1-6), `texture` (1-5), `enhancement_strength` (low/medium/high), `prompt` de hasta 1024 caracteres y `detail`.

## Capacidades

- Superresolucion de imagen con factores de ampliacion de 1, 2, 4 y 8 (hasta 8x en `topaz-image-upscale` y hasta 4x en los endpoints con modelos seleccionables).
- Escalado de video con factores de 1, 2 y 4 mediante `topaz-video-upscale`.
- Reduccion de ruido, correccion de compresion, enfoque y restauracion de textura en imagenes.
- Reconstruccion generativa de detalle fino con modelos Wonder/Recover y control de creatividad.
- Deteccion de sujeto diferenciada: `All`, `Foreground` y `Background`.
- Mejora de rostros con intensidad y creatividad configurables (`face_enhancement`, `face_enhancement_strength`, `face_enhancement_creativity`).
- Modelos especializados disponibles: `Text Refine` (texto en imagen), `CGI`, `High Fidelity` y `Low Resolution V2`.
- Formato de salida configurable: `jpeg` o `png`; opcion `crop_to_fill`.
- Prompt textual opcional (maximo 1024 caracteres) con opcion de autoprompt para generacion de detalle.
- Integracion mediante API REST con clave en cabecera `x-api-key` y patron de envio y consulta de resultado (`request_id`).
- Soporte de servidor MCP remoto en `https://api.muapi.ai/mcp` (streamable HTTP con bearer token), pensado para integrarse en agentes y clientes como Claude o Cursor.
- Estimacion de coste previa en vivo via endpoint `estimate-cost`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision semantica: el ambito del repositorio es estrictamente reescalado y restauracion de imagen y video.

## Casos de uso

- Restauracion de archivo fotografico en lote: mediante `topaz-upscale-image-precision` con `Low Resolution V2` o `High Fidelity V3`, se amplian escaneos antiguos a 4x controlando `denoise`, `fix_compression` y `face_enhancement`; el coste fijo por peticion (0,11 USD) permite presupuestar de antemano un lote de miles de imagenes.
- E-commerce y catalogos de producto: `topaz-upscale-image-precision` con `subject_detection=Foreground` amplia imagenes de producto a resoluciones exigidas por marketplaces, preservando color y bordes sin inventar detalle que altere la ficha.
- Impresion de gran formato: `topaz-image-upscale` permite factores de 8x a 0,075 USD por imagen para generar articulos listos para impresion a partir de originales de baja resolucion.
- Recuperacion de rostros en fotografia de eventos: el endpoint de precision con `Faces` y `face_enhancement=true`, ajustando `face_enhancement_strength` y `face_enhancement_creativity`, restaura retratos de movilidad reducida capturados en interiores.
- Mejora de video grabado con camaras de vigilancia o movil: `topaz-video-upscale` a 2x o 4x para material de archivo o contenido de divulgencia, con el patron submit-and-poll ejecutado desde un job en background.
- Aumento creativo de material para marketing: `topaz-upscale-image-creative` con `Bloom 2`, `autoprompt` y `creativity` (1-9) para generar detalle plausible en imagenes de stock de baja resolucion antes de su uso en campanas.
- Automatizacion con agentes: registrar el servidor MCP mediante `claude mcp add --transport http muapi ...` y exponer las herramientas de upscaling a un agente que decida y ejecute mejoras de imagenes dentro de un flujo mayor (por ejemplo, preparacion de assets para una publicacion).
- Normalizacion de entradas en pipelines de vision artificial: reescalar imagenes de entrada a una resolucion minima y formato uniforme antes de pasarlas a un modelo posterior, usando el endpoint de precision y salida `png`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay metricas objetivas (PSNR, SSIM, LPIPS) ni comparativas cuantitativas de calidad en la documentacion proporcionada.

## Requisitos de hardware

- No aplica ejecucion local: el repositorio no contiene pesos y la inferencia se realiza en la infraestructura de MuAPI (`"inference": false` en el repositorio).
- No se requiere GPU, VRAM ni instalacion de frameworks; solo conectividad HTTPS hacia `https://api.muapi.ai`.
- Cliente recomendado: cualquier entorno con curl o Python; el repositorio incluye `generate.py` como ejemplo de envio y consulta de resultados.
- Opciones de despliegue equivalentes (vLLM, llama.cpp, Ollama, TGI): no disponibles por tratarse de una API cerrada.
- Latencia y throughput: no disponibles. La arquitectura de la API es asincrona (devolucion de `request_id` y consulta posterior del resultado mediante `/predictions/REQUEST_ID/result`), lo que implica sondeo; los tiempos concretos no se documentan.
- Requisito operativo relevante: gestionar la clave `MUAPI_API_KEY` y presupuesto por peticion (0,075-0,34 USD), ademas de los costes adicionales que puedan derivarse de entradas como medios de referencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento de alternativas. A efectos operativos, la comparacion solo puede hacerse en terminos de acceso: se trata de una API de pago alojada, sin pesos descargables, frente a alternativas autoalojables que no se documentan en esta ficha.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar, inspeccionar ni ejecutar el modelo en local.
- La API no es la oficial de Topaz Labs, sino un servicio independiente (MuAPI); la disponibilidad, los modelos expuestos y los precios pueden cambiar sin aviso.
- La licencia MIT cubre unicamente el codigo de ejemplo; no se aporta detalle sobre los terminos de uso comercial de los modelos subyacentes de Topaz Labs.
- Los precios indicados corresponden a la lectura del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden variar; las entradas adicionales pueden incrementar el coste. No se indica precio para `topaz-video-upscale`.
- Riesgo de sobrecoste en lotes grandes si no se consulta la estimacion antes de ejecutar.
- Los modelos generativos (creativo y generative) pueden inventar detalle no presente en la imagen original; no son adecuados para contextos forenses, medicos o documentales donde se exija fidelidad.
- La reconstruccion de rostros con creatividad y strength elevados puede producir rasgos que no correspondan a la persona original.
- El idioma declarado es unicamente ingles; el comportamiento con texto en otros idiomas dentro de imagenes (por ejemplo, con `Text Refine`) no esta documentado.
- El campo `strength` del endpoint de precision aparece documentado con un rango anomalo (`01–1`); conviene validar el rango real antes de usarlo en produccion.
- No se documentan limites de tamano de entrada, cuotas de peticiones, politicas de retencion de datos ni niveles de servicio (SLA).
- La API es asincrona con sondeo; hay que implementar reintentos y gestion de `request_id` para no perder resultados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Topaz-API
- Topaz Image Upscale en MuAPI: https://muapi.ai/topaz-upscale-image
- Playground: https://muapi.ai/playground/topaz-image-upscale
- Obtencion de clave de API: https://muapi.ai/access-keys
- Base de la API REST: https://api.muapi.ai/api/v1
- Servidor MCP remoto: https://api.muapi.ai/mcp
