# Half-a-Revolution/whisper-large-v3-turbo-gguf

## Resumen

Whisper large-v3-turbo en formato GGUF (cuantización Q5_K_M) para el motor de inferencia transcribe.cpp. Es un espejo byte a byte del fichero `whisper-large-v3-turbo-Q5_K_M.gguf` publicado por handy-computer, que a su vez convierte y cuantiza el modelo original `openai/whisper-large-v3-turbo` de OpenAI. El repositorio lo mantiene Half-a-Revolution para que su aplicación de notas lnxy pueda descargar un único fichero desde una ubicación que controla, fijado a un commit concreto y verificado por SHA-256 antes de cargarse.

El modelo resuelve transcripción de voz a texto (ASR) multilingüe con detección automática de idioma y traducción al inglés. La variante turbo de Whisper large-v3 reduce el decodificador a 4 capas frente a las 32 del large-v3 original, lo que baja el coste de inferencia manteniendo la calidad del codificador. El resultado son aproximadamente 809 millones de parámetros en total, con una ventana de audio de 30 segundos por pasada.

La relevancia de esta ficha es práctica: demuestra el patrón de distribución de un modelo ASR cuantizado para ejecución local en dispositivos de Apple (Mac, iPhone, iPad) mediante Metal, con un tamaño de fichero de 619,6 MB y licencia MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) variante turbo; decodificador reducido a 4 capas |
| Parametros totales | 808.904.208 (~809 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana de inferencia |
| Tipos de cuantizacion | Q5_K_M (este fichero); otras cuantizaciones en el repo base de handy-computer, no detalladas |
| Idiomas soportados | 99 idiomas, entre ellos es, en, de, fr, it, pt, zh, ja, ko, ar, hi, ru, entre otros |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero único `whisper-large-v3-turbo-Q5_K_M.gguf`, 619.628.096 bytes) |

## Arquitectura y entrenamiento

Whisper es un transformer encoder-decoder para reconocimiento automático de voz. El encoder procesa espectrogramas Mel de 30 segundos; el decodificador genera tokens de texto condicionados por el audio y por tokens especiales de idioma y tarea. La variante large-v3-turbo recorta el decodificador de 32 a 4 capas, lo que reduce sustancialmente el coste de decodificación manteniendo el encoder de large-v3. El modelo original de OpenAI se entrenó con 680.000 horas de audio etiquetado y 5 millones de horas de audio sin etiquetar, con datos de multitud de idiomas y tareas (transcripción, traducción al inglés, detección de idioma).

Esta publicación no entrena ni ajusta nada: es una conversión a GGUF y una cuantización Q5_K_M realizada por handy-computer para transcribe.cpp, en la que los tensores se renombran, se reordenan y se almacenan a precisión reducida. El espejo de Half-a-Revolution copia el fichero sin modificarlo, byte a byte, desde el commit `18ada752005f5fddef499256f9a458d0b37a203a`. La cuantización puede costar algo de precisión frente al modelo completo, según advierte el propio autor.

## Capacidades

- Transcripción de voz a texto en 99 idiomas, con detección automática del idioma del audio.
- Traducción de voz a texto en inglés desde cualquiera de los idiomas soportados (tarea de traducción de Whisper).
- Segmentación y marcas de tiempo a nivel de segmento en la salida.
- Ejecución local en dispositivos de Apple mediante transcribe.cpp sobre Metal (Mac, iPhone, iPad), según el caso de uso descrito por el autor.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo ASR puro.
- No tiene modo de pensamiento, visión ni audio más allá de la ventana de 30 segundos por pasada.
- La verificación de integridad del fichero (SHA-256) forma parte del flujo de carga de la aplicación que lo consume.

## Casos de uso

- Dictado en aplicaciones de notas: la app lnxy usa este fichero para dictado en el dispositivo en Mac, iPhone e iPad, con transcribe.cpp sobre Metal; el modelo es adecuado por su tamaño contenido (619 MB) y su licencia MIT.
- Transcripción de reuniones y entrevistas: con ventanas de 30 segundos y marcas de tiempo, se puede segmentar audio largo y reconstruir la transcripción completa; el multilingüismo permite reuniones mixtas es/en.
- Subtitulado automático de vídeo: la salida con marcas de tiempo por segmento encaja en pipelines de subtítulos (SRT/VTT) que luego se revisan manualmente.
- Traducción de audio a inglés: útil para consumir contenido en otros idiomas (podcasts, vídeos) generando una transcripción en inglés sin servicio en la nube.
- Asistentes de voz locales y privados: al ejecutarse en el dispositivo, evita enviar audio a servidores externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Prototipado de ASR en aplicaciones móviles: el GGUF Q5_K_M y transcribe.cpp permiten integrar reconocimiento de voz en apps iOS/macOS sin depender de APIs de terceros.
- Indexación y búsqueda de archivos de audio: transcribir archivos para alimentar un índice de búsqueda de texto sobre grabaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card original de OpenAI para datos de evaluación; esta ficha no incluye cifras porque no se han proporcionado.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero Q5_K_M ocupa 619,6 MB; en la práctica se necesita algo más de memoria para buffers de activación y espectrogramas, pero no se dispone de cifras oficiales.
- GPU recomendadas: el caso de uso documentado es Apple Silicon (Mac, iPhone, iPad) mediante transcribe.cpp sobre Metal; no se detallan GPU NVIDIA concretas.
- Cabe en GPU de consumo: por tamaño, sí es plausible en GPUs con varios GB de memoria, pero no hay datos oficiales de compatibilidad ni de rendimiento.
- Opciones de despliegue: transcribe.cpp (motor para el que se publica este GGUF); otras opciones no están documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper large-v3-turbo GGUF Q5_K_M (esta ficha) | ~809 M | 30 s por ventana | 99 | MIT | GGUF |
| Whisper large-v3 (original) | no disponible en la informacion | 30 s por ventana | 99 | MIT | safetensors/bin |
| Whisper large-v3-turbo (original OpenAI) | ~809 M | 30 s por ventana | 99 | MIT | safetensors |

La comparación con alternativas de otros fabricantes (por ejemplo, modelos ASR de otras familias) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Ventana fija de 30 segundos por inferencia: los audios más largos requieren segmentación y gestión de solapamientos.
- La cuantización Q5_K_M puede degradar ligeramente la precisión frente al modelo completo, según advierte el autor.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios largos o música; conviene validar salidas en producción.
- Sesgos heredados del entrenamiento original de OpenAI; la model card remite a la original para su análisis.
- Idiomas de bajos recursos con menor calidad que los mayoritarios; la cobertura de 99 idiomas no implica calidad uniforme.
- Licencia MIT: permite uso comercial, pero no implica respaldo de OpenAI ni de handy-computer.
- El repositorio es un espejo sin modificaciones; cualquier problema del fichero original se reproduce aquí.
- No es un modelo de propósito general: no responde a instrucciones ni genera texto libre.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Half-a-Revolution/whisper-large-v3-turbo-gguf
- Modelo original: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio base GGUF: https://huggingface.co/handy-computer/whisper-large-v3-turbo-gguf
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación lnxy: https://halfarevolution.com
