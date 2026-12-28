# Abdou/quran-asr-small

## Resumen

quran-asr-small es un modelo de reconocimiento automático del habla (ASR) especializado en recitación coránica en árabe, desarrollado por el autor de Hugging Face Abdou. Con 33 millones de parámetros, está diseñado para ejecutarse de forma totalmente offline en dispositivos móviles mediante sherpa-onnx, ocupando apenas 36 MB en formato ONNX cuantizado a int8. El modelo transcribe las letras árabes de lo recitado, cubriendo tanto recitadores profesionales como aficionados, en las tradiciones Hafs y Warsh, desde tartil lento hasta hadr rápido.

La relevancia del modelo radica en su relación rendimiento-tamaño: obtiene un 4,49% de WER y un 2,17% de CER en el benchmark Quran-Lab, posicionándose como segundo de 33 en la leaderboard en el momento de su envío, superando a modelos mucho mayores como Whisper large-v3 (1.500 millones de parámetros) en la misma tarea. Es el hermano mayor de quran-asr-tiny y se apoya en arquitectura Conformer-CTC con salida para pronunciación Uthmani.

El modelo se entrenó con los datasets tarteel-ai/tlog e IqraEval/Iqra_train, y su autor publicó un artículo en Zenodo documentando la aproximación de modelos Conformer-CTC pequeños para reconocimiento de recitación coránica on-device.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (zipformer CTC en la práctica de despliegue sherpa-onnx) |
| Parametros totales | 33 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (modelo ONNX de 36 MB) |
| Idiomas soportados | árabe (recitación coránica, tradiciones Hafs y Warsh) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.int8.onnx` + `tokens.txt`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer-CTC, un transformer convolucional con decodificación CTC greedy sin modelo de lenguaje, sin léxico y sin pistas contextuales. Está pensado para ser ligero y ejecutable en dispositivo: el checkpoint int8 ocupa 36 MB y se carga como modelo zipformer CTC de sherpa-onnx en Android e iOS.

El entrenamiento se realizó sobre los datasets `tarteel-ai/tlog` e `IqraEval/Iqra_train`. No se utilizaron ninguno de los recitadores ni grabaciones del benchmark Quran-Lab, lo que garantiza una evaluación limpia. El modelo escribe ortografía Uthmani; para el benchmark, las palabras de salida se reescriben a ortografía estándar mediante una tabla fija (`spelling.json`) que no modifica palabras mal reconocidas. En las referencias de teléfono, que están en Uthmani, la salida en bruto obtiene 3,29% WER y 1,16% CER.

En un conjunto de prueba propio de 1.000 clips con recitadores nunca vistos en entrenamiento, el modelo alcanza 0,30% CER y 0,46% WER. El autor documenta el entrenamiento y la evaluación en el paper «Small Conformer-CTC Models for On-Device Quranic Recitation Recognition» (DOI 10.5281/zenodo.23761691).

## Capacidades

- Reconocimiento automático del habla en árabe para recitación coránica, desde tartil lento hasta hadr rápido.
- Transcripción en ortografía Uthmani de las letras recitadas, con soporte para las tradiciones Hafs y Warsh.
- Funcionamiento totalmente offline y on-device (36 MB int8, sherpa-onnx en Android e iOS).
- Pipeline de recuperación de aleyas exactas con tashkeel completo: segmentación por pausas, transcripción y emparejamiento con el mushaf (`recite.py` + `retrieve.py`).
- Reconocimiento en vivo desde micrófono, mostrando cada aleya a medida que se completa.
- Emparejamiento de texto transcrito contra el mushaf con `retrieve.py` (usa rapidfuzz y descarga el texto Uthmani Hafs una sola vez).
- Capacidad de identificar recitaciones con repeticiones o pausas intermedias, mostrando cada fragmento como una línea independiente con su referencia.
- No dispone de tool calling, agentes ni capacidades multimodales: es un modelo ASR puro.

## Casos de uso

- **Aplicaciones móviles de seguimiento de recitación:** el modelo se integra en apps Android/iOS como zipformer CTC de sherpa-onnx (36 MB), permitiendo transcribir la recitación del usuario sin conexión y verificar la correspondencia con el mushaf mediante `recite.py`.
- **Verificación de memorización (hifz) para estudiantes:** el pipeline segmenta la recitación por pausas y muestra las aleyas correctas con tashkeel completo, facilitando que el estudiante compruebe si memorizó el texto correctamente.
- **Transcripción y localización de recitaciones largas:** el ejemplo documentado de Al-Mulk por Mishary Alafasy (7,5 minutos) se transcribe y sitúa en 7 segundos en la CPU de un portátil, haciendo viable el procesamiento por lotes de audios extensos.
- **Reconocimiento en directo con el micrófono:** modo `--live` que muestra cada aleya al terminar de recitarla, útil en sesiones de estudio o en aplicaciones de práctica de tartil.
- **Búsqueda y recuperación de pasajes del Corán:** a partir de una transcripción imperfecta, `retrieve.py` empareja la salida del modelo con el texto del mushaf y devuelve la referencia exacta de la aleya (por ejemplo `112:1-2`) con el texto completo con tashkeel.
- **Análisis de errores de recitación por parte de investigadores:** el modelo reporta la puntuación de similitud entre las letras transcritas y el mushaf (por debajo de 75 se marca como poco claro), lo que permite construir herramientas de diagnóstico pedagógico.
- **Procesamiento offline en dispositivos con recursos limitados:** al ocupar 36 MB en int8 y no depender de modelos de lenguaje externos, es adecuado para entornos sin conexión y recursos de cómputo escasos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (benchmark Quran-Lab, `score.py` oficial, 600 clips, WER / CER en %). Las métricas del model-index aparecen como no verificadas (`verified: false`).

| Modelo | Params | Overall | Phone | EveryAyah | QUL |
|---|---:|---|---|---|---|
| zipformer_p-arabic-v3 (retrieval) | 66M | 3,46 / 1,84 | 7,56 / 1,79 | 0,00 / 0,00 | 4,40 / 3,77 |
| **quran-asr-small** (int8) | **33M** | **4,49 / 2,17** | 10,45 / 2,84 | 0,69 / 0,20 | 4,61 / 3,80 |
| fastconformer-quran | 115M | 5,41 / 2,96 | 8,88 / 2,66 | 0,93 / 0,26 | 7,78 / 5,91 |
| NVIDIA FastConformer | 115M | 7,44 / 3,08 | 16,77 / 5,61 | 1,50 / 0,49 | 7,61 / 4,20 |
| Whisper large-v3 | 1,5B | 10,10 / 4,26 | 26,23 / 12,39 | 5,48 / 1,79 | 4,69 / 1,83 |

En el conjunto de prueba propio con recitadores nunca vistos en entrenamiento (1.000 clips), el modelo alcanza 0,30% CER y 0,46% WER. En las referencias telefónicas en Uthmani, la salida en bruto obtiene 3,29% WER y 1,16% CER, frente al 10,45 / 2,84 tras la reescritura ortográfica del benchmark.

## Requisitos de hardware

- **VRAM estimada:** no requiere VRAM dedicada; con 33 millones de parámetros y 36 MB en int8, la inferencia es viable en CPU.
- **GPU recomendadas:** el modelo está orientado a CPU y dispositivos móviles; no se documentan GPU específicas.
- **Consumer GPU:** el modelo cabe con holgura en cualquier GPU de consumo (e incluso sin GPU), dado su tamaño; no se ofrecen cifras concretas de compatibilidad.
- **Opciones de despliegue:** sherpa-onnx (Android, iOS, escritorio); los scripts `transcribe.py` y `recite.py` se ejecutan con Python, sherpa-onnx, soundfile, numpy y scipy (más rapidfuzz y sounddevice para el modo en vivo).
- **Latencia y throughput:** un recital de 7,5 minutos (Al-Mulk por Mishary Alafasy) se transcribe y sitúa en 7 segundos en la CPU de un portátil. La recuperación en los clips QUL y de teléfono tarda unos 10 ms por clip (97% de acierto de aleya).

## Comparativa con modelos similares

| Modelo | Params | WER overall | CER overall | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| zipformer_p-arabic-v3 (retrieval) | 66M | 3,46 | 1,84 | no disponible | benchmark Quran-Lab |
| **quran-asr-small (int8)** | **33M** | **4,49** | **2,17** | **MIT** | **Hugging Face (Abdou/quran-asr-small)** |
| fastconformer-quran | 115M | 5,41 | 2,96 | no disponible | benchmark Quran-Lab |
| NVIDIA FastConformer | 115M | 7,44 | 3,08 | no disponible | benchmark Quran-Lab |
| Whisper large-v3 | 1,5B | 10,10 | 4,26 | MIT | Hugging Face (openai/whisper-large-v3) |

Contexto: la longitud de contexto de los modelos comparados no está disponible en la información proporcionada. La licencia de los modelos del benchmark distinta de Whisper large-v3 y quran-asr-small no se ha especificado en la documentación disponible.

## Limitaciones y advertencias

- **Ortografía Uthmani:** el modelo produce ortografía Uthmani; la conversión a ortografía estándar usada en el benchmark se hace con una tabla fija que no corrige palabras mal reconocidas.
- **Sin tashkeel en la salida directa:** el modelo escribe letras Uthmani sin tashkeel; para obtener aleyas con tashkeel completo hay que usar el pipeline de recuperación (`recite.py` + `retrieve.py`).
- **Textos ambiguos:** algunas aleyas aparecen palabra por palabra en varios lugares del Corán; la recuperación usa la posición relativa para seguir el orden, pero en esos casos puede existir ambigüedad.
- **Rendimiento inferior en audio telefónico:** el WER en clips de teléfono (10,45%) es notablemente peor que el global (4,49%), lo que exige cautela en despliegues con audio de baja calidad.
- **Dominio restringido:** está entrenado exclusivamente para recitación coránica en árabe (Hafs y Warsh); no es un ASR general para árabe conversacional ni para otros idiomas.
- **Evaluación no verificada:** las métricas del model-index figuran como no verificadas (`verified: false`); son declaraciones del autor.
- **Contaminación identificada:** un clip de teléfono del benchmark (36:71) resultó ser la misma grabación que una de los datos de entrenamiento, subida con otro identificador; el autor indica que se excluirá del entrenamiento futuro.
- **Umbral de claridad:** la puntuación de similitud por debajo de 75 marca fragmentos como poco claros, pero es un umbral heurístico documentado por el autor.
- **Licencia MIT:** permite uso comercial, sin restricciones adicionales documentadas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdou/quran-asr-small
- Modelo hermano pequeño: https://huggingface.co/Abdou/quran-asr-tiny
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Paper (Zenodo): https://zenodo.org/records/23761691
- DOI del paper: https://doi.org/10.5281/zenodo.23761691
- Benchmark Quran-Lab: https://huggingface.co/datasets/Quran-Lab/quranic-asr-benchmark
- Leaderboard Quran-Lab: https://huggingface.co/spaces/Quran-Lab/quranic-asr-leaderboard
- Dataset tarteel-ai/tlog: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset IqraEval/Iqra_train: https://huggingface.co/datasets/IqraEval/Iqra_train
