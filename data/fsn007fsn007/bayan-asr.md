# fsn007fsn007/bayan-asr

## Resumen

BAYAN (بَيَان) es una capa de decodificación para el modelo de reconocimiento automático del habla Cohere Transcribe 2.0 Nano, desarrollada por el usuario fsn007fsn007. No incorpora pesos nuevos ni ha sido entrenada: actúa exclusivamente sobre la búsqueda y el ensamblaje de las salidas del modelo base congelado. Su objetivo es mejorar la transcripción de audio en árabe, en particular dialecto saudí, y en inglés.

La propuesta es relevante porque demuestra que mejoras en el proceso de decodificación pueden reducir la tasa de error de palabras (WER) de un modelo pequeño hasta superar a un modelo más grande con decodificación estándar. En el conjunto de prueba saudí SADA, BAYAN baja el WER de Nano del 33,0 % al 28,0 %, mientras que el modelo 2B con decodificación estándar obtiene un 29,7 %. El modelo se distribuye con licencia Apache-2.0 y está orientado a la transcripción de grabaciones conversacionales largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base de reconocimiento automático del habla (Cohere Transcribe 2.0 Nano) con capa de decodificación BAYAN; arquitectura interna del base no detallada en la información disponible |
| Parametros totales | No disponible (BAYAN no añade pesos; los parámetros corresponden al modelo base Nano, no especificados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (procesa ventanas de 20 s con salto de 10 s en modo completo) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Árabe (incluido dialecto saudí) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (el modelo base se carga mediante `transformers`; BAYAN es código Python) |

## Arquitectura y entrenamiento

BAYAN no es un modelo entrenado, sino un pipeline de decodificación que se apoya en el modelo congelado Cohere Transcribe 2.0 Nano (revisión `5c711e69`). Consta de tres mecanismos: búsqueda dinámica con haz de tamaño 2 que mantiene dos hipótesis cuando el modelo muestra incertidumbre y colapsa a una cuando tiene confianza; re-decodificación con ventanas deslizantes de 20 s y salto de 10 s para grabaciones largas, de modo que cada segmento se decodifica con su audio circundante y cada palabra se alinea temporalmente a su segmento; y una guarda de daño que puntúa ambas versiones sobre el audio del segmento y solo sustituye la versión por segmento si la versión con ventana no empeora más de 0,1 en las palabras discrepantes.

Los pasos 2 y 3 solo se aplican cuando se dispone de la grabación completa; para clips cortos aislados, BAYAN se reduce al paso 1. El umbral de la guarda (0,1) se eligió sobre un conjunto privado de desarrollo conversacional saudí y se confirmó en una partición reservada, sin ajustarse sobre los conjuntos de prueba. Como el modelo base está congelado, no hay datos de entrenamiento ni proceso de RLHF/DPO propios de BAYAN.

## Capacidades

- Reconocimiento automático del habla en árabe (incluido dialecto saudí) e inglés.
- Decodificación mejorada con búsqueda dinámica de haz 2 para clips cortos.
- Re-decodificación con ventanas deslizantes para grabaciones largas con alineación temporal de palabras.
- Detección de actividad de voz basada en energía (conveniencia no evaluada) para segmentar cuando no se proporcionan segmentos.
- Ejecución en CPU (float32) y GPU (bfloat16) con selección automática de dispositivo.
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento.

## Casos de uso

- Transcripción de conversaciones telefónicas o de atención al cliente en dialecto saudí: BAYAN reduce el WER de Nano en SADA del 33,0 % al 28,0 %, lo que lo hace adecuado para audios conversacionales largos donde un modelo pequeño no basta con decodificación estándar.
- Subtitulado y actas de reuniones en árabe: el modo completo re-decodifica ventanas de 20 s con salto de 10 s y alinea cada palabra a su segmento, facilitando la generación de transcripciones con marcas temporales.
- Procesamiento en CPU de grabaciones en portátil: en un Intel Core Ultra 7 155H, 10 segmentos de SADA (30,6 s de voz) se transcriben en 4–7 s con Nano y en 20–25 s con BAYAN completo, lo que permite despliegues sin GPU.
- Transcripción de audio en inglés con clips cortos: en el modo ligero (solo paso 1) mejora de forma significativa en SPGISpeech (2,23 a 2,14) y VoxPopuli (6,51 a 6,47) sin regresiones significativas en el resto de conjuntos.
- Pipelines de transcripción por lotes con segmentos precalculados: la API `transcribe_recording` acepta una lista de segmentos `(inicio, fin)` en segundos, integrándose en flujos que ya dispongan de diarización o VAD.
- Evaluación comparativa de decodificación sobre modelos ASR congelados: al no añadir pesos, sirve como referencia reproducible para medir el impacto de cambios en la búsqueda sobre un modelo base fijo.

## Benchmarks y rendimiento

Árabe: conjuntos del Open Universal Arabic ASR Leaderboard (WER %, menor es mejor; normalizador oficial).

| Sistema | SADA | MASC clean | MASC noisy | Casablanca | Media (4) |
|---|---|---|---|---|---|
| Nano, ajustes de Cohere (ejecución propia) | 33,01 | 15,85 | 24,82 | 50,69 | 31,09 |
| Nano + BAYAN | 28,02 | 15,91 | 24,50 | 48,48 | 29,23 |
| 2B, decodificación estándar (ejecución propia) | 29,70 | 15,11 | 22,81 | 44,33 | 27,99 |
| Nano, publicado por Cohere | 30,61 | 15,61 | 24,35 | 47,53 | 29,53 |
| 2B, publicado por Cohere | 26,89 | 14,98 | 22,75 | 42,42 | 26,76 |

Inglés: conjuntos del Open ASR Leaderboard (unos 2000 enunciados por conjunto, modo ligero).

| | SPGISpeech | VoxPopuli | URGENT24 | GigaSpeech | AMI | Earnings22 | Media |
|---|---|---|---|---|---|---|---|
| Nano | 2,23 | 6,51 | 8,83 | 7,78 | 8,41 | 8,61 | 7,06 |
| Nano + BAYAN | 2,14 | 6,47 | 8,73 | 7,78 | 8,42 | 8,63 | 7,03 |
| 2B | 1,98 | 6,36 | 6,74 | 7,47 | 7,42 | 8,35 | 6,39 |

En SADA, la mejora frente a la decodificación greedy de Nano con el mismo prompt árabe/limpio (36,21 WER) supone 7020 errores de palabra menos, IC del 95 % [4980, 9230] con bootstrap agrupado por episodio. En Casablanca, 1688 errores menos, IC del 95 % [724, 2875]. MGB-2 y Common Voice 18 no se ejecutaron por no estar disponibles.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base Nano, no cuantificado en la ficha.
- GPU: funciona en GPU con bfloat16 y en CPU con float32; no se especifican modelos de GPU concretos.
- Cabe en CPU: sí; en un Intel Core Ultra 7 155H, 10 segmentos de SADA (30,6 s de voz) tardan 4–7 s con Nano, 4–10 s con BAYAN ligero, 20–25 s con BAYAN completo y 12–22 s con el modelo 2B. Los tiempos variaron hasta 2× entre ejecuciones.
- Despliegue: paquete Python `bayan` con interfaz de línea de comandos (`python -m bayan`) y API `Bayan`; requiere `torchaudio` para la alineación temporal de palabras y `transformers` fijado al commit usado en la evaluación.
- Latencia y throughput: el modo completo concentra su coste en la re-decodificación con ventanas; se recomienda cargar el modelo una vez por proceso, ya que la primera llamada paga un coste de calentamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SADA (WER) | Media árabe (4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano + BAYAN | No disponible | No disponible | 28,02 | 29,23 | Apache-2.0 | Hugging Face (código BAYAN) |
| Cohere Transcribe 2.0 Nano (estándar) | No disponible | No disponible | 33,01 (propia) / 30,61 (publicada) | 31,09 (propia) / 29,53 (publicada) | Apache-2.0 | Hugging Face |
| Cohere Transcribe 2.0 2B (estándar) | No disponible | No disponible | 29,70 (propia) / 26,89 (publicada) | 27,99 (propia) / 26,76 (publicada) | No disponible en la información | Hugging Face |

La comparación dentro de la tabla es homogénea (mismo audio y normalizador); frente a las cifras publicadas por Cohere existe una brecha de reproducción de 2,4 puntos en SADA y 3,2 en Casablanca en la ejecución propia de Nano.

## Limitaciones y advertencias

- BAYAN ayuda principalmente en grabaciones conversacionales largas y dialectales; en clips aislados de lectura o retransmisión las ganancias son pequeñas o nulas.
- `torchaudio` es obligatorio: sin él, la alineación temporal falla silenciosamente y las palabras con ventana se asignan a segmentos incorrectos.
- `transformers` está fijado a un commit concreto; cambios de versión pueden alterar el comportamiento.
- El detector de actividad de voz por energía incluido es una conveniencia y no formó parte del método evaluado.
- Existe una brecha de reproducción no identificada frente a las cifras publicadas por Cohere en SADA y Casablanca.
- No se evaluaron MGB-2 ni Common Voice 18 por indisponibilidad.
- No hay datos sobre sesgos, riesgo de alucinación ni comportamiento fuera de árabe e inglés.
- Licencia Apache-2.0 para el código BAYAN y el modelo base; no se indican restricciones adicionales de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fsn007fsn007/bayan-asr
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
