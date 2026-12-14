# Elisha622/smartcity-ai

## Resumen

SmartCity AI es un repositorio publicado en Hugging Face bajo el identificador `Elisha622/smartcity-ai` que, según su model card, no contiene un modelo de lenguaje con pesos entrenados, sino una plataforma de software para planificación urbana y gestión de tráfico orientada a ciudades de Emiratos Árabes Unidos. La plataforma se organiza en doce módulos que cubren análisis de tráfico, servicios al ciudadano, respuesta ante emergencias y planificación de infraestructuras a largo plazo, y se apoya en la red viaria real de los EAU (unos 171.000 enlaces y 50.000 km) extraída de OpenStreetMap y almacenada como geometría PostGIS.

El repositorio tiene un tamaño de 0,0 GB, no declara pipeline, licencia ni idiomas, y registra cero descargas y cero "likes" en el momento de la consulta. No se ha publicado información sobre arquitectura de red neuronal, número de parámetros, longitud de contexto ni formato de pesos, por lo que no es evaluable como modelo generativo en el sentido habitual.

La relevancia del proyecto reside en su enfoque de ingeniería: implementa clientes RTSP (RFC 2326) y ONVIF Profile S a nivel de socket, enrutado A* sobre geometría real, geocodificación difusa y clasificación de quejas ciudadanas basada en reglas, todo ejecutable en un portátil sin GPU ni claves de API de pago. Los componentes que requerirían un modelo entrenado (visión por computador para conteo de vehículos, detección de daños en calzada y síntesis mediante LLM en el planificador) están modelados detrás de interfaces preparadas para sustituirse por un modelo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio describe una plataforma de software, no una arquitectura de red neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se declara modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio no contiene pesos; tamaño de 0,0 GB) |

## Arquitectura y entrenamiento

No se dispone de información sobre arquitectura de modelo, datos de entrenamiento, número de tokens, composición del corpus ni procesos de RLHF o DPO. La model card describe una arquitectura de sistema distribuido con frontend en el puerto 3001, API documentada en el puerto 8001, PostgreSQL/PostGIS en 5432 y Redis en 6379, orquestada mediante Docker Compose 2.24 o superior. MongoDB figura en la arquitectura para almacenar fotogramas crudos de visión por computador y registros de LLM, pero se excluye del stack por defecto al no existir aún rutas de código que la utilicen; se activa con el perfil `full`.

Los componentes técnicos destacables descritos son el enrutado A* sobre un grafo de 136.000 nodos con un 97 % de conectividad, cuyos pesos de arista incorporan tiempos de viaje y congestión; el ajuste (snapping) de extremos de ruta con aviso cuando la distancia supera 1,5 km; la ingesta de OpenStreetMap vía Overpass; y la implementación de RTSP y ONVIF Profile S a nivel de socket con autenticación Basic y Digest, análisis SDP para códec y resolución, y SOAP con WS-Security `PasswordDigest`. No se documenta ningún proceso de entrenamiento propio.

## Capacidades

- Análisis de tráfico mediante visión por computador: la interfaz está preparada para YOLO y ByteTrack, pero la inferencia está modelada, no medida.
- Detección de daños en calzada: interfaz para YOLO y SegFormer, también con inferencia modelada.
- Análisis de quejas ciudadanas: clasificación basada en reglas, análisis de sentimiento, extracción de ubicación, prioridad y enrutado, sin GPU.
- Predicción de tráfico: línea base estacional real, con interfaz para TFT o LSTM.
- Planificador urbano con recuperación aumentada (RAG): recuperación fundamentada real, con la síntesis mediante LLM como punto de sustitución.
- Enrutado de emergencias y despacho: A* sobre la red viaria real de los EAU.
- Panel de gemelo digital y analítica gubernamental con KPI.
- Cliente de cámaras CCTV: RTSP y ONVIF Profile S reales, con descubrimiento de dispositivos, autenticación y lectura de fabricante, modelo, firmware y URI de stream y snapshot.
- Geocodificación difusa sobre unos 17.500 lugares con nombre (9.000 edificios, 4.200 servicios, 2.300 asentamientos, 1.950 puntos de referencia), búsqueda inversa desde coordenada y consultas de proximidad a 5 km.
- Registro de infraestructuras con proyectos de puentes y corredores, cada cifra con URL de fuente publicada.
- Diseño de corredores con análisis de desvío y detección de huecos frente a la red real.
- No se documenta soporte de tool calling, razonamiento multi-paso ni capacidades multilingües del propio modelo.

## Casos de uso

- Gestión de incidencias ciudadanas: el módulo de quejas clasifica texto libre, extrae la ubicación y asigna prioridad y ruta sin necesidad de GPU, lo que permite desplegarlo en un ayuntamiento de tamaño medio con volumen de decenas o cientos de quejas diarias.
- Despacho de servicios de emergencia: el enrutado A* sobre 136.000 nodos con pesos de congestión permite calcular la ruta más rápida en tiempo de viaje y avisar cuando la dirección geocodificada queda a más de 1,5 km del punto ajustado.
- Integración de cámaras de tráfico existentes: el cliente RTSP/ONVIF descubre dispositivos en red, negocia autenticación Digest y obtiene los URI de stream, lo que sirve para inventariar cámaras de un operador antes de contratar un sistema de analítica.
- Planificación de corredores viarios: el análisis de desvío y detección de huecos frente a la red real, cruzado con proyectos ya financiados, permite priorizar inversiones con evidencia geográfica.
- Consulta ciudadana de proximidad: la geocodificación inversa y las consultas de "qué hay a menos de 5 km" alimentan portales de servicios municipales o aplicaciones de atención al ciudadano.
- Prototipado de analítica de tráfico sin presupuesto de GPU: las interfaces de YOLO, ByteTrack y SegFormer permiten desarrollar y validar la lógica de negocio con inferencia simulada y sustituir después por un modelo entrenado con un cambio de método.
- Evaluación de infraestructura con trazabilidad documental: el registro de puentes y corredores con URL de fuente por cifra facilita informes auditables para licitaciones y prensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se requieren GPU ni claves de API de pago para el stack descrito: la plataforma está pensada para ejecutarse en un portátil.
- VRAM estimada para inferencia: no aplica al no incluir pesos de modelo; los módulos de visión por computador y síntesis con LLM requerirían GPU o API de pago si se sustituyen por modelos reales.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no aplica en la configuración actual.
- Despliegue: Docker Compose 2.24 o superior; servicios en los puertos 3001 (frontend), 8001 (API), 5432 (PostgreSQL/PostGIS) y 6379 (Redis). MongoDB opcional mediante el perfil `full`.
- Latencia y throughput: no disponibles. La ingesta inicial de la red viaria desde OpenStreetMap tarda entre 1 y 5 minutos según la model card.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje ni pesos comparables; se trata de una aplicación de planificación urbana, por lo que no procede compararla con modelos generativos por parámetros, contexto o licencia.

## Limitaciones y advertencias

- El repositorio no incluye pesos de modelo ni declara arquitectura, parámetros o contexto; no debe tratarse como un modelo de IA evaluable.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue en producción.
- No se declaran idiomas soportados; la model card indica que los nombres de lugares se ofrecen primero en inglés, lo que sugiere una orientación principal al inglés.
- Varios módulos clave (conteo de vehículos, detección de daños en calzada y síntesis del planificador) están modelados, no medidos, y requieren GPU o API de pago para funcionar con inferencia real.
- El acceso a cámaras de tráfico exige autorización: en Dubái las opera la RTA y en Abu Dabi la DMT / Integrated Transport Centre, con acuerdo de compartición de datos; las cámaras privadas requieren permiso escrito del propietario y el acuerdo debe registrarse en `authorization_ref`.
- MongoDB aparece en la arquitectura pero ninguna ruta de código la utiliza todavía.
- El proyecto está orientado a los EAU; su valor fuera de ese ámbito depende de sustituir la ingesta de red viaria y el registro de infraestructuras por datos locales.
- Riesgo de alucinación: no evaluable al no existir un modelo generativo propio; la componente de síntesis con LLM, cuando se sustituya, heredará los riesgos del modelo que se conecte.
- Sesgos conocidos: no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Elisha622/smartcity-ai
- Edición alojada en Hugging Face Space: https://elisha622-smartcity-ai.static.hf.space
- Edición en GitHub Pages: https://paulelisha500-ops.github.io/smartcity-ai/
- OpenStreetMap (fuente de la red viaria): https://www.openstreetmap.org
- Overpass API (ingesta de datos): https://overpass-api.de
- Documentación de RTSP (RFC 2326): https://www.rfc-editor.org/rfc/rfc2326
- Especificación ONVIF Profile S: https://www.onvif.org/profiles/profile-s/
