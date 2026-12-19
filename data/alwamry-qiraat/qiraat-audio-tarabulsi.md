# alwamry-qiraat/qiraat-audio-tarabulsi

## Resumen

`qiraat-audio-tarabulsi` es un conjunto de datos de audio publicado por el usuario `alwamry-qiraat` en Hugging Face, no un modelo de lenguaje. Contiene 6214 ficheros MP3 correspondientes a los 6214 versiculos (ayat) de las 114 suras del Coran, organizados con la ruta `ayat/<sura3><aya3>.mp3` y acompanados de un `manifest.json` con duracion por versiculo, hash SHA-256 y pruebas de origen y de los limites de corte.

La version 2 del repositorio (`cut_version=2-silence-mid`) aplica un recorte por puntos medios de silencio medidos sobre el propio audio, con coincidencia de palabras, y registra en el manifiesto 2489 limites con silencios inferiores a 120 ms. El repositorio ocupa 4.1 GB y no declara licencia, idiomas ni pipeline.

Su relevancia es acotada pero concreta: es un corpus alineado a nivel de versiculo util para entrenar o evaluar sistemas de reconocimiento de voz, segmentacion de recitacion coranica, sincronizacion de texto y audio, o para construir lineas base de recitacion (qira'at). No debe confundirse con un modelo de IA generativa: no hay pesos, arquitectura ni capacidades de inferencia descritas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de datos de audio, no modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | MP3 (`ayat/<sura3><aya3>.mp3`) + `ayat/manifest.json` |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Numero de ficheros de audio | 6214 |
| Cobertura | 114 suras, 6214 ayat |
| Tamano del repositorio | 4.1 GB |
| Metadatos por versiculo | duracion, SHA-256, pruebas de limite y origen |
| Version de corte | 2 (`2-silence-mid`) |
| Limites con silencio < 120 ms | 2489 |
| Descargas / likes | 0 / 1 |
| Fecha de creacion | 2026-12-18 |
| Ultima actualizacion | 2026-12-19 |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado, sino un corpus de audio. La unica "arquitectura" documentada es la estructura de ficheros (`ayat/<sura3><aya3>.mp3`, con tres digitos para la sura y tres para el aya) y el esquema del manifiesto, que almacena por versiculo la duracion, el hash SHA-256 y las pruebas de limite y de origen.

El proceso de construccion descrito en la model card es un recorte por deteccion de silencios: la version 2 corta en el punto medio del silencio medido en el audio, alineando con las palabras, y deja constancia en el manifiesto de 2489 limites con silencios menores de 120 ms. No se documentan la fuente original de las grabaciones, el recitador, la tasa de muestreo, el bitrate ni el procedimiento de validacion.

## Capacidades

- Almacenar audio de recitacion coranica segmentado por versiculo (6214 ficheros MP3).
- Proporcionar alineacion a nivel de aya entre audio y texto coranico mediante la nomenclatura `sura3 + aya3`.
- Suministrar metadatos verificables por fichero: duracion, SHA-256 y pruebas de limite y origen en `ayat/manifest.json`.
- Servir como material de entrenamiento o evaluacion para ASR en arabe coranico y para tareas de sincronizacion texto-audio.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues: no es un modelo.

## Casos de uso

- Entrenamiento y ajuste de modelos ASR en arabe coranico: el corpus ofrece 6214 segmentos etiquetados por sura y aya, lo que permite construir pares audio-transcripcion sin trabajo manual de segmentacion.
- Evaluacion de sistemas de sincronizacion texto-audio: el manifiesto con duraciones y limites de corte permite medir el error de alineacion de un sistema frente a una referencia documentada.
- Construccion de reproductores de recitacion con salto por versiculo: la nomenclatura `sura3 + aya3` permite mapear directamente la interfaz de usuario a ficheros concretos.
- Investigacion en qira'at: el repositorio se enmarca en un proyecto de lecturas coranicas, por lo que puede servir de base para comparar variantes de recitacion si se dispone de otros corpus del mismo autor.
- Verificacion de integridad de datos: los hashes SHA-256 del manifiesto permiten auditar que los ficheros descargados coinciden con la version publicada.
- Segmentacion y deteccion de silencios como caso de estudio: los 2489 limites con silencio inferior a 120 ms documentados son un conjunto de prueba realista para algoritmos de VAD y corte automatico.
- Creacion de lineas base de duracion por versiculo: las duraciones del manifiesto permiten estimar tiempos de recitacion y planificar temporizaciones en aplicaciones de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 4.1 GB para el repositorio completo; no requiere VRAM porque no hay inferencia de modelo.
- GPU: no aplica para el uso del corpus; para entrenar modelos ASR sobre el, se recomienda una GPU con al menos 16 GB de VRAM (RTX 4090, A100 40 GB o H100) segun el tamano del modelo y el tamano de lote.
- GPU de consumo: el corpus cabe en cualquier equipo; el entrenamiento de un ASR pequeno es viable en una RTX 3060 de 12 GB con precisión mixta y lotes reducidos.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI; el acceso se realiza descargando los MP3 y el `manifest.json` desde Hugging Face o mediante `huggingface_hub`.
- Latencia y throughput: no disponibles; dependen del sistema ASR o de procesamiento de audio que se construya sobre el corpus.

## Comparativa con modelos similares

| Criterio | qiraat-audio-tarabulsi | Corpus ASR generico (p. ej. Common Voice) | Modelo ASR arabe (p. ej. Whisper) |
|---|---|---|---|
| Tipo | Conjunto de datos de audio | Conjunto de datos de audio | Modelo de reconocimiento de voz |
| Tamano | 6214 MP3, 4.1 GB | Cientos de horas, multilingue | Pesos de red neuronal |
| Etiquetado | Aya y sura por fichero | Transcripcion por clip | No aplica |
| Licencia | no disponible | variable segun version | variable segun modelo |
| Uso directo | Segmentacion y evaluacion | Entrenamiento ASR general | Inferencia ASR |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; los modelos citados son referencias de categoria, no equivalentes funcionales.

## Limitaciones y advertencias

- No es un modelo: no genera texto, no razona y no tiene pesos ni arquitectura de red.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- No se documentan la fuente original del audio, el recitador, la tasa de muestreo ni el bitrate, lo que dificulta la reproducibilidad.
- El recorte por silencios puede introducir truncamientos en 2489 limites con silencio inferior a 120 ms; conviene revisar esos versiculos antes de usarlos como referencia.
- Solo cubre una recitacion concreta (tarabulsi, segun el nombre); no representa otras qira'at ni otros recitadores.
- No hay validacion humana ni metricas de calidad publicadas.
- El repositorio tiene 0 descargas y 1 like, por lo que no existe evidencia de uso o revision por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alwamry-qiraat/qiraat-audio-tarabulsi
- Manifiesto (ruta relativa en el repositorio): `ayat/manifest.json`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
