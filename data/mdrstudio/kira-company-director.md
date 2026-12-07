# MDRstudio/kira-company-director

## Resumen

KIRA Company Director es una aplicacion de escritorio para Windows, no un modelo de lenguaje en el sentido estricto del termino. El repositorio de Hugging Face, publicado por MDRstudio, actua como escaparate y punto de distribucion de un paquete de software propietario que integra un motor de reconocimiento de voz basado en Whisper, un sistema multiagente con 44 agentes autonomos y 9 avatares digitales, herramientas de emision RTMP multipantalla y una suite ofimatica completa. El peso del repositorio (2,7 GB) corresponde a los binarios y recursos de la aplicacion, no a pesos de un modelo neuronal entrenado por el autor.

La propuesta del producto es ofrecer a creadores independientes y periodistas ciudadanos una estacion de trabajo de produccion audiovisual y emision que funcione de forma local y privada, sin suscripciones ni dependencias obligatorias de la nube. El componente de IA relevante es el motor Whisper que se ejecuta en CPU para transcripcion y generacion de subtitulos en formato SRT y VTT, junto con la capa de orquestacion multiagente que coordina tareas de automatizacion dentro de la aplicacion.

Es importante subrayar que no se publican especificaciones de un modelo propio: no hay parametros, contexto, dataset de entrenamiento ni benchmarks en la informacion disponible. La ficha que sigue documenta lo que el autor declara en la model card y en los enlaces asociados, marcando explicitamente como "no disponible" todo aquello que no se puede verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicacion de escritorio Windows (x64) con motor STT Whisper integrado y orquestacion multiagente; no se especifica arquitectura de modelo propio |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) y georgiano (ka) segun los metadatos; la interfaz y la documentacion estan en ingles |
| Licencia | other (propietaria, gratuita para todos los usuarios segun la model card) |
| Formato de pesos | no disponible (el repositorio contiene binarios de la aplicacion, 2,7 GB) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de un modelo entrenado por MDRstudio. La model card describe un producto de software con varios modulos: un motor Whisper nativo que se ejecuta localmente en CPU para transcripcion y subtitulado, una red jerarquica de 44 agentes autonomos coordinados por un agente jefe, 9 avatares digitales para presentaciones en pantalla y un sistema de automatizacion visual basado en nodos. No se detalla que modelos subyacentes alimentan esos agentes, ni si se trata de modelos locales, remotos o una combinacion.

Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion como RLHF o DPO. Las unicas innovaciones tecnicas declaradas son de naturaleza de ingenieria de producto: transcripcion 100% offline en CPU, emision simultanea RTMP a hasta cuatro plataformas, conmutacion de video multicamara por hardware y utilidades de medios aceleradas por FFmpeg.

## Capacidades

- Transcripcion de voz a texto offline mediante Whisper en CPU, con generacion de subtitulos en SRT y VTT y transcripciones completas sin conexion.
- Orquestacion de 44 agentes de IA autonomos en una red jerarquica dirigida por un agente jefe.
- 9 avatares digitales para presentaciones en pantalla.
- Narracion automatica de video (Vid-Auto), reemplazo facial por IA y doblaje multilingue de video.
- Emision en directo simultanea por RTMP a hasta cuatro plataformas (YouTube, Twitch, Facebook y endpoints personalizados).
- Conmutacion de video multicamara: webcams, tarjetas capturadoras, pantalla y ventanas.
- Suite ofimatica integrada: procesador de textos, hoja de calculo, creador de presentaciones y visor y conversor PDF a PNG.
- Utilidades de medios con FFmpeg: compresion de video acelerada por hardware, corte de video, extraccion de audio y quemado de subtitulos.
- Automatizacion visual mediante lienzo de nodos, sin dependencia de Zapier o Make.
- Herramientas de verificacion de hechos y mapas satelitales 3D interactivos con navegacion celeste.
- Soporte de tool calling y function calling: no disponible.
- Capacidades multilingues del motor de IA: no disponible mas alla de los idiomas declarados en los metadatos (ingles y georgiano).

## Casos de uso

- Emision en directo multicanal para creadores independientes: la aplicacion permite conmutar entre varias camaras y fuentes de pantalla y emitir simultaneamente a cuatro plataformas RTMP, lo que sustituye a un conjunto de herramientas de emision de pago para un creador individual.
- Subtitulado y transcripcion de entrevistas o ruedas de prensa: el motor Whisper local genera archivos SRT y VTT sin enviar el audio a servicios externos, lo que resulta adecuado para periodismo con material sensible o bajo restricciones de confidencialidad.
- Produccion de documentales y reportajes: las herramientas de verificacion de hechos, los mapas satelitales 3D y la narracion automatica de video permiten montar piezas informativas con apoyo visual sin salir de la aplicacion.
- Doblaje y localizacion de video: el doblador multilingue y el reemplazo facial por IA facilitan adaptar contenido grabado a otras lenguas o presentadores, util para medios que publican en varios idiomas.
- Automatizacion de flujos de publicacion: el lienzo de nodos permite encadenar tareas locales (por ejemplo, transcribir, generar subtitulos, comprimir y publicar) sin contratar plataformas de automatizacion externas.
- Edicion y empaquetado de medios para redes: el compresor acelerado por hardware, el cortador de video y el quemado de subtitulos cubren el flujo final de preparacion de clips para su distribucion.
- Trabajo ofimatico integrado en la produccion: la suite de documentos, hojas de calculo y presentaciones permite redactar guiones, presupuestos o dosieres dentro del mismo entorno donde se produce el contenido audiovisual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Sistema operativo: Windows 10 de 64 bits (version 19041 o superior) o Windows 11; arquitectura x64.
- VRAM estimada para inferencia: no disponible; el motor Whisper declarado se ejecuta en CPU, por lo que no se especifica requisito de GPU para transcripcion.
- GPU recomendadas: no disponible; la model card no detalla requisitos de GPU para la conmutacion de video, la compresion acelerada por hardware ni los agentes de IA.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: aplicacion de escritorio distribuida a traves de Microsoft Store; no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no se publican pesos de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. KIRA Company Director no es un modelo de lenguaje publicable en terminos de parametros, contexto o licencia de pesos, sino una aplicacion de escritorio propietaria; no se han identificado en la informacion proporcionada alternativas comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- No se publican pesos de modelo ni especificaciones tecnicas de la IA subyacente; la evaluacion independiente del rendimiento del motor de agentes no es posible con la informacion disponible.
- La licencia figura como "other" y la model card la describe como propietaria y gratuita para todos; conviene revisar los terminos exactos en la Microsoft Store antes de un uso comercial o de redistribucion.
- El producto esta limitado a Windows 10 y 11 de 64 bits; no hay version para macOS, Linux ni ARM.
- Los idiomas declarados en los metadatos son ingles y georgiano; el soporte real de otros idiomas en la interfaz, la transcripcion o los agentes no esta documentado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy baja y poca validacion por parte de la comunidad.
- Las afirmaciones de la model card (44 agentes, 9 avatares, verificacion de hechos) no van acompanadas de documentacion tecnica, demos reproducibles ni metricas; deben tratarse como declaraciones del autor.
- Riesgo de alucinacion y sesgos: no evaluable sin acceso a los modelos subyacentes ni a datos de evaluacion.
- Dependencia de componentes de terceros (Whisper, FFmpeg) cuyas versiones y condiciones de licencia no se detallan.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MDRstudio/kira-company-director
- Listado en Microsoft Store: https://apps.microsoft.com/detail/9N2DR3G0JW0Z
- Repositorio de escaparate en GitHub: https://github.com/mdrstudiogroup-ai/kira-company-director
- Lista de reproduccion de la clase magistral en YouTube: https://youtube.com/playlist?list=PLMZoucptteXw
- Articulo en DEV.to: https://dev.to/mdr_studio_4d9a19a78abe01/kira-masterclass-complete-11-part-video-guide-to-the-sovereign-ai-media-studio-p9l
- Sitio web oficial: https://kiracompanydirector.netlify.app/
- Pagina de apoyo al proyecto: https://kiracompanydirector.netlify.app/#support
