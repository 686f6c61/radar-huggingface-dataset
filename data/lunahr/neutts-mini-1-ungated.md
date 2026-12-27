# lunahr/neutts-mini-1-ungated

## Resumen

NeuTTS Mini 1 es un modelo de síntesis de voz (text-to-speech) compacto desarrollado por Neuphonic, disenado para ejecutarse en el propio dispositivo: telefonos, portatiles y servidores. Habla nueve idiomas, emite audio en streaming mientras el resto de la frase se sigue generando, proporciona marcas temporales por palabra y clona voces a partir de unos segundos de audio, todo sin GPU ni PyTorch, directamente sobre la CPU (y en dispositivos Apple puede usar el Neural Engine).

El modelo se compone de un backbone de unos 37 millones de parametros y un decodificador de audio de unos 10,7 millones, con una salida mono a 24 kHz, 22 voces integradas y soporte de clonacion. La distribucion en cuantizacion q8_0 ocupa aproximadamente 80 MB (backbone + decodificador), y el repositorio completo incluye tambien el codificador de voz, los artefactos para el Neural Engine y el diccionario japones de Open JTalk.

Su relevancia actual radica en que, segun la model card, encabeza el Open TTS Leaderboard (22 de diciembre de 2026) en sus nueve idiomas, tanto con voces integradas (2,36 % de tasa de error media) como con clonacion de voz (1,94 %), y es primero en ingles con voces integradas (1,07 %), con un tiempo hasta el primer audio de 47 ms en Android. Esta replica en Hugging Face es una version "ungated" publicada por el usuario lunahr, mientras que el modelo original de Neuphonic requiere aceptar la licencia y facilitar afiliacion y rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de sintesis de voz en dos etapas: backbone de generacion de tokens (unos 37M de parametros) mas decodificador de audio (unos 10,7M de parametros), con codificador de voz para clonacion |
| Parametros totales | Aproximadamente 47,7M (37M backbone + 10,7M decoder); el codificador de voz suma unos 49,2 MB en q8_0 |
| Parametros activos | No es un modelo MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF q8_0 (backbone, decoder y voice encoder); artefactos `.mlmodelc` para el Neural Engine de Apple |
| Idiomas soportados | Ingles, frances, aleman, espanol, portugues, italiano, coreano, chino y japones |
| Licencia | NeuTTS Open License 1.1 (el codificador de voz es Apache 2.0 y el diccionario japones BSD 3-Clause) |
| Formato de pesos | GGUF y `.mlmodelc` (Core ML) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del backbone mas alla del desglose de componentes: un modelo de sintesis de aproximadamente 37M de parametros que genera la representacion del habla y un decodificador de audio de 10,7M que la convierte en audio mono a 24 kHz. Para la clonacion de voz se emplea un codificador de voz independiente (unos 49,2 MB en cuantizacion q8_0). La inferencia se disena para ejecutarse sobre CPU sin PyTorch, con soporte opcional del Neural Engine en dispositivos Apple mediante ficheros `.mlmodelc`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni otras innovaciones tecnicas concretas. La model card si menciona capacidades de inferencia destacadas: streaming de audio por bloques mientras se genera el resto de la frase, marcas temporales por palabra, normalizacion de texto plano (numeros, fechas, horas y precios leidos conforme a las reglas de cada idioma) y un diccionario japonés basado en Open JTalk. El procesamiento de texto japones emplea un diccionario empaquetado (107,3 MB) con licencia BSD 3-Clause.

## Capacidades

- Sintesis de voz en nueve idiomas: ingles, frances, aleman, espanol, portugues, italiano, coreano, chino y japones.
- 22 voces integradas listas para usar.
- Clonacion de voz a partir de unos segundos de audio, ejecutada en el dispositivo.
- Streaming de audio: reproduce audio mientras se sigue generando el resto de la frase.
- Marcas temporales por palabra, utiles para subtitulos y resaltado sincronizado.
- Normalizacion de texto plano: lee numeros, fechas, horas y precios segun las reglas de cada idioma.
- Ejecucion en CPU sin PyTorch ni GPU; soporte del Neural Engine en iPhone y Mac.
- Bibliotecas y bindings para Python, Swift (iPhone/Mac), Android y C desde el repositorio `neutts`.
- Salida de audio mono a 24 kHz.
- Capacidades multilingues con diccionario japonés dedicado (Open JTalk).

## Casos de uso

- Sintesis de voz en aplicaciones moviles sin conexion: el modelo se ejecuta en el propio telefono (elige CPU o Neural Engine) y necesita apenas unos 80 MB en cuantizacion q8_0, lo que permite ofrecer lectura de texto en voz alta en apps Android e iOS sin depender de la nube.
- Asistentes conversacionales con baja latencia: los 47 ms hasta el primer audio medidos en Android y un factor de tiempo real de 0,095 permiten respuestas de voz practicamente inmediatas en agentes conversacionales por voz.
- Generacion de subtitulos y sincronizacion de texto: las marcas temporales por palabra facilitan la creacion de subtitulos y el resaltado de texto sincronizado en reproductores, cursos o aplicaciones de accesibilidad.
- Clonacion de voz para locuciones personalizadas: con unos segundos de audio de referencia y el codificador de voz (49,2 MB) se pueden generar locuciones con la voz del usuario, util en creadores de contenido y prototipos de productos.
- Lectura de interfaces y notificaciones en sistemas embebidos: al ejecutarse en CPU con AVX2 en x86-64 o Armv8.2 en Linux ARM, encaja en kioscos, dispositivos IoT y sistemas de accesibilidad que leen numeros, fechas y precios normalizados en cada idioma.
- Localizacion multilingue de contenido de audio: un unico modelo cubre nueve idiomas, incluidos coreano, chino y japones, lo que simplifica pipelines de generacion de audio en aplicaciones internacionales.
- Generacion de audio en pipelines de datos: la biblioteca `neutts` permite integrar la sintesis en scripts de Python para producir lotes de audio (prototipado, pruebas, datos sinteticos) sin necesitar GPU.

## Benchmarks y rendimiento

La model card incluye una comparativa de rendimiento en inferencia (no de calidad) medida con medianas sobre 43 telefonos Android, con cinco frases cortas en ingles por modelo:

| Metrica | NeuTTS Mini 1 | Phonon 40M | Kokoro-82M |
|---|---:|---:|---:|
| Tiempo hasta escuchar el primer audio | 47 ms | 209 ms | 2.752 ms |
| Factor de tiempo real (RTF) | 0,095 | 0,193 | 1,081 |
| Memoria pico | 206 MB | 262 MB | 673 MB |

Nota: las metricas se midieron con un decodificador de audio anterior de 16M de parametros; el decodificador publicado de 10M es mas pequeno y se midio igual de rapido o mas. Las cifras corresponden a NeuTTS Mini 1 con sus hilos por defecto y a Phonon 40M y Kokoro-82M con dos hilos, conforme a las recomendaciones de sus fabricantes.

Ademas, la model card afirma que NeuTTS Mini 1 ocupa el primer puesto del Open TTS Leaderboard (22 de diciembre de 2026) en sus nueve idiomas:

| Categoria | Resultado |
|---|---|
| Tasa de error media con voces integradas (nueve idiomas) | 2,36 % |
| Tasa de error media con clonacion de voz (nueve idiomas) | 1,94 % |
| Ingles con voces integradas | 1,07 % (#1) |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo de texto-a-voz y no de un modelo de lenguaje.

## Requisitos de hardware

- Inferencia en CPU, sin GPU ni PyTorch: el backbone en q8_0 ocupa 54,1 MB y el decodificador 24,5 MB (unos 80 MB en total); el codificador de voz (49,2 MB) solo es necesario para crear voces nuevas.
- Memoria pico medida en Android: 206 MB (frente a 262 MB de Phonon 40M y 673 MB de Kokoro-82M).
- Requisitos de CPU: AVX2 en Intel y AMD; en Linux ARM, Armv8.2 con instrucciones de producto escalar y semiprecision.
- Compatible con macOS 13+ en Apple silicon, Linux x86-64 y ARM64, y Windows de 64 bits; en iPhone y Mac puede usar el Neural Engine mediante nueve ficheros `.mlmodelc` (122,1 MB).
- Instalacion ligera en Python: `pip install neutts` descarga `numpy`, `soundfile` y `huggingface_hub` (unos 130 MB en Linux).
- No es necesaria GPU consumer ni de datacenter para la inferencia; el modelo esta orientado a ejecucion en dispositivo.
- Opciones de despliegue: paquete Python `neutts` (PyPI), Swift para iPhone y Mac, Android y C; el formato GGUF podria procesarse con herramientas GGUF compatibles, aunque la model card no enumera vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47 ms hasta el primer audio y RTF de 0,095 en Android (mediana sobre 43 telefonos), equivalente a unas 10 veces mas rapido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Voces y clonacion | Idiomas | Tiempo al primer audio (Android) | RTF (Android) | Memoria pico | Licencia |
|---|---|---|---|---|---|---|---|
| NeuTTS Mini 1 | ~37M (backbone) + 10,7M (decoder) | 22 integradas + clonacion | 9 | 47 ms | 0,095 | 206 MB | NeuTTS Open License 1.1 |
| Phonon 40M | ~40M | No disponible en la informacion | No disponible | 209 ms | 0,193 | 262 MB | No disponible |
| Kokoro-82M | ~82M | No disponible en la informacion | No disponible | 2.752 ms | 1,081 | 673 MB | No disponible |

Los datos de los modelos comparables proceden unicamente de la grafica de la model card de NeuTTS Mini 1; no se dispone de mas especificaciones (contexto, formatos, licencias) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinacion; no disponible.
- El modelo esta disenado para sintesis de voz; no es un modelo de lenguaje y no debe usarse para tareas de generacion de texto, razonamiento o codigo.
- El japones requiere el diccionario de Open JTalk (107,3 MB) y depende de un procesamiento de texto especifico.
- La licencia NeuTTS Open License 1.1 no es una licencia de codigo abierto estandar: revisar las condiciones antes de uso comercial; el codificador de voz (Apache 2.0) y el diccionario japones (BSD 3-Clause) tienen licencias distintas.
- El modelo original en Hugging Face esta restringido ("gated"): requiere aceptar la licencia y facilitar afiliacion y rol, y el acceso se vincula a la cuenta de Hugging Face. Esta replica `lunahr/neutts-mini-1-ungated` no indica si respeta esos terminos.
- Advertencia de la model card: el unico sitio web oficial de Neuphonic es neuphonic.com; dominios como neutts.com no les pertenecen.
- La clonacion de voz plantea riesgos de uso indebido (suplantacion, contenido sintetico sin consentimiento); conviene aplicar controles de consentimiento y marcado en produccion.
- El modelo necesita AVX2 en CPU x86 o Armv8.2 en ARM Linux; entornos con CPU mas antiguas pueden no ser compatibles.
- El repositorio tiene muy poca traccion (0 descargas, 1 like) en el momento de la consulta, y no hay informacion sobre evaluaciones independientes de esta copia ungated.

## Enlaces

- Repositorio en Hugging Face (replica ungated): https://huggingface.co/lunahr/neutts-mini-1-ungated
- Modelo original de Neuphonic: https://huggingface.co/neuphonic/neutts-mini-1
- Demo en Spaces: https://huggingface.co/spaces/neuphonic/neutts-mini-1
- Repositorio en GitHub: https://github.com/neuphonic/neutts
- Paquete en PyPI: https://pypi.org/project/neutts/
- Sitio web de Neuphonic: https://neuphonic.com
- Politica de privacidad de Neuphonic: https://neuphonic.com/legal/privacy-policy
- Open TTS Leaderboard: https://huggingface.co/spaces/hf-audio/open_tts_leaderboard?model=neuphonic/neutts-mini-1
