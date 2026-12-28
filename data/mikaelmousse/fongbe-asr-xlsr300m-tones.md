# mikaelmousse/fongbe-asr-xlsr300m-tones

## Resumen

El modelo `mikaelmousse/fongbe-asr-xlsr300m-tones` es un sistema de reconocimiento automático del habla (ASR) especializado en fongbe (fon), una lengua tonal de Benin, desarrollado por M. A. Mousse (Institut Universitaire de Technologie, Université de Parakou). Se trata de un ajuste fino de `facebook/wav2vec2-xls-r-300m` con una cabeza CTC de 59 símbolos que incluye las marcas de tono (alto, bajo, ascendente y descendente) como diacríticos combinantes en Unicode NFD.

El modelo resuelve un problema poco cubierto: la transcripción de una lengua de bajos recursos preservando la información tonal, que en fongbe es fonológica y no meramente ortográfica. Se entrenó sobre 100 horas del corpus `JML-fon-speech-v1` (46.632 enunciados, 649 hablantes) con división estricta por hablante. Es relevante porque forma parte del estudio ToNiC (Tone-Noise Correction) sobre corrección de ruido tonal mediante canales de anotación estimados a partir de transcripciones repetidas, y porque publica código, particiones y logs de entrenamiento de forma abierta.

Arquitectura transformer convolucional (wav2vec2) de 300 millones de parámetros, licencia Apache-2.0 y disponible en formato de pesos de Hugging Face transformers con la pipeline `automatic-speech-recognition`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer con front end convolucional) + cabeza CTC |
| Parametros totales | 300 millones (modelo base `facebook/wav2vec2-xls-r-300m`) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de ASR por frames; entrada de audio mono a 16 kHz) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos entrenados en fp16) |
| Idiomas soportados | fongbe (fon) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento CC-BY-4.0 |
| Formato de pesos | safetensors / formato transformers (`AutoModelForCTC`, `Wav2Vec2Processor`) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/wav2vec2-xls-r-300m` y sustituye la cabeza por una clasificación CTC sobre 59 símbolos: token blank, frontera de palabra, 22 consonantes y 7 vocales multiplicadas por 5 clases tonales. El ajuste fino se hizo sobre todo el transformer manteniendo congelado el front end convolucional, con AdamW (5e-5 en el encoder, 1e-3 en la cabeza), 8 épocas y precisión fp16 en 2 GPU T4 (Kaggle). El checkpoint se seleccionó sobre el conjunto de desarrollo y la decodificación es greedy, sin modelo de lenguaje.

Los datos proceden del split `train100` de `JML-fon-speech-v1`: 46.632 enunciados, 100,0 horas y 649 hablantes. La partición garantiza que los hablantes de desarrollo y test nunca aparecen en entrenamiento, y que ningún texto sin tonos de esos splits aparece en entrenamiento; las particiones se publican con sumas SHA-256. Las etiquetas se usaron tal cual se publicaron, sin corrección de ruido tonal para este checkpoint (esa corrección corresponde a la propuesta ToNiC del estudio).

## Capacidades

- Transcripción de voz a texto en fongbe con marcas de tono embebidas como diacríticos combinantes en Unicode NFD.
- Salida en minúsculas, sin puntuación ni dígitos, con frontera de palabra explícita en el alfabeto CTC.
- Decodificación greedy sin modelo de lenguaje, por lo que el modelo es una pieza base para pipelines que añadan LM o corrección posterior.
- No soporta tool calling, function calling, modo agente ni razonamiento multietapa: es un modelo exclusivamente de ASR.
- No tiene capacidades de visión ni de audio más allá de la transcripción.
- Capacidad multilingüe: monolingüe en fon, aunque el modelo base XLS-R tiene preentrenamiento multilingüe del que hereda representaciones.

## Casos de uso

- Transcripción de corpus lingüísticos de fongbe: el modelo produce las marcas tonales necesarias para estudios fonológicos, con salida en NFD que se puede normalizar y comparar directamente con transcripciones de referencia.
- Subtitulado y documentación de material audiovisual en fongbe: adecuado para grabaciones de habla leída en las que el modelo fue entrenado, con 100 horas de dominio de entrenamiento y evaluación sobre 5,7 horas de hablantes no vistos.
- Sistemas de dictado y asistencia a transcripción para hablantes nativos: al conservar los tonos, las transcripciones son legibles y útiles como borrador para revisión humana.
- Investigación en corrección de ruido tonal (ToNiC): este checkpoint es la línea base `C_xlsr_base` del estudio, pensada para compararse frente a sistemas con corrección de anotaciones.
- Archivado y preservación digital de patrimonio oral: el modelo permite indexar y buscar grabaciones en fongbe sin depender de modelos comerciales sin soporte para la lengua.
- Evaluación comparativa de ASR de bajos recursos: sirve como referencia reproducible (particiones con SHA-256, código y logs publicados) para medir el efecto de cambios en datos y decodificación.
- Integración en pipelines de investigación con transformers: carga directa con `AutoModelForCTC` y `Wav2Vec2Processor`, compatible con endpoints que usan la librería transformers.

## Benchmarks y rendimiento

Resultados del estudio sobre `test_unseen` (2.676 enunciados, 5,7 horas, 60 hablantes nunca vistos en entrenamiento), decodificación greedy sin LM:

| Metrica | Valor |
|---|---|
| SER (silabas con tono) | 15,26 |
| TER (tonos) | 4,98 |
| WER (con tonos) | 23,04 |
| WER (sin tonos) | 18,04 |

Estos números provienen del split de test y del scorer propios del estudio y no son comparables con otros benchmarks sin reevaluación.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Para un wav2vec2 de 300M en fp16, el orden de magnitud habitual es de aproximadamente 1 a 1,5 GB de pesos, más activaciones según la duración del audio.
- GPU de entrenamiento usadas: 2 × NVIDIA T4 (Kaggle) en fp16, lo que confirma que el ajuste fino cabe en hardware de gama media en la nube.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para inferencia en fp16; A100, H100 o RTX 4090 quedan sobredimensionadas para esta tarea.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 3060 y superiores), aunque el dato exacto no está publicado.
- Opciones de despliegue: transformers (`AutoModelForCTC` + `Wav2Vec2Processor`), y por extensión servidores compatibles con transformers; el modelo está marcado como `endpoints_compatible`. Soporte en vLLM, llama.cpp, Ollama o TGI no está confirmado en la información disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de ASR para fongbe en la información disponible. Como referencia estructural, el propio autor lo sitúa frente a la línea base de su estudio (`C_xlsr_base`), y el modelo base es `facebook/wav2vec2-xls-r-300m`.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mikaelmousse/fongbe-asr-xlsr300m-tones` | 300M | no disponible | WER 23,04 con tonos en test_unseen propio | Apache-2.0 | Hugging Face + repo GitHub |
| `facebook/wav2vec2-xls-r-300m` (base) | 300M | no disponible | no disponible para fongbe | Apache-2.0 | Hugging Face |
| Otros ASR para fongbe | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con habla leída de un único corpus; el rendimiento en habla espontánea, ruidosa o con acentos no representados no está medido.
- Las etiquetas tonales del corpus son ruidosas: alrededor del 2 % de los tonos de cada transcripción discrepan entre dos transcripciones del mismo texto, sobre todo por omisión de tonos altos. Este checkpoint no aplica corrección de ese ruido.
- No hay modelo de lenguaje: los errores léxicos no se corrigen por contexto y la salida es greedy.
- No produce palabras prestadas del francés o del inglés, dígitos ni puntuación.
- La salida está normalizada en Unicode NFD y en minúsculas; cualquier evaluación debe aplicar la misma normalización a las referencias.
- Alucinación: como en todo ASR, existe riesgo de transcripciones plausibles pero incorrectas, mayor en segmentos cortos o con audio degradado; no hay datos cuantitativos publicados.
- Sesgos: el modelo refleja la distribución de 649 hablantes del corpus; el sesgo por género, edad o variante dialectal no está documentado.
- Licencia: los pesos son Apache-2.0, pero los datos de entrenamiento son CC-BY-4.0 (© J'aime Ma Langue), por lo que cualquier uso o redistribución debe mantener la atribución al corpus.
- El modelo tiene muy poco uso publicado (0 descargas y 1 like en el momento de la consulta) y fue creado en diciembre de 2026; no hay evidencia de validación por terceros fuera del estudio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikaelmousse/fongbe-asr-xlsr300m-tones
- Modelo base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Dataset de entrenamiento: https://huggingface.co/datasets/JaimeMaLangue/JML-fon-speech-v1
- Código, particiones, logs y evaluación: https://github.com/mikaelmousse/tonic-fongbe-gpu
