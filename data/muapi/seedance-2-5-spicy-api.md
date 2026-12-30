# Muapi/Seedance-2.5-Spicy-API

## Resumen

Seedance 2.5 Spicy API es una integracion de pago que expone, mediante una API REST alojada por MuAPI, el modelo de generacion de video Seedance 2.5 Spicy de ByteDance en su variante de alta intensidad. El repositorio de Hugging Face no contiene pesos del modelo: es una guia de integracion con ejemplos de codigo para llamar a los endpoints alojados con una sola clave de API. MuAPI es un servicio independiente y no la API oficial de ByteDance.

La variante Spicy se presenta como la version de mayor contraste y movimiento mas dramatico dentro de la familia Seedance 2.5, manteniendo sintesis de audio nativa y clips de hasta 30 segundos. Cubre seis modalidades: texto a video, imagen a video, video a video (edicion y extension), generacion con multiples referencias (omni reference) y transicion entre primer y ultimo fotograma, con resoluciones seleccionables de 480p a 4K.

Es relevante ahora porque permite acceder a un modelo de video cinematografico de 4K sin infraestructura propia, con precios por peticion que van de 0,935 USD (480p, 5 s) a 56,1 USD (4K, 30 s), y con soporte de MCP para integrarlo en flujos de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo propietario servido via API) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | en |
| Licencia | MIT (solo cubre el codigo de ejemplo; los pesos no se distribuyen) |
| Formato de pesos | no disponible (no hay pesos en el repositorio) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento del modelo Seedance 2.5 Spicy. La model card solo describe el comportamiento externo del servicio: generacion de video fotorrealista hasta 4K, sintesis de audio nativa, control preciso de trayectoria de camara y clips de hasta 30 segundos, con un estilo de mayor contraste e intensidad de movimiento frente al tier estandar.

La integracion se realiza contra la base `https://api.muapi.ai/api/v1` mediante peticiones POST a endpoints especificos por modalidad, con estimacion de coste previa a traves del endpoint `estimate-cost`. Existe tambien soporte de MCP (Model Context Protocol) segun las etiquetas del repositorio.

## Capacidades

- Generacion de video a partir de texto (text-to-video) hasta 4K y 30 segundos.
- Animacion de una imagen fija a video (image-to-video) con control de trayectoria de camara.
- Edicion de video existente mediante prompt en lenguaje natural (reiluminacion, estilo, clima, entorno y elementos concretos).
- Extension de video: continuacion cinematografica generada a partir del ultimo fotograma y un prompt.
- Generacion guiada con multiples referencias (imagenes, clips de video y audio) mediante el endpoint omni-reference.
- Transicion entre imagen inicial y final (first & last frame), con clips de hasta 30 segundos.
- Sintesis de audio nativa en las generaciones.
- Resolucion de salida seleccionable: 480p, 720p, 1080p y 4K, con duraciones de 5 a 30 segundos.
- Integracion via API REST y MCP; no soporta tool calling ni razonamiento multi-paso propio (es un servicio de generacion, no un LLM).

## Casos de uso

- Produccion publicitaria: generar piezas de 5 a 30 segundos en 4K a partir de un prompt de texto, con coste acotado por peticion (9,35 USD por 5 s en 4K), evitando rodajes y equipos de postproduccion.
- Previsualizacion de guiones (previz): animar storyboards mediante image-to-video para validar encuadres y trayectorias de camara antes del rodaje.
- Postproduccion y retoque: reiluminar o cambiar el entorno de metraje existente con video-edit sin volver a grabar, manteniendo identidad de sujeto y composicion de la referencia.
- Extension de material rodado: alargar clips cortos con video-extend a partir del ultimo fotograma para completar escenas o transiciones.
- Creacion de contenido con referencias cruzadas: combinar varias imagenes, clips y audio con omni-reference para mantener coherencia de personaje y estilo en videos promocionales o musicales.
- Transiciones entre planos: usar first & last frame para generar la interpolacion entre dos imagenes fijas en piezas cortas de animacion o branding.
- Integracion en agentes y automatizaciones: el soporte de MCP y la API REST permite disparar generaciones desde pipelines o asistentes que necesiten material audiovisual bajo demanda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica: el modelo no se distribuye en pesos y se consume exclusivamente como API alojada, por lo que no hay requisitos de VRAM ni GPU locales.
- El unico requisito es conectividad HTTPS contra `https://api.muapi.ai/api/v1` y una clave de API del servicio.
- No hay opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI); el despliegue es responsabilidad de MuAPI.
- Latencia y throughput estimados: no disponibles.
- Coste como alternativa al hardware: de 0,935 USD por peticion (480p, 5 s) a 56,1 USD (4K, 30 s), con incremento por resolucion y duracion y posible coste adicional por medios de referencia.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Resolucion maxima | Duracion maxima | Licencia | Precio por peticion |
|---|---|---|---|---|---|
| Seedance 2.5 Spicy (via MuAPI) | API de pago alojada | 4K | 30 s | MIT solo en codigo de ejemplo | 0,935 - 56,1 USD |
| Seedance 2.5 estandar (tier de ByteDance) | API oficial / terceros | no disponible | no disponible | propietaria | no disponible |
| Otros generadores texto a video (categoria) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay informacion suficiente en la fuente proporcionada para comparar arquitectura, parametros ni rendimiento con alternativas concretas; la comparacion se limita al tier Spicy frente al tier estandar del propio fabricante, que difiere en intensidad de movimiento y contraste.

## Limitaciones y advertencias

- El repositorio no contiene pesos: no es posible autoalojar el modelo ni inspeccionar su funcionamiento interno.
- MuAPI es un servicio independiente, no la API oficial de ByteDance; la disponibilidad, los precios y los terminos pueden cambiar sin aviso. Los precios listados se leyeron del endpoint `estimate-cost` el 30 de diciembre de 2026.
- La licencia MIT del repositorio cubre exclusivamente el codigo de ejemplo, no el modelo subyacente ni los videos generados.
- Los medios de referencia añaden coste y existe un riesgo real de facturas elevadas en ejecuciones en lote: conviene consultar `estimate-cost` antes de lanzar generaciones masivas.
- Riesgo de alucinacion visual y de inconsistencia temporal inherente a los modelos de generacion de video; no se han publicado metricas de calidad.
- Idioma documentado: solo ingles (en).
- Sin datos publicados sobre sesgos, moderacion de contenido ni cumplimiento normativo para uso comercial en produccion.
- Al ser una oferta recien creada (0 descargas y 0 likes en el repositorio), no hay evidencia comunitaria de fiabilidad ni de soporte a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-2.5-Spicy-API
- Producto en MuAPI: https://muapi.ai/seedance-2.5-spicy
- Playground texto a video: https://muapi.ai/playground/seedance-2.5-spicy-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Seedance-2.5-Spicy-API
