# minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter

## Resumen

El modelo `minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter` es un drafter de decodificacion especulativa bidimensional (2DSD, *Two-Dimensional Speculative Decoding*) desarrollado por Minseo Kim y colaboradores del SqueezeAILab (UC Berkeley y colaboradores), disenado para acelerar la inferencia de modelos de lenguaje con bucles (*looped language models*). No es un modelo generativo autonomo: es un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica, manteniendo la distribucion de salida del objetivo.

El modelo objetivo es `thinkingmachines/TML-d24-varloop-research`, la variante de bucle variable de Inkling 2 Mini, con 24 capas y un ancho oculto de 2304. El drafter tiene 555,8 millones de parametros, emplea una columna vertebral DFlash de 5 capas Transformer con convoluciones causales dentro de bloque y un selector de candidatos (rango 256, top 16 tokens) con tamano de bloque k = 8. Un unico drafter sirve para todas las profundidades de bucle r = 1, ..., R (R = 3 por defecto).

Su relevancia radica en que acelera la decodificacion de modelos con bucles entre 2,45x y 3,40x respecto a la decodificacion autorregresiva en tareas de razonamiento, matematicas y codigo, y lo hace sin degradar la precision (78,2 % frente a 79,2 % del autorregresivo en el promedio de siete tareas a R = 3). Ademas, el mismo drafter entrenado a R = 3 funciona sin reentrenamiento para R = 4 y R = 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash: 5 capas Transformer con convoluciones causales dentro de bloque y selector de candidatos (rango 256, top 16 tokens); tamano de bloque k = 8 |
| Parametros totales | 555.830.528 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un modulo de decodificacion especulativa que combina una columna vertebral DFlash de 5 capas Transformer con el ancho oculto del objetivo (2304), convoluciones causales dentro de bloque y un selector de candidatos de rango 256 y top 16 tokens, con tamano de bloque k = 8. Recibe como entrada contextos de bucle procedentes de cinco capas del objetivo por cada bucle (las entradas de las capas 2, 7, 12, 17 y 22 de las 24 capas): al redactar en el bucle r, el contexto combina caracteristicas del bucle R de los tokens confirmados con caracteristicas del bucle r de los tokens en vuelo. Reutiliza los embeddings y la cabeza LM congelados del checkpoint objetivo, mientras que el embedding de mascara es aprendido.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante veinte epocas con tamano de bloque 8, muestreando profundidades de entrenamiento r en {1, 2, 3} con probabilidades (0,5, 0,25, 0,25). La verificacion 2DSD se realiza con el ultimo bucle, por lo que conserva las salidas greedy y la distribucion de muestreo del objetivo. El drafter no incluye pesos del modelo objetivo y se distribuye bajo la misma licencia Apache 2.0 que `TML-d24-varloop-research`.

## Capacidades

- Decodificacion especulativa para modelos de lenguaje con bucles: propone bloques de hasta k = 8 tokens candidatos que el objetivo verifica.
- Soporte de multiples profundidades de bucle: un unico drafter sirve para r = 1, ..., R (R = 3 por defecto; funciona sin reentrenamiento para R = 4 y R = 5).
- Preservacion de salidas: mantiene las salidas greedy y la distribucion de muestreo del objetivo (soporta decodificacion greedy por defecto y muestreo con `--temperature 0.6 --top-p 0.95`).
- Aplicable a tareas de razonamiento matematico (GSM8K, MATH-500, AIME24/25, OlympiadBench), codigo (HumanEval+, MBPP+) y conocimiento cientifico (GPQA-Diamond).
- No es un modelo autonomo: no genera texto por si mismo ni soporta tool calling, function calling, agentes, vision ni audio. Todas estas capacidades dependen del modelo objetivo `TML-d24-varloop-research`.

## Casos de uso

- Aceleracion de inferencia en produccion para modelos con bucles: desplegar el drafter junto al objetivo en el repositorio 2DSD permite multiplicar por 2,45x-3,40x el throughput de decodificacion en tareas de razonamiento, manteniendo la precision del objetivo (78,2 % frente a 79,2 % a R = 3).
- Servicio de resolucion de problemas matematicos: con un throughput de 318,5 tok/s en GSM8K y 377,7 tok/s en MATH-500 (H100 NVL, concurrencia 1), es adecuado para aplicaciones interactivas de tutoria o resolucion de ejercicios donde la latencia importa.
- Generacion de codigo asistida: alcanza 407,9 tok/s en HumanEval+ y 355,1 tok/s en MBPP+ con 2DSD, lo que lo hace util en asistentes de programacion que necesitan respuestas largas y verificadas.
- Evaluacion de modelos de razonamiento a gran escala: al acelerar la decodificacion de benchmarks como AIME24/25 u OlympiadBench (344,8 y 322,5 tok/s), reduce el coste de ejecutar suites de evaluacion sobre el objetivo.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible para estudiar el impacto de la profundidad de bucle (R = 3, 4, 5) en el rendimiento y la precision, con codigo y paper publicos.
- Despliegue en entornos con vLLM: el drafter permite obtener speedups de 3,71x, 4,38x y 4,20x sobre la decodificacion autorregresiva en el motor oficial vLLM a R = 3, 4 y 5 respectivamente, integrable en infraestructura existente de servido de modelos.

## Benchmarks y rendimiento

Throughput de decodificacion en tokens de salida por segundo (speedup frente a autorregresivo), con respuestas repetitivas filtradas. Media geometrica sobre siete tareas, concurrencia 1, decodificacion greedy, R = 3, H100 NVL.

| Tarea | Autorregresivo | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| GSM8K | 121,3 | 225,1 (1,86x) | 318,5 (2,63x) |
| MATH-500 | 120,2 | 243,7 (2,03x) | 377,7 (3,14x) |
| HumanEval+ | 120,0 | 298,5 (2,49x) | 407,9 (3,40x) |
| MBPP+ | 121,2 | 284,5 (2,35x) | 355,1 (2,93x) |
| AIME24/25 | 117,1 | 257,9 (2,20x) | 344,8 (2,95x) |
| GPQA-Diamond | 116,9 | 240,2 (2,05x) | 286,6 (2,45x) |
| OlympiadBench | 116,4 | 250,4 (2,15x) | 322,5 (2,77x) |
| Media | 119,0 | 256,1 (2,15x) | 342,7 (2,88x) |

El mismo drafter, entrenado a R = 3, tambien redacta para el objetivo ejecutado con R = 4 y R = 5 sin reentrenamiento:

| Tarea | Autorregresivo (R = 4) | 2DSD (R = 4) | Autorregresivo (R = 5) | 2DSD (R = 5) |
|---|---:|---:|---:|---:|
| GSM8K | 96,2 | 288,6 (3,00x) | 79,8 | 234,0 (2,93x) |
| MATH-500 | 95,4 | 356,3 (3,73x) | 79,1 | 283,0 (3,58x) |
| HumanEval+ | 95,3 | 364,2 (3,82x) | 79,0 | 263,4 (3,33x) |
| MBPP+ | 96,3 | 327,5 (3,40x) | 79,7 | 267,1 (3,35x) |
| AIME24/25 | 93,0 | 329,8 (3,55x) | 77,1 | 271,9 (3,53x) |
| GPQA-Diamond | 93,1 | 273,8 (2,94x) | 77,0 | 213,0 (2,76x) |
| OlympiadBench | 92,7 | 311,0 (3,36x) | 77,0 | 246,4 (3,20x) |
| Media | 94,6 | 320,1 (3,39x) | 78,4 | 253,1 (3,23x) |

Speedup sobre decodificacion autorregresiva en el motor oficial vLLM: 3,71x, 4,38x y 4,20x a R = 3, 4 y 5 respectivamente.

Precision media (%) sobre las siete tareas, decodificacion greedy:

| Bucles | Autorregresivo (motor oficial) | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| R = 3 | 79,2 | 79,7 | 78,2 |
| R = 4 | 79,9 | no disponible | 80,0 |
| R = 5 | 79,0 | no disponible | 80,1 |

Las pequenas diferencias respecto al motor oficial provienen de las distintas rutas de kernels GPU que utiliza 2DSD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El repositorio ocupa 1,1 GB, lo que da una referencia del tamano de los pesos del drafter (555,8 M de parametros), pero la VRAM total depende del modelo objetivo `TML-d24-varloop-research` y de su cuantizacion.
- GPU recomendadas: los benchmarks se han ejecutado en H100 NVL. No se especifican otras GPU en la informacion disponible.
- Cabe en GPU consumer: no disponible; no se indica si el drafter o el objetivo caben en GPU de consumo.
- Opciones de despliegue: repositorio 2DSD (`scripts/inkling-python scripts/generate.py --model inkling-2-mini-varloop --drafter minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter`) y motor oficial vLLM (imagen publicada para Inkling 2). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 342,7 tok/s de media a R = 3 (2,88x), 320,1 tok/s a R = 4 (3,39x) y 253,1 tok/s a R = 5 (3,23x) en H100 NVL, concurrencia 1, decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput (media, R = 3) | Precision (media, R = 3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| 2DSD DFlash-2 drafter (este modelo) | 555,8 M | no disponible | 342,7 tok/s (2,88x) | 78,2 % | Apache 2.0 | Hugging Face + repo 2DSD |
| MTP (drafter incluido en el checkpoint oficial) | no disponible | no disponible | 256,1 tok/s (2,15x) | 79,7 % | no disponible | Motor oficial vLLM |
| Decodificacion autorregresiva (sin drafter) | no disponible | no disponible | 119,0 tok/s (1,00x) | 79,2 % | no disponible | Motor oficial vLLM |

El drafter 2DSD supera al MTP oficial en throughput (2,88x frente a 2,15x de media a R = 3) y es el unico que soporta R = 4 y R = 5 sin reentrenamiento; el MTP incluido en el checkpoint solo admite R = 3. La precision es ligeramente inferior a R = 3 (78,2 % frente a 79,7 % del MTP) y ligeramente superior a R = 4 y R = 5 (80,0 % y 80,1 % frente a 79,9 % y 79,0 % del autorregresivo).

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo `thinkingmachines/TML-d24-varloop-research` y el repositorio 2DSD o el motor vLLM para funcionar; no genera texto por si mismo.
- Dependencia de la arquitectura del objetivo: esta disenado especificamente para `TML-d24-varloop-research` con 24 capas y ancho oculto 2304; no es portable a otros modelos sin reentrenamiento.
- Ligera perdida de precision a R = 3: 78,2 % frente a 79,2 % del autorregresivo y 79,7 % del MTP en la media de siete tareas, atribuida a diferencias en las rutas de kernels GPU.
- El MTP oficial solo soporta R = 3; el drafter 2DSD cubre R = 3, 4 y 5, pero no se documentan otros valores de R.
- Datos no disponibles: no se especifican sesgos conocidos, riesgo de alucinacion, longitud de contexto, idiomas soportados, tipos de cuantizacion ni requisitos de VRAM.
- Restricciones de licencia: Apache 2.0, igual que el modelo objetivo; no se mencionan restricciones adicionales para uso comercial.
- El modelo no incluye pesos del objetivo y se entrena sobre sus salidas, por lo que su comportamiento esta ligado al del objetivo subyacente.
- No se documentan resultados de benchmarks de precision estandar (MMLU, HumanEval, GSM8K en formato de exactitud) mas alla de las medias por tarea reportadas en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Codigo 2DSD: https://github.com/SqueezeAILab/2DSD
- Modelo objetivo: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
