# iblislin/whisper-turbo-zhtw-ggml

## Resumen

`whisper-turbo-zhtw-ggml` es un modelo de reconocimiento automático del habla (ASR) especializado en mandarín de Taiwán (zh-TW) que escribe directamente en chino tradicional y tolera la alternancia de código (code-switching) con términos en inglés. Lo desarrolla el usuario de Hugging Face `iblislin` como pieza central de WhisperNib, una aplicación de dictado por voz sin conexión para Windows y Linux, aunque el modelo puede emplearse de forma independiente. Se distribuye en formato ggml para whisper.cpp, con conversiones adicionales a CTranslate2 en un repositorio hermano.

Tecnicamente es un ajuste fino con LoRA (rango 32, alpha 64) sobre `openai/whisper-large-v3-turbo`, que emplea un decoder de 4 capas; el adaptador se fusiona con la base y se convierte a ggml en f16, q8_0 y q6_k. La versión vigente es r7.1 (revisión `main`), que parte de cero respecto a r6: mantiene el corpus de voz pero añade mezcla de ruido real a 50 % de probabilidad con SNR uniforme entre 0 y 30 dB, además de 2.300 filas de audio no verbal con etiqueta vacía para aprender a no transcribir cuando nadie habla.

Su relevancia actual radica en dos frentes: reduce de forma drástica la fuga de caracteres simplificados (4,6 por cada 10.000 ideogramas frente a 2.436 del Whisper large-v3-turbo original) y mejora la robustez frente al ruido (MER de 10,87 % a 0 dB SNR en Common Voice 17 zh-TW), todo con pesos Apache 2.0 y ejecución local en CPU o GPU modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo, decoder de 4 capas) con adaptador LoRA fusionado |
| Parametros totales | no disponible (heredados de whisper-large-v3-turbo; el repo pesa 13,9 GB con todas las cuantizaciones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper de 30 s por segmento) |
| Tipos de cuantizacion | ggml f16, q8_0 y q6_k; CTranslate2 float16 |
| Idiomas soportados | zh (zh-TW, mandarín de Taiwán con code-switching a en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ggml (.bin) para whisper.cpp; CTranslate2 en el repo `iblislin/whisper-turbo-zhtw-ct2` |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un encoder-decoder de Whisper con un decoder reducido a 4 capas. Sobre esa base se entrenó un LoRA de rango 32 y alpha 64 que posteriormente se fusionó en los pesos y se convirtió a tres formatos: CTranslate2 float16, ggml f16, ggml q8_0 y ggml q6_k (este último en la etiqueta `r7.1-q6_k`). Cada ronda de la serie parte de la base original, no de los pesos de la ronda anterior: r7.1 es un nuevo LoRA entrenado desde cero.

El conjunto de entrenamiento de r7.1 consta de 76.047 filas de voz humana (las 76.065 de r6 menos 18 filas de NTUML2021 cuyo texto se solapaba con el conjunto de evaluación) más 2.300 filas no verbales con etiqueta vacía: 459 señales sintéticas (silencio, fluctuación, ruido blanco y rosa) y 1.841 fragmentos extraídos de un banco de ruido. En la mitad de las filas de voz se mezcla un segmento real de ese banco con SNR muestreada uniformemente entre 0 y 30 dB. El banco de ruido lo forman 3.719 grabaciones (12,34 horas) con licencias de dominio público, CC0 o CC BY; la r7 original utilizaba 126 grabaciones de MUSAN con licencias CC BY-SA, CC BY-ND o sin registro, que se retiraron sin pérdida medible para producir r7.1. El entrenamiento recorrió 3.673 pasos y se seleccionó el checkpoint del paso 3.500 por el mejor resultado en `dev`. No se documenta en la ficha disponible el uso de RLHF ni DPO.

## Capacidades

- Transcripción de voz en mandarín de Taiwán (zh-TW) con salida directa en chino tradicional: 4,6 caracteres simplificados por cada 10.000 ideogramas frente a 2.436 de la base, con 2,0 % de las salidas afectadas frente al 75 %.
- Alternancia de código (code-switching) entre mandarín de Taiwán y términos técnicos en inglés, con MER calculada sumando caracteres chinos y palabras inglesas.
- Dictado de uso general orientado a aplicaciones de entrada por voz que pegan el texto en la ventana activa.
- Robustez al ruido de fondo: entrenada con mezcla de ruido real de 0 a 30 dB SNR y evaluada en condiciones de 0 dB.
- Supresión de salida en tramos sin voz: 2.300 filas no verbales con etiqueta vacía; aun así, en r7.1 la salida ante silencio suele ser un único signo de puntuación («。»).
- Inferencia offline en CPU o GPU mediante whisper.cpp y CTranslate2.
- Compatible con el mecanismo de hotwords/prompt de Whisper, aunque la propia evaluación declara no usarlo.
- No dispone de capacidades de visión, audio generativo ni agentes.

## Casos de uso

- Dictado de escritorio en aplicaciones de entrada por voz: WhisperNib integra el modelo para captar una frase tras pulsar un atajo y pegar el texto en la ventana activa; los 4,92 % de MER en grabaciones reales de dictado y la salida en tradicional hacen viable el flujo sin postproceso.
- Atención al cliente en mandarín de Taiwán: la ventana de audio segmentada de Whisper (30 s por segmento) permite transcribir conversaciones por turnos, y la supresión de salida en silencio evita transcribir pausas o ruido de fondo.
- Transcripción de reuniones con terminología en inglés: el entrenamiento con code-switching permite capturar nombres de producto y términos técnicos sin forzar la traducción al chino.
- Subtitulado y actas de grabaciones ruidosas: el entrenamiento con SNR de 0 a 30 dB habilita el uso sobre audio de portátil con ruido ambiental (10,87 % de MER a 0 dB SNR sobre Common Voice 17 zh-TW).
- Puestos sin GPU dedicada: la variante q6_k se distribuye específicamente para equipos sin tarjeta gráfica discreta, de modo que la transcripción local en CPU resulta razonable en un equipo de escritorio.
- Integración en productos de ASR local sin dependencia de la nube: los pesos ggml Apache 2.0 pueden embeberse en cadenas whisper.cpp o CTranslate2 dentro de aplicaciones de escritorio o servidores propios.
- Investigación en ASR dialectal: el modelo sirve de punto de partida para experimentos de LoRA sobre whisper-large-v3-turbo con datos zh-TW, dado que la ficha documenta el recetario completo (filas, proporción de ruido, pasos).

## Benchmarks y rendimiento

Todos los resultados proceden de la model card del autor, no están verificados de forma independiente. La métrica es MER (%), que cuenta caracteres en chino y palabras en inglés, con OpenCC `s2twp` aplicado y puntuación excluida. El decoder es el greedy propio de WhisperNib, idioma `zh`, sin hotwords ni prompt. Los intervalos son de bootstrap emparejado al 95 % con 10.000 repeticiones y semilla fija; las cifras corresponden a una única semilla de entrenamiento.

| Evaluacion | r6 | r7 | r7.1 |
|---|---|---|---|
| Mantenedor, dictado (50 clips, privado) | 4,88 | 4,66 | 4,92 [3,37; 6,71] |
| Common Voice 17 zh-TW test (300 clips) | 5,33 | 5,12 | 5,08 [3,88; 6,38] |
| Common Voice 17 zh-TW + ruido real a 0 dB SNR (300 clips) | no disponible | no disponible | 10,87 [8,78; 13,07] |
| Common Voice fragmentos encadenados en entrada larga (43) | 7,04 | 6,73 | 6,95 [5,54; 8,43] |
| NTUML2021 test (300 clips) | 7,52 | 7,23 | 7,62 [6,20; 9,16] |
| Mantenedor, held-out (413 clips, privado) | 3,57 | 3,77 | 3,73 [2,95; 4,75] |

El autor publica dos correcciones sobre esta tabla: (1) los tres valores de NTUML2021 están unos 0,3 puntos por encima del valor real por un problema de conversión de la referencia, y deben leerse como 7,23 (r6), 6,94 (r7) y 7,34 (r7.1); (2) tras eliminar 5 clips de Common Voice y 8 de NTUML2021 cuyas frases aparecen en el texto de entrenamiento de las rondas r6 a r8, los valores pasan a 5,15 y 7,34 para r7.1 y a 5,40 y 7,23 para r6, sin cambiar las comparaciones. En las diez comparaciones pareadas publicadas los intervalos incluyen el cero, por lo que el autor concluye que no hay diferencia discernible en voz limpia entre r7.1, r6 y r7; la mejora de r7.1 respecto a r6 se concentra en ruido y en supresión de salida ante voz ausente.

| Fidelidad de escritura (FormosaSpeech, ~110.000 ideogramas) | Simplificados por cada 10.000 ideogramas | Salidas con algún simplificado |
|---|---|---|
| OpenAI large-v3-turbo | 2.436 | 75 % |
| whisper-turbo-zhtw r7.1 | 4,6 | 2,0 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks generales de ASR (WER sobre LibriSpeech, AISHELL u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no está cuantificada en la información disponible. Los pesos ggml de q8_0 y q6_k están pensados para ejecución en CPU; con base whisper-large-v3-turbo (809 M parámetros) la inferencia en GPU consumiría aproximadamente 1,6 GB en fp16 y algo más de 0,9 GB en q8_0, según el tamaño típico de la familia Whisper.
- GPU recomendadas: el autor midió la evaluación en una Tesla V100; no publica como recomendación explícita modelos de NVIDIA más allá de la base sobre la que se evaluó.
- ¿Cabe en GPU de consumo? Sí: al tratarse de whisper-large-v3-turbo (4 capas de decoder), cabe con holgura en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090; para equipos sin GPU discreta se distribuye la variante q6_k en la etiqueta `r7.1-q6_k`.
- Opciones de despliegue: whisper.cpp (formato nativo de este repositorio), CTranslate2 festival mediante `iblislin/whisper-turbo-zhtw-ct2` (formato float16), y cualquier runtime que consuma el encoder-decoder de Whisper. No se documentan vLLM, llama.cpp ni TGI, que no aplican a un modelo ASR encoder-decoder.
- Latencia y throughput: no disponibles; la ficha de modelo no los cuantifica.
- Descarga: el repositorio pesa 13,9 GB con todas las revisiones y cuantizaciones; conviene fijar la revisión (`--revision r7.1`, `r7.1-q6_k`, `r8.1`) para no bajar pesos no deseados.

## Comparativa con modelos similares

| Modelo | Base / arquitectura | Contexto de audio | Enfoque idiomatico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-turbo-zhtw r7.1 | whisper-large-v3-turbo (4 capas decoder) + LoRA | 30 s por segmento | zh-TW, tradicional nativo, code-switching en | Apache 2.0 | Hugging Face (ggml y CTranslate2, por tag) |
| OpenAI whisper-large-v3-turbo | Whisper large-v3-turbo | 30 s por segmento | multilingüe general; no especializado en zh-TW | MIT/Apache 2.0 (según distribución de OpenAI) | Hugging Face, whisper.cpp, CTranslate2 |
| whisper-turbo-zhtw r8.1 | misma base + otro LoRA de la serie | 30 s por segmento | zh-TW; orientado a usuarios con lista de palabras propias, con las debilidades descritas en su ficha | Apache 2.0 | etiqueta `r8.1` en el mismo repositorio |
| Breeze-ASR-25 (MediaTek) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | mencionado por el autor como modelo distinto y no utilizado en esta entrenamiento |

| Metrica comparativa (Common Voice 17 zh-TW test) | whisper-large-v3-turbo | whisper-turbo-zhtw r7.1 |
|---|---|---|
| MER (%) | no disponible en la ficha | 5,08 [3,88; 6,38] |
| Simplificados por 10.000 ideogramas en FormosaSpeech | 2.436 | 4,6 |
| Salidas con algún simplificado | 75 % | 2,0 % |

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente para mandarín de Taiwán con términos en inglés, y declara `zh` y `en` como únicos idiomas; no cubre otros idiomas ni otros dialectos chinos.
- No es un modelo multilingüe general: las capacidades originales de whisper-large-v3-turbo para otros idiomas pueden haberse degradado con el LoRA fusionado. La ficha no publica evaluación en terceros idiomas.
- Persiste cierta fuga de caracteres simplificados (4,6 por 10.000 ideogramas, 2,0 % de las salidas). El autor indica explícitamente que, si se necesita garantía cero, hay que postprocesar con OpenCC.
- Ante audio sin voz, r7.1 devuelve a menudo un único signo de puntuación «。»; la recomendación del autor es tratar las salidas con solo signos como vacío.
- Sobresalida/atajo estocástico: las puntuaciones vienen de una única semilla de entrenamiento y de muestras privadas no verificables de forma externa; los intervalos de confianza de bootstrap incluyen el cero en todas las comparaciones en voz limpia, por lo que diferencias inferiores a 1 punto porcentual no son distinguibles con estos conjuntos.
- Riesgo de contaminación de evaluación: el autor retiró 18 filas de NTUML2021 del conjunto de entrenamiento de r7.1 y, posteriormente, identificó 5 clips de Common Voice y 8 de NTUML2021 cuyo texto aparecía en las rondas r6 a r8; las comparativas publicadas en la ficha ya recogen el recálculo.
- Licencia Apache 2.0 en los pesos publicados, pero el banco de ruido y las grabaciones de entrenamiento tienen licencias individuales (dominio público, CC0, CC BY) cuya atribución figura en `ATTRIBUTION.txt`; cualquier redistribución debe conservar esa atribución.
- Los datos de referencia de NTUML2021 tienen espacios entre caracteres y requieren el ajuste de puntuación descrito en la ficha; un evaluador externo debe aplicar exactamente la misma conversión para reproducir cifras.
- La aplicación sin GPU discreta debe recurrir a la variante q6_k en su propia etiqueta; usar la cuantización equivocada reduce velocidad o precisión sin advertencia.
- No hay documentación sobre sesgos, robustez ante acentos regionales ni latencia en hardware modesto; conviene una prueba piloto antes de integrarlo en producción.

## Enlaces

- Hugging Face (repositorio ggml): https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml
- Etiqueta r7.1: https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml/tree/r7.1
- Etiqueta r8.1: https://huggingface.co/iblislin/whisper-turbo-zhtw-ggml/tree/r8.1
- Repositorio CTranslate2: https://huggingface.co/iblislin/whisper-turbo-zhtw-ct2
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Aplicación WhisperNib: https://github.com/iblislin/whisper-nib
