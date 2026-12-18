# alwamry-qiraat/qiraat-audio-deeban

## Resumen

`qiraat-audio-deeban` es un repositorio de audio publicado por el usuario `alwamry-qiraat` en Hugging Face que contiene la recitacion completa del Coran en la transmision de Qalun 'an Nafi', interpretada por el recitador Ahmad Deeban (أحمد ديبان). El paquete incluye 6.214 ficheros MP3 correspondientes a las 114 suras y 6.214 ayat, generados a partir de la fuente mp3quran y segmentados por versiculo mediante alineamiento de texto combinado con un mapa de silencios.

No se trata de un modelo de aprendizaje automatico en sentido estricto: la informacion disponible no describe arquitectura neuronal, parametros, contexto ni pesos en formatos como safetensors o GGUF. El repositorio funciona como un dataset de audio estructurado, con un manifiesto (`ayat/manifest.json`) que documenta para cada ayah el inicio, el fin, la duracion, el hash SHA-256 y la prueba de los limites de segmentacion.

Su relevancia practica radica en la granularidad y la trazabilidad de la segmentacion: al ofrecer cortes por versiculo verificables criptograficamente y con evidencia de frontera, resulta util para construir sistemas de recitacion sincronizada, busqueda por ayah, aplicaciones de aprendizaje o pipelines de evaluacion de modelos de voz en arabe coranico. El tamano del repositorio es de 2,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo neuronal; es un dataset de audio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | arabe (recitacion coranica en la transmision de Qalun 'an Nafi); no se declaran otros idiomas en la informacion disponible |
| Licencia | no disponible |
| Formato de pesos | no aplica; ficheros MP3 y manifiesto JSON (`ayat/manifest.json`) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado. El contenido es un corpus de audio: 6.214 ficheros MP3, uno por ayah, con nomenclatura `ayat/<sura3><aya3>.mp3` (codigo de sura y de ayah con tres digitos). La segmentacion de cada versiculo se obtuvo combinando alineamiento de texto con un mapa de silencios, y el manifiesto registra por ayah los tiempos de inicio y fin, la duracion, el SHA-256 y la prueba de frontera.

La innovacion tecnica destacable es esa evidencia de frontera y la verificabilidad por hash, que permiten reproducir y auditar los cortes sin depender de un proceso opaco. No se dispone de informacion sobre tasa de muestreo, bitrate, codec concreto ni proceso de normalizacion de audio.

## Capacidades

- Proporciona recitacion completa del Coran (114 suras, 6.214 ayat) en la transmision de Qalun 'an Nafi por Ahmad Deeban.
- Segmentacion por versiculo con limites documentados y verificables mediante SHA-256.
- Manifiesto JSON con metadatos por ayah (inicio, fin, duracion, hash, prueba de frontera).
- Nomenclatura determinista de ficheros (`<sura3><aya3>.mp3`) que facilita el acceso programatico.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni modo de pensamiento: no es un modelo de lenguaje.
- No se declaran capacidades multilingues adicionales al arabe.

## Casos de uso

- Reproduccion sincronizada por versiculo: una aplicacion movil o web puede cargar el manifiesto y reproducir exactamente el ayah seleccionado, usando los campos de inicio y fin para resaltar el texto correspondiente en pantalla.
- Busqueda y navegacion por ayah: la nomenclatura `<sura3><aya3>.mp3` permite resolver directamente cualquier versiculo sin indexar audio, lo que simplifica la construccion de buscadores y APIs de consulta.
- Aprendizaje y memorizacion (hifz): la separacion por ayah y la duracion registrada permiten repetir versiculos concretos, medir tiempos y construir planes de estudio con seguimiento.
- Verificacion de integridad de un corpus: los hashes SHA-256 del manifiesto permiten auditar que los ficheros distribuidos no se han alterado y que los cortes son reproducibles.
- Evaluacion de sistemas de reconocimiento de voz en arabe coranico: el corpus etiquetado por versiculo sirve como referencia para medir alineamiento forzado, deteccion de silencios o transcripcion.
- Generacion de subtitulos y transcripciones alineadas: los tiempos por ayah permiten construir pistas de subtitulos o ficheros de alineamiento temporal sin necesidad de un alineador adicional.
- Integracion en pipelines de datos: el manifiesto JSON se puede ingerir directamente en un proceso ETL para poblar bases de datos o indices de audio con metadatos ya calculados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: el contenido son ficheros MP3, no pesos de un modelo.
- Almacenamiento: aproximadamente 2,0 GB para el repositorio completo.
- Reproduccion: cualquier dispositivo capaz de decodificar MP3 (movil, navegador, escritorio); el consumo de CPU y memoria depende del reproductor, no del corpus.
- Despliegue: servidor de ficheros estaticos, CDN, object storage o carga directa desde Hugging Face; el manifiesto JSON puede servirse como recurso estatico.
- Latencia y throughput: dependen del ancho de banda y del reproductor; no hay datos de rendimiento publicados en la informacion disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre repositorios comparables en la documentacion proporcionada, por lo que la comparativa se limita a los datos de este repositorio.

| Aspecto | qiraat-audio-deeban | Alternativas comparables |
|---|---|---|
| Tipo | Dataset de audio (MP3 por ayah) | no disponible |
| Cobertura | 114 suras, 6.214 ayat | no disponible |
| Transmision | Qalun 'an Nafi | no disponible |
| Metadatos | Manifiesto JSON con tiempos, duracion, SHA-256 y prueba de frontera | no disponible |
| Tamano | 2,0 GB | no disponible |
| Licencia | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no admite inferencia; cualquier expectativa de uso como LLM o modelo de voz generativo no se cumple.
- La licencia no esta declarada, por lo que el uso comercial y la redistribucion no estan autorizados de forma explicita en la informacion disponible; conviene consultar al autor antes de reutilizar el audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- La fecha de creacion registrada (2026-12-18) es posterior a la fecha habitual de publicacion de fichas; conviene verificar la procedencia y la integridad del repositorio.
- La calidad de la segmentacion depende del alineamiento de texto y del mapa de silencios aplicados; no se publican metricas de error de frontera.
- No se especifican tasa de muestreo, bitrate ni cadena de procesado del audio, lo que limita la reproducibilidad tecnica.
- Solo cubre arabe coranico en una transmision concreta; no es adecuado para otros idiomas ni para arabe general.
- El contenido es religioso y debe tratarse con respeto; cualquier uso debe evitar manipulacion, edicion o reproduccion parcial fuera de contexto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alwamry-qiraat/qiraat-audio-deeban
- Manifiesto de segmentacion: https://huggingface.co/alwamry-qiraat/qiraat-audio-deeban/blob/main/ayat/manifest.json
- Fuente citada por el autor: mp3quran (no se proporciona URL en la informacion disponible)
