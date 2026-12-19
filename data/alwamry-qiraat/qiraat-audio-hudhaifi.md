# alwamry-qiraat/qiraat-audio-hudhaifi

## Resumen

`qiraat-audio-hudhaifi` es un repositorio de datos alojado en Hugging Face por el usuario `alwamry-qiraat`, no un modelo de lenguaje con pesos entrenados. Contiene una colección de 6214 ficheros MP3 con recitaciones de audio del Corán, organizados por sura y aya (114 suras, 6214 ayat), junto con un manifiesto en JSON que documenta duración, hash SHA-256 y pruebas de origen y límites de cada corte.

El repositorio ocupa 2,9 GB y sigue una convención de nombres estricta: `ayat/<sura3><aya3>.mp3`, con identificadores de tres dígitos para sura y aya. La versión 2 del conjunto aplica un método de corte basado en el punto medio del silencio medido en el audio (etiqueta `cut_version=2-silence-mid`), con 1065 límites de silencio inferiores a 120 ms registrados en el manifiesto.

Su relevancia es la de un corpus de audio etiquetado y verificable para tareas de procesamiento de audio religioso: segmentación por versículo, alineación forzada, entrenamiento de modelos ASR o TTS sobre recitación coránica y evaluación de sistemas de transcripción. No se trata de un modelo entrenado, por lo que no aplican parámetros, contexto ni benchmarks de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de datos de audio, no modelo neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (contenido en árabe coránico según los ficheros descritos) |
| Licencia | no disponible |
| Formato de pesos | MP3 (audio) + JSON (manifiesto); no hay pesos de modelo |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene una arquitectura de red neuronal ni un proceso de entrenamiento. Es un conjunto de datos compuesto por 6214 ficheros MP3 de recitación coránica, uno por aya, distribuidos en 114 suras.

La innovación técnica documentada es el método de segmentación: la versión 2 (`cut_version=2-silence-mid`) coloca los límites de corte en el punto medio del silencio medido en la señal de audio, en lugar de en marcas temporales arbitrarias. El manifiesto `ayat/manifest.json` registra por cada aya la duración, el hash SHA-256 y la prueba de origen y de límite, lo que permite verificar la integridad y reproducibilidad del conjunto. Se documentan 1065 límites con silencios inferiores a 120 ms.

## Capacidades

- Repositorio de audio: 6214 ficheros MP3, uno por aya, con nomenclatura `ayat/<sura3><aya3>.mp3`.
- Cobertura completa: 114 suras y 6214 ayat.
- Manifiesto estructurado en JSON con duración, SHA-256 y metadatos de límites por fichero.
- Verificación de integridad mediante hashes SHA-256.
- Segmentación reproducible con el método `2-silence-mid`.
- No incluye capacidades de generación de texto, razonamiento, código, visión ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Entrenamiento y ajuste de modelos ASR para recitación coránica: el corpus ofrece 6214 segmentos alineados por aya con duración y hash, lo que permite construir pares audio-transcripción verificables.
- Sistemas de seguimiento de recitación en tiempo real: los límites por aya permiten sincronizar la posición del recitador con el texto coránico en aplicaciones de lectura asistida.
- Evaluación de modelos de transcripción: el manifiesto con SHA-256 y duraciones facilita reproducir experimentos y detectar ficheros corruptos o alterados.
- Generación de datasets derivados: los segmentos MP3 pueden convertirse a espectrogramas o embeddings de audio para tareas de clasificación de estilo de recitación (qira'at).
- Aplicaciones educativas de memorización: la segmentación por aya con límites en el punto medio del silencio facilita reproducir versículos individuales con pausas naturales.
- Investigación en alineación forzada: los límites documentados sirven como referencia para medir el error de alineadores automáticos sobre audio recitado.
- Archivado y preservación digital: el uso de hashes SHA-256 y metadatos de origen permite auditar la procedencia de cada fichero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica inferencia de modelo: el repositorio es un conjunto de datos de 2,9 GB.
- Almacenamiento: aproximadamente 2,9 GB para el conjunto completo en MP3.
- Memoria y VRAM: no se requiere GPU para consumir los ficheros; para procesarlos (ASR, alineación o embeddings) la VRAM dependerá del modelo que se utilice, no de este repositorio.
- Despliegue: descarga directa desde Hugging Face o mediante las librerías `huggingface_hub` / `datasets`; no hay servidor de inferencia asociado.
- Latencia y throughput: no disponibles; dependen del pipeline de audio que se construya sobre el corpus.

## Comparativa con modelos similares

| Conjunto | Tipo | Contenido | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qiraat-audio-hudhaifi | Dataset de audio | 6214 MP3, 114 suras, manifiesto JSON | 2,9 GB | no disponible | Hugging Face, 0 descargas, 0 likes |
| Alternativas de corpus coránico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre conjuntos comparables en la búsqueda proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo: no debe esperarse inferencia, generación de texto ni pesos entrenados.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los ficheros de audio.
- Idiomas no declarados en los metadatos de Hugging Face; el contenido descrito corresponde a recitación coránica en árabe.
- 1065 límites presentan silencios inferiores a 120 ms, lo que puede provocar cortes ajustados en algunos ayat.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, lo que indica ausencia de validación comunitaria.
- La fecha de creación y actualización registrada (diciembre de 2026) es posterior a la fecha actual, lo que conviene verificar antes de citar el recurso.
- No se documentan sesgos, tasas de alucinación ni métricas de calidad de audio más allá de los metadatos del manifiesto.

## Enlaces

- Hugging Face: https://huggingface.co/alwamry-qiraat/qiraat-audio-hudhaifi
- Manifiesto (ruta indicada en la model card): `ayat/manifest.json` dentro del repositorio
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
