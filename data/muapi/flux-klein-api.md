# Muapi/FLUX-Klein-API

## Resumen

Muapi/FLUX-Klein-API no es un modelo de pesos abiertos, sino una guia de integracion para acceder al modelo de generacion de imagenes FLUX 3 Klein de Black Forest Labs a traves de la API REST alojada de MuAPI. El repositorio de Hugging Face no contiene pesos: solo documenta endpoints, esquemas de peticion, precios y ejemplos de codigo. MuAPI es un servicio independiente y no la API oficial de Black Forest Labs; la licencia MIT del repositorio cubre unicamente el codigo de ejemplo.

El modelo subyacente, FLUX 3 Klein, resuelve dos tareas principales: generacion de imagenes a partir de texto (text-to-image) y edicion de imagenes guiada por instrucciones en lenguaje natural (image-to-image), con soporte de hasta diez imagenes de referencia por peticion. La API expone tres rutas: `flux-3-klein-text-to-image`, `flux-3-klein-edit-image` y `portrait-stylist`. Los precios publicados por peticion van de 0,009 USD en resolucion 1K a 0,036 USD en 4K.

Su relevancia reside en la barrera de entrada: permite usar FLUX 3 Klein mediante una unica clave de API, sin necesidad de infraestructura GPU propia, con salidas de hasta 4K, nueve relaciones de aspecto, formatos PNG/JPEG/WebP y un servidor MCP remoto para integrarlo en flujos de agentes. La arquitectura y el tamano del modelo subyacente no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente FLUX 3 Klein de Black Forest Labs, sin detalles publicados en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no aplica (prompt maximo de 5000 caracteres) |
| Tipos de cuantizacion | no disponible (API alojada; no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el codigo de ejemplo; el servicio es de pago bajo los terminos de MuAPI) |
| Formato de pesos | no disponible; el repositorio no contiene pesos |

Otras especificaciones de la API:

| Parametro | Valor |
|---|---|
| URL base | `https://api.muapi.ai/api/v1` |
| Resoluciones de salida | 1K, 2K, 4K |
| Relaciones de aspecto (text-to-image y edit) | 1:1, 4:3, 3:4, 3:2, 2:3, 16:9, 9:16, 21:9, 9:21 (default 1:1 en text-to-image; auto en edit) |
| Formatos de salida | png, jpeg, webp (default png) |
| Imagenes por peticion | 1-4 (default 1) |
| Seed | 0-2147483647 |
| Mejora de prompt | `enhance_prompt`, default `true` |
| Imagenes de referencia en edicion | hasta 10 |
| Precio text-to-image | 0,009 USD (1K), 0,014 USD (2K), 0,036 USD (4K) |
| Precio edit-image | 0,009 USD (1K), 0,014 USD (2K), 0,036 USD (4K) |
| Precio portrait-stylist | 0,01 USD por peticion |
| Protocolo MCP | HTTPS streamable, bearer token en `https://api.muapi.ai/mcp` |

## Arquitectura y entrenamiento

La informacion proporcionada no incluye detalles de arquitectura, numero de parametros, datos de entrenamiento ni tecnicas de alineacion del modelo subyacente (FLUX 3 Klein, desarrollado por Black Forest Labs). El pipeline declarado en Hugging Face es `text-to-image`, con `inference: false`, y los tags indican compatibilidad con text-to-image e image-to-image. No consta informacion sobre decodificacion especulativa, atencion lineal ni otros mecanismos internos.

Lo que si se documenta es la arquitectura de integracion: una API REST asincrona en la que cada peticion devuelve un `request_id` que se consulta en `/predictions/{REQUEST_ID}/result`, un endpoint `estimate-cost` para consultar el precio antes de ejecutar lotes grandes, y un servidor MCP remoto que expone la funcionalidad a clientes compatibles como Claude o Cursor.

## Capacidades

- Generacion de imagenes desde texto con prompts de hasta 5000 caracteres.
- Edicion de imagenes con instrucciones en lenguaje natural, admitiendo entre 1 y 10 imagenes de referencia por peticion.
- Salida seleccionable en 1K, 2K o 4K.
- Nueve relaciones de aspecto en generacion y edicion (mas el modo `auto` en edicion y en retratos).
- Aplicacion de estilos de retrato predefinidos mediante `portrait-stylist` (20 estilos: peinado, maquillaje, gafas, ropa e iluminacion).
- Generacion de hasta cuatro variantes por peticion.
- Prompt enhancement automatico configurable (`enhance_prompt`).
- Control reproducible mediante `seed`.
- Integracion mediante REST asincrono y MCP (soporte de tool calling en flujos de agentes compatibles con MCP).
- No tiene capacidades de generacion de texto, razonamiento, codigo, matematicas ni audio documentadas.

## Casos de uso

- Generacion de imagenes de producto para comercio electronico: con salidas en 1K-4K, relaciones de aspecto como 1:1 y 4:3 y hasta cuatro variantes por peticion, se pueden producir lotes de imagenes para fichas de catalogo a 0,009-0,036 USD cada una sin infraestructura GPU.
- Edicion creativa con referencias multiples: el endpoint `flux-3-klein-edit-image` acepta hasta diez imagenes y una instruccion en lenguaje natural, lo que permite recomponer escenas, sustituir elementos o unificar estilo entre piezas.
- Prototipado visual de landing pages y banners: las relaciones 16:9, 9:16, 21:9 y 9:21 cubren formatos de web, movil y ultrapanoramico en una sola API.
- Automatizacion de retratos para marketing o redes sociales: el endpoint `portrait-stylist` aplica estilos predefinidos (iluminacion cinematografica, cyberpunk, gafas, vestuario) con una sola peticion de 0,01 USD, util para avatares y campanas.
- Integracion en agentes: mediante el servidor MCP en `https://api.muapi.ai/mcp`, un agente compatible con MCP puede invocar la generacion como herramienta y encadenar prompt, generate y evaluate en tareas de diseño asistido.
- Control de costes en produccion: el endpoint `estimate-cost` permite calcular el gasto por lote antes de lanzar generaciones masivas, relevante cuando se mezclan resoluciones 1K, 2K y 4K.
- Iteracion reproducible: fijar `seed` y formato de salida permite regenerar resultados para revisiones de arte o pruebas A/B de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el modelo se consume como API alojada; no se requiere GPU local ni descarga de pesos.
- Cliente: cualquier entorno con acceso HTTPS y una clave de API (`x-api-key` en REST, bearer token en MCP).
- El modelo declarado es `inference: false`, por lo que no existe despliegue local documentado en este repositorio (vLLM, llama.cpp, Ollama o TGI no aplican).
- Latencia y throughput no disponibles; el flujo es asincrono (envio, `request_id` y consulta de resultado), pensado para lotes.

## Comparativa con modelos similares

| Aspecto | Muapi/FLUX-Klein-API | API oficial de Black Forest Labs | Modelos abiertos autoalojados |
|---|---|---|---|
| Tipo de entrega | API REST de terceros + MCP | API del fabricante | Pesos descargables |
| Precio publicado en este repo | 0,009-0,036 USD por peticion | no disponible | no disponible |
| Resolucion de salida | 1K, 2K, 4K | no disponible | no disponible |
| Licencia del codigo del repo | MIT | no disponible | no disponible |
| Requiere GPU | No | No | Si |
| Contiene pesos | No | No | Si |

No se dispone de datos comparativos de rendimiento frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos; solo permite invocar un servicio de pago. No se puede desplegar localmente ni auditar el modelo.
- MuAPI es un servicio independiente, no la API oficial de Black Forest Labs; las condiciones de uso y los niveles de servicio son las de MuAPI.
- La licencia MIT del repositorio cubre unicamente el codigo de ejemplo, no el modelo ni las salidas generadas, que se rigen por los terminos de MuAPI y la legislacion aplicable.
- Los precios pueden cambiar; el propio README indica consultar `estimate-cost` antes de ejecuciones grandes, ya que las entradas de referencia pueden incrementar el coste.
- Idioma soportado declarado: solo ingles (`en`). Puede haber degradacion con prompts en castellano.
- Prompt limitado a 5000 caracteres.
- Riesgo de alucinacion visual y de sesgos inherentes al modelo subyacente: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Dependencia total de un tercero: caida de la API, cambios de esquema o retirada del endpoint son riesgos de produccion.
- No se documentan politicas de reintento, concurrencia ni limites de tasa en el material proporcionado.

## Enlaces

- Hugging Face: https://huggingface.co/Muapi/FLUX-Klein-API
- Pagina del servicio: https://muapi.ai/flux-klein
- Playground: https://muapi.ai/playground/flux-3-klein-text-to-image
- Claves de API: https://muapi.ai/access-keys
- Servidor MCP: https://api.muapi.ai/mcp
