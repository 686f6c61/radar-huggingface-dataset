# Muapi/Vidu-Q3-Uncensored-API

## Resumen

Vidu Q3 Uncensored API no es un modelo al uso, sino una guia de integracion para los endpoints alojados del tier "Spicy" de Vidu Q3 que ofrece el servicio independiente MuAPI. El repositorio de Hugging Face no contiene pesos: solo documentacion, precios y ejemplos de llamadas REST a una API de pago que expone generacion de video texto-a-video, imagen-a-video e interpolacion entre primer y ultimo fotograma, con moderacion de contenido relajada respecto a las rutas estandar.

El pipeline declarado es `text-to-video` y los endpoints cubren las variantes Pro (mayor fidelidad visual) y Turbo (mas rapida y barata) en tres modos (texto-a-video, imagen-a-video y first-last frames). Los precios por peticion parten de 0,0403 USD (Turbo, 360p, 1 segundo) y llegan hasta 0,736 USD (Pro, 1080p, 4 segundos), con salida hasta 1080p y una duracion visible de 1 a 4 segundos en las tablas publicadas.

Es relevante por su modelo de consumo puramente API (sin descarga de pesos, sin GPU propia), por la disponibilidad de un servidor MCP anunciado en los tags y porque introduce un tier con moderacion reducida orientado a adultos. conviene subrayar que "uncensored" describe el tier comercial de MuAPI, no un producto oficial de Vidu, y que MuAPI no es la API oficial del fabricante del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no publica pesos ni detalles de arquitectura; es una API alojada de terceros) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrada: prompt de texto e imagenes de referencia; no se publica limite de tokens) |
| Tipos de cuantizacion | No disponible (no aplica: no hay pesos descargables) |
| Idiomas soportados | Ingles (`en` segun los metadatos) |
| Licencia | MIT (cubre solo el codigo de ejemplo del repositorio; el uso del modelo via API se rige por los terminos de MuAPI) |
| Formato de pesos | No disponible. El repositorio declara explicitamente que no contiene pesos; el acceso es mediante REST (`https://api.muapi.ai/api/v1`) |

## Arquitectura y entrenamiento

No se publica informacion sobre la arquitectura del modelo generador (transformer de difusion, modelo espacio-temporal, etc.), el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Los metadatos unicamente indican que el pipeline subyacente es de generacion de video a partir de texto e imagen, con dos variantes de rendimiento (Pro y Turbo) y reiteran que el repositorio es una guia de integracion y no una distribucion de pesos.

Lo unico verificable a nivel tecnico es la capa de exposicion: una API REST en `https://api.muapi.ai/api/v1` con seis endpoints, un endpoint de estimacion de coste (`/models/{endpoint}/estimate-cost`), autenticacion mediante clave emitida en `https://muapi.ai/access-keys` y soporte de MCP segun los tags del repositorio. Las variantes Pro se orientan a fidelidad visual y consistencia temporal, mientras que Turbo prioriza latencia y coste. No hay informacion sobre decodificacion especulativa, escalado, atencion lineal ni otras innovaciones tecnicas.

## Capacidades

- Generacion de video a partir de texto (text-to-video) en resoluciones de 360p, 540p, 720p y 1080p.
- Generacion de video a partir de imagen inicial (image-to-video), preservando identidad del personaje, iluminacion y composicion.
- Interpolacion entre fotograma inicial y final (first-last frames) guiada por prompt de texto.
- Control de duracion publicado de 1 a 4 segundos por peticion.
- Dos perfiles de rendimiento: Pro (fidelidad, consistencia temporal, movimiento preciso) y Turbo (iteracion rapida, coste reducido).
- Estado de moderacion relajado ("tier Spicy") respecto a las rutas estandar, orientado a contenido para adultos.
- Integracion via REST API con clave unica y soporte anunciado de MCP (Model Context Protocol).
- Idioma de los prompts segun metadatos: ingles.
- No se documentan capacidades de audio, subtitulado, tool calling propio ni razonamiento multi-paso.

## Casos de uso

- Pruebas de concepto de video generativo sin infraestructura: llamando a los endpoints Pro o Turbo con una clave, un equipo puede generar clips en 360p o 720p con coste por peticion desde 0,0403 USD, evitando provisionar GPUs.
- Animacion de arte conceptual y storyboards: usar `vidu-q3-turbo-spicy-image-to-video` sobre keyframes existentes para producir previsiones animadas de escenas y decidir composicion antes de la produccion final.
- Revelados y transiciones controladas: con `vidu-q3-pro-spicy-first-last-frames` se define un fotograma A y un fotograma B y el modelo interpola el movimiento intermedio, util para morphs de producto o transiciones de escena.
- Contenido de redes sociales de formato corto: clips de 1 a 4 segundos generados en Turbo a 540p o 720p, adecuados para piezas muy breves de alta rotacion donde el coste por unidad (0,046-0,276 USD) es el criterio dominante.
- Catalogo de fondos y b-roll generado: generacion de planos de recurso desde texto en 1080p Pro (hasta 0,736 USD por 4 segundos) para bancos internos de video, sin requerir regalias ni stock externo.
- Flujos agente-automatizados via MCP: las tareas de generacion de video pueden exponerse a un orquestador que llame a la API como herramienta, por ejemplo un sistema que redacte un guion, lo convierta en prompts y solicite los clips de forma encadenada.
- Publicidad y creatividades para audiencia adulta: el tier Spicy admite prompts que las rutas estandar rechazarian, sujeto siempre a las reglas de contenido del servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas comparativas (FVD, VBench, CLIP score ni similares) de las variantes Pro, Turbo ni de la interpolacion de fotogramas.

## Requisitos de hardware

- No requiere GPU local: el modelo se invoca como API REST alojada en `https://api.muapi.ai/api/v1`; la inferencia ocurre en servidores de MuAPI.
- VRAM estimada para inferencia local: no disponible, porque no se distribuyen pesos.
- GPU recomendadas: no aplica; cualquier maquina capaz de hacer peticiones HTTPS con una clave de API es suficiente.
- Cabe en GPU de consumo: no aplica (no hay ejecucion local).
- Opciones de despliegue: llamadas HTTP directas (POST a los seis endpoints), integracion via cliente REST propio o via MCP; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no existen pesos.
- Latencia y throughput: no disponibles como cifra publicada. El tier Turbo esta explicitamente optimizado para iteracion rapida y alto volumen, y el precio por peticion (0,0403-0,368 USD en Turbo, 0,0575-0,736 USD en Pro) es el unico indicador cuantitativo de coste disponible. El coste puede variar por cambios de precio y por entradas como medios de referencia; se recomienda consultar `POST /models/{endpoint}/estimate-cost` antes de ejecuciones grandes.

## Comparativa con modelos similares

No se dispone de datos de rendimiento propios ni de caracteristicas suficientes de los modelos comparables dentro de la informacion proporcionada, por lo que la comparativa numerica queda como no disponible. Los unicos elementos verificables frente a alternativas de la misma categoria (generacion de video texto-a-video e imagen-a-video mediante API) son el modelo de acceso y los precios por peticion.

| Aspecto | Vidu Q3 Uncensored API (MuAPI) | Tieres estandar de Vidu Q3 | Modelos de video locales de codigo abierto |
|---|---|---|---|
| Tipo de distribucion | API alojada de tercero, sin pesos | API oficial del fabricante | Pesos descargables |
| Coste | Desde 0,0403 USD por peticion | No disponible | Coste de hardware propio |
| Salida | Hasta 1080p, 1-4 segundos por peticion | No disponible | No disponible |
| Moderacion | Relajada (tier Spicy, solo adultos) | Estricta | Depende del modelo |
| Licencia del repositorio | MIT (solo codigo de ejemplo) | No disponible | Variable |
| MCP | Anunciado en tags | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo del modelo. Reproducir el comportamiento localmente no es posible; depende por completo de la disponibilidad y los terminos de MuAPI.
- MuAPI es un servicio independiente y no la API oficial de Vidu. "Uncensored" y "Spicy" son etiquetas comerciales del revendedor, no nombres de producto de Vidu.
- Riesgo de alucinacion y artefactos propio de los generadores de video a partir de texto: el propio autor recomienda Pro para fidelidad y consistencia temporal, lo que implica que Turbo cede calidad de imagen y movimiento a cambio de velocidad.
- Duracion maxima publicada de 4 segundos por peticion; las secuencias largas exigen encadenado manual de clips.
- Idioma soportado declarado unicamente ingles; el rendimiento en castellano no esta documentado.
- Uso sujeto a restricciones: solo adultos (18+), prohibido contenido sexual con menores, prohibido representar a personas reales en contenido sexual o usar la imagen de alguien sin consentimiento. Las peticiones pueden seguir siendo rechazadas por la moderacion del servicio.
- Licencia MIT del repositorio solo cubre el codigo de ejemplo; el uso comercial de la API se rige por los terminos de MuAPI, que no se detallan en la ficha.
- Precios sujetos a cambio y dependientes de la resolucion, duracion y medios de referencia; una ejecucion a gran escala sin consultar `estimate-cost` puede desviarse del presupuesto previsto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y creado el mismo dia (31 de diciembre de 2026): madurez y soporte aun no contrastables.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Muapi/Vidu-Q3-Uncensored-API
- Pagina del tier Spicy en MuAPI: https://muapi.ai/vidu-spicy
- Playground (Vidu Q3 Pro Spicy Text-to-Video): https://muapi.ai/playground/vidu-q3-pro-spicy-text-to-video
- Obtencion de clave de API: https://muapi.ai/access-keys
- Ejemplos en GitHub: https://github.com/Anil-matcha/Vidu-Spicy-API
