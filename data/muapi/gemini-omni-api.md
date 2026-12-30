# Muapi/Gemini-Omni-API

## Resumen

Muapi/Gemini-Omni-API es un repositorio de Hugging Face que no contiene pesos de modelo, sino una guia de integracion para acceder a la API REST alojada de MuAPI, un servicio independiente de terceros que expone los modelos de generacion de video Gemini Omni de Google (texto a video e imagen a video, con audio sincronizado nativo). El autor del repositorio es la cuenta Muapi, y la licencia MIT declarada cubre unicamente el codigo de ejemplo, no los modelos subyacentes.

El problema que resuelve es el acceso programatico a una familia de modelos de video multimodal (Gemini Omni, Gemini Omni 1.1 Flash y Gemini Omni 1.2 Flash) mediante una unica clave y una API REST con precios por peticion desde 0,16 USD. Es relevante ahora porque la model card documenta seis endpoints, tarifas desglosadas por resolucion y duracion (de 360p a 4K, clips de 4 a 15 segundos) y soporte de MCP, lo que facilita integrar generacion de video con audio en pipelines automatizados.

No se publican datos de arquitectura, tamano de parametros ni longitud de contexto: al tratarse de un envoltorio de API sobre un modelo propietario de Google, toda la informacion tecnica del modelo subyacente queda fuera del alcance del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo subyacente propietario; el repositorio no contiene pesos) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (inferencia solo via API alojada) |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | MIT (segun la model card, cubre solo el codigo de ejemplo del repositorio) |
| Formato de pesos | No disponible (sin pesos; acceso mediante API REST) |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo subyacente, el volumen de datos de entrenamiento, la composicion del dataset ni sobre si se aplico RLHF o DPO. La model card describe Gemini Omni como un modelo «nativamente multimodal any-to-any» con «razonamiento unificado entre modalidades» para generar video de alta fidelidad con audio sincronizado directamente desde prompts de texto, y menciona que ese enfoque reduce artefactos de pipeline. Las variantes documentadas son Gemini Omni (base), Gemini Omni 1.1 Flash y Gemini Omni 1.2 Flash.

En el plano de la integracion, MuAPI ofrece una API REST con base `https://api.muapi.ai/api/v1` y seis endpoints: `POST /gemini-omni-text-to-video`, `POST /gemini-omni-flash-1-1-text-to-video`, `POST /gemini-omni-flash-1-2-text-to-video`, `POST /gemini-omni-image-to-video`, `POST /gemini-omni-flash-1-1-image-to-video` y `POST /gemini-omni-flash-1-2-image-to-video`. La model card menciona tambien soporte MCP y un endpoint de estimacion de coste (`POST /models/gemini-omni-text-to-video/estimate-cost`). La variante 1.1 Flash admite imagenes de referencia opcionales, un clip de video de referencia, perfil de voz y referencias de personaje; la 1.2 Flash genera clips de 3 a 15 segundos en resoluciones de 360p a 4K.

## Capacidades

- Generacion de video a partir de texto (text-to-video) con audio sincronizado nativo.
- Generacion de video a partir de una o varias imagenes de referencia (image-to-video), con preservacion de la identidad del sujeto.
- Transiciones controladas de primer/ultimo fotograma en la variante 1.1 Flash (imagen de inicio y, opcionalmente, imagen final).
- Entradas multimodales combinadas en una sola llamada en 1.1 Flash: imagenes de referencia, clip de video de referencia, perfil de voz y referencia de personaje.
- Rangos configurables de resolucion (360p, 720p, 1080p, 4K) y duracion (4-10 s en las variantes base y 1.1; 3-15 s en 1.2 Flash, que documenta 8 y 15 s en la tabla de precios).
- Acceso mediante API REST con clave unica y soporte declarado de MCP.
- Estimacion de coste programatica mediante el endpoint `estimate-cost`.
- No se documentan capacidades de tool calling generico, agentes multi-paso ni razonamiento de cadena de pensamiento.

## Casos de uso

- Generacion automatizada de clips publicitarios de 4 a 10 segundos: llamando a `gemini-omni-text-to-video` con 720p o 1080p, cada peticion cuesta entre 0,52 y 1,95 USD segun duracion, lo que permite presupuestar por pieza creativa.
- Animacion de fotogramas clave para storyboards: `gemini-omni-flash-1-1-image-to-video` acepta imagen de inicio y de fin para fijar la transicion, util en previsualizacion de escenas con control de plano inicial y final.
- Creacion de contenido para redes sociales con audio nativo: `gemini-omni-flash-1-2-text-to-video` cubre clips de 8 o 15 segundos en 360p por 0,184 y 0,345 USD, adecuado para volumen alto de piezas cortas.
- Clonacion de voz y personaje coherente en series cortas: la variante 1.1 Flash admite perfil de voz y referencia de personaje en la misma llamada, lo que mantiene consistencia entre episodios sin escribir scripts de postprocesado.
- Prototipado de pipelines de video en CI: el endpoint `estimate-cost` permite validar presupuestos en cada ejecucion antes de lanzar el lote, y la API REST se integra con scripts o automatizaciones MCP.
- Generacion de material de formacion o demostracion a partir de capturas: `gemini-omni-image-to-video` anima una o varias imagenes de referencia con un prompt de texto, sin necesidad de infraestructura GPU propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el modelo se ejecuta en la infraestructura de MuAPI y se consume mediante API REST.
- GPU recomendadas: no aplica en cliente; no se requiere GPU para llamar a la API.
- Cabe en GPU de consumo: no aplica, dado que no hay pesos descargables en el repositorio (`inference: false` en la model card).
- Opciones de despliegue: cliente HTTP contra `https://api.muapi.ai/api/v1`; soporte MCP declarado; no hay despliegue local con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la documentacion proporcionada; el coste por peticion si esta tabulado, desde 0,16 USD (360p, 4 s) hasta 3,9 USD (4K, 10 s) en `gemini-omni-text-to-video`.

## Comparativa con modelos similares

| Criterio | Muapi/Gemini-Omni-API | Modelos abiertos de text-to-video (referencia generica) | APIs propietarias de video (referencia generica) |
|---|---|---|---|
| Tipo de acceso | API REST alojada de terceros | Pesos descargables, inferencia local | API propietaria directa |
| Parametros | No disponible | No disponible en la informacion proporcionada | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Audio sincronizado | Si, nativo | No disponible | No disponible |
| Licencia | MIT solo para el codigo de ejemplo | Variable, no disponible | Comercial |
| Precio | Desde 0,16 USD por peticion | Coste de GPU propio | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada; la comparativa anterior es meramente estructural y no incluye cifras de rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo de inferencia: es exclusivamente una guia de integracion para una API de pago.
- MuAPI es un servicio independiente y no la API oficial de Google; la disponibilidad, los precios y el comportamiento del modelo dependen de ese tercero.
- Los precios indicados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026 y pueden cambiar; las entradas como medios de referencia pueden incrementar el coste.
- Los idiomas soportados se limitan al ingles segun la etiqueta `en` de la model card.
- La licencia MIT cubre solo el codigo de ejemplo; no se especifican las condiciones de uso comercial del modelo subyacente.
- El campo `Request fields` de la model card esta truncado en la informacion disponible, por lo que no se detallan todos los parametros aceptados por los endpoints.
- No hay informacion sobre sesgos, tasas de alucinacion visual, limites de contexto ni restricciones de contenido; conviene verificar la politica de uso de MuAPI y de Google antes de llevarlo a produccion.
- Al ser un servicio remoto, la latencia, el throughput y la disponibilidad no estan garantizados por el repositorio y dependen de la infraestructura de MuAPI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Gemini-Omni-API
- Gemini Omni en MuAPI: https://muapi.ai/gemini-omni
- Playground de text-to-video: https://muapi.ai/playground/gemini-omni-text-to-video
- Obtener clave de API: https://muapi.ai/access-keys
