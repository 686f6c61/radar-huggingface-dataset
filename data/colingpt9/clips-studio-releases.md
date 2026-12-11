# ColinGPT9/clips-studio-releases

## Resumen

Clips Kitty (anteriormente Clips Studio) es una aplicacion de escritorio de codigo abierto para Windows que automatiza el recorte de clips a partir de emisiones de Twitch, Kick y YouTube. El repositorio `ColinGPT9/clips-studio-releases` no contiene un modelo de IA: es el canal de distribucion del instalador de la aplicacion, alojado en Hugging Face porque los assets de release de GitHub tienen un limite de 2 GiB y el payload ronda los 215 GB de contenido empaquetado en artefactos comprimidos (107,6 GB de tamano de repositorio).

La aplicacion integra un pipeline completo que combina transcripcion automatica, un modelo de lenguaje ejecutado localmente mediante Ollama, seguimiento de sujeto para reencuadre vertical y un editor manual de correccion. Todo el procesamiento ocurre en la maquina del usuario: ni el video, ni la transcripcion, ni las inferencias del modelo de lenguaje salen del equipo. Esta ficha documenta el repositorio de distribucion y el producto que contiene, no un modelo de pesos publicados.

Es relevante ahora porque ejemplifica un patron creciente de distribucion de software de IA en Hugging Face como CDN de payloads binarios, y porque muestra una arquitectura de inferencia 100 % local para tareas de edicion de video asistida por LLM, un caso de uso con requisitos de privacidad estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplicable: repositorio de distribucion de software, no un modelo |
| Parametros totales | No disponible (el modelo de lenguaje se descarga aparte en el primer arranque) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (gestionados por el runtime Ollama) |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 (componentes empaquetados conservan sus propias licencias, ver NOTICE) |
| Formato de pesos | No aplicable; artefactos: `.nsis.7z`, `.zip`, `latest.yml` |
| Tamano del repositorio | 107,6 GB |
| Plataforma | Windows x64 |
| Componentes empaquetados | Aplicacion, motor Python, FFmpeg, runtime Ollama, pesos de seguimiento y transcripcion |

## Arquitectura y entrenamiento

No se trata de un modelo entrenado, por lo que no existen datos de entrenamiento, tokens procesados ni fases de RLHF o DPO que documentar. El repositorio contiene exclusivamente artefactos de instalacion: un paquete NSIS comprimido en 7z que descarga el instalador web, un fichero `latest.yml` con version y hash SHA512 para el actualizador interno, y una alternativa offline en ZIP que se ejecuta sin instalador.

La arquitectura del producto es un pipeline local por etapas: descarga del video de origen, transcripcion con pesos incluidos en el instalador, seleccion de momentos mediante un modelo de lenguaje servido por el runtime Ollama embebido, reencuadre vertical con seguimiento de sujeto, generacion de subtitulos y titulos, y una interfaz de edicion para correccion manual. La unica pieza que no viaja en el instalador es el modelo de lenguaje, que se obtiene en el primer arranque por motivos de licenciamiento: sus terminos vinculan a quien lo descarga, no son transferibles dentro de un paquete binario.

## Capacidades

- Deteccion automatica de momentos destacados en directos y videos largos de Twitch, Kick y YouTube.
- Reencuadre automatico a formato vertical con seguimiento de sujeto para publicacion en redes.
- Transcripcion automatica del audio y generacion de subtitulos incrustados.
- Generacion de titulos y textos descriptivos para los clips.
- Editor integrado para corregir recortes, subtitulos y titulos producidos por el pipeline.
- Procesamiento completamente offline una vez descargado el modelo de lenguaje: sin subida de video, audio ni transcripciones.
- Actualizacion automatica mediante el fichero `latest.yml` con verificacion SHA512.
- Distribucion alternativa via Microsoft Store con firma de Microsoft, o instalador web de aproximadamente 1 MB.

## Casos de uso

- Creacion de contenido para redes a partir de directos: un streamer pega la URL de su emision en Twitch o Kick y obtiene clips verticales con subtitulos listos para publicar, sin subir el material a servicios de terceros.
- Edicion de clips en entornos con requisitos de confidencialidad: al ejecutarse integramente en local, es apto para material bajo embargo o con derechos que impiden su procesamiento en la nube.
- Produccion de resumenes de sesiones largas: la deteccion de momentos combinada con la transcripcion permite extraer fragmentos relevantes de emisiones de varias horas.
- Flujos de trabajo para equipos de community management: el editor permite que una persona distinta de la que genero el clip ajuste encuadre y textos antes de la publicacion.
- Despliegue en equipos sin conectividad estable: la variante ZIP offline evita depender de descargas en el primer uso, salvo la del modelo de lenguaje.
- Evaluacion de pipelines locales de IA para video: sirve como referencia de integracion de FFmpeg, Ollama y modelos de vision en una aplicacion de escritorio empaquetada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: Windows x64 (unica plataforma soportada).
- Espacio en disco: el payload ronda los 215 GB de contenido empaquetado en artefactos que suman 107,6 GB en el repositorio; el instalador web descarga ese volumen, por lo que se recomienda reservar espacio equivalente mas margen para el modelo de lenguaje y los archivos temporales de video.
- VRAM: no disponible. Depende del modelo de lenguaje que se descargue en el primer arranque y del runtime Ollama; no se especifican minimos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: aplicacion de escritorio nativa, instalador web NSIS, paquete ZIP portable, Microsoft Store y contenedor Docker para el motor Python en tareas de desarrollo (documentado en el repositorio de GitHub).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Producto | Tipo | Ejecucion | Licencia | Distribucion |
|---|---|---|---|---|
| Clips Kitty | Aplicacion de recorte de video con IA | Local en Windows | AGPL-3.0 | Microsoft Store, instalador web, ZIP, Hugging Face como CDN |
| Opus Clip | Servicio SaaS de recorte de video | Nube | Propietaria | Web |
| Descript | Editor de video con transcripcion | Nube y escritorio | Propietaria | Descarga directa |
| Whisper (referencia) | Modelo de transcripcion | Local o nube | MIT | Hugging Face, GitHub |

La comparacion con servicios SaaS es estructural: Clips Kitty prioriza privacidad y coste cero de inferencia a cambio de exigir hardware local y descargas de gran volumen.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: descargar los ficheros directamente no produce ningun resultado utilizable. Debe usarse el instalador o el paquete ZIP.
- Solo disponible para Windows x64; no hay builds para macOS ni Linux.
- El modelo de lenguaje no se incluye en el instalador y se descarga en el primer arranque, lo que requiere conectividad inicial y aceptacion de la licencia correspondiente.
- El volumen de descarga (del orden de 107,6 GB en artefactos) puede ser prohibitivo en conexiones limitadas.
- La licencia AGPL-3.0 impone obligaciones de publicacion del codigo fuente a quien modifique y distribuya la aplicacion, o la ofrezca como servicio en red.
- Los componentes empaquetados (FFmpeg, Ollama, pesos de seguimiento y transcripcion) conservan sus propias licencias; es necesario revisar el fichero NOTICE antes de un uso comercial.
- La calidad de la deteccion de momentos y del reencuadre depende de los modelos subyacentes; no se han publicado metricas objetivas de precision.
- Riesgo de alucinacion en los titulos y textos generados por el modelo de lenguaje, que deben revisarse antes de publicar.
- Sin datos publicados sobre sesgos, idiomas soportados ni rendimiento medido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ColinGPT9/clips-studio-releases
- Codigo fuente en GitHub: https://github.com/ColinGPT9/clips-studio
- Documentacion de arquitectura: https://github.com/ColinGPT9/clips-studio/blob/main/ARCHITECTURE.md
- Guia de contribucion: https://github.com/ColinGPT9/clips-studio/blob/main/CONTRIBUTING.md
- Imagen de contenedor del motor: https://github.com/ColinGPT9/clips-studio/blob/main/docs/DOCKER.md
- Aviso de licencias de componentes: https://github.com/ColinGPT9/clips-studio/blob/main/NOTICE
- Ultima release: https://github.com/ColinGPT9/clips-studio/releases/latest
- Microsoft Store: https://apps.microsoft.com/detail/9NB6XT7DSQZZ
- Sitio web: https://colingpt9.github.io/clips-studio/
- Space en Hugging Face: https://huggingface.co/spaces/ColinGPT9/Clips-Studio
