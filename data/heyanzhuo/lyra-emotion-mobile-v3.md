# heyanzhuo/lyra-emotion-mobile-v3

## Resumen

Lyra Emotion Mobile v3 es un clasificador de emociones vocales de 12 clases para textos en chino e inglés, disenado para enrutar la interpretacion expresiva en sistemas TTS que se ejecutan en dispositivo. Lo publica el usuario heyanzhuo y deriva de `intfloat/multilingual-e5-small`, un encoder BERT multilingue al que se le ha recortado el vocabulario de 250.002 a 30.000 tokens (solo EN+ZH) y se le ha anadido una cabeza MLP de dos capas con mean-pooling nativo.

El repositorio empaqueta dos modelos complementarios: una red neuronal principal de 33,2 millones de parametros en formato GGUF (35,3 MiB en cuantizacion q8_0) que se ejecuta sobre `ggml-cpu` con repacking i8mm de ARMv8.2-A, y un fallback ultraligero de N-gramas TF-IDF + regresion logistica multinomial INT8 de 1,32 MB con cero dependencias externas. Todo el codigo de inferencia y cuantizacion es C++17 puro, sin Python, sin ONNX Runtime y sin contencion con el Hexagon HTP de Snapdragon.

La relevancia actual esta en el nicho: clasificacion de emociones de baja latencia (6-8 ms por frase en Snapdragon 8 Gen 3) con huella de memoria de 39-50 MB de RSS, pensada para acompanar a `heyanzhuo/qwen3-tts-0.6b-lyra-march7-emotion` en moviles y CPUs de escritorio. El modelo se publico el 30 de diciembre de 2026 y, a fecha de esta ficha, registra 0 descargas y 0 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT de 12 capas (derivado de intfloat/multilingual-e5-small) con mean-pooling y cabeza MLP de 2 capas; fallback N-gram TF-IDF + regresion logistica multinomial |
| Parametros totales | 33.164.172 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (los benchmarks usan frases de hasta 1366 tokens de promedio) |
| Tipos de cuantizacion | Q8_0, IQ4_NL, Q4_0, F32; INT8 en el modelo N-gram |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (v3), binario LYNG v1 para el N-gram |

## Arquitectura y entrenamiento

El modelo principal conserva las 12 capas completas del encoder BERT de `intfloat/multilingual-e5-small`, pero reduce el vocabulario a 30.000 tokens EN+ZH (tasa de UNK del 0,052%, reduccion de tamano del 72%) e incrusta un tokenizador SentencePiece Unigram implementado con decodificacion de Viterbi en C++. Sobre el encoder aplica mean-pooling nativo y una cabeza MLP de dos capas que produce las 12 clases de emocion. El exportador a GGUF pre-pliega el embedding `token_type[0]` y fusiona las proyecciones QKV para eliminar operaciones en tiempo de inferencia.

El entrenamiento usa destilacion de etiquetas suaves de los profesores `Qwen3.8-27B` y `mmBERT-base-v3`, con una funcion de perdida combinada de 0,65 KL + 0,35 CE. La segunda pieza, denominada `A_ngram`, es un modelo de regresion logisticamente multinomial por clase sobre 50.000 caracteristicas de TF-IDF sublinear con n-gramas de caracteres (1-4) y palabras (1-2), cuantizado a INT8; no requiere bibliotecas externas y funciona como respaldo cuando no se desea enlazar `libggml`. El repositorio incluye tambien un cuantizador propio basado en `libggml` que soporta q8_0, q4_0, iq4_nl y q4_k.

## Capacidades

- Clasificacion de texto en 12 emociones vocales canonicas: neutral, observational, warm, playful, tender, dry, firm, uneasy, tense, somber, angry y fearful.
- Clasificacion bilingue chino-ingles con un unico tokenizador compartido.
- Inferencia en dispositivo sobre ARM64 (ARMv8.2-A con `dotprod` e `i8mm`) y CPU de escritorio, en C++17 puro sobre `ggml-cpu`.
- Repacking dinamico de pesos `4x8` para instrucciones i8mm, con un binario ARM64 de 144 KB que comparte la misma `libggml` que `qwentts.cpp`.
- Fallback de cero dependencias con latencia de microsegundos (21-46 us) para entornos sin stack GGML.
- Integracion como modulo de enrutamiento previo a un TTS expresivo (encaje directo con `qwen3-tts-0.6b-lyra-march7-emotion`).
- No soporta generacion de texto, tool calling, agentes, vision ni audio; es un clasificador de un unico turno.

## Casos de uso

- Enrutamiento de emocion en TTS movil: clasificar el enunciado del usuario en una de las 12 emociones antes de invocar el sintetizador, seleccionando el estilo prosodico; los 6-8 ms de latencia lo permiten sin anadir retardo perceptible.
- Asistentes de voz en dispositivos con Snapdragon 8 Gen 3: ejecutar la clasificacion en CPU con 39-50 MB de RSS evita desplazar el modelo a aceleradores compartidos y deja libre el Hexagon HTP para el TTS.
- Moderacion de tono en aplicaciones de chat de texto: detectar Hostilidad (angry, tense) o riesgo (fearful, uneasy) en mensajes de usuario antes de mostrarlos a un humano, usando el fallback N-gram si el despliegue debe ser sin dependencias.
- Analisis de transcripciones de atencion al cliente: etiquetar 1366 tokens de promedio por conversacion en lotes y agregar estadisticas de tonalidad por agente o por cliente, con q4_0 para maximizar throughput.
- Investigacion en prosodia y emociones: linea base ligera y reproducible para comparar tecnicas de destilacion (KL) frente a clasificadores clasicos, con el maestro `mmBERT-base-v3` como referencia.
- Sistemas embebidos de bajo presupuesto: el modelo N-gram de 1,32 MB y 21-46 us entra en microcontroladores o firmwares con restricciones de memoria donde no cabe BERT.
- Preprocesado en pipelines de datos: etiquetar corpus EN/ZH in situ antes de alimentar un LLM o un sistema de dialogos, evitando encadenar un modelo grande solo para clasificar emocion.

## Benchmarks y rendimiento

Medidos en Snapdragon 8 Gen 3 (`pineapple`, ARMv8.2-A con i8mm, `taskset 0xfc`, t=4 para BERT, t=1 para N-gram), de extremo a extremo salvo donde se indique.

| Modelo | Tamano | VmRSS | zh_chat | Frase ≤40 tok | zh_v3 (40,6 tok) | zh_v3 Acc/F1/Top2 | lyra_real Acc/F1/Top2 | zh_chat Acc/F1 | dorian_ctx Acc/F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| c3b-q8_0 (recomendado) | 35,3 MiB | 49,7 MB | 6,1-6,5 ms | 7,1-7,7 ms | 8,4-9,3 ms | 0,809 / 0,799 / 0,928 | 0,773 / 0,450 / 0,901 | 0,533 / 0,535 | 0,423 / 0,388 |
| c3b-iq4_nl | 25,1 MiB | 39,4 MB | 7,4 ms | 8,9 ms | 11,0 ms | 0,791 / 0,781 / 0,930 | 0,802 / 0,475 / 0,901 | 0,563 / 0,567 | 0,431 / 0,392 |
| c3b-q4_0 | 25,1 MiB | 39,3 MB | 5,7 ms | 7,0 ms | 8,3 ms | 0,796 / 0,789 / 0,928 | 0,785 / 0,366 / 0,901 | 0,525 / 0,526 | 0,419 / 0,386 |
| ngram-int8 | 1,32 MB | ~8 MB | 0,021 ms | 0,039 ms | 0,040 ms | 0,767 / 0,766 / 0,898 | 0,750 / 0,337 / 0,866 | 0,550 / 0,549 | 0,358 / 0,318 |
| Ref. LFM2-350M-v2 (Q4) | 229,3 MiB | ~310 MB | n.d. | n.d. | n.d. | 0,676 / 0,664 / 0,846 | 0,517 / 0,227 / 0,733 | 0,471 / 0,470 | 0,478 / 0,430 |
| Profesor mmBERT-base-v3 | 310,0 MiB | n.d. | n.d. | n.d. | n.d. | 0,824 / 0,821 / 0,944 | 0,826 / 0,372 / 0,907 | 0,658 / 0,655 | 0,478 / 0,441 |

Escalado de hilos en Snapdragon 8 Gen 3 (i8mm, CPU_REPACK activo, datos parciales):

| Hilos | Q8_0 (zh_chat / ≤40 tok / 1366 prom.) | Q4_0 (zh_chat / ≤40 tok / 1366 prom.) |
|---:|---|---|
| 1 | 15,1 ms / 18,5 ms / 27,9 ms | 13,2 ms / 16,3 ms / 24,4 ms |
| 2 | 9,5 ms / 11,6 ms / 17,9 ms | 8,4 ms / 10,5 ms / 16,5 ms |
| 4 (optimo) | 6,5 ms (dato truncado en la fuente) | no disponible |

Nota: los valores de F1 bajos en `lyra_real` (0,337-0,475) frente a accuracy (0,773-0,802) indican un desbalance fuerte en ese conjunto, no una perdida de rendimiento globalada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM/ memoria: inferencia en CPU con 39-50 MB de RSS para los modelos GGUF y alrededor de 8 MB para el fallback N-gram; en GPU se puede ejecutar via `ggml-cpu` sin requerir VRAM dedicada.
- GPU recomendadas: no aplica, el modelo no esta pensado para GPU; se ha probado en Snapdragon 8 Gen 3 y CPU de escritorio.
- CPU: cualquier ARMv8.2-A con `dotprod` e `i8mm` para el repacking optimizado; x86-64 funciona sin repacking especifico.
- Cabe en hardware movil de gama alta y en Raspberry Pi o similares; no necesita GPU de consumo.
- Despliegue: binario C++17 propio `cpp/lyra_emotion.cpp` (via CMake), `lyra_emo_quantize.cpp` para recuantizar, y `lyra_emotion_ngram.cpp` para el respaldo. No hay integracion oficial con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo generativo.
- Latencia: 5,7-11 ms por frase segun cuantizacion y numero de hilos (6,5 ms con 4 hilos en Q8_0); 21-46 us para el N-gram en un solo nucleo. Throughput estimado: hasta ~175 frases/segundo en Q8_0 con 4 hilos en Snapdragon 8 Gen 3.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento (zh_v3 Acc) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lyra Emotion Mobile v3 (q8_0) | 33,2 M / 35,3 MiB | no disponible | 0,809 | Apache-2.0 | Hub de Hugging Face (0 descargas) |
| Lyra Emotion Mobile v3 (ngram) | 1,32 MB | no disponible | 0,767 | Apache-2.0 | Hub de Hugging Face |
| mmBERT-base-v3 (profesor) | 310 MiB | no disponible | 0,824 | no disponible | no disponible |
| LFM2-350M-v2 (Q4) | 229,3 MiB | no disponible | 0,676 | no disponible | no disponible |

El modelo principal supera al clasificador de 350 M de parametros en `zh_v3` (0,809 frente a 0,676) con una sexta parte del tamano y mayor velocidad, aunque se queda por debajo de su maestro `mmBERT-base-v3` (0,809 frente a 0,824) a cambio de un 72% menos de peso. El fallback N-gram de 1,32 MB alcanza 0,767 de accuracy, lo que lo situa por encima del clasificador de 350 M en esa misma metrica.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; el conjunto `lyra_real` muestra F1 muy inferiores a accuracy, lo que sugiere desbalance y posible sobreajuste a expresiones sobreexpresadas.
- Riesgo de alucinacion: no aplica como tal por ser un clasificador, pero si hay margen de error en las clases minoritarias (F1 de 0,337-0,475 en `lyra_real` frente a 0,75-0,80 de accuracy).
- Limitaciones de contexto e idioma: solo chino e ingles; el vocabulario se recorto a 30.000 tokens con un 0,052% de UNK, por lo que el rendimiento en otros idiomas o con jerga no cubierta sera pobre. No se publica la longitud maxima de contexto.
- Restriccion de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion, con atribucion y aviso de cambios; no se ha detallado el regimen de las etiquetas de entrenamiento destiladas.
- Caveat de produccion: el modelo esta destinado a enrutar prosodia en TTS, no a moderacion ni a diagnostico emocional; su uso fuera de ese entorno debe validarse. La cabeza MLP y la destilacion complican la trazabilidad y no se informa de evaluacion de calibracion.
- Reproducibilidad: 0 descargas y 0 likes en el Hub; el repositorio es reciente (30 de diciembre de 2026) y no hay versionado ni changelog publico.
- El modelo no es generativo y no admite tool calling; no es sustituible por un LLM para tareas de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heyanzhuo/lyra-emotion-mobile-v3
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo TTS emparejado: https://huggingface.co/heyanzhuo/qwen3-tts-0.6b-lyra-march7-emotion
- No se han encontrado articulos, papers, blogs ni repositorios adicionales en la busqueda web.
