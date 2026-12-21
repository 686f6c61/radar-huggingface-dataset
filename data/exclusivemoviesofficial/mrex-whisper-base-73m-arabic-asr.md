# ExclusiveMoviesOfficial/mrex-whisper-base-73m-arabic-asr

## Resumen

El modelo `mrex-whisper-base-73m-arabic-asr` es un ajuste fino (fine-tune) de `openai/whisper-base` para reconocimiento automático del habla (ASR) en arabe, publicado por el usuario ExclusiveMoviesOfficial. Con 72.593.920 parametros, se ha entrenado sobre el corpus MASC (Massive Arabic Speech Corpus), un conjunto de audio multi-dialecto en arabe de 16 kHz extraido de YouTube. El modelo transcribe voz en arabe a texto en arabe en ventanas de 30 segundos.

La relevancia de este modelo es limitada pero concreta: se trata de un experimento de investigacion que documenta de forma transparente su proceso de entrenamiento, sus datos y sus metricas. El autor reporta una reduccion relativa del 25,8 % en la tasa de error de palabras (WER) respecto al Whisper base original sobre las primeras 300 emisiones del split de test de MASC (0,4661 frente a 0,6285). Sin embargo, el propio autor advierte de que se trata de un fine-tune de investigacion sobre 16,67 horas de audio, no de un servicio de ASR listo para produccion.

La licencia es un punto critico: el autor etiqueta los pesos como "proprietary-exclusive-movies-ltd", aunque reconoce que los pesos derivan de Whisper base (Apache-2.0) y que la licencia Apache-2.0 del modelo original impone obligaciones de atribucion y redistribucion que acompanan a la obra derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 72.593.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana |
| Tipos de cuantizacion | no disponible (pesos en safetensors, fp16 durante entrenamiento) |
| Idiomas soportados | arabe (ar) |
| Licencia | proprietary-exclusive-movies-ltd (pesos derivados de Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-base`, un transformer encoder-decoder disenado para ASR, con 72.593.920 parametros, todos ellos entrenados segun el autor (contados cargando el modelo). El entrenamiento consistio en 12.543 pasos, batch de 16, learning rate de 1e-05, precision fp16, durante 17 epocas sobre 12.000 emisiones (200.688 pasadas de emision), realizadas en una Tesla T4 de Kaggle en 8427,7 segundos. La perdida final de entrenamiento (EMA) fue de 0,0064.

Los datos de entrenamiento provienen de MASC (Massive Arabic Speech Corpus), un corpus de 1.000 horas, 16 kHz, multi-dialecto, extraido de mas de 700 canales de YouTube, con licencia Creative Commons Attribution. El autor indica que leyo el corpus a traves del espejo de Hugging Face `MohamedRashad/MASC-Arabic` (cc-by-4.0, con 875.873 filas de train, 19.521 de validacion y 18.006 de test) y que filtro las emisiones de entrenamiento a aquellas entre 1 y 30 segundos de duracion. No se menciona uso de RLHF ni DPO. El script exacto de entrenamiento (`train_whisper_masc.py`) esta incluido en el repositorio.

## Capacidades

- Transcripcion de voz en arabe a texto en arabe, en ventanas de 30 segundos.
- Procesamiento de audio de 16 kHz mono como entrada.
- Generacion de texto en arabe como salida.
- No soporta traduccion.
- No soporta identificacion de hablantes ni diarizacion.
- No produce timestamps a nivel de palabra.
- No maneja audio de mas de 30 segundos en una sola pasada.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: solo arabe.

## Casos de uso

- Transcripcion de clips cortos en arabe (hasta 30 segundos): el modelo puede transcribir grabaciones breves de voz en arabe a texto, util para prototipos de investigacion o experimentos academicos.
- Evaluacion comparativa de fine-tunes de Whisper: sirve como referencia reproducible para medir el efecto de un fine-tune sobre un corpus pequeno (16,67 horas) frente al Whisper base.
- Investigacion sobre ASR en dialectos arabes: al estar entrenado sobre MASC (multi-dialecto), puede usarse para estudiar el comportamiento del modelo en distintos dialectos, aunque el corpus no incluye etiquetas por dialecto.
- Generacion de subtitulos para videos cortos en arabe: en un pipeline que trocee el audio en ventanas de 30 segundos, el modelo puede producir texto para subtitular clips breves.
- Base para nuevos fine-tunes: al incluir el script de entrenamiento y las configuraciones, el repositorio puede servir como punto de partida para ajustes adicionales sobre otros corpus arabes.
- Experimentos de destilacion o cuantizacion: el modelo, al ser pequeno (73M), es adecuado para probar tecnicas de compresion o despliegue en entornos con recursos limitados.
- Docencia y aprendizaje: el repositorio documenta de forma detallada el proceso de entrenamiento, las metricas y las decisiones de licencia, lo que lo hace util como material didactico sobre fine-tuning de Whisper.

## Benchmarks y rendimiento

| Metrica | Whisper base original | Fine-tune | Emisiones |
|---|---|---|---|
| WER | 0,6285 | 0,4661 | 300 |
| CER | 0,2622 | 0,167 | 300 |

Las metricas se midieron sobre las primeras 300 emisiones del split de test de MASC, que el entrenamiento no vio. La puntuacion se realizo sobre texto arabe normalizado (sin diacriticos, tatweel ni puntuacion; variantes de alef, ya y ta-marbuta unificadas). El autor reporta una reduccion relativa del 25,8 % en WER. No hay desglose por dialecto porque MASC no incluye etiquetas de dialecto por emision. No hay numero out-of-domain: el intento de evaluar FLEURS `ar_eg` test fallo por una ruta de archivo incorrecta (404) y el campo correspondiente en `metrics.json` es null; el autor indica que hay una evaluacion en CPU pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 73M de parametros, la inferencia en fp16 requiere aproximadamente 150-200 MB de VRAM para los pesos, mas el overhead de activaciones y del procesador de audio; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (el modelo se carga con `WhisperForConditionalGeneration` y `WhisperProcessor`), y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado en la model card).
- Latencia y throughput estimados: no disponible; el autor solo reporta el tiempo de entrenamiento (8427,7 s en Tesla T4), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mrex-whisper-base-73m-arabic-asr | 72,6M | 30 s de audio | WER 0,4661 en MASC test (300 emisiones) | proprietary-exclusive-movies-ltd (derivado de Apache-2.0) | Hugging Face |
| openai/whisper-base | 74M | 30 s de audio | WER 0,6285 en MASC test (300 emisiones) | Apache-2.0 | Hugging Face |
| whisper-small | 244M | 30 s de audio | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |
| whisper-tiny | 39M | 30 s de audio | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face |

La comparativa directa mas relevante es con `openai/whisper-base`, del que deriva: el fine-tune mejora el WER de 0,6285 a 0,4661 sobre el mismo conjunto de evaluacion. No se dispone de datos de otros modelos arabes de ASR en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un fine-tune de investigacion sobre solo 16,67 horas de audio (12.000 emisiones), no un servicio de ASR de produccion.
- No soporta traduccion, identificacion de hablantes, diarizacion ni timestamps a nivel de palabra.
- No maneja audio de mas de 30 segundos en una sola pasada; requiere troceado previo.
- No hay desglose de rendimiento por dialecto, pese a que MASC es multi-dialecto.
- No hay evaluacion out-of-domain (FLEURS `ar_eg` fallo por un 404 y el campo es null).
- La licencia declarada es "proprietary-exclusive-movies-ltd", pero los pesos derivan de `openai/whisper-base` (Apache-2.0), cuya seccion 4 exige mantener el aviso de atribucion, una declaracion de cambios y una copia de la licencia; el autor reconoce que la licencia Apache-2.0 del backbone condiciona los pesos derivados. Cualquier uso comercial debe revisarse con cuidado.
- El modelo se hizo publico porque Hugging Face rechazo la subida privada por limite de almacenamiento de la organizacion; esto no afecta a la calidad tecnica pero si al contexto de publicacion.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar texto plausible en segmentos con silencio o ruido; no se documenta ninguna mitigacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Solo soporta arabe; no hay capacidades multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-whisper-base-73m-arabic-asr
- Modelo base: https://huggingface.co/openai/whisper-base
- Corpus MASC (IEEE DataPort): https://ieee-dataport.org/open-access/masc-massive-arabic-speech-corpus
- Espejo de MASC en Hugging Face: https://huggingface.co/datasets/MohamedRashad/MASC-Arabic
- DOI de MASC: 10.21227/e1qb-jv46
