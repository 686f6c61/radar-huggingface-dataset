# gnani/prisma-v3

## Resumen

`gnani/prisma-v3` es un adaptador de Hugging Face Transformers para Prisma v3.0, el sistema de reconocimiento automatico del habla (ASR/STT) de Gnani.ai orientado a lenguas de la India. No es un modelo con pesos descargables: el repositorio actua como envoltorio de la API remota de Gnani, de modo que la inferencia se ejecuta en los servidores del proveedor y el usuario solo necesita una clave de API (`GNANI_API_KEY`) y el SDK `gnani-vachana` (>= 0.7.7, importable como `gnani`).

El valor diferencial esta en la cobertura linguistica (hindi, ingles, tamil, telugu, kannada, malayalam, marathi, bengali, gujarati y punyabi, con codigos BCP-47) y en las capacidades de la version 3.0: deteccion automatica de idioma (`indic-auto`), salida con mezcla de idiomas (`codemix`), transliteracion, pistas de contexto (keyterms, topic, nombres de hablantes) y streaming en tiempo real por WebSocket con deteccion de actividad de voz (VAD), ademas de la modalidad REST por lotes.

Es relevante para equipos que construyen transcripcion de audio en produccion para el mercado indio (call centers, telefonia, campo) sin querer desplegar infraestructura de GPU propia, a cambio de depender de un servicio externo de pago por uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (servicio ASR remoto; el repositorio es un adaptador de Transformers sobre la API Prisma v3.0) |
| Parametros totales | No disponible (no se distribuyen pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (ventana de audio sujeta a los limites del servicio; no documentada en la informacion disponible) |
| Tipos de cuantizacion | No aplica (inferencia gestionada en servidor) |
| Idiomas soportados | hi, en, ta, te, kn, ml, mr, bn, gu, pa (10 idiomas; codigos BCP-47 como `hi-IN`, `en-IN`, `ta-IN`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no se envian pesos; solo codigo adaptador con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo neuronal entrenado publicamente, sino un envoltorio que expone la API de Gnani Vachana mediante `transformers.pipeline("automatic-speech-recognition", model="gnani/gnani", trust_remote_code=True)`. Por debajo, el SDK `gnani-vachana` (>= 0.7.7) gestiona la autenticacion y el transporte hacia dos endpoints: REST (`POST /stt/v3`) para ficheros o buffers y WebSocket (`wss://api.vachana.ai/stt/v3/stream`) para streaming en tiempo real con VAD.

La version seleccionable es `prisma-v2.5` (predeterminada) o `prisma-v3.0`. La v3.0 anade deteccion automatica de idioma multilingue (`indic-auto`), salida `codemix`, transliteracion (solo REST y tiempo real) y pistas de contexto como keyterms, topic y nombres de hablantes (en lote, todas excepto `previous_text`). No se publican datos sobre arquitectura interna, numero de parametros, volumen de tokens de entrenamiento, composicion del dataset ni si se empleo RLHF o ajuste por preferencias.

## Capacidades

- Transcripcion de voz a texto en 10 idiomas de la India mas ingles, con seleccion de locale BCP-47 (`hi-IN`, `en-IN`, `ta-IN`, etc.).
- Deteccion automatica de idioma en modo multilingue (`indic-auto`, exclusivo de Prisma v3.0).
- Salida con mezcla de idiomas (`codemix`) y transliteracion (REST y tiempo real).
- Pistas de contexto para mejorar el reconocimiento: keyterms, topic y nombres de hablantes.
- Streaming en tiempo real por WebSocket con VAD para baja latencia.
- Transcripcion por lotes (REST) de ficheros o buffers de audio.
- Formatos de salida `verbatim` y `formatted`.
- Integracion directa con el pipeline `automatic-speech-recognition` de Hugging Face Transformers.
- No se documentan capacidades de generacion de texto, vision, tool calling ni agentes: el modelo es exclusivamente ASR.

## Casos de uso

- Atencion al cliente en call centers: transcripcion en tiempo real de llamadas en hindi, tamil, telugu o ingles indio mediante WebSocket con VAD, lo que permite alimentar sistemas de analitica de conversaciones y control de calidad sin desplegar GPUs.
- Telefonia y grabaciones de campo: el modo REST por lotes procesa audio telefónico y grabaciones con ruido (el autor afirma que la ventaja en WER aumenta en audio ruidoso), adecuado para digitalizar entrevistas o registros de campo.
- Subtitulado y actas de reuniones multilingues: la deteccion automatica de idioma (`indic-auto`) y la salida `codemix` permiten transcribir reuniones donde los hablantes alternan hindi e ingles sin configurar el idioma manualmente.
- Asistentes de voz para aplicaciones indias: el streaming de baja latencia con VAD encaja en pipelines de voz a texto para IVR, kioscos o apps moviles dirigidas a usuarios en lenguas regionales.
- Enriquecimiento de transcripciones con contexto: el uso de keyterms, topic y nombres de hablantes mejora la precision en dominios especificos (terminologia medica, nombres propios, jerga) sin reentrenar el modelo.
- Busqueda y analitica sobre archivos de audio: transcripcion por lotes con salida `formatted` para indexar contenido y construir buscadores o resumentes sobre grandes volumenes de grabaciones.
- Normalizacion de texto para pipelines posteriores: la transliteracion (REST y tiempo real) permite convertir texto entre sistemas de escritura antes de pasarlo a motores de traduccion o analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que Prisma obtiene un Word Error Rate inferior a alternativas lideres en benchmarks de lenguas indicas, con una brecha mayor en audio ruidoso (grabaciones de call center, entornos de campo y telefonia), pero no se proporcionan cifras concretas, datasets de evaluacion ni comparaciones numericas.

## Requisitos de hardware

- No requiere GPU local: la inferencia se ejecuta en los servidores de Gnani; el cliente solo necesita conectividad de red y una clave de API.
- No hay requisitos de VRAM ni de cuantizacion, ya que no se distribuyen pesos.
- Cualquier maquina con Python y el SDK `gnani-vachana` (>= 0.7.7) puede actuar como cliente, incluidos portatiles sin GPU.
- Opciones de despliegue: `transformers.pipeline` con `trust_remote_code=True`; transporte REST (`POST /stt/v3`) o WebSocket (`wss://api.vachana.ai/stt/v3/stream`). No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor recomienda el modo WebSocket para la latencia mas baja.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gnani/prisma-v3 | No disponible (servicio remoto) | No disponible | Sin cifras publicadas; el autor afirma menor WER en lenguas indicas | Apache 2.0 (adaptador) | API hospedada con clave |
| Whisper (OpenAI) | No disponible en esta ficha | No disponible | No comparado en la informacion | No disponible en esta ficha | Pesos descargables |
| Modelos ASR indicos autoalojados | No disponible en esta ficha | No disponible | No comparado en la informacion | No disponible en esta ficha | Pesos descargables |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica rigurosa; la unica comparacion cualitativa es la afirmacion del autor sobre el WER en benchmarks indicos.

## Limitaciones y advertencias

- Dependencia de servicio externo: sin conexion a los servidores de Gnani y sin `GNANI_API_KEY` el modelo no funciona; no hay pesos para ejecucion local u offline.
- Coste y cuotas: el uso esta sujeto a las condiciones comerciales de la API de Gnani, no detalladas en la model card.
- Privacidad: el audio se envia a servidores de terceros; hay que evaluar el cumplimiento normativo antes de usarlo con datos sensibles.
- Licencia: el adaptador es Apache 2.0, pero el uso del servicio subyacente se rige por los terminos de Gnani, no por la licencia del repositorio.
- Idiomas: la cobertura se limita a los 10 idiomas listados; no se documenta soporte para otras lenguas.
- Riesgo de alucinacion y errores de transcripcion: como todo ASR, puede producir palabras inexistentes o incorrectas, especialmente con ruido, acentos o terminologia especializada; no se publican tasas de error.
- Sin datos de arquitectura ni entrenamiento: no es posible auditar sesgos, composicion del dataset ni comportamiento fuera de dominio.
- Repositorio con muy poca traccion (23 descargas, 1 like en el momento de la consulta) y fechas de creacion y actualizacion poco habituales; conviene verificar la vigencia del SDK y de los endpoints antes de integrarlo.
- La model card no especifica limites de tamano o formato de audio; remite a la documentacion externa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gnani/prisma-v3
- Web de Gnani.ai: https://gnani.ai/
- Consola de APIs: https://app.gnani.ai/voice
- Documentacion de la API: https://docs.gnani.ai/
- Vision general de STT: https://docs.gnani.ai/api/STT/overview
- STT REST: https://docs.gnani.ai/api/STT/speech-to-text
- STT Realtime WebSocket: https://docs.gnani.ai/api/STT/stt-websocket
- SDK gnani-vachana en PyPI: https://pypi.org/project/gnani-vachana/
- Pipelines de Hugging Face Transformers: https://huggingface.co/docs/transformers/main_classes/pipelines
- Repositorio de Transformers: https://github.com/huggingface/transformers
