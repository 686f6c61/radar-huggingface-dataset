# ExclusiveMovies/MR-EX-ASI-VoiceCTC-ar-eg-Trained-20261226

## Resumen

MR-EX-ASI Voice CTC ar_eg es un modelo de reconocimiento automático del habla (ASR) a nivel de carácter, desarrollado por ExclusiveMovies y entrenado específicamente sobre árabe egipcio. Se trata de un modelo pequeño (10,8 millones de parámetros) entrenado desde cero, sin pesos preentrenados, sobre el split de entrenamiento de FLEURS `ar_eg`. El modelo emplea una arquitectura CTC clásica: un subsampler convolucional con stride 4 en tiempo, seguido de 8 capas de encoder transformer con dimensión 320 y 4 cabezas de atención, y una cabeza CTC sobre 37 símbolos.

Su relevancia radica en ser un artefacto de referencia para árabe egipcio con métricas de error (CER) reportadas de forma honesta y reproducible: CER de 0,4433 en el split de test (379 clips) y 0,4365 en dev (268 clips) tras 6 épocas, partiendo de un CER de 0,9955 con inicialización aleatoria. El modelo se publica bajo una licencia propietaria de Exclusive Movies LTD, con todos los checkpoints de las 6 épocas disponibles, y sirve como caso de estudio de entrenamiento desde cero en hardware muy limitado (un núcleo de CPU y 2 GB de RAM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv subsampler (stride 4 en tiempo) + 8 capas transformer encoder, d=320, 4 cabezas + cabeza CTC sobre 37 símbolos |
| Parametros totales | 10.787.749 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio; clips de entrenamiento limitados a 12 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | árabe (árabe egipcio, `ar_eg`) |
| Licencia | propietaria, Exclusive Movies LTD (Egipto, 2020; Reino Unido, 2025), todos los derechos reservados |
| Formato de pesos | no disponible (tamaño del repo: 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer con un subsampler convolucional que reduce la secuencia temporal por un factor de 4, seguido de 8 capas de transformer encoder con dimensión de modelo 320 y 4 cabezas de atención. La salida se decodifica mediante una cabeza CTC de 37 símbolos (caracteres árabes normalizados más el token blank). El entrenamiento parte de inicialización aleatoria, sin pesos preentrenados, sobre el split de entrenamiento de FLEURS `ar_eg` (dataset `ExclusiveMoviesOfficial/fleurs`, CC-BY-4.0, 16 kHz mono): 1.813 clips (4,87 h) con duración igual o inferior a 12 segundos. Los clips más largos se excluyen de los lotes de entrenamiento por motivos de memoria, pero permanecen en la evaluación de dev y test. Dev tiene 268 clips y test 379 clips, sin solapamiento entre splits.

El entrenamiento se realizó en segmentos de aproximadamente 70 segundos sobre un único núcleo de CPU con 2 GB de RAM, guardando pesos, índice de época y paso en cada segmento, pero sin guardar los momentos del optimizador, por lo que Adam se reinicia en cada frontera de segmento. Esa discontinuidad explica el aplanamiento de la mejora por época. No se aplicó parada temprana: el CER de dev mejoró en la época final. La época 6 fue seleccionada por CER de dev (0,4365) antes de evaluar el split de test. La métrica reportada es CER a nivel de corpus (suma de distancias de edición sobre suma de caracteres de referencia), con decodificación CTC greedy (argmax por frame, colapso de blanks) sin modelo de lenguaje ni beam search.

## Capacidades

- Reconocimiento automático del habla para árabe egipcio en modalidad de habla leída (no conversacional).
- Decodificación CTC greedy a nivel de carácter, con normalización de la referencia a letras árabes únicamente (sin diacríticos, tatweel, puntuación, dígitos ni escritura latina).
- Entrenado desde cero, sin dependencia de pesos preentrenados de terceros.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales más allá del reconocimiento de voz (sin visión ni audio generativo).
- Soporte multilingüe limitado al árabe; el dominio declarado es árabe egipcio.
- No se declara soporte de modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de grabaciones de habla leída en árabe egipcio: el modelo puede transcribir clips de hasta aproximadamente 12 segundos de forma directa con decodificación greedy, adecuado para audiolibros, locuciones o material educativo locutado.
- Evaluación comparativa de ASR en árabe egipcio: al publicar todos los checkpoints de las 6 épocas y métricas por época, sirve como baseline reproducible para estudiar el efecto de épocas y segmentación en CTC.
- Prototipado académico en hardware limitado: con 10,8 millones de parámetros y entrenamiento viable en un núcleo de CPU con 2 GB de RAM, es útil para experimentos educativos sobre entrenamiento de ASR desde cero.
- Generación de datasets etiquetados: transcripción asistida de clips cortos para revisión humana posterior, que puede emplearse para ampliar corpus de árabe egipcio (con revisión de errores dada la tasa de CER de ~44 %).
- Investigación sobre normalización de transcripciones: permite estudiar el desajuste ortográfico entre audio dialectal (árabe egipcio) y transcripción en árabe estándar moderno.
- Pruebas de interna de despliegue de modelos CTC pequeños: útil para validar pipelines de decodificación greedy, integración con frameworks ASR y medición de CER a nivel de corpus.
- Análisis de sesgo de género en habla: el split de test es solo de voz femenina y el held-out masculino es de 131 clips, lo que permite comparar el rendimiento entre géneros (CER masculino 0,5233 frente a CER de test femenino 0,4433 en época 6).

## Benchmarks y rendimiento

| Época | CER dev | Distancia de edición | Caracteres de referencia |
|---|---|---|---|
| Inicialización aleatoria | 0,9955 | no disponible | no disponible |
| 1 | 0,7191 | 15488 | 21539 |
| 2 | 0,5160 | 11114 | 21539 |
| 3 | 0,4539 | 9777 | 21539 |
| 4 | 0,4407 | 9493 | 21539 |
| 5 | 0,4439 | 9561 | 21539 |
| 6 | 0,4365 | 9401 | 21539 |

| Época | CER masculino held-out | Clips |
|---|---|---|
| 1 | 0,7722 | 131 |
| 2 | 0,6370 | 131 |
| 3 | 0,5857 | 131 |
| 4 | 0,5243 | 131 |
| 5 | 0,5645 | 131 |
| 6 | 0,5233 | 131 |

| Split | CER (época 6) | Distancia de edición | Caracteres de referencia | Clips |
|---|---|---|---|---|
| Test (solo voz femenina) | 0,4433 | 13829 | 31194 | 379 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de ASR (WER/CER sobre Common Voice, etc.) en la información disponible. Diversos resultados comparativos con otros modelos no están disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo tiene 10.787.749 parámetros, lo que en float32 supone aproximadamente 43 MB de pesos y del orden de 22 MB en float16, además de la activación del encoder.
- GPU recomendadas: no disponible; no se especifican requisitos de GPU en la model card.
- ¿Cabe en GPU consumer? Caba con amplio margen en cualquier GPU consumer con al menos 1 GB de VRAM por el tamaño del modelo, aunque no se declara ningún requisito oficial.
- Opciones de despliegue: no disponible. La decodificación reportada es CTC greedy sin modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizó en un único núcleo de CPU con 2 GB de RAM en segmentos de ~70 segundos, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos ASR en árabe en la información disponible. Como referencia estructural, el modelo es un CTC transformer pequeño de 10,8 M de parámetros entrenado sobre FLEURS `ar_eg`; cualquier comparativa con modelos como Whisper o MMS está fuera de la información proporcionada y no debe inferirse.

| Modelo | Parámetros | Contexto/entrada | CER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-EX-ASI Voice CTC ar_eg | 10.787.749 | clips de entrenamiento ≤12 s | 0,4433 test / 0,4365 dev | propietaria (Exclusive Movies LTD) | Hugging Face, sin descargas ni likes |
| Alternativas ASR árabe | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Habla leída, no conversacional: el modelo se entrenó sobre habla leída y el rendimiento en conversación espontánea no está medido.
- Desajuste ortográfico inflador de CER: las transcripciones están en ortografía de árabe estándar moderno mientras el audio es dialecto egipcio, lo que aumenta el CER por encima de la tasa de error real de reconocimiento.
- Sin etiquetas de hablante: el corpus solo tiene MALE/FEMALE, el número de hablantes no está controlado y el rendimiento por hablante no se puede caracterizar.
- Sesgo de género: el split de test es únicamente de voz femenina; la única cifra masculina es el held-out de 131 clips con CER 0,5233 (frente a 0,4433 en test).
- CER muy alto: un CER de 0,44 significa que aproximadamente el 44 % de los caracteres presentan sustitución, eliminación o inserción; no es apto para producción sin un modelo de lenguaje o postprocesado adicionales.
- Solo decodificación greedy: no se empleó modelo de lenguaje externo ni beam search en ninguna de las cifras reportadas, por lo que las métricas no reflejan configuraciones de decodificación más avanzadas.
- Limitación por duración: los clips mayores de 12 segundos se excluyen de los lotes de entrenamiento por motivos de memoria, lo que puede degradar el rendimiento en audios largos.
- Entrenamiento discontinuo: el optimizador Adam se reinicia en cada segmento de ~70 s porque no se guardaron los momentos, lo que afecta a la trayectoria de convergencia y explica el aplanamiento y la regresión en la época 5.
- Licencia propietaria: todos los derechos reservados por Exclusive Movies LTD; el uso comercial está sujeto a los términos del archivo LICENSE y no se concede ningún derecho por defecto. Los componentes de terceros (FLEURS `ar_eg`) mantienen su licencia CC-BY-4.0.
- Alojamiento inestable: el repositorio está en el espacio personal de ExclusiveMovies, no en la organización oficial, por límite de almacenamiento; el espacio personal está en un plan PRO de 1 TB que puede caducar si no se renueva, por lo que la disponibilidad a largo plazo no está garantizada. El artefacto de referencia es la copia en la organización `ExclusiveMoviesOfficial`.
- Sin cuantizaciones publicadas ni formatos de pesos declarados, lo que limita la portabilidad previa a conversión.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/MR-EX-ASI-VoiceCTC-ar-eg-Trained-20261226
- Dataset de origen FLEURS: https://huggingface.co/datasets/ExclusiveMoviesOfficial/fleurs
- Licencia (LICENSE en el repo): https://huggingface.co/ExclusiveMovies/MR-EX-ASI-VoiceCTC-ar-eg-Trained-20261226/blob/main/LICENSE
