# minseo25/2dsd-inkling-2-mini-varloop-dflash-drafter

## Resumen

2dsd-inkling-2-mini-varloop-dflash-drafter es un modelo borrador (drafter) de decodificación especulativa publicado por minseo25, asociado al proyecto de investigación 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models) del SqueezeAILab. No es un modelo generativo autónomo: es un componente auxiliar de 439 millones de parámetros que acelera la inferencia del modelo objetivo thinkingmachines/TML-d24-varloop-research, la variante de bucle variable de Inkling 2 Mini, ejecutado con R = 3 bucles y KV por bucle.

El drafter emplea una arquitectura DFlash condicionada por profundidad: cinco capas Transformer con el ancho oculto del objetivo (2304) y tamaño de bloque k = 8. Su innovación principal es que un único drafter sirve para todos los niveles de bucle r = 1, ..., R, tomando como contexto las activaciones de cinco capas del objetivo (las capas 2, 7, 12, 17 y 22 de 24) por cada bucle. Esto permite aplicar decodificación especulativa en las dos dimensiones del modelo con bucles: profundidad de bucle y longitud de secuencia.

Es relevante porque demuestra aceleraciones de hasta 3,56x en HumanEval+ y una media de 3,00x sobre siete tareas de razonamiento y código con R = 3, manteniendo la distribución de salida del modelo objetivo. Además, el mismo drafter entrenado a R = 3 generaliza sin reentrenamiento a R = 4 y R = 5, con aceleraciones medias de 3,42x y 3,28x respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash drafter (Transformer de 5 capas) condicionado por profundidad de bucle, sobre objetivo con bucles |
| Parametros totales | 439.447.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un Transformer de cinco capas con ancho oculto 2304, igual al del modelo objetivo, que opera con tamaño de bloque k = 8. Recibe entradas de contexto de bucle procedentes de cinco capas del objetivo por cada bucle (las entradas de las capas 0-based 2, 7, 12, 17 y 22 de 24): al redactar en el bucle r, el contexto combina características del bucle R de los tokens ya confirmados con características del bucle r de los tokens en vuelo. Reutiliza los embeddings y la LM head congelados del checkpoint objetivo, mientras que el embedding de máscara sí se aprende. El drafter no incluye pesos del modelo objetivo.

El entrenamiento se realizó sobre rollouts de 13.000 prompts durante seis épocas con tamaño de bloque 16, muestreando profundidades de entrenamiento r en {1, 2, 3} con probabilidades (0,5, 0,25, 0,25). La verificación de 2DSD se hace con el último bucle, de modo que se preservan las salidas greedy y la distribución de muestreo del objetivo. El drafter MTP incluido con el checkpoint objetivo solo soporta R = 3, mientras que este drafter cubre R = 3, 4 y 5.

## Capacidades

- Aceleración de decodificación especulativa para el modelo objetivo TML-d24-varloop-research en configuraciones de R = 3, R = 4 y R = 5 bucles.
- Redacción condicionada por profundidad: un único drafter sirve para todos los niveles de bucle del objetivo.
- Preservación de la distribución de salida: la verificación con el último bucle mantiene las salidas greedy y el muestreo del objetivo (soporta decodificación greedy por defecto y muestreo con temperatura y top-p).
- No es un modelo generativo autónomo: no genera texto, código ni razonamiento por sí mismo; requiere el modelo objetivo y el motor de 2DSD.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento propios.
- Capacidades multilingües: no disponibles (heredadas, en su caso, del modelo objetivo).

## Casos de uso

- Aceleración de inferencia de Inkling 2 Mini en producción: desplegar el objetivo con el drafter y el motor 2DSD para reducir la latencia de decodificación en torno a 3x en tareas de razonamiento y código, manteniendo la calidad de salida.
- Servicio de generación de código de baja latencia: en pipelines de autocompletado o revisión de código, el drafter alcanza 331,4 tok/s en HumanEval+ frente a 93,0 tok/s en autoregresivo, lo que reduce el tiempo de respuesta percibido.
- Razonamiento matemático interactivo: para asistentes que resuelven problemas de MATH-500 o AIME, la aceleración de 3,28x y 3,05x respectivamente permite iteraciones más rápidas en entornos de tutoría o evaluación.
- Evaluación por lotes de modelos con bucles: al mantener la distribución del objetivo, el drafter es adecuado para generar grandes volúmenes de respuestas en benchmarks sin alterar las métricas de calidad (diferencias de accuracy de ±1,5 puntos atribuidas a rutas de kernels).
- Investigación en decodificación especulativa: servir de base para experimentos de decodificación bidimensional en modelos con bucles, comparando con MTP y autoregresivo en las mismas condiciones.
- Despliegue con presupuesto de cómputo ajustado: al no requerir reentrenamiento para R = 4 y R = 5, permite reutilizar un único drafter al variar el número de bucles del objetivo según la carga, con aceleraciones medias de 3,42x y 3,28x.
- Inferencia en GPU de gama alta con concurrencia 1: los datos publicados (H100 NVL, greedy) sirven de referencia para dimensionar servicios de decodificación de un solo flujo.

## Benchmarks y rendimiento

Throughput de decodificación en tokens de salida por segundo (aceleración frente a autoregresivo), concurrencia 1, decodificación greedy, R = 3, H100 NVL:

| Tarea | Autoregresivo | MTP | 2DSD |
|---|---:|---:|---:|
| GSM8K | 93,1 | 225,1 (2,42x) | 255,8 (2,75x) |
| MATH-500 | 92,8 | 243,7 (2,63x) | 304,5 (3,28x) |
| HumanEval+ | 93,0 | 298,5 (3,21x) | 331,4 (3,56x) |
| MBPP+ | 93,0 | 284,5 (3,06x) | 292,2 (3,14x) |
| AIME24/25 | 91,8 | 257,9 (2,81x) | 280,1 (3,05x) |
| GPQA-Diamond | 91,8 | 240,2 (2,62x) | 226,4 (2,47x) |
| OlympiadBench | 91,5 | 250,4 (2,74x) | 265,6 (2,90x) |
| Media | 92,5 | 257,2 (2,77x) | 279,4 (3,00x) |

Generalización a otros números de bucles sin reentrenamiento:

| Tarea | Autoregresivo (R = 4) | 2DSD (R = 4) | Autoregresivo (R = 5) | 2DSD (R = 5) |
|---|---:|---:|---:|---:|
| GSM8K | 73,6 | 222,5 (3,02x) | 60,7 | 181,2 (2,99x) |
| MATH-500 | 73,3 | 277,7 (3,79x) | 60,5 | 221,8 (3,67x) |
| HumanEval+ | 73,4 | 284,7 (3,88x) | 60,5 | 210,5 (3,48x) |
| MBPP+ | 73,4 | 260,1 (3,54x) | 60,6 | 202,1 (3,34x) |
| AIME24/25 | 72,6 | 258,5 (3,56x) | 60,0 | 215,6 (3,60x) |
| GPQA-Diamond | 72,6 | 209,6 (2,89x) | 59,9 | 163,2 (2,72x) |
| OlympiadBench | 72,4 | 244,0 (3,37x) | 59,7 | 195,4 (3,27x) |
| Media | 73,0 | 251,0 (3,42x) | 60,3 | 198,5 (3,28x) |

Precisión media (%) sobre las siete tareas, decodificación greedy:

| Bucles | Autoregresivo | MTP | 2DSD |
|---|---:|---:|---:|
| R = 3 | 79,2 | 79,7 | 78,2 |
| R = 4 | 79,9 | – | 80,0 |
| R = 5 | 79,0 | – | 80,1 |

## Requisitos de hardware

- VRAM estimada para el drafter: el repo ocupa 0,9 GB en safetensors; con 439 millones de parámetros, la inferencia en precisión completa requiere aproximadamente 1-2 GB adicionales, más el espacio del modelo objetivo, que no se cuantifica en la información disponible.
- GPU de referencia en las mediciones: H100 NVL, concurrencia 1.
- GPU recomendadas: H100 o A100 para reproducir los datos publicados; no hay datos de rendimiento en GPU de consumo.
- Cabe en GPU de consumo: el drafter por sí solo sí (menos de 1 GB de pesos), pero el sistema completo depende del modelo objetivo y del motor 2DSD; no disponible si el objetivo cabe en consumer.
- Opciones de despliegue: exclusivamente el repositorio SqueezeAILab/2DSD (scripts generate.py con --model inkling-2-mini-varloop y --drafter); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este drafter.
- Latencia y throughput: 279,4 tok/s de media a R = 3 (3,00x), 251,0 tok/s a R = 4 (3,42x) y 198,5 tok/s a R = 5 (3,28x) en H100 NVL.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Bucles soportados | Aceleracion media (R = 3) | Licencia |
|---|---|---:|---|---:|---|
| 2dsd-inkling-2-mini-varloop-dflash-drafter | Drafter especulativo DFlash | 439,4 M | R = 3, 4, 5 | 3,00x | Apache 2.0 |
| MTP (incluido con el checkpoint objetivo) | Drafter especulativo MTP | no disponible | solo R = 3 | 2,77x | Apache 2.0 (del objetivo) |
| Decodificacion autoregresiva | Sin drafter | no disponible | R = 3, 4, 5 | 1,00x | no aplica |

No se dispone de datos de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo thinkingmachines/TML-d24-varloop-research y el motor 2DSD; no puede usarse con vLLM, llama.cpp u otros runners estándar.
- Solo acelera la decodificación; no mejora la calidad del modelo objetivo y puede introducir pequeñas diferencias de precisión (R = 3: 78,2 frente a 79,2 en autoregresivo) por las distintas rutas de kernels.
- En GPQA-Diamond a R = 3 el rendimiento es inferior al autoregresivo (226,4 frente a 91,8 tok/s base, 2,47x) y también por debajo de MTP; conviene validar por tarea antes de desplegar.
- Los datos de throughput se midieron con concurrencia 1 y decodificación greedy en H100 NVL; no se han publicado cifras para mayor concurrencia, muestreo o GPUs de consumo.
- El drafter MTP incluido con el objetivo solo soporta R = 3; este drafter cubre R = 3, 4 y 5, pero no se documentan otros valores de R.
- Sesgos y riesgo de alucinación: no evaluados en la información disponible; el drafter hereda los del modelo objetivo, sobre cuyas salidas se entrena.
- Idiomas soportados: no disponibles; dependen del modelo objetivo.
- Licencia Apache 2.0 permite uso comercial, pero el drafter se entrena sobre salidas del objetivo y no incluye sus pesos; el cumplimiento debe verificar también la licencia del objetivo.
- Modelo de investigación con 19 descargas y 0 likes en el momento de la consulta; no hay garantías de mantenimiento ni pipeline declarado.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-inkling-2-mini-varloop-dflash-drafter
- Modelo objetivo: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Código 2DSD: https://github.com/SqueezeAILab/2DSD
