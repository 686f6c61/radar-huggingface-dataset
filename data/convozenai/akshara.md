# ConvoZenAI/akshara

## Resumen

Akshara es un modelo de reconocimiento automatico del habla (ASR, speech-to-text) desarrollado por ConvoZen, orientado a lenguas de la India y a habla con mezcla de codigos (code-switching), por ejemplo hindi-ingles o tamil-ingles. Cubre nueve idiomas: hindi, ingles, bengali, gujarati, kannada, malayo, marati, tamil y telugu, y se distribuye como servicio gestionado a traves de la API de ConvoZen mediante su SDK de Python (`pip install convozen`), no como pesos descargables.

La propuesta de valor es practica: transcripcion multilingue con funcionalidades de nivel produccion como marcas de tiempo por palabra, sesgo hacia palabras clave (keyword boosting), diarizacion de hablantes en audio mono y separacion por canales en audio estereo. Esto lo hace adecuado para entornos de call center, atencion al cliente y analitica de conversaciones en el mercado indico, donde la mezcla de idiomas es la norma y no la excepcion.

El modelo no publica arquitectura, numero de parametros ni datos de entrenamiento, y la inferencia depende de conectividad a internet y de una clave de API. Su relevancia actual radica en cubrir un nicho linguistico poco servido por los ASR generalistas, aunque con la contrapartida de ser un servicio cerrado y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica a un modelo ASR) |
| Tipos de cuantizacion | no disponible (servicio gestionado via API) |
| Idiomas soportados | hi (hindi), en (ingles), bn (bengali), gu (gujarati), kn (kannada), ml (malayo), mr (marati), ta (tamil), te (telugu) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se distribuyen pesos; acceso mediante API y SDK `convozen`) |

## Arquitectura y entrenamiento

La informacion publicada no detalla la arquitectura del modelo: no se especifica si emplea un encoder-decoder tipo Transformer, un modelo CTC puro, un enfoque híbrido ni el paradigma de atencion. Tampoco se indican el numero de parametros, la duracion o el volumen del corpus de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste fino supervisado o refuerzo.

El unico dato tecnico derivado de la interfaz es la existencia de un parametro `blank_penalty` para penalizar tokens en blanco, lo que sugiere un mecanismo de decodificacion con tokens blank (compatible con enfoques CTC o similares), aunque esto es una inferencia y no una confirmacion del autor. El modelo se sirve exclusivamente a traves de la API de ConvoZen, por lo que el SDK actua como cliente remoto y no como runtime local.

## Capacidades

- Transcripcion de voz a texto en nueve idiomas indicos e ingles.
- Soporte de habla con mezcla de codigos (code-switching), por ejemplo hindi-ingles y tamil-ingles.
- Marcas de tiempo por palabra (`word_time_stamps=True`), con inicio y fin en segundos de cada palabra.
- Sesgo hacia vocabulario de dominio mediante `keywords` (keyword boosting).
- Diarizacion de hablantes en audio mono (`diarize=True`), con deteccion automatica o numero esperado de hablantes entre 2 y 20 (`n_speakers`).
- Reduccion de ruido de fondo aplicada al proceso de diarizacion (`denoise=True`).
- Tratamiento de audio estereo con un hablante por canal (`audio_channels="stereo"`), orientado a grabaciones de call center.
- Devolucion de una puntuacion de confianza (`score`, donde valores mas cercanos a 0 indican mayor confianza).
- Ajuste de decodificacion mediante `blank_penalty`.

## Casos de uso

- **Atencion al cliente en call centers**: el modelo transcribe conversaciones en hindi, tamil o telugu con mezcla de ingles, y con `audio_channels="stereo"` separa automaticamente agente y cliente en grabaciones de doble canal, lo que permite generar transcripciones etiquetadas por hablante sin postprocesado adicional.
- **Analitica de conversaciones y control de calidad**: con diarizacion en audio mono (`diarize=True`, `n_speakers` entre 2 y 20) y marcas de tiempo por palabra, se pueden calcular tiempos de habla, solapamientos y localizar fragmentos concretos para revisiones de cumplimiento.
- **Subtitulado y transcripcion de contenido audiovisual**: las marcas de tiempo por palabra permiten alinear subtitulos con el audio en videos multilingues, cubriendo desde hindi hasta malayo o kannada en un mismo flujo.
- **Sesgo de vocabulario para dominios tecnicos**: con `keywords` se puede incluir terminologia especifica de producto, nombres propios o jerga sectorial para reducir errores en transcripciones de soporte tecnico o ventas.
- **Transcripcion de reuniones con multiples participantes**: la diarizacion con numero de hablantes conocido (2-20) y `denoise=True` permite generar actas por interviniente en reuniones con ruido ambiental moderado.
- **Procesamiento de audio telefonico ruidoso**: la combinacion de `denoise=True` y diarizacion esta pensada para grabaciones de baja calidad, habituales en lineas telefonicas y centros de contacto.
- **Integracion en pipelines de voz a texto bajo demanda**: al ser una API, se puede invocar desde servicios backend sin gestionar infraestructura de GPU, lo que simplifica el despliegue en productos con picos de trafico variables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas comparativas, metricas WER/CER ni evaluaciones por idioma, pese a estar etiquetada con `eval-results`.

## Requisitos de hardware

- **VRAM para inferencia**: no aplica en local; el modelo se ejecuta en la infraestructura de ConvoZen y se consume mediante API.
- **GPU recomendadas**: no disponible (no se especifica el hardware del servidor).
- **Consumer GPU**: no aplica; no se distribuyen pesos ni runtime local.
- **Opciones de despliegue**: exclusivamente a traves del SDK oficial `convozen` (`pip install convozen`) y la API de ConvoZen, con autenticacion mediante la variable de entorno `CONVOZEN_API_KEY`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. Dependeran de la red, del tamano del audio y de la carga del servicio remoto.
- **Requisitos del cliente**: conexion a internet, clave de API valida y una ruta a un archivo de audio en disco como entrada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas indicos | Code-switching | Despliegue | Licencia |
|---|---|---|---|---|---|
| Akshara (ConvoZen) | ASR gestionado via API | 9 (hi, en, bn, gu, kn, ml, mr, ta, te) | Si | API + SDK Python | no disponible |
| Whisper (OpenAI) | ASR open source | Cobertura amplia, no optimizado para indico | Parcial | Local y API | MIT (segun version) |
| AI4Bharat IndicWhisper / IndicWav2Vec | ASR open source especializado en indico | Amplia en lenguas indicas | Limitado | Local | Abierta (segun modelo) |

Nota: los datos de los modelos comparables son orientativos y no provienen de la informacion proporcionada; no se dispone de metricas comparativas publicadas para Akshara.

## Limitaciones y advertencias

- **Dependencia de la nube**: el audio se envia a la API de ConvoZen, por lo que se requiere conexion a internet y una clave de API valida; no hay inferencia offline ni pesos descargables.
- **Entrada restringida**: la entrada debe ser una ruta a un archivo de audio en disco, no un stream ni un buffer en memoria.
- **Licencia no declarada**: no se especifica la licencia, lo que impide evaluar con certeza las condiciones de uso comercial y la redistribucion.
- **Sin transparencia tecnica**: no se publican arquitectura, parametros, datos de entrenamiento ni evaluaciones, lo que dificulta la reproducibilidad y la auditoria.
- **Riesgo de alucinacion en ASR**: como cualquier sistema de reconocimiento de voz, puede generar transcripciones plausibles pero incorrectas en audio ruidoso, con acentos marcados o con vocabulario fuera de dominio; la puntuacion `score` ayuda a detectarlo pero no lo elimina.
- **Cobertura limitada a nueve idiomas**: no cubre otras lenguas indicas ni variantes dialectales no representadas en el conjunto declarado.
- **Diarizacion y estereo son excluyentes**: no se debe pasar `diarize=True` con `audio_channels="stereo"`, ya que los canales se tratan como hablantes separados.
- **`denoise` solo aplica a diarizacion**: no se ofrece reduccion de ruido para transcripcion simple.
- **Privacidad y cumplimiento**: al enviar audio a un servicio externo, es necesario evaluar requisitos de proteccion de datos y residencia de la informacion antes de usarlo en produccion.
- **Metricas ausentes**: no hay datos publicados de WER/CER por idioma, lo que impide estimar la calidad esperada en cada lengua.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ConvoZenAI/akshara
- Portal de desarrolladores de ConvoZen (generacion de API key): https://app.convozen.ai/developers
