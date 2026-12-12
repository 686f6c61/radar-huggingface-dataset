# Admitdisha/voicelab

## Resumen

VoiceLab es un proyecto de estudio de voz open source que se distribuye como aplicación autoalojada, no como un modelo único. El repositorio de Hugging Face bajo el identificador Admitdisha/voicelab no contiene pesos de un modelo propio: es un paquete de orquestación que integra varios modelos de terceros (Coqui XTTS-v2 para síntesis y clonación de voz, faster-whisper para transcripción, FreeVC para cambio de voz, Demucs para separación de fuentes, AudioLDM para efectos de sonido y MusicGen para música) detrás de una interfaz web local en el puerto 8000.

El problema que aborda es la dependencia de servicios comerciales de voz (tipo ElevenLabs) con claves de API y suscripciones: VoiceLab ejecuta todo en local o en una instancia gratuita de Oracle Cloud, sin enviar datos a terceros. Incluye además un agente automático que encadena generación de guion con un LLM externo, voz sintetizada, montaje con clips de Pexels y subida a YouTube mediante la API de Google.

La relevancia es la de un agregador práctico de la pila de modelos de audio abiertos, con instrucciones de despliegue concretas (script cloud-init para Ampere A1 de Oracle, requisitos de GPU de 6 GB o más, 16 GB de RAM recomendados). No aporta arquitectura propia ni pesos entrenados por el autor; la model card está redactada en hindi romanizado y no declara licencia, idiomas ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (proyecto de orquestación; no define arquitectura propia) |
| Parametros totales | No disponible (depende de cada modelo integrado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los modelos subyacentes gestionan sus propios formatos) |
| Idiomas soportados | 17 idiomas en TTS (incluido hindi) y 99 idiomas en transcripción, según la model card |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio no publica pesos; descarga modelos de terceros en el primer uso) |

## Arquitectura y entrenamiento

VoiceLab no entrena ningún modelo. Es una aplicación Python (compatible con Python 3.10 a 3.13 y ffmpeg) que actúa como capa de servicio sobre modelos preentrenados de la comunidad. La cadena de componentes declarada es: Coqui XTTS-v2 para text-to-speech y clonación de voz a partir de 10 segundos a 2 minutos de audio de referencia; faster-whisper (implementación optimizada de Whisper) para speech-to-text y generación de subtítulos SRT; FreeVC para conversión de voz speech-to-speech; Demucs (variante htdemucs) para aislar voz y eliminar música o ruido; AudioLDM para efectos de sonido a partir de texto; y MusicGen para generación musical, con la variante facebook/musicgen-medium configurable mediante la variable de entorno VOICELAB_MUSIC_MODEL.

La función de doblaje combina Whisper, Argos Translate, XTTS-v2 y Demucs en un pipeline secuencial: transcribir, traducir, resintetizar con la voz original y separar fuentes. El agente de vídeo automático delega la escritura del guion en un LLM externo compatible con la API de OpenAI (Google AI Studio por defecto, con soporte para Groq u Ollama), obtiene clips de stock de Pexels y publica en YouTube vía OAuth 2.0. No se documentan datos de entrenamiento, RLHF ni innovaciones de decodificación propias; la única optimización relevante es la detección automática de GPU NVIDIA para acelerar la inferencia.

## Capacidades

- Síntesis de voz (text-to-speech) en 17 idiomas, incluido hindi, mediante Coqui XTTS-v2.
- Clonación de voz a partir de grabaciones de 10 segundos a 2 minutos.
- Transcripción de audio a texto y generación de subtítulos SRT en 99 idiomas con faster-whisper.
- Cambio de voz speech-to-speech con FreeVC.
- Doblaje de vídeo o audio: traducción y resíntesis manteniendo el timbre de la voz original.
- Aislamiento de voz y eliminación de ruido o música con Demucs (htdemucs).
- Generación de efectos de sonido a partir de texto con AudioLDM.
- Generación de música a partir de texto con MusicGen.
- Agente automático de vídeo: guion con LLM externo, voz en off, montaje con clips de stock y subida a YouTube con etiqueta de contenido sintético.
- Automatización programada mediante peticiones POST a /api/studio con autenticación Bearer (compatible con cron-job.org).
- Interfaz web local en http://localhost:8000 y despliegue como sitio público con TLS automático vía sslip.io.

## Casos de uso

- Doblaje de contenido audiovisual a otros idiomas: el pipeline Whisper + Argos Translate + XTTS-v2 + Demucs permite traducir un vídeo y resintetizar la locución conservando el timbre del hablante original, útil para creadores que quieren publicar en varios mercados sin estudio de doblaje.
- Producción de voz en off para vídeos cortos: XTTS-v2 genera narración en 17 idiomas a partir de un guion de texto y una muestra de voz, lo que permite mantener una voz de marca consistente en series de contenido.
- Subtitulado automático de archivos multimedia: faster-whisper transcribe y exporta SRT en 99 idiomas, adecuado para accesibilidad y para cumplir requisitos de subtítulos en plataformas.
- Limpieza de audio para pódcast y entrevistas: Demucs separa la voz de la música de fondo o del ruido ambiente, mejorando la inteligibilidad antes de publicar o de reutilizar el audio.
- Creación de bancos de voces sintéticas para prototipado: la clonación con muestras cortas permite generar locuciones de prueba en fases de diseño de producto sin contratar actores de voz.
- Generación de música y efectos para maquetas: MusicGen y AudioLDM producen pistas y efectos a partir de descripciones textuales, útiles para prototipos de vídeo, juegos o presentaciones internas.
- Automatización de canales de YouTube: el agente encadena tema, guion, voz, montaje y subida; con una tarea programada diaria en cron-job.org se puede mantener una cadencia de publicación sin intervención manual.
- Despliegue en infraestructura gratuita: el script cloud-init para Oracle Cloud Ampere A1 (4 OCPU, 24 GB de memoria) permite tener una instancia Always Free sirviendo la aplicación con HTTPS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con 6 GB o más de VRAM para acelerar todos los componentes; la aplicación detecta la GPU automáticamente.
- Funcionamiento solo con CPU posible, con latencias de varios segundos por línea de TTS y de varios minutos para música, efectos de sonido o doblaje.
- RAM recomendada: mínimo 16 GB.
- Almacenamiento: la instalación inicial ocupa aproximadamente 5 a 8 GB; cada modelo adicional se descarga en el primer uso y después opera sin conexión.
- Despliegue en la nube: instancia Ampere A1.Flex de Oracle Cloud (4 OCPU, 24 GB de memoria, volumen de arranque de 100 GB, hasta 200 GB gratuitos), con Ubuntu 24.04.
- Opciones de servicio: aplicación web propia en el puerto 8000 (host y puerto configurables con PORT y HOST); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no se sirve un LLM propio.
- El agente de vídeo requiere un LLM externo accesible por API compatible con OpenAI (Google AI Studio, Groq u Ollama).
- Latencia y throughput concretos: no disponibles.

## Comparativa con modelos similares

| Proyecto | Enfoque | Modelos integrados | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| VoiceLab | Suite de estudio de voz autoalojada | XTTS-v2, faster-whisper, FreeVC, Demucs, AudioLDM, MusicGen | 17 en TTS, 99 en ASR | No disponible | Local o Oracle Cloud gratuito |
| Coqui XTTS-v2 | Modelo TTS y clonación | Propio | 17 | Coqui Public Model License (no comercial) | Local, Python |
| ElevenLabs | Servicio comercial de voz | Propietario | Múltiples | Propietaria, suscripción | API en la nube |
| OpenVoice / otros clonadores abiertos | Clonación de voz | Propio | Variable | Variable según proyecto | Local |

La comparación directa no es homogénea: VoiceLab es un integrador, mientras que XTTS-v2 o ElevenLabs son motores de voz. La ventaja de VoiceLab es la ausencia de claves de API y de coste por uso; su desventaja es que hereda las limitaciones y licencias de cada modelo subyacente.

## Limitaciones y advertencias

- El repositorio no declara licencia en los metadatos de Hugging Face; antes de un uso comercial hay que verificar la licencia de cada modelo integrado, en particular la de Coqui XTTS-v2, que restringe el uso comercial.
- La model card está en hindi romanizado y no incluye información técnica verificable sobre arquitectura, pesos ni evaluación.
- La clonación de voz plantea riesgos de suplantación y fraude; es necesario contar con consentimiento explícito de la persona cuya voz se clona y cumplir la normativa aplicable sobre deepfakes y contenido sintético.
- Riesgo de alucinación en la transcripción de Whisper en audio con ruido, acentos marcados o solapamiento de hablantes, y errores de traducción en Argos Translate que se propagan al doblaje.
- Las subidas a YouTube mediante proyectos de API no verificados quedan en privado hasta superar la auditoría de Google; además, las aplicaciones OAuth en modo Testing exigen reconexión cada 7 días y existe una cuota diaria de subidas.
- La calidad de la síntesis y de la clonación depende de la duración y limpieza de la muestra de referencia; con menos de 10 segundos o con ruido de fondo el resultado se degrada.
- En CPU, los tiempos de generación de música, efectos y doblaje pueden ser de varios minutos por petición, lo que limita su uso interactivo.
- La aplicación expone un servidor web con autenticación por contraseña única (VOICELAB_PASSWORD); una contraseña débil o un puerto mal configurado expone el servicio si se publica en internet.
- No hay datos publicados de benchmarks, latencia ni throughput que permitan estimar capacidad en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Admitdisha/voicelab
- Coqui XTTS-v2 (modelo TTS y clonación): no se proporciona enlace en la información disponible
- faster-whisper (transcripción): no se proporciona enlace en la información disponible
- FreeVC (cambio de voz): no se proporciona enlace en la información disponible
- Demucs (separación de fuentes): no se proporciona enlace en la información disponible
- AudioLDM (efectos de sonido): no se proporciona enlace en la información disponible
- MusicGen (generación musical): no se proporciona enlace en la información disponible
- Google AI Studio (clave de LLM gratuita): https://aistudio.google.com
- Pexels API (clips de stock): https://www.pexels.com/api
- Google Cloud Console (API de YouTube): https://console.cloud.google.com
- Oracle Cloud Free Tier: https://www.oracle.com/cloud/free
- cron-job.org (automatización programada): https://cron-job.org
