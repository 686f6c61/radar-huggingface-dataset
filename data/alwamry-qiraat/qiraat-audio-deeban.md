# alwamry-qiraat/qiraat-audio-deeban

## Resumen

qiraat-audio-deeban es un repositorio de audio publicado por el usuario alwamry-qiraat en Hugging Face, orientado a grabaciones de recitacion coranica segmentadas por versiculo (ayat). El repositorio contiene 6214 archivos MP3 correspondientes a 114 suras y 6214 ayat, con una nomenclatura de ficheros del tipo `ayat/<sura3><aya3>.mp3` y un manifest en `ayat/manifest.json` que incluye duracion por aya, hash sha256 y pruebas de segmentacion y origen. No es un modelo de IA entrenado en el sentido habitual (no hay pesos, arquitectura ni pipeline declarados), sino un conjunto de datos de audio con metadatos de segmentacion.

La version 2 del corte aplica limites situados en el punto medio del silencio medido a partir del propio audio, con coincidencia por palabras (cut_version=2-silence-mid). El manifest registra 3749 limites con un silencio corto inferior a 120 milisegundos. El tamano del repositorio es de 3,5 GB.

Su relevancia radica en que ofrece una segmentacion reproducible y verificable (hashes y pruebas por aya) de recitaciones completas, util para construir datasets de reconocimiento de voz, alineacion forzada o evaluacion de sistemas de audio en arabe coranico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un conjunto de datos de audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (recitacion coranica); no se declaran idiomas adicionales |
| Licencia | no disponible |
| Formato de pesos | no disponible; los datos son MP3 mas un manifest JSON |

## Arquitectura y entrenamiento

No se trata de un modelo neuronal: el repositorio no contiene pesos, configuracion de arquitectura ni informacion de entrenamiento. El contenido es un corpus de audio de 6214 archivos MP3 que cubren 114 suras y 6214 ayat, acompanado de un manifest en JSON con la duracion por aya, el sha256 de cada fichero y pruebas de los limites de segmentacion y de la fuente.

La innovacion tecnica declarada es el metodo de corte de la version 2: los limites entre ayat se fijan en el punto medio del silencio medido sobre el propio audio, con coincidencia de palabras, lo que da lugar a 3749 limites con silencio inferior a 120 ms registrados en el manifest. Esta aproximacion permite reproducir y auditar la segmentacion sin depender de marcas manuales.

## Capacidades

- Distribucion de audio de recitacion coranica segmentado por aya en 6214 ficheros MP3.
- Cobertura de 114 suras y 6214 ayat.
- Metadatos por aya: duracion, sha256 y pruebas de limite y de origen en `ayat/manifest.json`.
- Nomenclatura determinista de ficheros (`ayat/<sura3><aya3>.mp3`) que facilita el emparejamiento con texto.
- Verificacion de integridad mediante hashes sha256.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Construccion de un dataset de reconocimiento de voz en arabe coranico: los MP3 por aya y el manifest con duraciones permiten emparejar cada clip con su transcripcion y generar pares audio-texto de forma directa.
- Alineacion forzada y evaluacion de segmentadores: los limites de la version 2 (punto medio del silencio, 3749 limites por debajo de 120 ms) sirven como referencia para medir el error de algoritmos de deteccion de fronteras entre ayat.
- Verificacion de integridad de corpus: los sha256 del manifest permiten comprobar que los clips no se han alterado en procesos de copia o reprocesado.
- Desarrollo de aplicaciones de recitacion guiada: un reproductor puede cargar `ayat/<sura3><aya3>.mp3` y usar la duracion del manifest para resaltar cada aya en sincronia.
- Entrenamiento de sistemas de texto a voz o de recuperacion por audio en dominio religioso: el corpus ofrece recitaciones etiquetadas por versiculo y con limites auditables.
- Segmentacion y control de calidad de nuevas grabaciones: el esquema de corte y sus metricas (silencio menor de 120 ms) se puede replicar para validar nuevas recitaciones antes de incorporarlas al corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia de modelo: el repositorio son 3,5 GB de ficheros MP3 y un manifest JSON.
- Almacenamiento: aproximadamente 3,5 GB para el conjunto completo; no requiere VRAM.
- CPU: suficiente para decodificar MP3 y para calcular sha256 del manifest.
- GPU: no necesaria para el uso del corpus; puede requerirse si se emplea como datos de entrada para entrenar o evaluar modelos de audio.
- Despliegue: no hay servidor de inferencia; el consumo se hace mediante descarga directa de Hugging Face y lectura de `ayat/manifest.json` con cualquier cliente HTTP o biblioteca de audio.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada otros repositorios comparables ni datos de modelos de la misma categoria.

| Repositorio | Tamano | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| alwamry-qiraat/qiraat-audio-deeban | 3,5 GB | 6214 MP3 (114 suras) + manifest JSON | no disponible | publico en Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de IA: no incluye arquitectura, pesos ni pipeline; no debe emplearse como modelo de generacion.
- La licencia no esta declarada en la informacion disponible, por lo que el uso comercial de los audios y del manifest es incierto.
- No se especifican los idiomas soportados en metadatos; el contenido es recitacion coranica en arabe, pero la model card no lo declara formalmente.
- No se indica el origen exacto de las grabaciones ni los permisos asociados a las recitaciones empleadas.
- La segmentacion se basa en silencio medido (punto medio y umbral de 120 ms); los clips con continuidad sin pausa pueden presentar limites imprecisos.
- No hay informacion sobre calidad de audio, bitrate ni normalizacion de volumen de los MP3.
- No existe documentacion sobre desequilibrio entre suras (longitud de ayat muy variable), lo que puede afectar a datasets derivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alwamry-qiraat/qiraat-audio-deeban
