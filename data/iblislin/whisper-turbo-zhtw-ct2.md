# iblislin/whisper-turbo-zhtw-ct2

## Resumen

whisper-turbo-zhtw-ct2 es un modelo de reconocimiento automático del habla (ASR) especializado en mandarín de Taiwán (zh-TW), desarrollado por iblislin como adaptación de `openai/whisper-large-v3-turbo`. Está pensado para dictado por voz en herramientas de escritorio como WhisperNib (aplicación de entrada de voz sin conexión para Windows y Linux), aunque puede utilizarse de forma independiente. La versión actual es r7.1, publicada en diciembre de 2026.

El modelo parte del checkpoint whisper-large-v3-turbo (decodificador de 4 capas) y se ha afinado mediante LoRA (rango 32, alpha 64), fusionado posteriormente con la base y convertido a CTranslate2 float16 y a formatos ggml (f16, q8_0) para whisper.cpp. Su especialización es el dictado en mandarín taiwanés con cambio de código (code-switching) a inglés, y la versión r7.1 añade robustez frente a ruido de fondo y supresión de salidas en segmentos sin voz.

La relevancia actual radica en su enfoque práctico: reduce la tasa de error en condiciones ruidosas (mejora de 1,46 pp a 0 dB SNR respecto a r6) y evita transcribir texto cuando no hay habla, un problema habitual en aplicaciones de dictado siempre activas. El repositorio ocupa 6,5 GB y acumula 66 descargas y 1 me gusta en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder, decodificador de 4 capas) con adaptación LoRA fusionada |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; no se especifica en la información) |
| Tipos de cuantización | float16 (CTranslate2); f16 y q8_0 (ggml/whisper.cpp) |
| Idiomas soportados | zh (mandarín de Taiwán), en (cambio de código) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 float16; ggml (f16, q8_0) en repositorio hermano |

## Arquitectura y entrenamiento

El modelo se basa en `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con decodificador de 4 capas. Sobre esta base se aplicó un LoRA con rango 32 y alpha 64, que se fusionó con los pesos originales antes de convertirlo a CTranslate2 float16 y a ggml. La versión r7.1 se entrenó desde cero como un nuevo LoRA, no como continuación de r6.

El conjunto de entrenamiento consta de 76.047 filas de voz real (las 76.065 de r6 menos 18 filas de NTUML2021 cuya transcripción se solapaba con el conjunto de evaluación). A cada fila de voz se le aplicó una probabilidad del 50 % de mezclar una grabación ambiental real con una relación señal-ruido (SNR) uniforme entre 0 y 30 dB. Además, se añadieron 2.300 filas sin voz: 459 de señales sintéticas (silencio, jitter, ruido blanco, ruido rosa) y 1.841 extraídas de un banco de ruido de 3.719 segmentos (12,34 horas) con licencias de dominio público, CC0 o CC BY. El entrenamiento duró 3.673 pasos, seleccionando el paso 3.500 como mejor checkpoint de validación. La versión r7.1 surge de eliminar 126 segmentos de ruido con licencias no compatibles (CC BY-SA, CC BY-ND y una sin registro) del banco original de r7 y reentrenar con el resto.

## Capacidades

- Reconocimiento automático del habla en mandarín de Taiwán (zh-TW) con soporte de cambio de código a inglés (términos técnicos y palabras sueltas).
- Dictado de voz para aplicaciones de escritorio: transcripción de frases cortas y largas orientada a inserción directa de texto.
- Robustez frente a ruido de fondo: entrenado con mezclas de ruido real a SNR de 0 a 30 dB.
- Supresión de alucinaciones en ausencia de voz: entrenado con filas sin etiqueta para evitar generar texto cuando no hay habla.
- Compatibilidad con CTranslate2 (faster-whisper) y whisper.cpp (formatos ggml f16 y q8_0).
- Detección de voz (VAD) integrada en el pipeline de la aplicación WhisperNib; el modelo en sí no implementa VAD, pero se ha evaluado con y sin ella.
- No dispone de capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; es exclusivamente un modelo ASR.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: el modelo transcribe frases dictadas por el usuario y las inserta en la ventana activa. Su entrenamiento específico en mandarín taiwanés y su tolerancia a ruido lo hacen adecuado para entornos de oficina o domésticos con ruido ambiental.
- Transcripción de reuniones y notas de voz en zh-TW: con una ventana de audio de Whisper y soporte de cambio de código, puede transcribir conversaciones donde se intercalan términos en inglés (nombres de tecnologías, siglas).
- Subtitulado y accesibilidad para contenido en mandarín taiwanés: útil para generar subtítulos en vídeos o grabaciones donde el hablante alterna entre chino e inglés.
- Integración en pipelines de transcripción offline: al estar disponible en CTranslate2 y ggml, puede desplegarse sin conexión en equipos locales, cumpliendo requisitos de privacidad.
- Procesamiento de audio con ruido de fondo: su entrenamiento con SNR de 0 a 30 dB lo hace apropiado para grabaciones con ruido de ventiladores, teclados o tráfico, donde otros modelos Whisper fallan más.
- Filtrado de segmentos sin voz en sistemas de grabación continua: la supresión de salidas en segmentos no verbales (solo 8-9 de 102 segmentos generan texto sin VAD, frente a 102 en r6) permite usarlo en aplicaciones de escucha permanente sin saturar de transcripciones vacías.
- Evaluación comparativa de ASR en zh-TW: sirve como referencia para medir mejoras en modelos de reconocimiento de mandarín taiwanés con métricas MER y pruebas de robustez a ruido.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) corresponden a la versión r7.1, evaluada con decodificación greedy, idioma `zh`, sin hotwords ni prompts, con normalización OpenCC s2twp y puntuación excluida. La métrica es MER (tasa de error mixta: caracteres para chino, palabras para inglés).

| Conjunto de evaluación | MER (%) | IC 95 % |
|---|---|---|
| Common Voice 17.0 zh-TW test (300 clips, sin hotwords) | 5,08 | 3,88 – 6,38 |
| Mismos 300 clips con ruido real a 0 dB SNR | 10,87 | 8,78 – 13,07 |
| Conjunto de dictado del mantenedor (50 clips, privado) | 4,92 | 3,37 – 6,71 |

Comparación con r6 y r7 en voz limpia (MER %, diferencias en puntos porcentuales):

| Conjunto (segmentos) | r6 | r7 | r7.1 | r7.1 − r6 | r7.1 − r7 |
|---|---|---|---|---|---|
| Dictado del mantenedor (50) | 4,88 | 4,66 | 4,92 | +0,04 [−0,54, +0,57] | +0,27 [−0,24, +0,89] |
| Common Voice zh-TW test (300) | 5,33 | 5,12 | 5,08 | −0,25 [−0,89, +0,38] | −0,04 [−0,50, +0,39] |
| Entrada larga desde fragmentos CV (43) | 7,04 | 6,73 | 6,95 | −0,09 [−1,07, +0,91] | +0,22 [−0,36, +0,83] |
| NTUML2021 evaluación (300) | 7,52 | 7,23 | 7,62 | +0,11 [−0,60, +0,81] | +0,40 [−0,14, +0,92] |
| Grabaciones held-out del mantenedor (413) | 3,57 | 3,77 | 3,73 | +0,17 [−0,08, +0,42] | −0,03 [−0,28, +0,20] |

Los diez intervalos de confianza contienen 0, por lo que no hay diferencias distinguibles en voz limpia entre r7.1, r6 y r7.

Comparación en voz ruidosa (mismos 300 clips de Common Voice con ruido real no presente en entrenamiento):

| SNR | r6 | r7 | r7.1 | r7.1 − r6 | r7.1 − r7 |
|---|---|---|---|---|---|
| 0 dB | 12,33 | 11,08 | 10,87 | −1,46 [−2,61, −0,30] | −0,21 [−1,06, +0,64] |
| 5 dB | 9,00 | 8,33 | 7,96 | −1,04 [−1,99, −0,12] | −0,37 [−1,07, +0,32] |
| 10 dB | 7,04 | 6,50 | 6,54 | −0,50 [−1,20, +0,24] | +0,04 [−0,59, +0,68] |
| 20 dB | 6,12 | 5,58 | 5,58 | −0,54 [−1,21, +0,12] | 0,00 [−0,43, +0,46] |

En 0 dB y 5 dB la mejora frente a r6 es estadísticamente significativa (intervalos que no contienen 0).

Prueba de no voz: 102 segmentos públicos sin habla (silencio, jitter, ruido blanco/rosa, teclado, respiración, ventilador, calle, música), contando cuántos generan cualquier salida antes y después de tratar como vacías las salidas solo de puntuación:

| Motor y configuración | r6 | r7 | r7.1 |
|---|---|---|---|
| whisper.cpp q8_0, sin VAD | 102 → 102 | 98 → 6 | 102 → 8 |
| whisper.cpp q8_0, configuración de la app (VAD activo) | 9 → 9 | 9 → 8 | 9 → 7 |
| CTranslate2 float16, sin VAD | 102 → 102 | 101 → 4 | 102 → 9 |
| CTranslate2 float16, configuración de la app (VAD interno) | 7 → 7 | 7 → 4 | 7 → 5 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 6,5 GB; en CTranslate2 float16 los pesos rondan ese tamaño, por lo que se recomienda al menos 8 GB de VRAM para cargar el modelo completo en GPU. En ggml q8_0 el consumo es menor (aproximadamente la mitad), aunque no se proporciona una cifra exacta.
- GPU recomendadas: el autor evaluó con una Tesla V100. Por tamaño, cabría en GPUs con 8-16 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100). No se han publicado requisitos oficiales.
- GPU de consumo: sí, es viable en GPUs de consumo con 8 GB o más en cuantización q8_0 o float16; en GPUs con menos VRAM habría que recurrir a cuantizaciones más agresivas no publicadas en la información disponible.
- Opciones de despliegue: CTranslate2 (faster-whisper), whisper.cpp (formatos ggml f16 y q8_0), y la aplicación WhisperNib. No se mencionan vLLM, Ollama ni TGI, que no son aplicables a un modelo ASR.
- Latencia y throughput: no disponible. El autor no publica mediciones de velocidad, solo de precisión.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| whisper-turbo-zhtw-ct2 (r7.1) | whisper-large-v3-turbo | no disponible | no disponible | Mandarín Taiwán + code-switching, robusto a ruido | Apache 2.0 | Hugging Face (CTranslate2 y ggml) |
| openai/whisper-large-v3-turbo | — | no disponible en la información | no disponible | ASR multilingüe general | Apache 2.0 | Hugging Face |
| MediaTek Breeze-ASR-25 | no disponible | no disponible | no disponible | Mandarín taiwanés (mencionado como no utilizado) | no disponible | no disponible |
| iblislin/whisper-turbo-zhtw-ggml | whisper-large-v3-turbo | no disponible | no disponible | Misma especialización, formato ggml | Apache 2.0 | Hugging Face |

Nota: la model card indica explícitamente que este modelo no es Breeze-ASR-25 ni deriva de él. No se han publicado comparativas directas con otros modelos en la información disponible.

## Limitaciones y advertencias

- En segmentos sin voz, r7.1 suele devolver un único carácter «。» (punto chino) en lugar de una cadena vacía. Es necesario tratar las salidas compuestas solo por puntuación como vacías; de lo contrario, el modelo insertará puntuación espuria.
- Los benchmarks son de una sola semilla de entrenamiento; no se ha medido la variabilidad entre semillas.
- Los intervalos de confianza en voz limpia incluyen 0, por lo que no se puede afirmar mejora ni empeoramiento frente a r6 o r7 en esas condiciones.
- En la prueba de no voz, r7.1 genera más salidas que r7 en algunos casos (respiración), aunque la diferencia no es estadísticamente concluyente (p = 0,63 en whisper.cpp, p = 0,06 en CTranslate2).
- El modelo está especializado en mandarín de Taiwán y cambio de código a inglés; no se ha evaluado su rendimiento en otros dialectos del chino ni en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El repositorio incluye un archivo `ATTRIBUTION.txt` con las atribuciones de las grabaciones de ruido; es necesario conservarlo si se redistribuye.
- La versión r7.1 debe descargarse fijando `--revision r7.1`; el tag `main` apunta a r7.1, pero versiones anteriores (r6, r4, r3.2) tienen sus propias model cards y pesos.
- No se dispone de información sobre sesgos demográficos, acentos regionales dentro de zh-TW ni sobre el comportamiento con audio de muy baja calidad fuera de las condiciones evaluadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/iblislin/whisper-turbo-zhtw-ct2
- Repositorio ggml hermano: https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml
- Aplicación WhisperNib: https://github.com/iblislin/whisper-nib
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Conjunto de evaluación Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
