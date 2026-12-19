# alwamry-qiraat/qiraat-audio-hosari

## Resumen

`qiraat-audio-hosari` es un repositorio de audio publicado por el usuario `alwamry-qiraat` en Hugging Face que contiene 6.211 archivos MP3 con la recitación del Corán por ayat (versículo), correspondientes a las 114 suras y 6.211 ayats. Cada archivo sigue la convención de nombres `ayat/<sura3><aya3>.mp3`, acompañado de un `ayat/manifest.json` con duración por ayat, hash SHA-256 y pruebas de límites y origen.

No se trata de un modelo de lenguaje ni de un modelo de IA en sentido estricto, sino de un dataset de audio empaquetado como repositorio de 3,9 GB. La versión 2 del material aplica un recorte de límites basado en el punto medio de silencios medidos en el audio (coincidencia de palabras, `cut_version=2-silence-mid`), con 1.043 límites con silencio inferior a 120 ms registrados en el manifest. Tres ayats no están disponibles: 56:30, 75:26 y 86:6.

Su relevancia radica en que proporciona una segmentación por versículo lista para usar en pipelines de ASR, alineación forzada, evaluación de modelos de reconocimiento de voz en árabe coránico o generación de subtítulos sincronizados, con trazabilidad criptográfica por archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de datos de audio, no es un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (recitacion coranica) |
| Licencia | no disponible |
| Formato de pesos | MP3 (audio) y JSON (manifest) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene pesos de un modelo neuronal. El contenido es un conjunto de 6.211 ficheros MP3 organizados en la carpeta `ayat/`, con nombres del tipo `<sura3><aya3>.mp3` (tres dígitos para la sura y tres para el ayat). El tamaño total del repositorio es de 3,9 GB.

El proceso de construcción documentado en la model card indica una segmentación por ayat realizada mediante detección de silencios y coincidencia de palabras, con versión de corte `2-silence-mid`: los límites se sitúan en el punto medio del silencio medido. Se registran 1.043 límites con silencios inferiores a 120 ms en el manifest, lo que señala casos donde la separación entre versículos es muy breve. El manifest incluye duración por ayat, hash SHA-256 y pruebas de límites y origen (`boundary/source proof`), lo que permite verificar integridad y trazabilidad de cada fichero.

## Capacidades

- Repositorio de audio, no de un modelo: no genera texto, código ni razonamiento.
- Contiene recitación completa del Corán en 6.211 ficheros MP3 (114 suras, 6.211 ayats).
- Segmentación por versículo con nomenclatura determinista `ayat/<sura3><aya3>.mp3`.
- Manifest JSON con duración, SHA-256 y pruebas de límites por ayat.
- Metadatos de versión de corte (`cut_version=2-silence-mid`) y recuento de límites con silencio inferior a 120 ms.
- Registro explícito de 3 ayats ausentes (56:30, 75:26, 86:6).
- No dispone de soporte de tool calling, agentes, visión, audio generativo ni capacidades multilingües más allá del árabe coránico.

## Casos de uso

- Entrenamiento y ajuste fino de modelos ASR en árabe coránico: los 6.211 MP3 segmentados por ayat permiten construir pares audio-transcripción alineados con el texto canónico del Corán, usando el manifest para validar duraciones y hashes.
- Evaluación de sistemas de alineación forzada (forced alignment): los límites por ayat y las pruebas de silencio permiten medir el error de alineación respecto a referencias conocidas.
- Generación de subtítulos sincronizados por versículo: la segmentación por ayat y el manifest con duración facilitan la creación de pistas de subtítulos con marcas de tiempo por versículo.
- Aplicaciones de recitación guiada o memorización (hifz): la división por ayat permite reproducir, repetir o comparar versículos individuales en interfaces de estudio.
- Investigación en procesamiento de audio religioso: el conjunto sirve como corpus de referencia para estudiar detección de silencios, segmentación y calidad de codificación MP3 en recitación.
- Auditoría de integridad de datasets: los hashes SHA-256 por fichero del manifest permiten verificar que el corpus no se ha alterado en pipelines de datos.
- Desarrollo de buscadores o índices por versículo: la nomenclatura determinista y el manifest habilitan indexación directa de audio por sura y ayat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 3,9 GB para el repositorio completo; no requiere VRAM para su uso como dataset.
- Inferencia: no aplica (no es un modelo); el consumo de recursos depende del sistema que consuma el audio (ASR, alineador, reproductor).
- GPU recomendadas: no disponibles; para entrenar modelos ASR sobre este corpus se recomienda una GPU con al menos 16-24 GB de VRAM (por ejemplo, RTX 4090, A100 o H100) según el tamaño del modelo de reconocimiento.
- Cabe en GPU consumer: sí, en la medida en que el audio se procesa con modelos ASR pequeños o medianos; el repositorio en sí no ocupa VRAM.
- Opciones de despliegue: descarga directa desde Hugging Face, servidores de ficheros estáticos, o carga en pipelines de entrenamiento (por ejemplo, con `datasets` o scripts personalizados que lean el manifest JSON).
- Latencia y throughput: no disponibles; dependen del codificador MP3 y del modelo que consuma el audio.

## Comparativa con modelos similares

| Repositorio | Tipo | Contenido | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alwamry-qiraat/qiraat-audio-hosari | Dataset de audio | 6.211 MP3 por ayat, manifest JSON | 3,9 GB | no disponible | Hugging Face |
| Quranic audio datasets (p. ej. everyayah) | Dataset de audio | Recitaciones por ayat de varios recitadores | variable | variable segun fuente | web publica |
| Modelos ASR en arabe (p. ej. Whisper, MMS) | Modelo | Reconocimiento de voz | variable | variable | Hugging Face |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas; la tabla anterior es orientativa y no incluye metricas de rendimiento.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse como tal ni usarse para generacion de texto, codigo o razonamiento.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el material es recitación coránica y puede estar sujeto a derechos del recitador y de la grabación.
- Tres ayats ausentes: 56:30, 75:26 y 86:6 no están incluidos, lo que impide un corpus completo sin tratamiento adicional.
- 1.043 límites con silencio inferior a 120 ms: la segmentación puede presentar cortes muy ajustados entre versículos, con riesgo de solapamiento o truncamiento en algunos ficheros.
- Idioma único: el contenido es exclusivamente árabe coránico; no cubre árabe moderno estándar ni otros dialectos.
- Calidad de audio no documentada: no se especifican bitrate, frecuencia de muestreo ni condiciones de grabación en la información disponible.
- Trazabilidad limitada a hashes y límites: el manifest no documenta el proceso completo de generación ni la fuente original de las grabaciones.
- Advertencia de uso responsable: al tratarse de texto religioso, cualquier aplicación debe respetar la integridad de la recitación y evitar manipulaciones del audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alwamry-qiraat/qiraat-audio-hosari
- Manifest del corpus: https://huggingface.co/alwamry-qiraat/qiraat-audio-hosari/blob/main/ayat/manifest.json
- Carpeta de audio: https://huggingface.co/alwamry-qiraat/qiraat-audio-hosari/tree/main/ayat
