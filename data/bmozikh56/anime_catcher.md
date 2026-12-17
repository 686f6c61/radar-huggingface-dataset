# bmozikh56/Anime_Catcher

## Resumen

Anime_Catcher (publicado bajo el ID `bmozikh56/Anime_Catcher`) no es un modelo de inteligencia artificial, sino un repositorio de Hugging Face que contiene el codigo y la configuracion de un bot de Telegram para la descarga y gestion de episodios de anime. El proyecto, titulado "Anime Downloader Bot" en su model card, implementa un flujo completo de busqueda, resolucion de listas de episodios (sub y dub), extraccion de streams HLS sin recodificacion, muxado de subtitulos en ingles como pista suave y entrega del archivo final a Telegram o Google Drive.

El repositorio se despliega como Space de Hugging Face con SDK Docker en el puerto 7860. La model card describe una hoja de ruta de cinco fases (busqueda enriquecida con metadatos de AniList, calendario de emisiones, watchlist con auto-descarga, funciones de confort y biblioteca privada) que, segun el autor, ya estan completadas. No se proporciona informacion sobre arquitectura de red neuronal, parametros, contexto ni licencia.

La relevancia de esta ficha es limitada para el publico objetivo de evaluacion de modelos: no hay pesos, no hay pipeline declarado y no hay datos de entrenamiento. Se documenta como ficha tecnica del repositorio para dejar constancia de que no constituye un modelo evaluable en terminos de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo de IA; es una aplicacion Docker) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene codigo y configuracion de Space Docker) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual de un modelo de lenguaje. El repositorio describe una aplicacion de software con las siguientes piezas tecnicas: un bot de Telegram, un resolvedor de fuentes de anime que obtiene listas de episodios sub y dub, un extractor de streams HLS que descarga el video H.264 (x264) sin recodificar, un muxer que inserta la pista de subtitulos en ingles como pista suave marcada como `default+forced`, y un componente de entrega que sube el archivo a Telegram o Google Drive con reintento cruzado en caso de fallo.

La model card menciona que el proyecto elimino la codificacion x265 que se ejecutaba en GitHub Actions y que ya no existe dependencia de GitHub. Tambien describe el parseo de subtitulos en formatos WebVTT y ASS, incluyendo la eliminacion de bloques de karaoke y coordenadas de dibujo vectorial, y la fusion de pistas de signs/songs con la pista de dialogo en una unica linea de tiempo deduplicada.

No se documenta ningun proceso de entrenamiento, dataset, RLHF, DPO ni innovacion de inferencia, porque no hay modelo.

## Capacidades

- Busqueda de anime con metadatos enriquecidos (ano, formato, puntuacion, estado, generos, portada y siguiente episodio) obtenidos de AniList sin clave de API.
- Resolucion de listas de episodios en versiones sub y dub.
- Descarga de streams HLS sin recodificacion, manteniendo el video H.264 original.
- Muxado de subtitulos en ingles (WebVTT y ASS) como pista suave `default+forced`, con limpieza de karaoke y dibujos vectoriales.
- Fusion de pistas de signs/songs con la pista de dialogo en una sola linea de tiempo.
- Entrega de archivos a Telegram o Google Drive con reintento cruzado ante fallo.
- Nomenclatura de archivos con espacios (`Title SxxExx [audio] [quality]`).
- Descubrimiento con tendencias, temporada actual, mas populares, seleccion aleatoria y navegacion por 18 generos y 36 etiquetas populares, con paginacion de 10 resultados por pulsacion.
- Calendario de emisiones (hoy y esta semana) con horas por zona horaria del propietario, seguimiento de series con eleccion sub/dub y recordatorio diario.
- Watchlist de series en emision con auto-descarga de nuevos episodios, pausa y baja desde la tarjeta de cada serie.
- Deteccion de secuelas y siguiente cour, con continuacion automatica cuando la serie ya se esta descargando.
- Horas de silencio con resumen al finalizar la ventana y recuperacion de episodios perdidos en orden.
- Feed `.ics` privado para suscribir las series seguidas en Google Calendar o Apple Calendar.
- Biblioteca privada en un grupo con Topics habilitados, un topic por serie, enlazado mediante `/link`.

No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento, porque no es un modelo de IA.

## Casos de uso

- Descarga automatizada de episodios de anime en emision: el bot consulta el calendario de emisiones y descarga automaticamente los nuevos episodios de las series seguidas, entregandolos a Telegram o Google Drive segun la configuracion de cada serie.
- Visionado con subtitulos en ingles activados por defecto: la pista de subtitulos se marca como `default+forced`, de modo que reproductores como VLC o aplicaciones de TV y movil que ignoran una pista `default` simple arrancan el episodio con el subtitulo ya visible.
- Busqueda y descubrimiento de titulos: el usuario puede explorar tendencias, temporada, populares, seleccion aleatoria y navegar por 18 generos y 36 etiquetas, con tarjetas que incluyen portada, puntuacion, estado y siguiente emision.
- Gestion de una biblioteca personal de episodios: un grupo privado con Topics habilitados mantiene los episodios terminados, un topic por serie, mientras el chat del bot actua como panel de control.
- Suscripcion a un calendario de emisiones: el feed `.ics` permite ver en Google Calendar o Apple Calendar las series seguidas y sus horarios de emision.
- Recuperacion de episodios perdidos: la funcion de catch-up descarga en orden los episodios no descargados de una serie con auto-descarga activa.
- Seguimiento de secuelas y siguientes cours: el bot pregunta una vez si se desea seguir una secuela anunciada y, cuando empieza a emitirse, la sigue y la descarga automaticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se especifican requisitos de VRAM ni de GPU, porque el repositorio no contiene un modelo de IA.
- El despliegue se realiza como Space de Hugging Face con SDK Docker en el puerto 7860, sobre infraestructura gratuita segun la model card.
- No se documentan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) porque no aplican.
- No se documentan latencia ni throughput. La model card indica que el video se entrega "casi al instante" porque no hay recodificacion HEVC, pero no se aportan cifras.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables, ya que el repositorio no contiene un modelo de IA sino una aplicacion de descarga y gestion de anime.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo, pipeline declarado, licencia ni idiomas soportados; no es evaluable como modelo de IA.
- La licencia no esta disponible, por lo que no se puede determinar si el uso comercial esta permitido.
- El bot depende de servicios de terceros (AniList, animeschedule.net, fuentes de anime, Telegram y Google Drive); la model card indica que AniList y animeschedule.net tienen mecanismos de respaldo, pero no se detallan los terminos de uso de las fuentes de anime.
- La model card describe una hoja de ruta de cinco fases marcadas como completadas, pero no se aporta evidencia de pruebas ni de calidad del codigo.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma, porque no aplican a una aplicacion de descarga.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Cualquier uso en produccion requiere revisar la legalidad de la descarga de contenido audiovisual en la jurisdiccion correspondiente y los terminos de servicio de las plataformas implicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bmozikh56/Anime_Catcher
- AniList (fuente de metadatos citada): https://anilist.co
- animeschedule.net (fuente de horarios citada): https://animeschedule.net
