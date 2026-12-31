# mjhtakbir/snapvid

## Resumen

SnapVid no es un modelo de inteligencia artificial: es una aplicacion web autoalojada para descargar video y audio de TikTok, Instagram, Facebook y YouTube, publicada como repositorio en Hugging Face bajo el ID `mjhtakbir/snapvid`. Su autor es el usuario `mjhtakbir` y la licencia declarada es MIT. El proyecto combina Next.js 15 en modo SSR standalone, un backend FastAPI, `yt-dlp`, `curl_cffi` para suplantar la huella TLS de Chrome, y FFmpeg, todo empaquetado en un unico contenedor Docker de unos 130 MB de RAM en reposo.

El problema que aborda es la extraccion de enlaces y streams de video en plataformas sociales que bloquean clientes automatizados por IP. Para ello implementa rotacion de clientes de YouTube (`android_vr`, `tv`, `ios`, `web_embedded`, `mweb` con un resolvedor JavaScript en Node.js), tecnicas de impersonacion TLS de Chrome y alternativas basadas en HTML y endpoints de embed cuando la extraccion directa falla. Tambien incluye una cache en memoria con TTL de 15 minutos para extracciones repetidas y un proxy de streaming por chunks con consumo de RAM despreciable.

Su relevancia no reside en capacidades de lenguajes naturales, sino en el despliegue: se puede publicar en el plan gratuito de Render con dominio personalizado y SSL, y aporta 64 paginas de aterrizaje SEO nativas en 8 idiomas (ingles, bengali, hindi, indonesio, espanol, portugues, vietnamita y arabe con RTL) con etiquetas `hreflang`, URL canonicas dinamicas, JSON-LD de tipo `WebApplication`, `HowTo`, `FAQPage` y `BreadcrumbList`, ademas de `/sitemap.xml`, `/robots.txt` y manifiesto PWA instalable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: aplicacion web (Next.js 15 SSR standalone + FastAPI + yt-dlp + curl_cffi + FFmpeg) en contenedor Docker |
| Parametros totales | No disponible (no es un modelo de IA) |
| Parametros activos | No disponible (no es un modelo de IA) |
| Longitud de contexto | No disponible (no es un modelo de IA) |
| Tipos de cuantizacion | No disponible (no es un modelo de IA) |
| Idiomas soportados | Interfaz y paginas SEO en 8 idiomas: ingles, bengali, hindi, indonesio, espanol, portugues, vietnamita y arabe |
| Licencia | MIT |
| Formato de pesos | No disponible; el artefacto distribuido es el repositorio con Dockerfile, no pesos de red neuronal |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal. La arquitectura es una pila de dos capas: un frontend Next.js 15 en modo SSR standalone que genera las 64 paginas de aterrizaje SEO (8 idiomas por 8 herramientas), y un backend Python con FastAPI que orquesta las descargas. La extraccion la realiza `yt-dlp` complementado con `curl_cffi` para emular el handshake TLS de Chrome y evitar bloqueos por huella de cliente. El procesado de audio y video y el remuxing se delegan en FFmpeg.

Los mecanismos tecnicos destacables son cuatro. Primero, la rotacion de clientes de YouTube con cinco perfiles (`android_vr`, `tv`, `ios`, `web_embedded`, `mweb`) mas un resolvedor de firma en Node.js. Segundo, respaldos propios basados en HTML y en los endpoints de embed de TikTok (`/embed/captioned/`) e Instagram cuando la via directa falla. Tercero, una cache en memoria con TTL de 15 minutos que reduce las extracciones repetidas a menos de 5 ms. Cuarto, un proxy de streaming por chunks disenado para no consumir RAM al servir el archivo al cliente.

## Capacidades

- Descarga de video de TikTok sin marca de agua, incluida conversion a MP3.
- Descarga de video y Reels de Instagram.
- Descarga de video de Facebook en 1080p y 4K, incluidos Reels.
- Descarga de YouTube en MP4 y MP3, incluidos Shorts.
- Rotacion automatica de clientes de YouTube y suplantacion de huella TLS de Chrome para reducir el bloqueo por IP.
- Respaldo mediante extraccion HTML y endpoints de embed si falla la ruta principal.
- Cache en memoria con TTL de 15 minutos para consultas repetidas.
- Proxy de streaming por chunks con consumo de memoria minimo.
- 64 paginas de aterrizaje SEO en 8 idiomas con etiquetas `hreflang`, canonicas dinamicas y deteccion automatica del dominio activo.
- Marcado JSON-LD (`WebApplication`, `HowTo`, `FAQPage`, `BreadcrumbList`), `/sitemap.xml`, `/robots.txt` y manifiesto PWA instalable.
- Endpoint de salud (`/api/v1/health`) pensado para sondas de mantenimiento externas.
- Configuracion por variables de entorno: `SITE_URL`, `NEXT_PUBLIC_BRAND_NAME`, `GOOGLE_SITE_VERIFICATION`, `COOKIES_TXT` y `PROXY_URL`.

## Casos de uso

- Despliegue de un servicio publico de descarga de video: se construye la imagen Docker del repositorio, se publica como Web Service en Render en instancia gratuita y el modelo atiende peticiones de descarga de las cuatro plataformas con un consumo de unos 130 MB de RAM.
- Captura de contenido para redes con marca en un flujo de marketing: la herramienta descarga TikTok sin marca de agua e Instagram Reels, y se integra en un pipeline interno de recopilacion de anuncios y referencias creativas.
- Archivado de material audiovisual propio: se pasa la URL de un video propio de YouTube o Facebook y se obtiene el MP4 en 1080p o 4K o el audio en MP3, con FFmpeg remuxeando en el propio contenedor.
- Construccion de una red de paginas SEO locales: las 64 landings con `hreflang`, canonicas y JSON-LD permiten posicionar busquedas de tipo "descargar video de TikTok sin marca de agua" en 8 mercados sin escribir plantillas a mano, y el dominio se detecta por cabecera.
- Servicio gratuito de mantenimiento permanente: el endpoint `/api/v1/health` se consulta cada 10 minutos desde un cron externo para evitar el apagado por inactividad del plan gratuito de Render.
- Acceso a contenido restringido por region o inicio de sesion: mediante `COOKIES_TXT` con cookies de una cuenta auxiliar y `PROXY_URL` con un proxy HTTP/SOCKS5 rotativo se desbloquean videos de YouTube e Instagram con restricciones.
- Punto de partida para un producto de conversion multimedia: el contenedor expone FastAPI, de modo que los endpoints de extraccion se pueden reutilizar detras de una interfaz propia o de una app movil sin reescribir la logica anti-bloqueo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento aportados por el autor son operativos: unos 130 MB de RAM para el contenedor, menos de 5 ms para extracciones repetidas servidas desde la cache de 15 minutos y un proxy de streaming por chunks con consumo de RAM despreciable.

## Requisitos de hardware

- No aplica VRAM: no hay inferencia de red neuronal; el recurso limitante es memoria RAM y CPU del contenedor.
- Consumo de memoria declarado: aproximadamente 130 MB de RAM para el contenedor unificado en reposo.
- GPU: no requiere GPU en ningun caso; el requisito es conectividad de red saliente y capacidad de CPU para FFmpeg.
- Opcion de despliegue recomendada por el autor: Docker en el plan gratuito de Render, con dominio personalizado y SSL automatico.
- Mantenimiento: sonda periodica al endpoint `/api/v1/health` (cada 10 minutos) para evitar el apagado por inactividad en el plan gratuito.
- Red: el rendimiento real de descarga depende del ancho de banda y del bloqueo por IP de la plataforma de origen; con `PROXY_URL` se puede enrutar trafico por proxy HTTP/SOCKS5 rotativo.
- Latencia y throughput: no disponible de forma cuantificada; solo se documenta el valor de cache de menos de 5 ms.

## Comparativa con modelos similares

No disponible: no se ha proporcionado informacion sobre herramientas comparables. A efectos de categoria, SnapVid pertenece a la familia de frontales autoalojados sobre `yt-dlp` (con `cobalt`, `Stacher` o instancias propias de `yt-dlp` mas web UI) y, frente a modelos de lenguajes, no es comparable en parametros, contexto ni benchmarks.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no tiene parametros, contexto ni cuantizaciones; cualquier evaluacion en esos terminos no aplica.
- No se han publicado licencias ni datos de autor distintos de la licencia MIT del repositorio; no hay informacion sobre los idiomas que procesa el backend aparte de los 8 idiomas de la interfaz.
- La legalidad y los terminos de uso de las plataformas de origen son responsabilidad del operador: TikTok, Instagram, Facebook y YouTube limitan la descarga automatizada de contenido ajeno.
- Riesgo de bloqueo: aunque se usan impersonacion TLS de Chrome, rotacion de clientes de YouTube y proxies, ninguna tecnica elimina los limites de IP, la necesidad de cookies o los cambios de API que pueden romper `yt-dlp` en cualquier momento.
- `COOKIES_TXT` requiere cookies de una cuenta auxiliar; el uso de cuentas reales puede conllevar suspension si se interpreta como automatizacion no autorizada.
- La cache en memoria con TTL de 15 minutos no se comparte entre instancias: en despliegues con varias replicas la tasa de acierto cae y puede devolver enlaces caducados en el extremo del TTL.
- El plan gratuito de Render apaga la instancia por inactividad; sin el cron de mantenimiento el servicio queda no disponible de forma intermitente.
- No hay datos publicados de exactitud de la extraccion, tasa de exito por plataforma ni latencia por peticion; en produccion conviene medir estos indicadores antes de dimensionar el servicio.
- El uso de `PROXY_URL` traslada el trafico a un tercero con implicaciones de privacidad que deben evaluarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mjhtakbir/snapvid
- Panel de despliegue en Render: https://dashboard.render.com
- Servicio de cron para mantener vivo el servicio: https://cron-job.org
