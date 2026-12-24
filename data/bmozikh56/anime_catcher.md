# bmozikh56/Anime_Catcher

## Resumen

Anime Catcher es un proyecto publicado en Hugging Face bajo el identificador `bmozikh56/Anime_Catcher`, creado el 6 de diciembre de 2026 y actualizado el 24 de diciembre de 2026. Pese a estar alojado en el Hub de modelos, no se trata de un modelo de inteligencia artificial: la model card lo describe como un bot de Telegram para buscar, descargar y entregar episodios de anime con subtitulos, empaquetado como Space de tipo Docker (`sdk: docker`, puerto 7860). No se han publicado pesos, arquitectura de red neuronal, tokenizador ni artefactos de inferencia.

El bot resuelve un problema de automatizacion domestica: localizar episodios en fuentes de streaming HLS, extraer el flujo de video H.264 sin recodificar, muxear la pista de subtitulos en ingles como pista blanda marcada `default+forced` y entregar el archivo a Telegram o a Google Drive. Incluye metadatos de AniList, calendario de emisiones, lista de seguimiento con descarga automatica y una biblioteca privada organizada por topics.

Su relevancia actual es limitada desde el punto de vista de IA: el repositorio no contiene informacion sobre parametros, contexto, cuantizacion ni licencia. La ficha se completa con los datos disponibles de la model card y se marca explicitamente como "no disponible" todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de IA; es una aplicacion Docker con `sdk: docker`, `app_port: 7860`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el bot trabaja con audio japones/ingles y subtitulos en ingles, segun la model card) |
| Licencia | No disponible |
| Formato de pesos | No disponible (no hay pesos publicados; el artefacto es un Space Docker) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir. El artefacto es un Space de Hugging Face con SDK Docker, que expone un bot de Telegram como servicio. La model card detalla el flujo funcional: busqueda en un catalogo reproducible, resolucion de listas de episodios en version subtitulada o doblada, extraccion del flujo HLS sin recodificar a x264, muxado de la pista de subtitulos en ingles y entrega del archivo resultante a Telegram o Google Drive.

El procesamiento de subtitulos contempla los formatos WebVTT y ASS, ambos normalmente con *typeset*: se eliminan los bloques de karaoke (una cue por letra) y las coordenadas de dibujo vectorial, y se fusiona en una unica linea de tiempo la pista separada de carteles y canciones con la del dialogo, deduplicando. La pista resultante se marca `default+forced`. Los archivos entregados se nombran con el patron `Title SxxExx [audio] [quality]`, por ejemplo `Blue Box S02E13 [dub] [720p].mp4`, normalizando espacios en lugar de slug. Si falla la subida al destino elegido, el archivo se reintenta y se entrega por el otro canal (Telegram a Drive o Drive a Telegram).

No consta informacion sobre datos de entrenamiento, ajuste por RLHF/DPO ni innovaciones tecnicas de aprendizaje automatico, porque el proyecto no entrena ningun modelo.

## Capacidades

- Busqueda de anime con metadatos de AniList (ano, formato, puntuacion, estado, generos, portada y siguiente episodio), sin clave de API.
- Descubrimiento con tendencias, temporada actual, mas populares, seleccion aleatoria y navegacion por 18 generos y 36 etiquetas populares, con paginacion mediante boton de "10 more".
- Resolucion automatica de la correspondencia entre titulo elegido y catalogo reproducible, con cache de la correspondencia para evitar consultas repetidas.
- Descarga de episodios completos en H.264, sin recodificacion HEVC (la recodificacion x265 anterior en GitHub Actions fue eliminada).
- Extraccion y limpieza de subtitulos en ingles en WebVTT y ASS, con eliminacion de karaoke y vectores y fusion de la pista de carteles y canciones.
- Entrega de archivos a Telegram o Google Drive, con reintento automatico en el canal alternativo si falla la subida.
- Calendario de emisiones de hoy y de la semana, con horas por dia en la zona horaria del propietario y seguimiento por version subtitulada o doblada (fuente: animeschedule.net, con AniList como respaldo).
- Lista de seguimiento y watchlist con descarga automatica de nuevas emisiones, pausa o baja por titulo y deteccion de secuelas anunciadas.
- Aviso de "next cour" cuando AniList lista la segunda parte como `SEQUEL`, con continuidad automatica si el usuario sigue la serie.
- "Quiet hours" que retienen los mensajes automaticos y envian un unico resumen al terminar la ventana.
- Recuperacion (*catch-up*) de episodios perdidos de series con descarga automatica, en orden.
- Feed `.ics` privado para suscribir las series seguidas en Google Calendar o Apple Calendar.
- Biblioteca privada en un grupo separado con topics, un topic por serie, enlazado con `/link`.
- Ajustes centralizados: calidad por defecto (480p, 720p o 1080p), almacenamiento, idioma y un modo de archivo unico solo para el propietario.

## Casos de uso

- Descarga programada de series en emision: tras anadir una serie a la watchlist, el bot descarga automaticamente cada episodio nuevo en cuanto se publica y lo entrega en Telegram o Google Drive, eliminando la busqueda manual episodio a episodio.
- Visionado en television o movil con subtitulo activo por defecto: la marca `default+forced` hace que reproductores que ignoran una pista `default` simple (VLC, muchas apps de television y movil) arranquen el episodio con el subtitulo en ingles ya activado.
- Recuperacion de episodios perdidos: la funcion de *catch-up* descarga en orden los episodios omitidos de una serie con descarga automatica, util cuando el usuario ha estado fuera o el bot ha estado detenido varios dias.
- Calendario personalizado de estrenos: el feed `.ics` permite integrar la programacion de las series seguidas en Google Calendar o Apple Calendar, y el calendario del bot muestra horas por dia ajustadas a la zona horaria del propietario.
- Descubrimiento de contenido: las secciones de tendencias, temporada, populares, aleatorias y navegacion por 18 generos y 36 etiquetas, con recomendaciones de AniList, sirven para localizar titulos nuevos con metadatos de puntuacion y estado de emision.
- Archivo domestico a largo plazo: la biblioteca privada con topics mantiene un topic por serie dentro de un grupo aparte, mientras el chat del bot permanece como panel de control.
- Continuidad entre temporadas: cuando AniList anuncia una secuela o un "next cour" de una serie seguida, el bot pregunta una vez y continua la descarga automatica al estrenarse.
- Uso desatendido en infraestructura gratuita: el despliegue como Space Docker permite ejecutar el bot sin supervision reduciendo al minimo la calidad del video, que se mantiene en x264 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no procede. No hay modelo de IA que cargar; el consumo relevante es CPU, red y almacenamiento del contenedor Docker del Space.
- GPU recomendadas: no disponible. El proyecto no utiliza GPUs.
- Ejecucion en GPU de consumo: no aplica.
- Opciones de despliegue: Hugging Face Spaces con SDK Docker (puerto 7860). No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card indica que, al servir el H.264 original sin codificacion HEVC, el episodio queda "listo casi al instante"; sin embargo, no se publican medidas de tiempo de descarga ni de subida.
- Almacenamiento: no disponible. Los archivos se almacenan en Telegram o Google Drive, no en el contenedor del Space; aun asi, conviene dimensionar el disco temporal del Space para el archivo del episodio en curso.
- Red: el bot realiza llamadas a AniList, animeschedule.net, las fuentes de streaming y la API de Telegram o Google Drive. La model card indica que AniList tiene un tiempo limite por llamada y que, si falla o esta bloqueada, se recurre a la busqueda basica del catalogo.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bmozikh56/Anime_Catcher` | Bot de Telegram en Space Docker, sin modelo de IA | No disponible | No disponible | No disponible | Repositorio de Hugging Face (0 descargas, 0 likes en la fecha consultada) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos ni proyectos comparables en la informacion proporcionada. Ademas, la categoria del artefacto (bot de descarga de anime) no es equivalente a la de modelos de lenguaje, por lo que una comparacion por parametros o contexto no seria significativa.

## Limitaciones y advertencias

- El repositorio no incluye licencia explicita. No hay autorizacion declarada para uso comercial, redistribucion ni modificacion; conviene contactar con el autor antes de reutilizar el codigo.
- No se publican pesos ni codigo fuente en los datos disponibles. El Space existe como aplicacion desplegable, pero un tercero no puede auditar el contenido del contenedor a partir de la ficha.
- El bot trata con fuentes de streaming que no se enumeran en la model card. No consta que se acumulen permisos y es habitual que este tipo de fuentes cambien de estructura, lo que puede romper la resolucion de episodios sin aviso.
- La dependencia de AniList y animeschedule.net implica fallos externos: la model card reconoce que animeschedule puede no estar accesible y que AniList puede ir lenta o bloqueada. En ese caso el bot recurre a la busqueda basica o a datos de emision en version subtitulada, que pueden no coincidir con la version doblada.
- No hay informacion sobre sesgos ni sobre calidad de las traducciones de subtitulos: la pista de subtitulos en ingles proviene de las fuentes y se limpia, pero no se traduce ni se verifica su exactitud en la model card.
- No hay datos de rendimiento, latencia ni fiabilidad bajo carga. El estado del repositorio (0 descargas, 0 likes) no permite inferir validacion por parte de la comunidad.
- Las etiquetas de Hugging Face solo incluyen `region:us`. No hay pipeline, idiomas ni licencia declarados, por lo que el artefacto puede no ajustarse a las expectativas de un usuario que busque un modelo de IA en el Hub.
- El uso de este tipo de bot para descargar contenido puede tener implicaciones legales o de condiciones de uso segun la jurisdiccion; la ficha no evalua esos aspectos.

## Enlaces

- Hugging Face: https://huggingface.co/bmozikh56/Anime_Catcher
- AniList (fuente de metadatos citada): no disponible en la informacion proporcionada
- animeschedule.net (fuente de horarios citada): no disponible en la informacion proporcionada
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada
