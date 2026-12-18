# alwamry-qiraat/qiraat-audio-salah-hashim

## Resumen

`alwamry-qiraat/qiraat-audio-salah-hashim` es un repositorio de datos de audio publicado por el usuario `alwamry-qiraat` en Hugging Face. No se trata de un modelo de aprendizaje automatico entrenado, sino de una coleccion de ficheros MP3 con recitaciones del Coran segmentadas por aleyas (ayat), atribuidas al recitador Salah Al-Hashim en la riwaya Qaloon an Nafi. El repositorio ocupa aproximadamente 0,1 GB y contiene 378 ficheros MP3 organizados como `ayat/<sura3><aya3>.mp3`, junto con un manifiesto `ayat/manifest.json` que documenta por cada aleya el inicio, el fin, la duracion, el hash SHA-256 y la prueba de los limites de segmentacion.

El problema que resuelve es la disponibilidad de audio coranico alineado a nivel de aleya con metadatos verificables, algo util para construir corpus de reconocimiento de voz, sistemas de alineacion texto-audio o aplicaciones de recitacion sincronizada. La relevancia es limitada fuera de ese nicho: la model card indica que la fuente original solo cubre 7 suras (1, 12, 40, 50, 53, 75 y 76), aunque se mencionan 114 suras y 6214 ayat como ambito de referencia, lo que sugiere una cobertura parcial o en proceso de ampliacion. No hay informacion sobre arquitectura, parametros ni contexto porque no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de datos de audio, no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (contenido en arabe por la naturaleza del material) |
| Licencia | no disponible |
| Formato de pesos | no aplica; ficheros MP3 y un manifiesto JSON |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene pesos de un modelo entrenado ni una arquitectura de red neuronal. Su contenido son 378 ficheros MP3 con recitaciones coranicas segmentadas por aleya, generados a partir de una fuente de mp3quran. Segun la model card, los limites de cada segmento se obtuvieron mediante alineacion de texto combinada con un mapa de silencios, y cada entrada del manifiesto incluye prueba del limite detectado, duracion y SHA-256 para verificar integridad.

No se documenta ningun proceso de entrenamiento, ajuste fino, RLHF ni innovacion tecnica de modelado. La unica aportacion tecnica es el pipeline de segmentacion y la trazabilidad de los cortes mediante el manifiesto.

## Capacidades

- Almacenamiento y distribucion de audio coranico en formato MP3, un fichero por aleya.
- Segmentacion a nivel de aleya con limites documentados en `ayat/manifest.json`.
- Metadatos por segmento: inicio, fin, duracion, SHA-256 y prueba de limite.
- Recitacion atribuida a Salah Al-Hashim en la riwaya Qaloon an Nafi.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente.
- No incluye capacidades multilingues ni modos especiales de inferencia.

## Casos de uso

- Construccion de corpus de ASR en arabe: los MP3 segmentados por aleya y el manifiesto con duraciones permiten emparejar cada audio con su texto coranico para entrenar o evaluar modelos de reconocimiento de voz.
- Alineacion texto-audio: los campos de inicio y fin del manifiesto sirven para validar algoritmos de forced alignment sobre recitacion coranica.
- Aplicaciones de recitacion sincronizada: un reproductor puede cargar `ayat/<sura3><aya3>.mp3` y resaltar la aleya correspondiente usando los tiempos del manifiesto.
- Verificacion de integridad de datos: los hashes SHA-256 por segmento permiten comprobar que el audio no se ha alterado en pipelines de datos.
- Estudio de variantes de recitacion (qiraat): el repositorio se enmarca en una coleccion por recitador y riwaya, util para comparar interpretaciones entre recitadores.
- Prototipos de busqueda por audio: indexar los segmentos por su transcripcion para recuperar aleyas a partir de una consulta de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: es un repositorio de datos, no un modelo de inferencia.
- Almacenamiento: aproximadamente 0,1 GB para el conjunto completo de 378 ficheros MP3 y el manifiesto.
- Reproduccion: cualquier reproductor de audio o libreria capaz de leer MP3 (por ejemplo, ffmpeg, librosa o pydub).
- Procesamiento: la carga del manifiesto JSON y el calculo de hashes SHA-256 son operaciones de CPU sin requisitos relevantes.
- Despliegue: descarga directa desde Hugging Face o mediante `huggingface_hub`; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| alwamry-qiraat/qiraat-audio-salah-hashim | Datos de audio | 378 MP3, 7 suras en la fuente, manifiesto JSON | no disponible | Hugging Face |
| mp3quran (fuente citada) | Datos de audio | Recitaciones coranicas completas por recitador | no disponible | Sitio web externo |
| Otros repositorios `qiraat-audio` del mismo autor | Datos de audio | Recitadores y riwayas distintas | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar parametros, contexto o rendimiento, al no tratarse de modelos de lenguaje.

## Limitaciones y advertencias

- Cobertura parcial: la model card indica que la fuente solo tiene 7 suras (1, 12, 40, 50, 53, 75 y 76), pese a mencionar 114 suras y 6214 ayat como ambito, por lo que no debe asumirse el Coran completo.
- Licencia no especificada: no hay licencia declarada, lo que impide determinar condiciones de uso comercial o redistribucion.
- Sin informacion de idiomas ni pipeline declarados en los metadatos de Hugging Face.
- La calidad de la segmentacion depende del metodo de alineacion de texto y mapa de silencios; conviene validar los limites del manifiesto antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria observable.
- No es un modelo: no debe evaluarse con benchmarks de LLM ni desplegarse con frameworks de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/alwamry-qiraat/qiraat-audio-salah-hashim
- Fuente citada en la model card: mp3quran (sin URL concreta en la informacion disponible)
