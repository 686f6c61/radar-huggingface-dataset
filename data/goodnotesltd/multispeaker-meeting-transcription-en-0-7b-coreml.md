# GoodnotesLtd/multispeaker-meeting-transcription-en-0.7b-coreml

## Resumen

Multispeaker meeting transcription, English, 0.7B, Core ML es un modelo de reconocimiento automático del habla (ASR) para Macs con Apple silicon, desarrollado por Goodnotes Ltd. Transcribe reuniones y llamadas separando las palabras de cada hablante, incluso cuando varias personas hablan simultáneamente. No realiza diarización por sí mismo: requiere un diarizador externo que indique qué hablante interviene en cada momento (marcas de 0 a 1 cada 80 ms, hasta 8 hablantes).

El modelo es un ajuste fino (finetune) de BUT-FIT/Pandemonium, que a su vez deriva de NVIDIA Parakeet-TDT-0.6b-v3. El encoder se ejecuta una vez por hablante y en cuatro puntos del mismo los hablantes "se escuchan" entre sí (capas conjuntas), produciendo por hablante una fila de unidades de palabra con marcas temporales. Se distribuye con pesos cuantizados a 8 bits en formato Core ML y ofrece dos funciones con los mismos pesos: `after` (ventanas de 60 s sobre grabaciones finalizadas) y `live` (ventanas de 10 s con actualización cada 1,92 s para audio en curso).

Es relevante porque lleva la transcripción multihablante de reuniones al entorno local de macOS sin dependencia de servicios en la nube, con un tamaño de repo de 1,5 GB y licencia CC BY 4.0. Incluye además un modelo auxiliar de 3 millones de pesos que restituye mayúsculas, puntuación y formas contraídas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo Conformer (derivado de Parakeet-TDT-0.6b-v3) con capas conjuntas entre hablantes, condicionado por hablante y con cabecera de texto (text head) no entrenada en el ajuste |
| Parametros totales | No disponible (repo de 1,5 GB; los archivos del encoder y la cabecera de texto suman 736.714.245 bytes en 8 bits; modelo auxiliar de puntuación de 3 millones de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventanas de 60 s en `after` (con hasta 10 s de contexto adicional por lado) y ventanas de 10 s en `live` (una nueva cada 1,92 s) |
| Tipos de cuantizacion | Pesos de 8 bits en Core ML (coremltools 9.0, PyTorch 2.9.1) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML (`.mlmodelc`), más `vocab.json`, `word-lists.bin`, `form.bin`/`form.json` y `metadata.json` |

## Arquitectura y entrenamiento

Parte de los pesos publicados de BUT-FIT/Pandemonium (revisión `92909594c6e3d47e1a98c261eaaf045b907bb1b1`). Se entrenaron todos los pesos del encoder durante 1.064 pasos, con 40 minutos de audio por paso; la cabecera de texto no se entrenó. Después se convirtió a Core ML con cuantización a 8 bits. El modelo requiere un diarizador externo que proporcione las marcas de actividad por hablante: el encoder se ejecuta una vez por hablante y en cuatro puntos del recorrido los hablantes se condicionan mutuamente (archivos `joint0` a `joint3`). La salida es una fila de unidades de palabra con marcas temporales por hablante. Existen listas de palabras (`word-lists.bin`) para búsqueda por haz (beam search) que favorece palabras reales; sin ellas puede tomarse la mejor unidad de palabra en cada instante.

El modelo auxiliar de 3 millones de pesos se entrenó sobre unas 42 horas de las mismas grabaciones (23 % procedentes de Earnings-21) y añade mayúsculas, comas, puntos, signos de interrogación y formas contraídas ("we're"), además de convertir palabras numéricas en dígitos. Los datos de entrenamiento del encoder incluyen AMI Meeting Corpus (122 reuniones con micrófono lejano, 71,3 h, 45,4 %; y 31 reuniones con mezcla de auriculares, 19,2 h, 16,5 %), NOTSOFAR-1 (72 reuniones del conjunto de entrenamiento), VoxPopuli y Earnings-21. No se indica en la información disponible si hubo RLHF, DPO u otras técnicas de alineación.

## Capacidades

- Transcripción de reuniones y llamadas en inglés con separación por hablante (hasta 8 hablantes) condicionada por un diarizador externo.
- Manejo de habla simultánea (solapamiento de hablantes) gracias a las capas conjuntas del encoder.
- Procesamiento de audio de formato largo: modo `after` para grabaciones finalizadas (ventanas de 60 s con 10 s de contexto por lado) y modo `live` para audio en tiempo real (ventanas de 10 s cada 1,92 s).
- En modo `live`, una palabra se considera final cuando termina al menos 2,96 s antes del final de la ventana; en un M4 Pro, la primera aparición de una palabra llegó 1,4 s después de emitirse y la versión final 3,9 s después (medianas).
- Restitución de mayúsculas, puntuación y formas contraídas mediante un modelo auxiliar de 3 millones de pesos, más conversión de palabras numéricas a dígitos.
- Búsqueda por haz con listas de palabras para mejorar la precisión léxica.
- No se mencionan soporte de tool calling, capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción de reuniones locales en macOS: grabar una reunión con un único micrófono lejano y obtener el texto separado por hablante ejecutando el modelo en el Mac, sin enviar audio a la nube, aprovechando las ventanas de 60 s del modo `after`.
- Actas de llamadas comerciales: procesar grabaciones de llamadas de negocios (el modelo se evaluó sobre Earnings-22 con 10,0 errores por cada 100 palabras en modo solo texto) y generar borradores de acta con hablantes identificados.
- Subtitulado o transcripción casi en tiempo real de videollamadas: usar el modo `live` con ventanas de 10 s y un diarizador que aporte las marcas de hablante con hasta 1 s de retraso, aceptando mayor tasa de error y reprocesando después con `after`.
- Edición y búsqueda de archivos de audio: indexar grabaciones históricas de reuniones y permitir búsquedas por hablante y palabra clave gracias a las marcas temporales por unidad de palabra.
- Aplicaciones de notas en Mac: integrar el modelo en una app de notas para convertir en texto legible (con mayúsculas y puntuación del modelo auxiliar) reuniones o clases grabadas.
- Evaluación e investigación en ASR multihablante: reproducir los resultados publicados sobre Earnings-22, EdAcc, AMI, NOTSOFAR-1 y CHiME-6 para comparar diarizadores o estrategias de decodificación en un entorno Apple silicon.

## Benchmarks y rendimiento

Resultados publicados por el autor del modo `live` (29 de diciembre de 2026, esta forma Core ML y con listas de palabras). La métrica son errores (palabras omitidas, añadidas o incorrectas) por cada 100 palabras frente a transcripciones humanas; en todas las filas excepto la primera, una palabra atribuida al hablante equivocado cuenta también como error. Las marcas de hablante provinieron de Nemotron-3-Diarization durante la grabación.

| Grabaciones | Número | Horas | Errores / 100 palabras |
|---|---:|---:|---:|
| Earnings-22, llamadas de negocios (solo palabras) | 61 | 12,1 | 10,0 |
| EdAcc, videollamadas de dos personas | 60 | 9,8 | 15,0 |
| AMI, un micrófono lejano | 11 | 6,9 | 16,0 |
| NOTSOFAR-1, un micrófono lejano | 43 | 4,5 | 21,0 |
| CHiME-6, cenas en casa | 4 | 4,0 | 51,4 |

Advertencia del autor: otras reuniones de AMI y NOTSOFAR-1 forman parte de los datos de entrenamiento, y no es posible verificar los datos de entrenamiento de los modelos base a nivel de grabación individual.

## Requisitos de hardware

- Plataforma: Macs con Apple silicon y macOS 15 o posterior. El repositorio solo contiene archivos de modelo; el programa anfitrión debe cortar las ventanas, ejecutar la búsqueda de palabras, aplicar puntuación y convertir palabras numéricas en dígitos.
- VRAM/memoria: no disponible de forma explícita; el repo ocupa 1,5 GB y los pesos están cuantizados a 8 bits. El autor recomienda cargar una función a la vez cuando la memoria sea escasa (`after` o `live`).
- Compilación inicial: macOS compila cada función la primera vez que se carga, unos 45 s para `after` y 19 s para `live` en un M4 Pro; las cargas posteriores tardan unos 0,3 s.
- Latencia en modo `live` (M4 Pro): la primera aparición de una palabra llega 1,4 s después de emitirse y la versión final 3,9 s después (medianas); una palabra se considera final 2,96 s antes del final de la ventana.
- No aplica a GPU NVIDIA ni a despliegues con vLLM, llama.cpp, Ollama o TGI: el formato es exclusivamente Core ML.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / ventana | Multihablante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GoodnotesLtd multispeaker-meeting-transcription-en-0.7b-coreml | No disponible en detalle (repo 1,5 GB, pesos 8 bits) | 60 s (`after`) / 10 s (`live`) | Sí, condicionado por diarizador externo (hasta 8 hablantes) | CC BY 4.0 | Hugging Face (Core ML) |
| BUT-FIT/Pandemonium | No disponible | No disponible | Sí | No disponible | Hugging Face |
| NVIDIA Parakeet-TDT-0.6b-v3 | 0,6B | No disponible | No disponible en la información | No disponible | Hugging Face |
| NVIDIA Nemotron-3-Diarization | No disponible | No disponible | Diarización (no ASR) | No disponible | Hugging Face |

Los datos de parámetros, contexto y licencia de los modelos comparables no aparecen en la información proporcionada, por lo que la comparación se limita a lo indicado.

## Limitaciones y advertencias

- Solo inglés; el texto bruto sale en minúsculas, sin signos y con números escritos como palabras hasta que se aplica el modelo auxiliar.
- Requiere un diarizador externo y un programa anfitrión que no se incluye en el repositorio (corte de ventanas, unión de ventanas, búsqueda por haz, puntuación, conversión de números).
- En modo `live`, las marcas de hablante del diarizador pueden llegar hasta 1 s tarde respecto al audio, y el texto en directo tiene más errores que el procesado con `after`; se recomienda reprocesar la grabación completa al terminar.
- Evaluación: CHiME-6 (cenas en casa) muestra 51,4 errores por cada 100 palabras; las salas domésticas con ruido y solapamiento alto son un punto débil claro.
- Contaminación de datos: parte de AMI y NOTSOFAR-1 está en el entrenamiento, por lo que los resultados sobre esos corpus no son una medida limpia de generalización.
- Licencia CC BY 4.0: permite uso comercial con atribución; existen condiciones adicionales en `LICENSES.md`.
- Ni BUT Speech@FIT ni NVIDIA fabricaron, revisaron ni respaldan este modelo, según declara el autor.
- Riesgo de alucinación no cuantificado en la información disponible; como en todo ASR, existen errores de sustitución que pueden alterar nombres propios o términos técnicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GoodnotesLtd/multispeaker-meeting-transcription-en-0.7b-coreml
- Licencias: https://huggingface.co/GoodnotesLtd/multispeaker-meeting-transcription-en-0.7b-coreml/blob/main/LICENSES.md
- Modelo base Pandemonium: https://huggingface.co/BUT-FIT/Pandemonium
- Modelo base original Parakeet-TDT-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Diarizador empleado en las pruebas: https://huggingface.co/nvidia/Nemotron-3-Diarization
- AMI Meeting Corpus: https://groups.inf.ed.ac.uk/ami/corpus/
- NOTSOFAR-1 Challenge: https://github.com/microsoft/NOTSOFAR1-Challenge
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
