# fsn007fsn007/bayan-asr

## Resumen

BAYAN (بَيَان) es una capa de decodificación para el modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollada por el usuario fsn007fsn007 y publicada bajo licencia Apache 2.0. No añade pesos ni realiza entrenamiento alguno: modifica únicamente cómo se buscan y ensamblan las salidas del modelo base congelado. Su objetivo es mejorar la transcripción de árabe, en particular del dialecto saudí, sobre el conjunto de evaluación SADA.

El método combina tres componentes: decodificación beam-2 determinista con dos hipótesis, re-decodificación por ventanas deslizantes de 20 segundos con desplazamiento de 10 segundos para grabaciones largas, y un mecanismo de control de daños ("damage guard") que decide qué versión conservar en función de la probabilidad logarítmica de las palabras discrepantes. Aplicado sobre Nano, reduce el WER en SADA del 33,0 % al 28,0 % y supera al modelo Cohere de 2.000 millones de parámetros con decodificación estándar (29,7 %) en ese mismo conjunto.

La relevancia de BAYAN reside en que demuestra que es posible mejorar sustancialmente la precisión en un dialecto árabe específico sin reentrenar el modelo, mediante ingeniería de decodificación reproducible con scripts de evaluación públicos. El modelo soporta árabe e inglés, con la advertencia de que el ajuste del umbral del guard se realizó sobre un conjunto de desarrollo privado de conversación saudí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa de decodificación sobre Cohere Transcribe 2.0 Nano (modelo base congelado); no se especifica la arquitectura interna del modelo base en la información disponible |
| Parametros totales | No disponible (herencia del modelo base Nano; no se indican cifras) |
| Parametros activos | No disponible |
| Longitud de contexto | Chunk de modelo de aproximadamente 35 segundos; grabaciones más largas se dividen en puntos silenciosos o mediante ventanas de 20 s con hop de 10 s |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (con énfasis en dialecto saudí) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (depende del modelo base Cohere Transcribe 2.0 Nano; la capa BAYAN no contiene pesos propios) |

## Arquitectura y entrenamiento

BAYAN no entrena ningún parámetro: es un envoltorio de decodificación que opera sobre la revisión `5c711e69` de Cohere Transcribe 2.0 Nano. El flujo tiene tres pasos. Primero, una decodificación beam-2 determinista con dos hipótesis ordenadas por probabilidad logarítmica normalizada por longitud, con parada temprana cuando dos hipótesis han finalizado; el resultado equivale a `generate(num_beams=2, length_penalty=1.0, early_stopping=True)` y se ejecuta en todos los audios. Segundo, para grabaciones completas, una re-decodificación con ventanas de 20 segundos y desplazamiento de 10 segundos, de forma que cada segmento se decodifica con audio circundante, con marcas temporales por palabra mapeadas al segmento. Tercero, un "damage guard" que, en los segmentos donde difieren ambas versiones, puntúa las dos con Nano sobre el audio del segmento y sustituye la versión por segmentos por la ventana solo si la suma de log-probabilidad de las palabras discrepantes (más una palabra a cada lado) no empeora más de 0,1 nat.

El umbral de 0,1 del guard se eligió sobre un conjunto de desarrollo privado de conversación saudí, confirmado en una partición reservada y nunca ajustado sobre los conjuntos de test presentados. El paso 1 se aplica siempre; los pasos 2 y 3 solo cuando se dispone de una grabación completa. Los scripts de evaluación son públicos y descargan listas de test y normalizador del repositorio del leaderboard árabe; SADA requiere token de la API de Kaggle y MASC/Casablanca se obtienen de Hugging Face.

## Capacidades

- Reconocimiento automático del habla (ASR) en árabe e inglés.
- Transcripción optimizada para el dialecto saudí de árabe.
- Re-decodificación por ventanas para grabaciones largas con marcas temporales por palabra.
- Decodificación beam-2 determinista con parada temprana, equivalente a la configuración estándar de generación.
- Control automático de calidad sobre segmentos discrepantes mediante probabilidad logarítmica.
- Inferencia en CUDA, Apple GPU (mps) y CPU (float32 en CPU y Apple GPU, bfloat16 en NVIDIA).
- Detector de actividad de voz basado en energía como conveniencia cuando no se proporcionan segmentos (no forma parte del método evaluado).

## Casos de uso

- Transcripción de conversaciones saudíes: BAYAN reduce el WER de Nano del 33,0 % al 28,0 % en SADA, lo que lo hace adecuado para analítica de llamadas o grabaciones de atención al cliente en dialecto saudí sin necesidad de entrenar un modelo propio.
- Pipeline de transcripción largo con marcas temporales: el procesamiento por ventanas de 20 segundos con hop de 10 segundos permite transcribir grabaciones de más de 35 segundos manteniendo contexto acústico anterior y posterior, con tiempos por palabra.
- Subtitulado y transcripción offline en Mac: la arquitectura soporta Apple GPU (mps) además de CUDA y CPU, lo que posibilita transcripciones locales sin infraestructura GPU dedicada.
- Evaluación reproducible de ASR árabe: los scripts públicos (`evaluate/prepare_ouasr.py`, `run_eval.py`, `score.py`) permiten construir un benchmark de referencia con WER/CER e intervalos de confianza bootstrap pareados.
- Mejora de un sistema ASR en producción sin reentrenar el modelo: al ser un envoltorio de decodificación, BAYAN se puede integrar sobre el modelo base congelado en entornos donde no se dispone de recursos de fine-tuning.
- Transcriptores de clips cortos en modo rápido: la opción `--light` ejecuta solo el paso 1, adecuada para clips aislados o escenarios de baja latencia.

## Benchmarks y rendimiento

Árabe: conjuntos del Open Universal Arabic ASR Leaderboard (WER %, menor es mejor; normalizador oficial, mismo audio para todos los sistemas):

| Sistema | SADA | MASC clean | MASC noisy | Casablanca | Media (4) |
|---|---|---|---|---|---|
| Nano, configuración Cohere (efectuado por el autor) | 33,01 | 15,85 | 24,82 | 50,69 | 31,09 |
| **Nano + BAYAN** | **28,02** | 15,91 | 24,50 | **48,48** | **29,23** |
| 2B, decodificación estándar (efectuado por el autor) | 29,70 | 15,11 | 22,81 | 44,33 | 27,99 |
| Nano, publicado por Cohere | 30,61 | 15,61 | 24,35 | 47,53 | 29,53 |
| 2B, publicado por Cohere | 26,89 | 14,98 | 22,75 | 42,42 | 26,76 |

- Ganancia en SADA frente a decodificación greedy de Nano con el mismo prompt árabe/limpio (36,21 WER): 7.020 errores de palabra menos, IC 95 % [4.980, 9.230].
- Ganancia en Casablanca: 1.688 errores menos, IC 95 % [724, 2.875]. MASC: sin cambio significativo.
- No ejecutados: MGB-2 y Common Voice 18 (no disponibles para el autor).
- Diferencia de reproducción: la ejecución de Nano en configuración Cohere se aproxima a los números publicados en MASC (menos de 0,5 puntos) pero está 2,4 puntos peor en SADA y 3,2 puntos peor en Casablanca, por causas no identificadas.

Inglés: conjuntos del Open ASR Leaderboard (unas 2.000 enunciados por conjunto, WER %):

| Sistema | SPGISpeech | VoxPopuli | URGENT24 | GigaSpeech | AMI | Earnings22 | Media |
|---|---|---|---|---|---|---|---|
| Nano | 2,23 | 6,51 | 8,83 | 7,78 | 8,41 | 8,61 | 7,06 |
| **Nano + BAYAN** | **2,14** | **6,47** | 8,73 | 7,78 | 8,42 | 8,63 | **7,03** |
| 2B | 1,98 | 6,36 | 6,74 | 7,47 | 7,42 | 8,35 | 6,39 |

Mejoras significativas en SPGISpeech y VoxPopuli; sin cambios en los otros cuatro conjuntos; sin regresiones significativas.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el autor ejecutó la evaluación en GPU NVIDIA en bfloat16.
- Compatibilidad con GPU de consumo: no se especifica; la inferencia soporta CUDA, Apple GPU (mps) y CPU.
- Opciones de despliegue: inferencia vía Python (`from bayan import Bayan`, con `device="auto"` que selecciona CUDA, Apple GPU o CPU) y CLI (`python -m bayan`). Requiere `torchaudio` para el timing de palabras.
- Latencia y throughput: no disponible.
- Se recomienda `--light` (solo paso 1) para clips cortos o modo rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / chunk | SADA WER | Media árabe (4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (base) | no disponible (Nano) | aprox. 35 s por chunk | 33,01 (config. Cohere, ejecución del autor) | 31,09 | no disponible en la información | Hugging Face |
| Nano + BAYAN | no disponible (heredados) | ventanas 20 s / hop 10 s | 28,02 | 29,23 | Apache 2.0 | `fsn007fsn007/bayan-asr` |
| Cohere Transcribe 2.0 (2B) | 2.000 millones (2B) | aprox. 35 s por chunk | 29,70 (estándar, ejecución del autor) | 27,99 | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- BAYAN no mejora de forma consistente en todos los conjuntos: MASC sin cambio, avances significativos en SADA y Casablanca; el comportamiento depende del dialecto y del tipo de audio.
- El umbral del guard (0,1) se eligió en un conjunto privado de conversación saudí; no se puede reproducir completamente, aunque se indica que se confirmó en una partición reservada.
- Existe una brecha de reproducción: la ejecución de Nano en configuración Cohere difiere de los números publicados por Cohere en SADA (2,4 puntos) y Casablanca (3,2 puntos). Las comparaciones internas son homogéneas, pero frente a cifras publicadas hay que tener en cuenta esta discrepancia.
- No se han evaluado MGB-2 ni Common Voice 18.
- En CPU y Apple GPU se infiere en float32, con posibles diferencias pequeñas frente a la tabla (en un episodio de SADA, 48 de 53 segmentos fueron idénticos palabra por palabra).
- El "damage guard" depende de la suma de log-probabilidad y tiende hacia el texto más corto; su eficacia frente a inserciones de audio adyacente es empírica.
- El detector de actividad de voz basado en energía es una conveniencia y no forma parte del método evaluado; para grabaciones largas conviene proporcionar segmentos explícitos.
- Los datos de parámetros, cuantización, VRAM y latencia no están disponibles; no se pueden dimensionar despliegues sin consultar el modelo base.
- No se reportan sesgos específicos; el riesgo de alucinación y los errores de reconocimiento son los propios de un modelo ASR.

## Enlaces

- Hugging Face: https://huggingface.co/fsn007fsn007/bayan-asr
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio del leaderboard árabe: https://github.com/Natural-Language-Processing-Elm/open_universal_arabic_asr_leaderboard
