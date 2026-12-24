# alwamry-qiraat/qiraat-audio-banna

## Resumen

`alwamry-qiraat/qiraat-audio-banna` no es un modelo de lenguaje entrenado, sino un repositorio de datos publicado en Hugging Face con una coleccion de audio del Coran recitado por Mahmud Ali al-Banna en la transmision de Hafs an Asim, segmentada versiculo a versiculo. El repositorio contiene 6236 archivos MP3 correspondientes a las 114 suras y a los 6236 versiculos, organizados en la carpeta `ayat/` con el patron de nombres `<sura3><aya3>.mp3`, junto con un manifiesto `ayat/manifest.json` que registra la duracion de cada versiculo, su hash SHA-256 y pruebas de los limites de segmentacion.

El interes de este repositorio es su enfoque de curacion de datos de audio: la model card documenta que 488 versiculos fueron reconstruidos a partir de la grabacion de radio a 128 kbps con limites calculados y verificados, 19 versiculos fueron recortados de un prefijo sobrante, y 8 versiculos fueron re-segmentados desde la emision porque el archivo fuente estaba incompleto. Ademas, se identifican 3 versiculos con defectos en la grabacion original (repeticiones audibles) que no se han corregido.

El tamano del repositorio es de 0,8 GB. No se dispone de informacion sobre arquitectura, parametros ni contexto, ya que se trata de un conjunto de datos de audio y no de un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de datos de audio, no modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (recitacion coranica; no declarado en metadatos) |
| Licencia | no disponible |
| Formato de pesos | MP3 (audio) y JSON (manifiesto) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni pesos de red neuronal. Se trata de un dataset de audio formado por 6236 archivos MP3, uno por versiculo, con un manifiesto JSON que documenta duracion, SHA-256 y pruebas de limites de segmentacion.

La model card describe el proceso de curacion: la fuente original son los archivos de everyayah (mahmoud_ali_al_banna_32kbps) segmentados por versiculo; 488 versiculos se reconstruyeron desde la grabacion de radio a 128 kbps con limites verificados (`boundary.start = start_repaired_v3`), 19 versiculos se recortaron de un prefijo sobrante (`boundary.start = trimmed_lead_v5` con `lead_trim_seconds`), y 8 versiculos se re-segmentaron desde la emision (`boundary = broadcast_<start>/<end>`). Se documentan 3 versiculos con defectos en la fuente original (3:49, 14:21, 63:10) marcados como `source_defect` en el manifiesto de revision.

## Capacidades

- Almacenamiento y distribucion de audio coranico segmentado por versiculo (6236 archivos MP3).
- Manifiesto JSON con duracion por versiculo, SHA-256 y pruebas de limites de segmentacion.
- Trazabilidad de la curacion: campos de limite (`source`, `start_repaired_v3`, `trimmed_lead_v5`, `broadcast_<start>/<end>`) y de defectos (`source_defect`).
- No es un modelo generativo: no soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Entrenamiento de modelos de reconocimiento automatico del habla (ASR) en arabe coranico: los 6236 archivos segmentados por versiculo con manifiesto de duraciones y hashes permiten construir pares audio-transcripcion alineados.
- Investigacion en recitacion coranica (qiraat): el repositorio documenta la transmision de Hafs an Asim y la recitacion de Mahmud Ali al-Banna, util para estudios comparativos de estilo y pronunciacion.
- Aplicaciones de reproduccion de audio por versiculo: el patron de nombres `<sura3><aya3>.mp3` facilita la indexacion directa por sura y aya en aplicaciones moviles o web.
- Verificacion de integridad de datos: los hashes SHA-256 del manifiesto permiten validar la integridad de los archivos tras la descarga o la redistribucion.
- Analisis de calidad de segmentacion: los campos de limites y las marcas de defectos permiten auditar y filtrar los versiculos reconstruidos o con defectos de origen.
- Construccion de corpus de audio para investigacion en procesamiento de senal: duraciones por versiculo y marcas de recorte (`lead_trim_seconds`) son utiles para normalizacion y segmentacion automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 0,8 GB para el repositorio completo (6236 archivos MP3 y manifiesto JSON).
- VRAM: no aplica; no requiere GPU para su uso como dataset.
- GPU recomendadas: no aplica para el repositorio en si; para entrenar modelos ASR sobre estos datos se requeriria una GPU (no se especifica cual).
- Opciones de despliegue: descarga directa desde Hugging Face; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de repositorios comparables de audio coranico segmentado por versiculo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Idiomas no declarados en los metadatos de Hugging Face; la model card indica recitacion en arabe.
- 3 versiculos presentan defectos en la grabacion original (3:49, 14:21, 63:10) con repeticiones audibles; estan marcados como `source_defect` en el manifiesto.
- 488 versiculos reconstruidos desde la emision de radio a 128 kbps y 19 recortados de prefijos sobrantes; la calidad y los limites dependen de la verificacion documentada.
- La model card indica que el juicio final es auditivo, no solo de comprobacion automatica.
- Los metadatos de Hugging Face no declaran pipeline, licencia ni idiomas; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/alwamry-qiraat/qiraat-audio-banna
