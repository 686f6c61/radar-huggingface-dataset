# alwamry-qiraat/qiraat-audio-banna

## Resumen

qiraat-audio-banna es un repositorio de audio publicado por el usuario alwamry-qiraat en Hugging Face, con un tamaño aproximado de 0,4 GB. No se trata de un modelo de inteligencia artificial entrenado, sino de un conjunto de datos de audio consistente en grabaciones de recitación coránica del recitador Mahmud Ali al-Banna, según la transmisión Hafs 'an 'Asim, segmentadas versículo a versículo (aya a aya) a partir de la fuente everyayah.

El repositorio organiza los archivos como `ayat/<sura3><aya3>.mp3`, es decir, un archivo MP3 por cada versículo, identificado con tres dígitos para la sura y tres para la aya. Incluye además un manifiesto `ayat/manifest.json` con la duración de cada versículo, su hash SHA-256 y pruebas de frontera y de origen. La model card indica 114 suras y un número de ayat no especificado, y menciona explícitamente "0 mp3 files", lo que sugiere que el contenido podría no estar presente o que la cifra no se actualizó.

Su relevancia radica en el uso como corpus de audio etiquetado y verificado criptográficamente para tareas de procesamiento de voz en árabe coránico, como reconocimiento automático de recitación (ASR), segmentación por versículos o alineación de texto y audio. No hay información sobre arquitectura de modelo, parámetros ni contexto porque no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un conjunto de datos de audio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el contenido es recitación coránica en árabe) |
| Licencia | no disponible |
| Formato de pesos | no disponible (archivos MP3 y manifiesto JSON) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni pesos. Su estructura es un directorio `ayat/` con archivos MP3 nombrados con el patrón `<sura3><aya3>.mp3` (tres dígitos para la sura y tres para la aya) y un archivo `manifest.json` que documenta, por versículo, la duración, el hash SHA-256 y pruebas de frontera y de origen.

La fuente declarada es everyayah y la transmisión indicada es Hafs 'an 'Asim, con el recitador Mahmud Ali al-Banna. No se dispone de información sobre el proceso de segmentación, la tasa de muestreo, el bitrate ni la metodología de verificación más allá de lo indicado en el manifiesto.

## Capacidades

- Almacenamiento de audio MP3 de recitación coránica segmentado por versículos.
- Manifiesto JSON con duración, hash SHA-256 y pruebas de frontera y origen por cada aya.
- Organización determinista de archivos por sura y aya, apta para indexación automática.
- No es un modelo generativo: no ofrece generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling, soporte de agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni capacidades de audio como modelo (solo como datos).

## Casos de uso

- Entrenamiento de sistemas ASR para recitación coránica: el corpus segmentado por versículos permite entrenar o ajustar modelos de reconocimiento de voz en árabe clásico con alineación exacta entre audio y texto coránico.
- Evaluación de modelos de reconocimiento de recitación: el manifiesto con duraciones y hashes permite construir conjuntos de test reproducibles y verificar la integridad de los datos.
- Alineación texto-audio (forced alignment): los archivos por aya y sus duraciones conocidas facilitan la alineación forzada de transcripciones coránicas con el audio.
- Segmentación automática de recitación: los datos etiquetados por versículo sirven para entrenar detectores de fronteras entre ayat.
- Aplicaciones de estudio y memorización del Corán: un reproductor puede cargar directamente `ayat/<sura3><aya3>.mp3` y mostrar la aya correspondiente.
- Verificación de integridad de datasets: los hashes SHA-256 del manifiesto permiten auditar la procedencia y detectar archivos corruptos o modificados.
- Investigación en procesamiento de voz árabe: corpus de referencia para modelos de síntesis, diarización o análisis prosódico de recitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia de modelo: el repositorio es un conjunto de datos de audio de aproximadamente 0,4 GB.
- Almacenamiento: unos 0,4 GB en disco para el repositorio completo.
- Reproducción: cualquier dispositivo capaz de decodificar MP3; no requiere GPU.
- Procesamiento de los datos (ASR, alineación): la carga depende del modelo que se use sobre el corpus, no del corpus en sí.
- Opciones de descarga: `huggingface_hub` o `git clone` con Git LFS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos sobre repositorios comparables de audio coránico segmentado por versículos.

## Limitaciones y advertencias

- La model card indica "0 mp3 files", por lo que el contenido de audio podría no estar presente o la cifra podría estar desactualizada; conviene verificar el repositorio antes de usarlo.
- El número de ayat no se especifica ("? ayat"), lo que impide confirmar la cobertura completa del Corán.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe consultarse al autor antes de cualquier uso en producción.
- No se indican idiomas en los metadatos, aunque el contenido es recitación en árabe.
- No hay información sobre tasa de muestreo, bitrate, calidad de audio ni metodología de segmentación.
- Al tratarse de un dataset y no de un modelo, no dispone de capacidades generativas, tool calling ni agentes.
- El uso de grabaciones de recitación coránica puede estar sujeto a consideraciones culturales y religiosas adicionales según el contexto de aplicación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alwamry-qiraat/qiraat-audio-banna
- Fuente citada en la model card: everyayah (no se proporciona URL directa en la información disponible)
