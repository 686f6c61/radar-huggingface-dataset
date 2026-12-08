# acedatacloud/QwenImageAPI

## Resumen

`acedatacloud/QwenImageAPI` no es un modelo de pesos abiertos, sino un repositorio de integracion en Hugging Face que documenta el acceso a la API alojada de generacion de imagenes Qwen Image, operada por Ace Data Cloud. El repositorio contiene unicamente ejemplos de llamada (curl) y enlaces a la guia de integracion; el propio autor indica explicitamente que "contiene no model weights or training artifacts" y que la inferencia se ejecuta en `api.acedata.cloud`. Por tanto, cualquier evaluacion tecnica del modelo subyacente (arquitectura, parametros, datos de entrenamiento) queda fuera del alcance de la informacion disponible.

La API expone un pipeline `text-to-image` con soporte para control de lienzo mediante la sintaxis `ANCHO*ALTO` (por ejemplo `1024*1024`), generacion asincrona con `task_id` y recuperacion posterior del resultado, y edicion o revision de composiciones aportando entre una y tres imagenes de referencia (`image_urls`). Se ofrecen al menos dos variantes: `qwen-image-3.0` y `qwen-image-3.0-pro`, esta ultima orientada a trabajos sensibles al diseno y a rotulacion de texto pequeno.

Su relevancia practica es la de un servicio gestionado: permite a desarrolladores integrar generacion de imagenes (incluido texto bilingue en el lienzo, segun el ejemplo de la model card) sin desplegar infraestructura propia. No obstante, al no publicarse pesos, licencia ni especificaciones del modelo, no es comparable con una release open source y debe tratarse como una dependencia de API de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (servicio de API; el repositorio no incluye pesos ni artefactos de entrenamiento) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la inferencia se ejecuta en servidor, fuera del control del usuario) |
| Idiomas soportados | no disponible; el ejemplo de la model card emplea rotulacion bilingue (chino `海岸` e ingles `COAST`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se distribuyen pesos; acceso via HTTP/JSON) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo subyacente en el repositorio. La model card solo declara la etiqueta de pipeline `text-to-image` y el parametro `inference: false`, lo que confirma que el repositorio de Hugging Face no ejecuta inferencia ni aloja pesos. No hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas (atencion, decodificacion, etc.).

La unica informacion operativa disponible describe la interfaz: parametros `model`, `n`, `size` (formato `ANCHO*ALTO`), `prompt`, `async` y `image_urls` (de una a tres imagenes para revision de composicion). La generacion es asincrona y el resultado se recupera consultando el endpoint `/qwen-image/tasks` con `action: retrieve` y el `task_id` devuelto; la URL final de la imagen aparece en `response.data[].image_url`.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) mediante prompt en lenguaje natural.
- Control explicito de resolucion y relacion de aspecto mediante la sintaxis `ANCHO*ALTO` (ejemplo documentado: `1024*1024`).
- Generacion de multiples imagenes por peticion a traves del parametro `n`.
- Rotulacion de texto dentro de la imagen, incluido texto bilingue (chino e ingles en el ejemplo de la model card).
- Edicion o revision de composiciones: admite de una a tres imagenes de referencia (`image_urls`) junto con una descripcion de los elementos a conservar.
- Variante `qwen-image-3.0-pro` orientada a trabajos sensibles al diseno y a rotulacion de texto pequeno.
- Ejecucion asincrona con seguimiento de tareas mediante `task_id` y consulta repetible del estado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada general ni audio.

## Casos de uso

- Carteleria y diseno grafico automatizado: generar posters con titulares y rotulacion controlada en varios idiomas, usando `qwen-image-3.0-pro` cuando el texto es pequeno o el diseno es sensible al layout, y revisando la ortografia del texto generado antes de imprimir (la propia model card advierte de comprobar la rotulacion).
- Iteracion de composiciones creativas: partir de una a tres imagenes de referencia y describir los elementos que deben conservarse para producir variantes de un diseno existente, util en flujos de aprobacion con clientes.
- Generacion de assets para marketing y redes sociales: producir imagenes a resoluciones concretas (`1080*1080`, `1200*628`) ajustando el parametro `size` a cada formato de plataforma.
- Prototipado rapido en equipos de producto: obtener bocetos visuales a partir de descripciones textuales antes de encargar trabajo a un disenador, con generacion asincrona que permite lanzar lotes y recoger resultados despues.
- Integracion en pipelines backend: el esquema HTTP/JSON con `task_id` y consulta de estado encaja en colas de trabajos o workers que no pueden mantener conexiones largas, ya que la generacion se resuelve por sondeo.
- Localizacion de material grafico: generar una misma pieza con rotulacion en distintos idiomas (el ejemplo documentado combina chino e ingles) para mercados con requisitos linguisticos diferentes.
- Generacion por lotes para pruebas A/B: usar `n` para obtener varias propuestas por prompt y seleccionar la mejor segun metricas de campana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el cliente; la inferencia se ejecuta en la infraestructura de Ace Data Cloud (`api.acedata.cloud`).
- GPU recomendadas: no disponible; no se documenta el hardware del servicio.
- GPU de consumo: irrelevante para el uso de la API, ya que no se descargan pesos. No es posible ejecutar el modelo en local con esta informacion.
- Opciones de despliegue: unicamente llamadas HTTP a la API gestionada (endpoints `/qwen-image/images` y `/qwen-image/tasks`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ni existe repositorio de pesos para ello.
- Latencia y throughput: no disponibles. El diseno asincrono implica que el tiempo hasta el resultado depende de la cola del servicio; la model card no publica cifras.
- Requisitos de acceso: clave de API (`ACEDATACLOUD_API_TOKEN`); una clave restringida necesita permisos sobre `/qwen-image/images` y `/qwen-image/tasks`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos tecnicos (parametros, contexto, benchmarks, licencia) del modelo subyacente ni de alternativas, por lo que no es posible establecer una comparacion rigurosa con otros modelos de generacion de imagenes.

## Limitaciones y advertencias

- No es un modelo open source: el repositorio no contiene pesos ni artefactos de entrenamiento; todo el valor tecnico reside en un servicio de terceros.
- Licencia no disponible: no se puede confirmar si el uso comercial de las imagenes generadas esta permitido; es imprescindible verificar las condiciones del proveedor antes de usarlo en produccion.
- Dependencia de un proveedor unico: la disponibilidad, los precios y la version del modelo (`qwen-image-3.0`, `qwen-image-3.0-pro`) los controla Ace Data Cloud; la model card remite a una pagina de tarifas que puede cambiar.
- Riesgo de errores en el texto renderizado: la propia documentacion recomienda revisar la rotulacion generada antes de imprimir, lo que indica que la fidelidad tipografica no esta garantizada.
- Sin datos sobre sesgos, alucinacion visual o limitaciones idiomaticas: no hay informacion publicada al respecto en el repositorio.
- Sin garantias de reproducibilidad: la model card advierte de que la misma peticion puede producir un resultado diferente.
- Sin control sobre la version del modelo: no se documenta un mecanismo de fijado de version mas alla del identificador `qwen-image-3.0`, lo que complica la reproducibilidad a largo plazo.
- Coste por uso: cada generacion consume creditos del servicio; conviene consultar las tarifas vigentes antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/acedatacloud/QwenImageAPI
- Guia de integracion de la API (ingles / chino): https://platform.acedata.cloud/documents/qwen-image-images-integration
- Consola de aplicaciones y gestion de claves: https://platform.acedata.cloud/console/applications
- Tarifas de Qwen Image: https://platform.acedata.cloud/services/9a33d10b-9f5d-438f-9701-c34906a2d891?tab=pricing
- Flujos de trabajo adicionales (repositorio Skills): https://github.com/AceDataCloud/Skills/blob/main/skills/qwen-image/SKILL.md
- Imagen de ejemplo de la model card: https://cdn.acedata.cloud/assets/examples/qwen-image/40d5c76b-2f84-4b04-9ea0-b706417ae622-bac6a9e9de22.png
