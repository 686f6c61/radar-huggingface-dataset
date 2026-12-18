# Abdou/quran-asr-small

## Resumen

`quran-asr-small` es un modelo de reconocimiento automático del habla (ASR) especializado en recitación coránica, desarrollado por el usuario Abdou y publicado en Hugging Face. Se trata de un Conformer-CTC de 33 millones de parámetros que transcribe recitación del Corán en árabe, tanto en la riwaya de Hafs como en la de Warsh, desde un tartil lento hasta un hadr rápido. Su principal propuesta es la eficiencia: el modelo se distribuye como un fichero ONNX int8 de 36 MB y está pensado para ejecutarse de forma totalmente offline en un teléfono móvil mediante sherpa-onnx.

El modelo es el hermano mayor de `quran-asr-tiny` y está orientado a un caso de uso muy concreto: escribir las letras árabes de lo que se recita, tanto para recitadores profesionales como para usuarios comunes. Según la model card, obtiene un 4,49 % de WER y un 2,17 % de CER en el benchmark Quran-Lab, lo que lo situaba en el puesto 2 de 33 en la clasificación en el momento del envío. Ninguno de los recitadores ni grabaciones del benchmark se utilizó durante el entrenamiento.

Su relevancia actual radica en que demuestra que un modelo de menos de 40 MB puede superar en precisión a modelos de 1,5 B parámetros (como Whisper large-v3) en una tarea de dominio específico, lo que lo convierte en una opción viable para aplicaciones móviles de recitación, corrección y seguimiento en tiempo real sin conexión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabeza CTC (transformer convolucional) |
| Parametros totales | 33 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX int8, 36 MB) |
| Idiomas soportados | arabe (recitacion coranica, Hafs y Warsh) |
| Licencia | MIT |
| Formato de pesos | ONNX (model.int8.onnx + tokens.txt), compatible con sherpa-onnx |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer-CTC: un encoder Conformer (que combina bloques de auto-atención con convoluciones) seguido de una cabeza de Connectionist Temporal Classification (CTC). La decodificación es CTC voraz (greedy), sin modelo de lenguaje, sin léxico y sin pistas externas, lo que simplifica enormemente el despliegue y reduce la latencia.

El entrenamiento se realizó con los datasets `tarteel-ai/tlog` e `IqraEval/Iqra_train`, según los metadatos de la model card. No se dispone de información detallada sobre el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo CTC puro). Como innovación destacable, el modelo escribe en ortografía Uthmani y, para el benchmark, las palabras de salida se reescriben a ortografía estándar mediante una tabla fija (`spelling.json`) que nunca altera una palabra mal reconocida. Además, el autor reporta un 0,30 % de CER y un 0,46 % de WER en un conjunto de prueba propio de 1.000 clips con recitadores nunca vistos en entrenamiento.

## Capacidades

- Reconocimiento automático de voz especializado en recitación coránica en árabe.
- Transcripción en ortografía Uthmani (letras árabes sin tashkeel) y conversión opcional a ortografía estándar.
- Soporte de las riwayas de Hafs y Warsh.
- Funcionamiento offline en dispositivo (on-device), sin conexión a red.
- Decodificación CTC voraz sin modelo de lenguaje ni léxico.
- Integración con sherpa-onnx como modelo zipformer CTC en Android e iOS.
- Pipeline de recuperación de aleyas exactas con tashkeel (`recite.py` + `retrieve.py`) que segmenta por pausas, transcribe cada fragmento y lo empareja con el mushaf.
- Soporte de entrada de audio en varios formatos (wav, mp3, flac, ogg) y modo en directo por micrófono.
- No dispone de tool calling, capacidades de agente, visión ni audio más allá del ASR.

## Casos de uso

- Aplicación móvil de seguimiento de recitación: el modelo se carga como ONNX int8 de 36 MB en Android o iOS vía sherpa-onnx y transcribe en tiempo real lo que recita el usuario, permitiendo resaltar la aleya correspondiente en el mushaf sin conexión.
- Corrección de recitadores: el pipeline `recite.py` segmenta la recitación por pausas y empareja cada fragmento con el texto del Corán, mostrando la aleya exacta con tashkeel y una puntuación de coincidencia; las puntuaciones por debajo de 75 se marcan como poco claras, lo que ayuda a detectar errores.
- Búsqueda de aleyas a partir de audio: dado un fragmento de recitación, el módulo `retrieve.py` devuelve la referencia (por ejemplo, `112:1-2`) y el texto completo de las aleyas en unos 10 ms por clip, con un 97 % de acierto en los clips QUL y de teléfono del benchmark.
- Transcripción masiva de grabaciones de recitadores: el modelo procesa audio de cualquier duración (wav, mp3, flac, ogg) y, según la model card, transcribe y sitúa un audio de 7,5 minutos en unos 7 segundos en la CPU de un portátil.
- Aplicaciones educativas de memorización: al mostrar las aleyas recitadas en orden y detectar repeticiones (por ejemplo, cuando el recitador vuelve atrás), el modelo sirve para verificar la memorización y el orden de las aleyas.
- Integración en dispositivos de bajo consumo: al ser un modelo de 33 M parámetros en int8, puede ejecutarse en teléfonos y dispositivos embebidos sin GPU, lo que lo hace adecuado para aplicaciones de recitación en entornos con poca conectividad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark Quran-Lab (script oficial `score.py`, 600 clips). WER / CER en porcentaje:

| Modelo | Parametros | Overall | Phone | EveryAyah | QUL |
|---|---:|---|---|---|---|
| zipformer_p-arabic-v3 (retrieval) | 66 M | 3,46 / 1,84 | 7,56 / 1,79 | 0,00 / 0,00 | 4,40 / 3,77 |
| **quran-asr-small (int8)** | **33 M** | **4,49 / 2,17** | 10,45 / 2,84 | 0,69 / 0,20 | 4,61 / 3,80 |
| fastconformer-quran | 115 M | 5,41 / 2,96 | 8,88 / 2,66 | 0,93 / 0,26 | 7,78 / 5,91 |
| NVIDIA FastConformer | 115 M | 7,44 / 3,08 | 16,77 / 5,61 | 1,50 / 0,49 | 7,61 / 4,20 |
| Whisper large-v3 | 1,5 B | 10,10 / 4,26 | 26,23 / 12,39 | 5,48 / 1,79 | 4,69 / 1,83 |

Datos adicionales reportados por el autor:

- Conjunto de prueba propio con recitadores nunca vistos en entrenamiento (1.000 clips): 0,30 % CER y 0,46 % WER.
- En las referencias de teléfono, que están en Uthmani, la salida bruta del modelo obtiene 3,29 % WER y 1,16 % CER.
- El pipeline de recuperación devuelve la aleya correcta en el 97 % de los clips QUL y de teléfono del benchmark, en unos 10 ms por clip.

## Requisitos de hardware

- VRAM estimada: el modelo int8 ocupa 36 MB, por lo que la huella de memoria es mínima y no requiere GPU dedicada.
- GPU recomendadas: no es necesario GPU; funciona en CPU de portátil y en teléfonos móviles. En la model card se menciona que un audio de 7,5 minutos se transcribe y sitúa en unos 7 segundos en la CPU de un portátil.
- Cabe en cualquier GPU de consumo (incluso integradas) y en dispositivos móviles Android e iOS.
- Opciones de despliegue: sherpa-onnx (modelo zipformer CTC con `model.int8.onnx` + `tokens.txt`), con scripts de Python (`transcribe.py`, `recite.py`, `retrieve.py`) que usan `sherpa-onnx`, `soundfile`, `numpy`, `scipy`, `rapidfuzz` y `sounddevice`.
- Latencia y throughput: no se proporcionan cifras de throughput; la latencia del pipeline de recuperación es de unos 10 ms por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER / CER (Quran-Lab) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| quran-asr-small | 33 M | no disponible | 4,49 / 2,17 | MIT | Hugging Face, sherpa-onnx |
| zipformer_p-arabic-v3 | 66 M | no disponible | 3,46 / 1,84 | no disponible | no disponible |
| fastconformer-quran | 115 M | no disponible | 5,41 / 2,96 | no disponible | no disponible |
| NVIDIA FastConformer | 115 M | no disponible | 7,44 / 3,08 | no disponible | no disponible |
| Whisper large-v3 | 1,5 B | no disponible | 10,10 / 4,26 | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo escribe letras Uthmani sin tashkeel; para obtener la aleya exacta con tashkeel es necesario usar el pipeline de recuperación (`recite.py` / `retrieve.py`).
- Puede confundir letras o palabras; la model card recomienda el emparejamiento con el mushaf para corregir y localizar la aleya.
- En el benchmark, los clips de teléfono tienen un WER notablemente peor (10,45 %) que el resto de fuentes, por lo que la calidad en grabaciones telefónicas es inferior.
- El modelo está especializado exclusivamente en recitación coránica en árabe; no es un ASR general de árabe ni de otros idiomas.
- La decodificación es CTC voraz sin modelo de lenguaje, lo que limita la corrección contextual.
- El texto mostrado por el pipeline de recuperación es el del mushaf de Hafs; otras riwayas se encuentran pero se escriben como en Hafs.
- Un clip de teléfono del benchmark (36:71) resultó ser la misma grabación que una del conjunto de entrenamiento, subida dos veces con identificadores distintos; el autor indica que se excluye de futuros entrenamientos.
- La licencia MIT permite uso comercial, pero no se especifican restricciones adicionales sobre el uso del contenido coránico ni sobre los datasets de entrenamiento.
- No se dispone de información sobre sesgos, alucinaciones fuera del dominio coránico ni sobre el rendimiento en acentos o dialectos no cubiertos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdou/quran-asr-small
- Modelo hermano (tiny): https://huggingface.co/Abdou/quran-asr-tiny
- Paper: https://zenodo.org/records/23761691
- DOI: https://doi.org/10.5281/zenodo.23761691
- Benchmark Quran-Lab: https://huggingface.co/datasets/Quran-Lab/quranic-asr-benchmark
- Leaderboard: https://huggingface.co/spaces/Quran-Lab/quranic-asr-leaderboard
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset tarteel-ai/tlog: https://huggingface.co/datasets/tarteel-ai/tlog
- Dataset IqraEval/Iqra_train: https://huggingface.co/datasets/IqraEval/Iqra_train
