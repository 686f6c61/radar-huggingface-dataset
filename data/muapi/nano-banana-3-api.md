# Muapi/Nano-Banana-3-API

## Resumen

Muapi/Nano-Banana-3-API no es un modelo de pesos abiertos, sino un repositorio guía de integración para acceder, mediante una API REST alojada y de pago, al modelo de generación de imagen Nano Banana 3 de Google. Lo publica Muapi, un servicio independiente que no mantiene relación oficial con Google, y la licencia MIT declarada cubre únicamente el código de ejemplo del repositorio, que no contiene pesos del modelo.

El repositorio es relevante para desarrolladores que necesitan integrar generación y edición de imágenes de alta resolución (hasta 8K) sin desplegar infraestructura propia: expone seis endpoints (`nano-banana-3`, `nano-banana-3-cheap`, `nano-banana-3-edit`, `nano-banana-3-segment`, `nano-banana-3-upscale` y `nano-banana-3-edit-cheap`) con precios por petición desde 0,03 USD y ancho de petición de hasta 20 000 caracteres en el campo `prompt`.

La ficha documenta el modelo como producto de inferencia alojada: los datos de arquitectura, parámetros y entrenamiento no se publican en la model card y se marcan como no disponibles; toda la información técnica disponible corresponde a la superficie de la API, los formatos de salida, los límites de las peticiones y las tarifas por endpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo alojado por Muapi; no se publican pesos ni arquitectura) |
| Parametros totales | No disponible |
| Longitud de contexto | No aplica como contexto conversacional; en la API el campo `prompt` admite hasta 20.000 caracteres en los endpoints de generacion y edicion |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (segun la model card, cubre unicamente el codigo de ejemplo del repositorio) |
| Formato de pesos | No disponible (el repositorio no contiene pesos; entrega imagenes en JPEG, PNG o WebP) |

Especificaciones adicionales del servicio:

| Parametro | Valor |
|---|---|
| Pipeline | text-to-image (incluye image-to-image y edicion) |
| Endpoint base | `https://api.muapi.ai/api/v1` |
| Endpoints disponibles | `POST /nano-banana-3`, `POST /nano-banana-3-cheap`, `POST /nano-banana-3-edit`, `POST /nano-banana-3-segment`, `POST /nano-banana-3-upscale`, `POST /nano-banana-3-edit-cheap` |
| Resoluciones de salida | 1K, 2K, 4K, 8K |
| Relaciones de aspecto | 15 valores: `auto`, `1:1`, `2:3`, `3:2`, `3:4`, `4:3`, `4:5`, `5:4`, `9:16`, `16:9`, `21:9`, `4:1`, `1:4`, `8:1`, `1:8` |
| Fondo | `auto`, `transparent`, `opaque` |
| Formato de salida | `jpeg`, `png`, `webp` |
| Imagenes de referencia | Hasta 14 elementos en `images_list` (edicion) |
| Objetos a segmentar | Hasta 6 elementos en `objects` (`nano-banana-3-segment`) |
| Referencia de video | Campo `video_url` en generacion y edicion |
| Busqueda web | Campo `enable_web_search`, por defecto `false` |
| Precio minimo | 0,03 USD por peticion (1K en endpoints `-cheap`) |
| Inferencia | No (`inference: false` en la model card) |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura del modelo de Google Nano Banana 3: no indica si es un transformer de difusion, un modelo multimodal de imagen o una combinacion de ambos, ni datos sobre el numero de parametros, el entrenamiento, el volumen de tokens o la composicion del dataset. Tampoco se menciona el uso de RLHF, DPO u otras tecnicas de alineacion.

Como el repositorio es una guia de integracion de un servicio alojado, la unica "arquitectura" observable es la de la interfaz: una API REST con seis endpoints especializados, campos de entrada tipados (prompt, resolucion, relacion de aspecto, fondo, formato de salida, imagenes y videos de referencia, mascara), una etiqueta `mcp` que indica compatibilidad con el Model Context Protocol y un endpoint auxiliar `estimate-cost` en `https://api.muapi.ai/api/v1/models/nano-banana-3/estimate-cost` para consultar el precio antes de lanzar peticiones. El repo no describe innovaciones tecnicas internas como decodificacion especulativa, atencion lineal ni esquemas de cuantizacion.

## Capacidades

- Generacion de imagenes texto-a-imagen en 1K, 2K, 4K y 8K, con 15 relaciones de aspecto configurables.
- Edicion y combinacion de hasta 14 imagenes de referencia en una misma peticion, con edicion regional opcional mediante mascara en blanco y negro (`mask_url`).
- Segmentacion de objetos: hasta 6 objetos por nombre o marcados sobre la imagen, entregando un PNG transparente por objeto, en posicion original o centrada.
- Reescalado (upscaling) de una imagen a 2K, 4K u 8K conservando composicion y relacion de aspecto, sin prompt.
- Fondo transparente nativo en PNG o WebP, ademas de fondo opaquo o automatico.
- Referencia de video en generacion y edicion mediante el campo `video_url`.
- Grounding opcional con busqueda web en tiempo real (`enable_web_search`).
- Exportacion en formato fijado (`jpeg`, `png`, `webp`).
- Compatibilidad con el Model Context Protocol (`mcp`), orientada a su uso desde agentes y herramientas.
- Prompts de hasta 20.000 caracteres en generacion y edicion (500 caracteres en `segment`).
- Dos niveles de precio por operacion (`-cheap` frente a los endpoints estandar) con identico conjunto de campos de entrada segun la tabla del repositorio.
- Unico idioma declarado: ingles.

## Casos de uso

- Generacion masiva de catalogos de producto: llamadas a `nano-banana-3-cheap` con relaciones de aspecto `4:5` o `1:1` y fondo transparente permiten obtener recortes de producto listos para maquetar a 0,03 USD por imagen en 1K, reduciendo el coste frente a produccion fotografica.
- Edicion publicitaria multi-referencia: `nano-banana-3-edit` acepta hasta 14 imagenes de referencia y una mascara regional, lo que permite sustituir fondos, cambiar etiquetas o retocar zonas concretas sin regenerar la escena completa.
- Pruebas de concepto de agentes con MCP: al estar etiquetada como `mcp` y exponer una API REST simple, el servicio puede conectarse a un cliente de agentes para que el agente genere, edite o segmenta imagenes como paso intermedio de un flujo de trabajo.
- Produccion de material grafico para sectores que requieren resolucion alta: el endpoint `nano-banana-3-upscale` lleva una imagen a 8K por 0,2 USD sin prompt, util para carteleria, packaging o fondos de pantalla de gran formato.
- Extraccion de activos para composicion digital: `nano-banana-3-segment` devuelve un PNG transparente por objeto (hasta 6) y permite ahorrar trabajo manual de recorte en flujos de diseño o videojuegos.
- Planos de video a partir de referencias fotograficas: el campo `video_url` tanto en generacion como en edicion permite condicionar la salida o editar fotogramas concretos de una secuencia existente.
- Generacion con datos actuales: la opcion `enable_web_search` permite incorporar contexto de la web en tiempo real para prompts que dependen de informacion reciente.
- Automatizacion de presupuestos: el endpoint `estimate-cost` permite calcular el coste antes de lanzar lotes grandes, aunque la propia model card advierte de que las tarifas pueden cambiar y de que las entradas adicionales (por ejemplo, medios de referencia) pueden incrementar el importe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de FID, CLIP, preferencia humana ni comparativas cuantitativas con otros modelos de generacion de imagen. Tampoco se publican latencias ni throughput por endpoint.

## Requisitos de hardware

- No se requiere GPU: el modelo se ejecuta en la infraestructura de Muapi y se accede mediante API REST (`inference: false` en la model card, el repositorio no contiene pesos).
- VRAM estimada para inferencia local: no disponible, porque no hay pesos publicados.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no aplica, al ser un servicio alojado.
- Opciones de despliegue: cliente HTTP contra `https://api.muapi.ai/api/v1` con cabecera `Content-Type: application/json` y clave de API; compatibilidad declarada con MCP; no procede vLLM, llama.cpp, Ollama ni TGI al no existir pesos.
- Latencia y throughput: no disponibles en la model card; no se publican tiempos de respuesta por endpoint ni por resolucion.
- Coste como sustituto de la planificacion de recursos: entre 0,03 USD (1K en `-cheap`) y 0,36 USD (8K en `nano-banana-3`), segun las tarifas recogidas en la model card el 30 de diciembre de 2026.

## Comparativa con modelos similares

No disponible: la model card no incluye comparativas frente a otros modelos de generacion de imagen (por ejemplo, otros servicios alojados o modelos abiertos de difusion), ni datos de rendimiento que permitan situar a Nano Banana 3 frente a alternativas.

| Criterio | Nano Banana 3 (via Muapi) | Alternativas abiertas | Alternativas alojadas |
|---|---|---|---|
| Parametros | No disponible | No disponible | No disponible |
| Contexto / limite de entrada | Prompt de hasta 20.000 caracteres en generacion y edicion; 500 en segmentacion | No disponible | No disponible |
| Resolucion de salida | 1K, 2K, 4K, 8K | No disponible | No disponible |
| Rendimiento | No disponible | No disponible | No disponible |
| Licencia | MIT (solo codigo de ejemplo); pesos no publicados | No disponible | No disponible |
| Disponibilidad | API de pago con clave en `api.muapi.ai` | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible descargar ni autoalojar el modelo. Cualquier afirmacion sobre arquitectura, tamano o entrenamiento por parte del lector seria especulativa.
- Muapi es un servicio independiente y no es la API oficial de Google; el repositorio lo declara explicitamente. Puede haber diferencias de comportamiento, limites o disponibilidad respecto al acceso oficial.
- La licencia MIT declarada cubre unicamente el codigo de ejemplo; no establece derechos sobre el modelo subyacente ni sobre las imagenes generadas, cuyo regimen depende de los terminos de Muapi y de Google.
- Los precios pueden cambiar y los medios de referencia (imagenes, video, mascara) pueden incrementar el coste; debe consultarse `estimate-cost` antes de lotes grandes.
- Unico idioma declarado: ingles. Los prompts en castellano no estan garantizados en la model card.
- Riesgo de alucinacion visual: la generacion texto-a-imagen puede producir contenido inexacto o elementos no solicitados; no se documentan niveles de fidelidad ni metricas de calidad.
- Sesgos conocidos: no documentados en la model card, pero todo generador de imagen entrenado con datos web puede reflejar sesgos de genero, etnia o estilo; no se ofrecen mecanismos de filtrado descritos.
- Limites de entrada: en `nano-banana-3-segment` el prompt se limita a 500 caracteres, `objects` a 6 elementos, `placement` a `original` o `centered`, y `images_list` a 14 imagenes en edicion.
- `video_url`, `mask_url` y `marked_image_url` se documentan como campos opcionales sin validaciones descritas (formatos admitidos, duraciones maximas o tamanos de archivo).
- Revision de la informacion: la model card fue creada y actualizada el 30 de diciembre de 2026 y no ha registrado descargas ni likes en ese momento, por lo que no existe evidencia comunitaria de uso en produccion recogida en el repositorio.

## Enlaces

- [Repositorio en Hugging Face: Muapi/Nano-Banana-3-API](https://huggingface.co/Muapi/Nano-Banana-3-API)
- [Pagina del producto en MuAPI](https://muapi.ai/nano-banana-3)
- [Playground](https://muapi.ai/playground/nano-banana-3)
- [Obtencion de clave de API](https://muapi.ai/access-keys)
- [Endpoint de estimacion de coste](https://api.muapi.ai/api/v1/models/nano-banana-3/estimate-cost)
