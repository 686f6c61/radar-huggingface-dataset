# eliehabib/cohere-transcribe-2.0-localscribe-pro-trellis

## Resumen
Local Scribe Pro (v2) es un paquete preempaquetado de reconocimiento automatico del habla (ASR) derivado del modelo CohereLabs/cohere-transcribe-2.0, adaptado por eliehabib para su uso en la aplicacion Local Scribe. Se distribuye como un bundle orientado a Apple Silicon con aceleracion Metal, e incluye cabezales de alineamiento temporal a nivel de palabra, lo que permite obtener marcas de tiempo precisas al transcribir audio.

El modelo resuelve el problema de ejecutar transcripcion de voz completamente en local en equipos con chips Apple (M1/M2/M3/M4), sin depender de APIs en la nube. Su tamano de bundle es de 864 MB (0,9 GB en el repositorio), lo que lo hace adecuado para descarga directa en portatiles y sobremesas. Licencia Apache 2.0, sin restricciones de uso comercial.

Es relevante ahora porque consolida un flujo de transcripcion on-device con timing por palabra y formato optimizado, algo poco habitual en bundles derivados de modelos base grandes. No obstante, se trata de un modelo derivado con cero descargas y cero likes en el momento de la consulta, por lo que debe evaluarse con cautela.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de CohereLabs/cohere-transcribe-2.0; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribucion empaquetada en formato binario propio de Local Scribe v2) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Local Scribe v2 (weights.bin, index.json, vocab.json, align/) |

## Arquitectura y entrenamiento
La model card no proporciona informacion sobre la arquitectura interna del modelo base CohereLabs/cohere-transcribe-2.0, ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). El paquete de eliehabib es un bundle derivado: reempaqueta los pesos del modelo base en un formato binario propio de Local Scribe v2 y anade cabezales de alineamiento temporal por palabra (carpeta align/).

El formato resultante esta disenado especificamente para Apple Silicon con Metal, lo que sugiere una conversion orientada a inferencia on-device eficiente. No se documenta en la model card si el ajuste de alineamiento implico reentrenamiento adicional de los pesos de reconocimiento ni que datos se usaron para los cabezales de timing.

## Capacidades
- Reconocimiento automatico del habla (ASR) sobre audio de entrada.
- Alineamiento temporal a nivel de palabra (word-level timing heads), habilitando subtitulos sincronizados y anotacion de audio.
- Ejecucion local on-device en Apple Silicon con aceleracion Metal.
- Distribucion como bundle autocontenido para la aplicacion Local Scribe.
- No se documentan capacidades de traduccion, identificacion de hablantes, vision, tool calling ni razonamiento multi-paso.

## Casos de uso
- Transcripcion de reuniones en local: el modelo convierte audio grabado en texto sin salir del equipo, gracias a su ejecucion on-device en Apple Silicon y su bundle de 864 MB.
- Generacion de subtitulos sincronizados: los cabezales de alineamiento por palabra permiten exportar ficheros SRT/VTT con marcas temporales precisas para videos y podcasts.
- Notas de voz y dictado personal: integracion en la app Local Scribe para convertir notas de audio en texto en portatiles Apple sin conexion.
- Periodismo y documentacion de entrevistas: transcripcion de entrevistas largas localmente, con marcas de tiempo por palabra para localizar citas rapidamente.
- Accesibilidad: generacion de transcripciones y subtitulos para contenido audiovisual dirigido a personas con discapacidad auditiva, ejecutando el modelo en el propio dispositivo del usuario.
- Archivo y busqueda de audio: indexar grabaciones de clase o conferencias con texto y timestamps para permitir busqueda por palabras clave posterior.
- Pipelines de contenido en macOS: automatizar la transcripcion de videos en flujos de edicion en Final Cut o DaVinci con el modelo corriendo localmente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/unified memory estimada: no disponible con precision; el bundle ocupa 864 MB, por lo que la memoria unificada necesaria sera superior para cargar pesos y estado de inferencia (dato exacto no disponible).
- Plataforma objetivo: Apple Silicon con Metal (chips M-series). No se indica soporte para GPU NVIDIA ni AMD.
- Cabe en equipos consumer Apple Silicon: si, por el tamano del bundle (0,9 GB) y la orientacion a Metal; no se especifican los chips minimos concretos.
- Opciones de despliegue: formato propietario Local Scribe v2 (weights.bin, index.json, vocab.json, align/) integrado en la aplicacion Local Scribe; no disponible para vLLM, llama.cpp, Ollama o TGI en el momento de la consulta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Local Scribe Pro (v2) | No disponible | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| CohereLabs/cohere-transcribe-2.0 | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| Whisper (variantes) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa fiable con alternativas como Whisper o modelos ASR on-device.

## Limitaciones y advertencias
- Modelo derivado con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de validacion por terceros.
- No se documentan idiomas soportados; el rendimiento multilingue es incierto.
- No se publican benchmarks (WER, CER, RTF) ni comparativas, lo que impide evaluar calidad objetiva antes de desplegar.
- Restringido de facto a Apple Silicon con Metal; no sirve para servidores Linux o GPUs NVIDIA sin reempaquetado.
- El formato de pesos (Local Scribe v2) no es estandar y depende de la aplicacion Local Scribe; portabilidad limitada.
- Los cabezales de alineamiento por palabra no detallan su precision; podrian derivar en timestamps imprecisos en audio ruidoso.
- Aunque la licencia es Apache 2.0 (uso comercial permitido), el modelo base CohereLabs/cohere-transcribe-2.0 tambien es Apache 2.0, pero conviene verificar terminos adicionales del modelo base antes de produccion.

## Enlaces
- Hugging Face (modelo): https://huggingface.co/eliehabib/cohere-transcribe-2.0-localscribe-pro-trellis
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Aplicacion Local Scribe: https://localscribe.app
