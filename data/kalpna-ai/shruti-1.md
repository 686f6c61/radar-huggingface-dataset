# Kalpna-AI/shruti-1

## Resumen

Shruti 1 es un modelo de reconocimiento automático del habla (ASR) en streaming desarrollado por Kalpna-AI, orientado a hindi, hinglish, inglés, maratí y bengalí. Su propuesta principal es la transcripción en tiempo real con un modelo de menos de 1 GB que funciona en CPU sin necesidad de GPU, con una latencia de primeras palabras de 0,7 a 2,2 segundos y un coste computacional de 0,4 a 0,6 veces la duración del audio en un equipo de 3 hilos de CPU.

El modelo no se distribuye como pesos descargables en el repositorio de Hugging Face: el repositorio contiene la model card y un cuaderno de inicio rápido, y el acceso al modelo se realiza a través de la API de Kalpna (WebSocket para streaming y endpoint HTTP para ficheros). La característica diferencial es el soporte explícito de code-switching, es decir, habla que mezcla palabras en inglés dentro de hindi, maratí o bengalí, con salida en escritura devanagari o bengalí y las palabras inglesas en alfabeto latino.

Es relevante ahora porque cubre un nicho poco atendido, el ASR en tiempo real para lenguas índicas con mezcla de inglés, con un coste de infraestructura muy bajo y una API gestionada con plan gratuito de 1 hora de audio diaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el autor indica que el modelo ocupa menos de 1 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (sesiones en streaming de hasta 60 s; ficheros de hasta 45 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hi (hindi), hinglish, en (inglés), mr (maratí), bn (bengalí), mr_cs (maratí con inglés), bn_cs (bengalí con inglés) |
| Licencia | other, con licencia denominada kalpna-api (enlace: https://kalpna.ai/developers) |
| Formato de pesos | no disponible (acceso mediante API, no se publican pesos) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo: no se especifica si se trata de un transformer, un modelo híbrido o una arquitectura de tipo streaming con atención causal por bloques. Tampoco se indican el número de parámetros, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de ajuste como RLHF o DPO.

Los únicos datos técnicos disponibles son de despliegue y rendimiento: el modelo pesa menos de 1 GB, se ejecuta en CPU más rápido que el tiempo real con 3 hilos, produce las primeras palabras entre 0,7 y 2,2 segundos tras el inicio del habla y consume entre 0,4 y 0,6 unidades de cómputo por unidad de audio. La API de streaming acepta PCM16 mono a 16 kHz en tramas de tamaño arbitrario (100 ms es lo típico) y devuelve transcripciones parciales y finales por WebSocket, lo que implica un diseño de inferencia incremental con segmentación por pausas.

## Capacidades

- Reconocimiento automático del habla en streaming: transcripción incremental mientras la persona habla, con mensajes `partial` (frase en curso) y `final` (frase cerrada tras una pausa breve).
- Transcripción de ficheros completos en formatos WAV, FLAC, OGG, MP3 y M4A, con marcas de tiempo opcionales por segmento.
- Soporte de code-switching: hindi con palabras en inglés (`hinglish`), maratí con inglés (`mr_cs`) y bengalí con inglés (`bn_cs`), con salida en la escritura local para el idioma base y en alfabeto latino para las palabras inglesas.
- Selección explícita del idioma por petición mediante el parámetro `language`; el modelo no realiza detección automática de idioma.
- Sesiones de streaming de hasta 60 segundos y ficheros de hasta 45 segundos y 25 MB.
- Gestión de cuotas y errores mediante códigos estructurados (`quota_exceeded`, `rate_limited`, `busy`, `unsupported_language`, `audio_too_long`, `file_too_large`, `unsupported_audio`).
- No soporta separación de hablantes (diarización), detección de idioma, ni otras lenguas índicas distintas de hindi, maratí y bengalí.

## Casos de uso

- Atención al cliente telefónica en hindi o hinglish: el modelo transcribe llamadas de hasta 45 segundos por fichero o sesiones en vivo de hasta 60 segundos, lo que permite integrarlo en un flujo de agente virtual que recibe texto parcial mientras el usuario habla y responde antes de que termine la frase.
- Subtitulado en directo y captioning: con latencia de primeras palabras de 0,7 a 2,2 segundos y consumo de 0,4 a 0,6 veces la duración del audio, es adecuado para generar subtítulos en tiempo real en eventos, clases o retransmisiones dirigidas a público hindi.
- Dictado por voz en aplicaciones móviles: el modelo escribe en devanagari y mantiene las palabras inglesas en alfabeto latino, lo que encaja con el uso real de usuarios que dictan mensajes mezclando hindi e inglés en aplicaciones de mensajería.
- Notas de reuniones y notas de voz: la transcripción de ficheros con marcas de tiempo por segmento permite generar actas o resúmenes con referencias temporales a partir de grabaciones cortas, dividiendo audios largos en fragmentos de 45 segundos.
- Procesamiento de llamadas de campo en maratí y bengalí: los modos `mr_cs` y `bn_cs` cubren hablantes que intercalan términos técnicos o administrativos en inglés, frecuentes en contextos de banca, agricultura o servicios públicos.
- Transcripción en infraestructura sin GPU: al ejecutarse en CPU con 3 hilos y menos de 1 GB de modelo, es viable en servidores modestos o en el borde para aplicaciones de voz con requisitos de coste bajos.
- Interfaz de voz para consultas administrativas: el ejemplo de la model card muestra una consulta sobre el pago de un programa agrícola, un escenario típico de líneas de atención ciudadana donde el texto transcrito alimenta un sistema de consulta posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el autor está midiendo la tasa de error de palabras (WER) sobre conjuntos públicos de habla índica y que los resultados y el script de reproducción se añadirán al repositorio.

Los únicos datos de rendimiento publicados son operativos:

| Metrica | Valor |
|---|---|
| Tamano del modelo | menos de 1 GB |
| Hilos de CPU en la demo | 3 |
| Latencia de primeras palabras | 0,7 a 2,2 s |
| Coste computacional | 0,4 a 0,6 veces la duración del audio |
| Duracion maxima en streaming | 60 s por sesion |
| Duracion maxima por fichero | 45 s y 25 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo gestionado; el autor indica que el modelo funciona solo en CPU y no requiere GPU.
- GPU recomendadas: no disponibles ni necesarias según la documentación.
- Cabe en GPU de consumo: sí, aunque el despliegue previsto es en CPU; no se publican pesos para ejecución local.
- Opciones de despliegue: API gestionada de Kalpna mediante WebSocket (`wss://api.kalpna.ai/v1/speech/stream`) y endpoint HTTP (`POST https://api.kalpna.ai/v1/speech/transcribe`). No se documentan opciones de despliegue local con vLLM, llama.cpp, Ollama ni TGI, ni se publican pesos.
- Latencia y throughput: primeras palabras en 0,7 a 2,2 segundos; cómputo de 0,4 a 0,6 veces la duración del audio con 3 hilos de CPU en la demo del autor. El plan gratuito permite 1 hora de audio al día y 10 peticiones por minuto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones internas (parámetros, arquitectura, contexto) que permitan una comparación cuantitativa con alternativas como Whisper de OpenAI o modelos ASR índicos de AI4Bharat. La siguiente tabla recoge únicamente los aspectos verificables a partir de la información disponible.

| Aspecto | Shruti 1 (Kalpna-AI) | Alternativas ASR índicas |
|---|---|---|
| Idiomas | hi, hinglish, en, mr, bn, mr_cs, bn_cs | no disponible |
| Streaming en tiempo real | sí, WebSocket con parciales y finales | no disponible |
| Code-switching explícito | sí, con salida mixta devanagari/latino | no disponible |
| Distribución | solo API gestionada, sin pesos públicos | no disponible |
| Ejecución en CPU | sí, menos de 1 GB, 3 hilos | no disponible |
| Licencia | kalpna-api (propietaria) | no disponible |
| Benchmarks publicados | no disponibles | no disponible |

## Limitaciones y advertencias

- No realiza detección automática de idioma: el idioma debe indicarse en cada petición mediante el parámetro `language`.
- No admite grabaciones largas de una sola vez: los ficheros están limitados a 45 segundos y 25 MB, y las sesiones en vivo a 60 segundos; es necesario dividir audios más largos.
- Cobertura lingüística restringida: no soporta tamil, telugu, gujarati ni otras lenguas índicas.
- Sin separación de hablantes: no identifica quién dice qué en conversaciones con varias personas.
- Rendimiento degradado en audio muy ruidoso, con música o con varias voces simultáneas.
- Riesgo de errores en números, nombres propios y palabras poco frecuentes; los números suelen transcribirse como palabras. El autor recomienda verificar cualquier dato que determine una acción sobre una persona (nombre, importe, dirección) antes de actuar.
- Licencia propietaria `kalpna-api`: el uso está sujeto a los términos de https://kalpna.ai/developers; no se publican pesos, por lo que no es posible el despliegue local ni la auditoría del modelo.
- Límites del plan gratuito: 1 hora de audio al día y 10 peticiones por minuto, con errores de cuota y de tasa documentados.
- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluación de robustez; la ausencia de benchmarks publicados impide estimar la calidad esperada frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Kalpna-AI/shruti-1
- Demo en el navegador (Space): https://huggingface.co/spaces/Kalpna-AI/shruti-1-playground
- Clave de API gratuita: https://kalpna.ai/dashboard/keys
- Documentación de la API: https://kalpna.ai/developers
- Cuaderno de inicio rápido: examples/quickstart.ipynb (en el repositorio)
- Listado de modelos y límites: https://api.kalpna.ai/v1/models?task=stt
- Endpoint de streaming: wss://api.kalpna.ai/v1/speech/stream
- Endpoint de transcripción de ficheros: https://api.kalpna.ai/v1/speech/transcribe
