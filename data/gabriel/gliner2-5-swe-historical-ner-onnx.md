# Gabriel/gliner2.5-swe-historical-ner-onnx

## Resumen

`Gabriel/gliner2.5-swe-historical-ner-onnx` es una exportación a ONNX de un modelo de reconocimiento de entidades nombradas (NER) en modo zero-shot, especializado en sueco histórico. Se obtiene afinando `fastino/gliner2.5-multi-v1` (licencia Apache 2.0) sobre corpus diacrónicos y documentación de archivo, y se distribuye en un único grafo de 125 MB con pesos cuantizados a 4 bits que puede ejecutarse tanto en CPU como en WebGPU dentro del navegador. El proyecto nace de las necesidades de RA-ATR, la herramienta de etiquetado asistido del Archivo Nacional de Suecia (Riksarkivet), para sugerir anotaciones sobre transcripciones de documentos entre los siglos XVI y XIX.

El modelo está pensado para seis tipos cerrados (persona, lugar, fecha, ocupación, organización y suma de dinero) y admite además tipos nuevos definidos mediante una descripción textual en el prompt, lo que lo convierte en un NER configurable sin reentrenamiento. Su interés práctico es doble: cubre un dominio poco atendido (sueco de los siglos XVI a XIX, con variación ortográfica y tipográfica) y lo hace con una huella de 0,4 GB en el repositorio, apta para despliegue local o en cliente.

La versión actual, publicada el 30 de diciembre de 2026, añade entrenamiento sobre páginas de archivo transcritas; conserva los mismos nombres y formas de entrada y salida que la versión anterior. El modelo se evalúa oficialmente sobre el split de evaluación de SWENER-1800, con F1 exacto entre 0,65 y 0,81 según el tipo de entidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador tipo transformer (familia GLiNER 2.5) con cabecera de puntuación de spans y de límites de entidad (begins/ends); grafo ONNX propio, sin la búsqueda de nombres de la librería `gliner2` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible; en la práctica, RA-ATR consulta spans de hasta 24 palabras |
| Tipos de cuantizacion | 4 bits (fichero `model_q4.onnx`, 125 MB) |
| Idiomas soportados | sueco (`sv`), con foco en sueco histórico (siglos XVI-XIX) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_q4.onnx`), `vocabulary.json`, `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo parte de `fastino/gliner2.5-multi-v1`, un codificador multilingüe de la familia GLiNER 2.5 que puntúa, por cada span candidato y cada tipo de entidad, una probabilidad (salida `out` de forma `[c, q]` tras sigmoide) y, en paralelo, estima la probabilidad de que una entidad comience o termine en cada posición (`begins` y `ends`, forma `[l+1, q]`). La exportación no estándar del autor elimina la búsqueda de spans de la librería `gliner2`: el consumidor debe restringir la evaluación a los tramos situados entre los 32 puntos de inicio y los 32 puntos de final más probables, y aplicar NMS por solapamiento, tal como hace RA-ATR.

El entrenamiento adicional se realizó sobre SWENER-1800 (CC BY 4.0), SUCX 3.0 NER (CC BY 4.0), cartas medievales suecas de 1380-1382 etiquetadas por Pontus Henningsson, textos suecos diacrónicos de Riksarkivet (MIT) con etiquetas generadas en parte por Gemma 4 31B, 12 000 pasajes de registros manuscritos transcritos y 2 514 pasajes de registros con anotación humana. Los textos se trocearon, las consignas de tipos se variaron en redacción y orden y se preservaron las mayúsculas. El vocabulario se recortó eliminando unidades léxicas no usadas por sueco y sueco-inglés. No se documenta uso de RLHF o DPO.

## Capacidades

- NER zero-shot en sueco histórico para personas, lugares, fechas, ocupaciones, organizaciones y sumas de dinero.
- NER configurable: el usuario describe un tipo nuevo en el prompt (por ejemplo, "ship" o "time of day") y el modelo lo puntúa. El rendimiento cae en tipos no vistos (F1 parcial de 0,52 en horas del día y 0,12 en síntomas en evaluaciones previas a la cuantización, con umbral 0,3).
- Detección de límites de entidad mediante las salidas `begins` y `ends`, útil para filtrar spans candidatos antes de inferir.
- Ejecución en navegador con ONNX Runtime y WebGPU, o en CPU.
- Integración en herramientas de etiquetado asistido: RA-ATR lo usa para proponer etiquetas sobre transcripciones de archivo.
- Idiomas: sueco. No se ha medido su rendimiento en otros idiomas ni en sueco moderno.
- No ofrece generación de texto, visión, audio, matemáticas ni razonamiento general.

## Casos de uso

- Etiquetado asistido de transcripciones de archivo: RA-ATR lo emplea para sugerir spans de persona, lugar, fecha, ocupación, organización y dinero en transcripciones manuscritas de los siglos XVI-XIX, reduciendo el tiempo de revisión humana.
- Indexación y búsqueda de documentos históricos: extracción automática de personas y lugares sobre digitalizaciones de parish records, certificates y registros municipales para construir índices navegables.
- Enriquecimiento de corpus de investigación: generación de capas de anotación sobre corpus diacrónicos de Riksarkivet (mini_cleaned_diachronic_swe) para estudios lingüísticos o cartografía de entidades.
- Onomástica y demografía histórica: detección de personas (con título o profesión) y sumas de dinero en cuentas y libros de cuentas para extraer estructuras de propiedad y precios.
- Procesamiento en cliente en archivos personales: el modelo cabe en 125 MB y puede correr con WebGPU en el navegador de un investigador para anonimizar o indexar localmente un lote de digitalizaciones, sin enviar datos a un servidor.
- Búsqueda con tipos definidos por el usuario: la API de GLiNER permite consultar la misma transcripción con consignas como "ship" o "time of day" para tareas de minería documental ad hoc.
- Integración en pipelines de gestión documental: servicio ONNX en microservicio para enriquecer metadatos de documentos históricos digitalizados a escala de archivo.

## Benchmarks y rendimiento

Evaluación sobre el split de evaluación de SWENER-1800 (prensa del siglo XIX). F1 exacto (el inicio y el final coinciden con la anotación del experto) y F1 "touching" (comparte al menos una palabra con la anotación del experto):

| Tipo | F1 exacto | F1 touching |
|---|---|---|
| persona | 0,81 | 0,96 |
| lugar | 0,72 | 0,88 |
| fecha | 0,74 | 0,87 |
| ocupación | 0,80 | 0,84 |
| organización | 0,65 | 0,73 |
| dinero | 0,77 | 0,90 |

Otras mediciones del autor:

- Sobre 75 cartas medievales anotadas por expertos y no usadas en entrenamiento, la versión previa a la cuantización alcanzó 0,96 en personas y 0,96 en lugares (touching).
- En tipos no vistos, 0,52 touching para horas del día y 0,12 para síntomas con umbral 0,3, en la versión previa a la cuantización.
- No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- Tamaño del repositorio: 0,4 GB; el único fichero de pesos (`model_q4.onnx`) ocupa 125 MB.
- Inferencia en CPU: posible, dado el grafo de 125 MB en 4 bits.
- Inferencia en GPU: compatible con ONNX Runtime y WebGPU; funciona en navegadores con WebGPU habilitado.
- VRAM estimada: no disponible de forma explícita; por el tamaño del fichero de pesos, se espera una huella muy inferior a 1 GB, lo que lo hace apto para GPUs consumer modestas (por ejemplo, RTX 3050 o superiores) y para ejecución en CPU.
- Opciones de despliegue: ONNX Runtime (CPU y WebGPU). No es compatible con `gliner2` por el cambio de grafo; no hay build de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas cuantitativas del autor frente a alternativas de la misma tarea. Los modelos comparables en categoría son GLiNER 2.5 multilingüe (base del que deriva) y modelos suecos de NER de dominio general como los entrenados sobre SUCX, pero no hay datos disponibles para esa comparación en la información proporcionada.

| Modelo | Tamaño | Contexto | Rendimiento en sueco histórico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gliner2.5-swe-historical-ner-onnx | 125 MB (4 bits) | no disponible | F1 exacto 0,65-0,81 en SWENER-1800 (ver tabla) | Apache 2.0 | ONNX en HF |
| fastino/gliner2.5-multi-v1 | no disponible | no disponible | no disponible (base) | Apache 2.0 | HF |
| Modelos NER suecos de dominio general | no disponibles | no disponibles | no disponibles | no disponibles | no disponibles |

## Limitaciones y advertencias

- No se ha medido en idiomas distintos del sueco ni en sueco moderno; su uso fuera de sueco histórico puede degradarse.
- Las ocupaciones y las organizaciones son los tipos con peor rendimiento (F1 exacto 0,80 y 0,65 respectivamente).
- Los títulos (por ejemplo, tratamientos) se etiquetan como parte del nombre de la persona, tal como en los datos de entrenamiento; conviene ajustar el postprocesado si no se desea ese comportamiento.
- Los tipos no vistos funcionan peor: se documentan F1 touching de 0,52 y 0,12 en dos ejemplos, con umbral 0,3.
- Parte de las etiquetas de entrenamiento (en especial los tipos secundarios y los pasajes manuscritos) provienen de modelos (Gemma 4 31B) y no de anotación humana, lo que puede introducir ruido y sesgos.
- El modelo no viene con búsqueda de spans: el consumidor debe implementar la selección de candidatos (`begins`/`ends`) y el NMS, o adoptar el esquema de RA-ATR (spans de hasta 24 palabras, top-32 por extremo).
- Se recomienda revisión humana antes de usar las anotaciones en producción, tal como indica el propio autor.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribución y el aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Gabriel/gliner2.5-swe-historical-ner-onnx
- Modelo base: https://huggingface.co/fastino/gliner2.5-multi-v1
- RA-ATR (herramienta de etiquetado asistido del Archivo Nacional de Suecia): https://github.com/AI-Riksarkivet/ra-atr
- Dataset SWENER-1800: https://huggingface.co/datasets/Riksarkivet/swener_1800
- Dataset SUCX 3.0 NER: https://huggingface.co/datasets/KBLab/sucx3_ner
- Dataset mini_cleaned_diachronic_swe: https://huggingface.co/datasets/Riksarkivet/mini_cleaned_diachronic_swe
- Tesis Old Swedish Entities: https://urn.kb.se/resolve?urn=urn:nbn:se:lnu:diva-148739
- SDHK (Archivo Nacional de Suecia): https://sok.riksarkivet.se/sdhk
- Gemma 4 31B (etiquetado auxiliar): https://huggingface.co/google/gemma-4-31B-it-qat-w4a16-ct
