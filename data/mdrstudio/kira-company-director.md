# MDRstudio/kira-company-director

## Resumen

KIRA Company Director (v3.1.1) es una aplicación de escritorio para Windows 10 y Windows 11 (64 bits) desarrollada por MDRstudio, distribuida de forma gratuita a través de la Microsoft Store. No es un modelo de lenguaje en el sentido habitual: el repositorio de Hugging Face actúa como punto de distribución de un paquete de software de 2,7 GB que integra un estudio de emisión multiplataforma, una red de 44 agentes de IA, 9 avatares digitales, transcripción local con Whisper, una suite ofimática y utilidades de producción de vídeo basadas en FFmpeg.

El enfoque declarado por el autor es "local-first": la transcripción de voz, el procesamiento de documentos y el tratamiento de medios se ejecutan en el hardware del usuario sin dependencias obligatorias de la nube. La propuesta de valor es concentrar en un solo equipo la capacidad técnica de una pequeña productora: conmutación multicámara, emisión simultánea por RTMP a hasta cuatro plataformas, generación automática de subtítulos y automatización visual por nodos.

Su relevancia actual radica en el segmento de creadores independientes y periodistas ciudadanos que necesitan flujos de producción y automatización sin suscripciones. La model card no aporta información sobre arquitectura de red neuronal, número de parámetros ni ventana de contexto, por lo que las especificaciones de modelo que siguen se limitan a lo publicado y se marcan como no disponibles los apartados no informados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe arquitectura de red neuronal; el paquete es una aplicación de escritorio con componentes de IA: Whisper para STT y un sistema multiagente propietario) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y georgiano (ka), segun los metadatos del repositorio |
| Licencia | other (la model card la describe como "Proprietary | Free for All") |
| Formato de pesos | No disponible (el repositorio es un paquete de aplicacion, no pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

La documentacion disponible no detalla la arquitectura de los componentes de IA. Los tags del repositorio y la model card indican un sistema **multi-agente jerarquico** con un "Chief Agent" que orquesta 44 agentes autonomas y 9 avatares digitales, ademas de un motor **Whisper** nativo que se ejecuta en CPU para transcripcion y generacion de subtitulos SRT y VTT. Tambien se mencionan modulos de sincronizacion labial neuronal ("Neural Lip-Sync") para presentadores virtuales.

No se publican datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset, ni tecnicas de alineacion como RLHF o DPO. Tampoco se especifica si los agentes se apoyan en modelos locales, en modelos remotos o en una combinacion, ni la dimension de las redes implicadas.

## Capacidades

- Estudio de emision multiplataforma con conmutacion de video entre camaras web, tarjetas de captura, pantalla y ventanas.
- Emision simultanea por RTMP a hasta cuatro plataformas (YouTube, Twitch, Facebook y endpoints personalizados).
- Red de 44 agentes de IA autonomas coordinadas por un agente jefe, mas 9 avatares digitales para presentacion en pantalla.
- Generacion automatica de video narrativo (modulo "Vid-Auto"), sustitucion de rostros por IA y doblaje multilingue de video.
- Transcripcion de voz a texto 100 % offline con Whisper nativo sobre CPU, con exportacion de subtitulos .SRT y .VTT.
- Suite ofimatica integrada: procesador de texto (Docs), hoja de calculo (Sheets), presentaciones (Slides) y herramientas PDF con conversion de PDF a PNG.
- Utilidades de produccion con FFmpeg: compresion acelerada por hardware, corte de video, extraccion de audio e incrustacion de subtitulos.
- Automatizacion visual por nodos, sin necesidad de Zapier ni Make.
- Herramientas de verificacion de hechos ("KIRA Fact-Check") y mapas satelitales 3D para narrativa documental.
- Estudio digital con entorno de produccion virtual y sincronizacion labial neuronal.

## Casos de uso

- **Emision multicamara para creadores solitarios**: conmutar entre camaras web, captura de pantalla y tarjetas de captura, emitiendo a la vez a YouTube, Twitch y Facebook por RTMP sin servicios de pago intermedios.
- **Subtitulado y transcripcion de entrevistas**: generar .SRT y .VTT en local con Whisper sobre CPU, util para periodistas que manejan material sensible y no quieren subirlo a la nube.
- **Postproduccion rapida de clips**: comprimir con aceleracion por hardware, recortar, extraer audio e incrustar subtitulos para publicar cortos en redes sociales sin salir de la aplicacion.
- **Doblaje y localizacion de video**: combinar el doblaje multilingue y la sincronizacion labial neuronal para adaptar piezas a otros idiomas, util en canales con audiencia internacional.
- **Automatizacion de flujos internos**: construir con el lienzo visual de nodos los pipelines de publicacion y notificacion que normalmente requeririan planes de pago de Zapier o Make.
- **Documentales y verificacion de informacion**: usar los mapas satelitales 3D y el espacio de investigacion Fact-Check para contrastar afirmaciones y producir piezas con contexto geografico.
- **Prototipado de presentadores virtuales**: emplear los 9 avatares digitales y el estudio virtual para presentaciones corporativas o formatos informativos automatizados.
- **Produccion de documentos y materiales**: redactar guiones en Docs, planificar calendarios en Sheets y montar presentaciones en Slides dentro del mismo entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad, latencia ni evaluaciones de los componentes de IA.

## Requisitos de hardware

- **Sistema operativo**: Windows 10 (64 bits, version 19041 o superior) o Windows 11; arquitectura x64. No hay version para Linux ni macOS.
- **VRAM estimada**: no disponible. La transcripcion con Whisper se ejecuta en CPU, por lo que no se especifican requisitos de GPU.
- **GPU recomendadas**: no disponible; la model card no detalla aceleracion por GPU para los modulos de IA, aunque la compresion de video con FFmpeg puede aprovechar aceleracion por hardware.
- **Compatibilidad con GPU de consumo**: no disponible de forma explicita.
- **Opciones de despliegue**: aplicacion de escritorio nativa instalada desde la Microsoft Store; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible.
- **Tamano del repositorio**: 2,7 GB.

## Comparativa con modelos similares

No disponible. La ficha corresponde a un paquete de software de escritorio con multiples modulos y no a un modelo de lenguajes comparable con pesos publicados; la informacion proporcionada no incluye alternativas de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Los metadatos declaran dos idiomas (ingles y georgiano), pero la documentacion de los modulos (interfaz, tutoria y articulos) esta en ingles; no se detalla la cobertura real de idiomas de los agentes ni del doblaje.
- La licencia figura como "other" en Hugging Face y como "Proprietary | Free for All" en la model card: es gratuito, pero el codigo no es abierto y no se permite la redistribucion ni la modificacion. Las condiciones exactas deben consultarse en la Microsoft Store antes de un uso comercial o de integracion en productos propios.
- La application es exclusiva para Windows x64; no hay hoja de ruta publicada para Linux, macOS o ARM.
- Los agentes dependen de componentes propietarios cuyo modelo subyacente no se divulga, lo que impide auditar la generacion de contenido y evaluar el riesgo de alucinacion.
- Los modulos de sustitucion de rostros, avatares y sincronizacion labial plantean consideraciones de consentimiento, derechos de imagen y posibles usos de suplantacion; no se documentan controles ni salvaguardas.
- El repositorio muestra 0 descargas y 1 like, con fecha de creacion en octubre de 2026 y actualizacion en diciembre de 2026: el proyecto es muy reciente y no existen evidencias publicas de uso en produccion a gran escala.
- La emision por RTMP a YouTube, Twitch y Facebook requiere cuentas y claves propias del usuario; la ausencia de dependencias de nube no elimina las politicas de cada plataforma.
- No se documentan requisitos minimos de RAM, CPU, disco ni GPU mas alla del sistema operativo y la arquitectura, lo que dificulta dimensionar equipos para los modulos de video y avatares.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/MDRstudio/kira-company-director
- Listado en Microsoft Store: https://apps.microsoft.com/detail/9N2DR3G0JW0Z
- Sitio web oficial: https://kiracompanydirector.vercel.app/
- Documentacion: https://kiracompanydirector.vercel.app/#docs
- Articulo de blog: https://kiracompanydirector.blogspot.com/2026/10/the-media-company-is-now-one-person-for.html
- Lista de reproduccion de YouTube (masterclass en 11 partes): https://youtube.com/playlist?list=PLMZoucptteXw
- Apoyo al proyecto: https://kiracompanydirector.vercel.app/#support
