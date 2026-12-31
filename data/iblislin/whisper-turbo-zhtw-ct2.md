# iblislin/whisper-turbo-zhtw-ct2

## Resumen

whisper-turbo-zhtw (r7.1) es un modelo de reconocimiento automático del habla (ASR) especializado en mandarín de Taiwán (zh-TW) con salida directa en chino tradicional, desarrollado por iblislin. Se construye sobre `openai/whisper-large-v3-turbo` mediante un ajuste fino con LoRA (rango 32, alfa 64) que se fusiona de nuevo en el modelo base y se convierte a CTranslate2 en precisión float16 para su uso con WhisperNib, una aplicación de dictado sin conexión para Windows y Linux. También existe una variante en formato ggml para whisper.cpp.

El problema que resuelve es concreto: los modelos Whisper estándar producen una proporción alta de caracteres simplificados cuando se les pide mandarín de Taiwán y tienen dificultades con el cambio de código (code-switching) entre chino e inglés en frases técnicas, además de generar texto cuando hay silencio o ruido de fondo. En el conjunto de lectura FormosaSpeech, Whisper large-v3-turbo original genera 2.436 caracteres simplificados por cada 10.000, mientras que esta versión r7.1 baja a 4,6 y reduce del 75 % al 2,0 % las salidas con al menos un simplificado.

La revisión r7.1 reentrena el LoRA desde el modelo base (no continúa r6) añadiendo robustez frente al ruido —mezcla de grabaciones reales con SNR uniforme entre 0 y 30 dB en el 50 % de las filas— y 2.300 ejemplos de etiqueta vacía para enseñar al modelo a no transcribir cuando no hay voz. La versión r7.1 sustituye a r7, que no se publicó porque su banco de ruidos incluía 126 clips con licencias distintas de dominio público, CC0 o CC BY.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), 4 capas de decoder; ajuste LoRA rank 32, alpha 64 fusionado en el modelo base |
| Parametros totales | No disponible (heredados de whisper-large-v3-turbo; el tamaño del repositorio es de 8,1 GB en CTranslate2 float16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s por segmento (heredada de Whisper); no disponible el número de tokens del encoder |
| Tipos de cuantizacion | float16 (CTranslate2); en la variante ggml: f16 y q8_0 |
| Idiomas soportados | zh (mandarín de Taiwán, salida en chino tradicional) y en |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 float16 (repositorio principal); ggml f16 y q8_0 en `iblislin/whisper-turbo-zhtw-ggml` |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un Whisper con 4 capas de decoder en lugar de las 32 de large-v3, lo que reduce parámetros y latencia. Sobre él se entrenó un LoRA (rank 32, alpha 64) desde cero para esta revisión, con los mismos datos de voz que r6: 76.047 filas de voz real (se eliminaron 18 filas de NTUML2021 cuyos textos se solapaban con el conjunto de evaluación) y 3.673 pasos de entrenamiento, tomando el checkpoint 3.500 como mejor en desarrollo. No hay datos sobre número total de tokens de audio, composición detallada del dataset ni uso de RLHF/DPO.

Las innovaciones de r7.1 respecto a r6 son dos. Primero, robustez al ruido: cada fila de voz tiene un 50 % de probabilidad de mezclarse con una grabación ambiental real, con SNR uniforme entre 0 y 30 dB; el banco de ruidos contiene 3.719 segmentos y 12,34 horas, todos con licencias de dominio público, CC0 o CC BY (atribuciones en `ATTRIBUTION.txt`). Segundo, detección de ausencia de voz: se añadieron 2.300 filas con etiqueta vacía (459 de señal sintética —silencio, jitter, ruido blanco y rosa— y 1.841 recortes del banco de ruidos). El modelo no deriva de Breeze-ASR-25 de MediaTek ni la ha utilizado.

## Capacidades

- Reconocimiento de voz en mandarín de Taiwán (zh-TW) con salida nativa en chino tradicional, sin necesidad de conversión posterior con OpenCC.
- Cambio de código chino-inglés dentro de una misma frase, orientado a dictado con términos técnicos.
- Robustez frente a ruido ambiental real: SNR entre 0 y 30 dB durante el entrenamiento.
- Supresión de transcripciones falsas cuando no hay voz: 2.300 ejemplos negativos enseñan a devolver etiqueta vacía. En la práctica r7.1 suele devolver una sola puntuación («。」) ante silencio, que debe tratarse como cadena vacía.
- Dictado de enunciados cortos orientado a inserción directa de texto en la ventana activa (caso de uso de WhisperNib).
- Decodificación greedy propia de WhisperNib con supresión de tokens y truncado de repeticiones.
- No dispone de hotwords ni de prompting en la evaluación publicada (los resultados son sin hotwords); existe una revisión `r8.1` para usuarios con word list propio.
- No es un modelo de visión, agentes ni generación de texto general; su única tarea es ASR.

## Casos de uso

- Dictado de escritorio sin conexión: WhisperNib activa el modelo con un atajo de teclado y pega el texto transcrito en la ventana activa. La salida en chino tradicional evita pasos de postprocesado y el supresor de silencios evita insertar signos sueltos.
- Transcripción de reuniones confidenciales en local: al ejecutarse con CTranslate2 o whisper.cpp no requiere enviar audio a la nube, lo que encaja con requisitos de privacidad en entornos taiwaneses.
- Notas técnicas con términos en inglés: la capacidad de code-switching permite transcribir frases del tipo «ajusta el parámetro `batch_size` a 32» sin que el modelo degrade a caracteres simplificados.
- Grabación de entrevistas o clases grabadas en entornos ruidosos: el entrenamiento con SNR entre 0 y 30 dB y MER de 10,87 % a 0 dB SNR permiten uso en condiciones de ruido moderado.
- Subtitulado y transcripción de archivos de audio en lotes: el formato CTranslate2 es compatible con batching en servidor y el formato ggml con inferencia CPU.
- Esquemas de evaluación ASR en investigación: sirve como línea base regional para chino tradicional frente a Whisper original, dado que el autor publica intervalos de confianza bootstrap y correcciones de puntuación.
- Investigación sobre detección de actividad de voz embebida en ASR: el modelo deja explícito qué ocurre (puntuación aislada) cuando no hay voz, lo que permite filtrar en postprocesado.

## Benchmarks y rendimiento

Datos declarados por el autor (`verified: false`). Corresponde a la revisión r7.1, MER % con intervalos de confianza al 95 % calculados con bootstrap pareado de 10.000 remuestreos, la implementación de puntuación con OpenCC `s2twp` y sin puntuación en el cómputo.

| Evaluación | MER % | IC 95 % |
|---|---|---|
| Common Voice 17.0 zh-TW test (300 clips, sin hotwords) | 5,08 | 3,88 – 6,38 |
| Mismos 300 clips con ruido real a 0 dB SNR | 10,87 | 8,78 – 13,07 |
| Conjunto de dictado privado del mantenedor (50 clips, sin hotwords) | 4,92 | 3,37 – 6,71 |

La model card incluye además comparativas con las revisiones r6 y r7 en varios conjuntos. Todos los intervalos de la diferencia r7.1 − r6 y r7.1 − r7 contienen el cero, es decir, no se demuestran diferencias en voz limpia; los conjuntos son Common Voice zh-TW test (300), Common Voice concatenado en entradas largas (43), NTUML2021 (300) y dos grupos privados del mantenedor (50 y 413 clips). Se documenta una corrección posterior (2026-12-24) que rebajó en unos 0,3 puntos los MER de NTUML2021 respecto a la publicación inicial; también se documenta que 5 clips de Common Voice y 8 de NTUML2021 solapaban con textos de entrenamiento de r6–r8, lo que no cambia las comparaciones.

Sobre la salida en chino tradicional, el autor reporta sobre FormosaSpeech (≈110.000 caracteres han, sin prompt ni OpenCC): 4,6 caracteres simplificados por cada 10.000 en r7.1 frente a 2.436 en Whisper large-v3-turbo original; y 2,0 % de salidas con algún simplificado frente a 75 %. No hay resultados de benchmarks estándar como WER de LibriSpeech, MMLU o HumanEval, ya que el modelo es exclusivamente ASR.

## Requisitos de hardware

- El autor reporta que la evaluación se hizo en una Tesla V100, en float16 y con una única instancia.
- VRAM estimada para inferencia: no disponible en la documentación; por tamaño de parámetros del Whisper large-v3-turbo y pesos float16 (8,1 GB de repositorio), se puede deducir que cabe en GPU con 8–16 GB, aunque el autor no publica mediciones.
- Compatibilidad con habitualmente se usa en RTX 4090, A100 o H100 mediante CTranslate2; el autor no da números de latencia ni throughput.
- La variante ggml (f16, q8_0) permite ejecución en CPU vía whisper.cpp; el autor no especifica latencias concretas.
- Opciones de despliegue documentadas: CTranslate2 (librería principal), whisper.cpp y la aplicación WhisperNNib para Windows y Linux.
- No se documentan requisitos de VRAM para batching ni throughput con vLLM, TGI u Ollama, ya que son motores no habituales para Whisper.

## Comparativa con modelos similares

| Modelo | Base | Parámetros | Idiomas de salida | Licencia | Uso principal | MER en Common Voice zh-TW test |
|---|---|---|---|---|---|---|
| whisper-turbo-zhtw r7.1 | whisper-large-v3-turbo + LoRA | 4 capas de decoder (large-v3-turbo) | zh-TW (tradicional) y en | Apache-2.0 | Dictado ASR | 5,08 (300 clips) |
| openai/whisper-large-v3-turbo | — | 4 capas de decoder | multilingüe, salida en simplificado | MIT (antiguamente; verificar) | ASR general | No disponible en esta ficha; el autor reporta 75 % de salidas con al menos un simplificado |
| Breeze-ASR-25 (MediaTek) | — | No disponible en esta ficha | zh-TW | No disponible en esta ficha | ASR para mandarín de Taiwán | No disponible en esta ficha |

Sobre Breeze-ASR-25 la model card matiza que este modelo no se derivó de él ni lo usó de ninguna forma, lo que evita confundir ambos proyectos. No hay números comparables de Breeze en la información disponible.

## Limitaciones y advertencias

- La evaluación es de un único entrenamiento y una única semilla; el autor no ha medido la varianza entre semillas, por lo que los márgenes de mejora por debajo de ~1 punto porcentual no son concluyentes.
- En voz limpia, las diferencias con r6 y r7 no son estadísticamente significativas en los cinco conjuntos evaluados.
- La salida en chino tradicional no es completamente pura: quedan ~4,6 simplificados por cada 10.000 caracteres. El autor recomienda OpenCC (`s2twp`) si se requiere garantizar que no aparezca ninguna forma simplificada.
- Ante silencio, r7.1 suele devolver «。» aislado; las aplicaciones deben tratar cualquier salida solo-puntuación como cadena vacía.
- El rendimiento con hotwords o prompts no está en las métricas publicadas.
- La revisión `r8.1` (para uso con word list propio) se describe como con debilidades documentadas en su model card; no se recomienda para dictado general.
- No hay más idiomas que zh/en; no se evaluó el modelo en otros dialectos del chino ni en cantonés.
- Las métricas principales (Common Voice, NTUML2021) contienen algunos solapamientos con los textos de entrenamiento (5 y 8 clips respectivamente), lo que puede inflar ligeramente los resultados; el autor publica los valores recalculados sin ellos, con diferencias no significativas.
- Existe una corrección publicada el 2026-12-24 en los MER de NTUML2021 (aprox. −0,3 puntos) por un fallo de puntuación con referencias espaciadas; quienes reproduzcan deben usar los valores corregidos.
- La licencia Apache-2.0 autoriza uso comercial, pero conviene revisar `ATTRIBUTION.txt` si se redistribuye el modelo con datos de ruido (aunque el autor declara que todos los ruidos son PD/CC0/CC BY).

## Enlaces

- [iblislin/whisper-turbo-zhtw-ct2 (CTranslate2 float16)](https://huggingface.co/iblislin/whisper-turbo-zhtw-ct2)
- [Revisión r7.1 (tag)](https://huggingface.co/iblislin/whisper-turbo-zhtw-ct2/tree/r7.1)
- [Revisión r8.1 (tag con word list)](https://huggingface.co/iblislin/whisper-turbo-zhtw-ct2/tree/r8.1)
- [Variante ggml: iblislin/whisper-turbo-zhtw-ggml](https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml)
- [WhisperNib (app de dictado offline)](https://github.com/iblislin/whisper-nib)
- [Modelo base: openai/whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo)
- [Conjunto Common Voice 17.0 (Mozilla Foundation)](https://commonvoice.mozilla.org/)
