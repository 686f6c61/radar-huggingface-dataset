# m-shalll/whisper-large-v3-turbo-quran

## Resumen

whisper-large-v3-turbo-quran es un ajuste fino de openai/whisper-large-v3-turbo (809 millones de parametros: encoder de large-v3 con decoder de 4 capas) especializado en la transcripcion de recitaciones del Coran en arabe con diacriticos completos (harakat). Lo desarrolla el usuario m-shalll como parte de un proyecto universitario de reconocimiento de voz que implementa y amplia el trabajo de Çalık, Kilimci y Küçükmanisa sobre deteccion de errores de pronunciacion en frases arabes mediante modelos transformer con voz.

El modelo resuelve un problema muy concreto: transcribir recitacion coranica de forma que cada palabra, letra y vocal pueda verificarse una a una, algo que los modelos Whisper genericos no garantizan porque su salida suele omitir los diacriticos. Con un WER del 3,9 % en recitadores no vistos y del 5,3 % en recitadores vistos (sin diacriticos), reduce aproximadamente a la mitad la tasa de error de la variante whisper-small-quran del mismo autor.

Es relevante ahora porque demuestra que un ajuste fino ligero (dos epocas, unas 30 horas de audio, entrenado en una GPU de Google Colab) sobre un modelo base abierto puede alcanzar precision util para evaluacion de pronunciacion en un dominio especializado, con licencia MIT y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3 encoder + decoder de 4 capas) |
| Parametros totales | 808.878.080 (809 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de audio de 30 s por fragmento en el pipeline) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Arabe (ar) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos del repositorio: tamano del repo de 3,2 GB, pipeline automatic-speech-recognition, modelo base openai/whisper-large-v3-turbo, dataset de entrenamiento tarteel-ai/everyayah, 11 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo parte de Whisper large-v3-turbo, que combina el encoder de large-v3 con un decoder reducido a 4 capas, lo que da los 809 millones de parametros. El ajuste fino se realizo sobre un subconjunto aleatorio de aproximadamente 30 horas del split de entrenamiento de EveryAyah (clips de 30 s o menos, 16 kHz), unas 6.800 muestras tras excluir a tres recitadores reservados para evaluacion (Husary, Yasser ad-Dussary y Abdul Basit). La validacion uso unas 2 horas del split de validacion sin esos recitadores, y el texto objetivo son los versiculos diacritizados del propio dataset.

El entrenamiento incluyo aumento de datos (velocidad 0,9-1,1x, ganancia aleatoria, ruido de fondo a 10-30 dB de SNR, recorte de silencios y normalizacion de sonoridad) y se ejecuto durante 2 epocas (850 pasos de optimizador) con batch 8 y 2 pasos de acumulacion de gradientes (batch efectivo 16), AdamW, tasa de aprendizaje 5e-6 con 300 pasos de warmup y decaimiento lineal, precision mixta fp16, gradient checkpointing, recorte de gradientes y perdida de entropia cruzada. Se selecciono el checkpoint con menor WER de validacion (3,7 % en el paso 850, medido sobre una muestra de 40 batches). Todo el computo se realizo en una GPU de Google Colab. No se menciona RLHF ni DPO.

## Capacidades

- Reconocimiento automatico del habla en arabe para recitacion coranica, con salida diacritizada (harakat incluidos).
- Transcripcion orientada a verificacion palabra por palabra, letra por letra y vocal por vocal.
- Evaluacion de pronunciacion: el repositorio asociado incluye utilidades (`text_utils.compare`, `asr.py`, `app.py`) para comparar la recitacion con el versiculo esperado y detectar errores de palabra, letra y vocal.
- Confianza por palabra: la probabilidad minima del token dentro de una palabra sirve como senal de aviso (por debajo de 0,3, el 92 % de las palabras son realmente erroneas).
- Alternativas top-3 por palabra, segun la documentacion del repositorio.
- Soporte de prompt con el versiculo esperado, que reduce el WER al 1,0 % en recitadores vistos (a costa de sesgar la transcripcion hacia el texto esperado).
- Decodificacion greedy o beam search (beam 5 mejora ligeramente el WER: 5,1 % frente a 5,3 %).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Evaluacion automatica de recitacion en plataformas educativas: el modelo transcribe la recitacion con diacriticos y las utilidades del repositorio comparan palabra a palabra con el versiculo esperado, senalando errores de vocalizacion o de letra y asignando confianza por palabra.
- Correccion de pronunciacion en aplicaciones de aprendizaje del Coran: la senal de confianza por palabra (por debajo de 0,5 el 72 % de las palabras son erroneas) permite resaltar los tramos dudosos para que el estudiante los repita o el profesor los revise.
- Generacion de subtitulos diacritizados para archivos de audio de recitadores profesionales: con un WER del 3,9 % en recitadores no vistos y del 5,3 % en vistos, la transcripcion es suficientemente precisa para archivos de audio de estudio en estilo murattal.
- Indexacion y busqueda de contenido coranico en audio: al transcribir con diacriticos y normalizar, se puede alinear el audio con el texto canonico para localizar versiculos dentro de grabaciones largas.
- Investigacion en ASR de arabe clasico: el modelo y su codigo de evaluacion sirven como linea base reproducible para experimentos de reconocimiento de habla en arabe con diacriticos, dado que el autor publica el pipeline de entrenamiento y evaluacion.
- Demo interactiva y prototipado: el modelo cabe en unos 1,6 GB de VRAM en fp16, por lo que se puede desplegar en una GPU pequena para demos web de evaluacion de recitacion; para la demo alojada el autor usa la variante small porque en CPU el large tarda decenas de segundos por versiculo.
- Verificacion asistida de grabaciones de recitadores: combinando la transcripcion con el prompt del versiculo esperado (WER del 1,0 %) se pueden detectar desviaciones respecto al texto canonico en grabaciones de estudio.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Las metricas sin diacriticos se calculan tras normalizar (eliminar diacriticos, tatweel, marcas de anotacion coranica y numeros de versiculo; unificar formas de alef, ya y ta marbuta). "WER diac." conserva los harakat. Decodificacion greedy salvo indicacion.

| Conjunto de prueba | Versiculos | WER | CER | WER diac. | CER diac. |
|---|---|---|---|---|---|
| Recitadores vistos (EveryAyah test, 9 recitadores) | 459 | 5,3 % | 1,5 % | 6,6 % | 1,4 % |
| Recitadores vistos, beam search 5 | 459 | 5,1 % | 1,4 % | 6,4 % | 1,4 % |
| Recitadores no vistos (3 recitadores reservados) | 1000 | 3,9 % | 0,9 % | 5,7 % | 1,1 % |
| Recitadores vistos, versiculo esperado como prompt | 459 | 1,0 % | 0,3 % | 1,5 % | 0,3 % |

El autor advierte que la fila con prompt no es comparable con las demas, porque el prompt contiene la respuesta y puede hacer que el modelo "oiga" el texto esperado aunque el recitador se equivoque.

WER por recitador (greedy). Vistos: Abdullah Basfar 0,3 %, Ali Hajjaj Alsuesy 1,6 %, Abu Bakr ash-Shaatree 1,8 %, Yaser Salamah 2,0 %, Muhsin al-Qasim 2,5 %, Muhammad Abdulkareem 4,3 %, Abdulsamad 5,0 %, Hani Rifai 6,2 %, Menshawi 23,8 %. No vistos: Husary 1,5 %, Yasser ad-Dussary 2,6 %, Abdul Basit 7,9 %. La dispersion se atribuye sobre todo a calidad de grabacion y estilo: las grabaciones de Menshawi tienen decadas y ruido, y Abdul Basit y Abdulsamad recitan en estilo lento y muy ornamentado.

Calibracion de confianza (conjunto de prueba de recitadores vistos):

| Confianza de palabra | Palabras | Realmente erroneas |
|---|---|---|
| < 0,3 | 12 | 92 % |
| 0,3-0,5 | 83 | 72 % |
| 0,5-0,7 | 173 | 47 % |
| 0,7-0,9 | 235 | 16 % |
| >= 0,9 | 3782 | 1,2 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en fp16, segun la model card.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre en fp16; el autor no especifica modelos concretos. El entrenamiento se hizo en una GPU de Google Colab.
- Cabe en GPU de consumo: si, dado el requisito de 1,6 GB en fp16; el autor no detalla modelos concretos de RTX.
- Opciones de despliegue: pipeline de transformers (`pipeline("automatic-speech-recognition", ..., chunk_length_s=30)`), con audio remuestreado a 16 kHz por el pipeline. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: en CPU tarda decenas de segundos por versiculo, motivo por el que la demo alojada usa el modelo small; no se proporcionan cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER (ara. coranico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-quran | 809 M | fragmentos de 30 s | 3,9 % (no vistos) / 5,3 % (vistos), sin diacriticos | MIT | Hugging Face |
| whisper-small-quran (mismo autor) | no disponible | no disponible | aproximadamente el doble de error que large-v3-turbo-quran | no disponible | Hugging Face |
| openai/whisper-large-v3-turbo (base) | 809 M | fragmentos de 30 s | no disponible en la informacion proporcionada | no disponible | Hugging Face |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos especializados en arabe coranico. El autor solo indica que este modelo reduce aproximadamente a la mitad la tasa de error de whisper-small-quran y que la variante small se usa en la demo alojada por su menor coste en CPU.

## Limitaciones y advertencias

- Solo recitadores profesionales: todo el audio de entrenamiento y prueba son hombres adultos profesionales en estilo murattal, mayoritariamente grabaciones de estudio. No se ha medido la precision con aprendices, ninos, mujeres, microfonos de telefono ni salas ruidosas.
- Solapamiento de versiculos: todos los recitadores recitan el mismo Coran, por lo que los versiculos de prueba tambien aparecen en entrenamiento (dichos por otros recitadores). El modelo ha memorizado parcialmente el texto, lo que ayuda a transcribir pero hace que las metricas sean optimistas para habla que se aparta del texto.
- Es un modelo de transcripcion, no un juez: escribe lo que oye; la evaluacion de errores de pronunciacion debe hacerse con la comparacion posterior contra el versiculo esperado.
- El prompt con el versiculo esperado sesga la salida hacia el texto esperado y puede ocultar errores del recitador; sus metricas no son comparables con las del modo sin prompt.
- Gran variabilidad entre recitadores: el WER va del 0,3 % (Abdullah Basfar) al 23,8 % (Menshawi), ligado a calidad de grabacion y estilo de recitacion.
- Solo arabe: no se documenta soporte para otros idiomas.
- Licencia MIT: permisiva para uso comercial, pero conviene revisar las condiciones del modelo base y del dataset EveryAyah.
- Entrenamiento ligero (2 epocas, unas 30 h de audio): el rendimiento fuera del dominio de recitacion coranica de estudio no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-shalll/whisper-large-v3-turbo-quran
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Variante small del mismo autor: https://huggingface.co/m-shalll/whisper-small-quran
- Repositorio de codigo, evaluacion y demo: https://github.com/m-shalll/Quran-Recitation-ASR
- Dataset de entrenamiento: https://huggingface.co/datasets/tarteel-ai/everyayah
- Articulo de referencia: Çalık, Kilimci y Küçükmanisa, "Detection of pronunciation errors in Arabic sentences using LLM with voice-based transformer models", Koc. J. Sci. Eng., 2026, doi:10.34088/kojose.1867692 (https://doi.org/10.34088/kojose.1867692)
- Paper de Whisper: arXiv:2212.04356
