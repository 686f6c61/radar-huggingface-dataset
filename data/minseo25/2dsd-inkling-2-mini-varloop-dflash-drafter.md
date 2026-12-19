# minseo25/2dsd-inkling-2-mini-varloop-dflash-drafter

## Resumen

El 2DSD DFlash drafter para TML-d24-varloop-research es un modelo auxiliar de decodificación especulativa publicado por minseo25, derivado del proyecto de investigación 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models) de SqueezeAILab. Su propósito no es generar texto de forma autónoma, sino acelerar la inferencia del modelo objetivo TML-d24-varloop-research, la variante de bucle variable de Inkling 2 Mini, proponiendo tokens candidatos que el modelo objetivo verifica en paralelo mediante su último bucle.

El drafter emplea una arquitectura DFlash de 5 capas Transformer con el ancho oculto del objetivo (2304) y opera con un tamaño de bloque k = 8. Incorpora contexto de bucle procedente de cinco capas del objetivo por cada bucle (las entradas de las capas 2, 7, 12, 17 y 22 de 24), combinando características del bucle R de los tokens confirmados con características del bucle r de los tokens en vuelo. Con 439,4 millones de parámetros, es un componente ligero que ofrece aceleraciones de hasta 2,33× de media en decodificación greedy sobre H100 NVL, sin degradar la distribución de salida del modelo objetivo.

Su relevancia radica en que demuestra que un único drafter entrenado a R = 3 puede servir para profundidades de bucle R = 4 y R = 5 sin reentrenamiento, superando al drafter MTP incluido en el checkpoint oficial en varias tareas y manteniendo la precisión del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash drafter (5 capas Transformer, ancho oculto 2304, block size k = 8) |
| Parametros totales | 439.447.808 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter sigue el esquema DFlash de decodificación especulativa: 5 capas Transformer que comparten el ancho oculto del modelo objetivo (2304) y generan bloques de hasta k = 8 tokens candidatos. Un único drafter sirve para todas las profundidades de bucle r = 1, ..., R (con R = 3 en el entrenamiento). Como entrada de contexto de bucle utiliza las activaciones de cinco capas del objetivo por bucle (capas 0-indexadas 2, 7, 12, 17 y 22 de 24): al redactar en el bucle r, el contexto combina características del bucle R de los tokens ya confirmados con características del bucle r de los tokens en vuelo. Reutiliza los embeddings y la LM head congelados del checkpoint objetivo, mientras que el embedding de máscara sí se aprende.

El entrenamiento se realizó sobre rollouts de 13.000 prompts durante seis épocas con block size 16, muestreando profundidades de entrenamiento r en {1, 2, 3} con probabilidades (0,5, 0,25, 0,25). La verificación en 2DSD se realiza con el último bucle, de modo que se preservan las salidas greedy y la distribución de muestreo del objetivo. El drafter no incluye pesos del modelo objetivo y se distribuye bajo Apache 2.0, la misma licencia que TML-d24-varloop-research.

## Capacidades

- Decodificación especulativa para modelos con bucles: propone bloques de k = 8 tokens candidatos que el objetivo verifica en paralelo.
- Soporte multi-bucle: un único drafter entrenado a R = 3 funciona también con R = 4 y R = 5 sin reentrenamiento.
- Preservación de la distribución: al verificar con el último bucle, mantiene las salidas greedy y el muestreo con temperatura y top-p del objetivo.
- Integración con el repositorio 2DSD mediante el flag `--drafter` y el modelo `inkling-2-mini-varloop`.
- No es un modelo generativo autónomo: no tiene capacidades propias de razonamiento, código, matemáticas, visión ni tool calling; estas dependen del modelo objetivo.
- No se documentan capacidades multilingües propias.

## Casos de uso

- Aceleración de inferencia en producción para el modelo Inkling 2 Mini varloop: sustituir la decodificación autorregresiva por 2DSD con este drafter reduce la latencia por token entre 2,11× y 2,76× según la tarea, manteniendo la precisión del objetivo.
- Servicio de razonamiento matemático de alto rendimiento: en MATH-500 se alcanzan 304,5 tok/s frente a 120,2 tok/s autorregresivos (2,53×), adecuado para aplicaciones interactivas que resuelven problemas matemáticos de forma iterativa.
- Generación de código en pipelines de evaluación: en HumanEval+ y MBPP+ el drafter logra 2,76× y 2,41× respectivamente, útil para sistemas que generan y validan código a gran escala.
- Despliegue con presupuestos de cómputo variables: el mismo drafter sirve para configuraciones R = 4 y R = 5 (2,64× y 2,52× de media), permitiendo ajustar la profundidad de bucle según la latencia objetivo sin reentrenar.
- Investigación en decodificación especulativa: base reproducible para comparar DFlash frente a MTP y autorregresivo en siete tareas de razonamiento y código.
- Evaluación de precisión en modo greedy: útil en entornos donde la determinismo de la salida es requisito, ya que 2DSD conserva las salidas greedy del objetivo (precisión media de 78,2 % a R = 3, 80,0 % a R = 4 y 80,1 % a R = 5).

## Benchmarks y rendimiento

Rendimiento de decodificación en tok/s de salida (aceleración frente a autorregresivo), concurrencia 1, decodificación greedy, R = 3, H100 NVL:

| Tarea | Autorregresivo | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| GSM8K | 121,3 | 225,1 (1,86×) | 255,8 (2,11×) |
| MATH-500 | 120,2 | 243,7 (2,03×) | 304,5 (2,53×) |
| HumanEval+ | 120,0 | 298,5 (2,49×) | 331,4 (2,76×) |
| MBPP+ | 121,2 | 284,5 (2,35×) | 292,2 (2,41×) |
| AIME24/25 | 117,1 | 257,9 (2,20×) | 280,1 (2,39×) |
| GPQA-Diamond | 116,9 | 240,2 (2,05×) | 226,4 (1,94×) |
| OlympiadBench | 116,4 | 250,4 (2,15×) | 265,6 (2,28×) |
| Media | 119,0 | 256,1 (2,15×) | 277,6 (2,33×) |

El mismo drafter entrenado a R = 3 funciona con R = 4 y R = 5 sin reentrenamiento:

| Tarea | Autorregresivo (R = 4) | 2DSD (R = 4) | Autorregresivo (R = 5) | 2DSD (R = 5) |
|---|---:|---:|---:|---:|
| GSM8K | 96,2 | 222,5 (2,31×) | 79,8 | 181,2 (2,27×) |
| MATH-500 | 95,4 | 277,7 (2,91×) | 79,1 | 221,8 (2,80×) |
| HumanEval+ | 95,3 | 284,7 (2,99×) | 79,0 | 210,5 (2,66×) |
| MBPP+ | 96,3 | 260,1 (2,70×) | 79,7 | 202,1 (2,54×) |
| AIME24/25 | 93,0 | 258,5 (2,78×) | 77,1 | 215,6 (2,80×) |
| GPQA-Diamond | 93,1 | 209,6 (2,25×) | 77,0 | 163,2 (2,12×) |
| OlympiadBench | 92,7 | 244,0 (2,63×) | 77,0 | 195,4 (2,54×) |
| Media | 94,6 | 249,7 (2,64×) | 78,4 | 197,6 (2,52×) |

Aceleración sobre autorregresivo en el motor vLLM oficial: 3,00×, 3,42× y 3,28× a R = 3, 4 y 5 respectivamente.

Precisión media (%) sobre las siete tareas, decodificación greedy:

| Bucles | Autorregresivo (motor oficial) | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| R = 3 | 79,2 | 79,7 | 78,2 |
| R = 4 | 79,9 | – | 80,0 |
| R = 5 | 79,0 | – | 80,1 |

## Requisitos de hardware

- VRAM estimada para el drafter: no disponible en la información proporcionada; el repositorio ocupa 0,9 GB en disco, lo que orienta a una huella de memoria reducida en comparación con el modelo objetivo.
- GPU de referencia para los benchmarks: H100 NVL, concurrencia 1.
- Cabe en GPU consumer: no confirmado en la información disponible; el tamaño de 439,4 millones de parámetros sugiere que es viable en GPUs de gama alta consumer, pero no se documentan pruebas.
- Opciones de despliegue: repositorio SqueezeAILab/2DSD (script `scripts/generate.py` con `--model inkling-2-mini-varloop` y `--drafter`); el motor vLLM oficial se usa para las comparativas MTP, no para 2DSD.
- Latencia y throughput: 277,6 tok/s de media a R = 3 en H100 NVL (2,33× sobre autorregresivo); 249,7 tok/s a R = 4 y 197,6 tok/s a R = 5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD DFlash drafter (este) | 439,4 M | no disponible | 277,6 tok/s media a R = 3 (2,33×); 78,2 % precisión | Apache 2.0 | Hugging Face |
| MTP drafter oficial de Inkling 2 | no disponible | no disponible | 256,1 tok/s media a R = 3 (2,15×); 79,7 % precisión; solo R = 3 | no disponible | Incluido en el checkpoint oficial |
| Decodificación autorregresiva (sin drafter) | no aplica | no disponible | 119,0 tok/s media a R = 3; 79,2 % precisión | no disponible | Motor vLLM oficial |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo TML-d24-varloop-research y el repositorio 2DSD para funcionar.
- En GPQA-Diamond a R = 3 el rendimiento es inferior al autorregresivo (226,4 frente a 116,9 tok/s autorregresivo es superior en throughput, pero la aceleración de 1,94× es la más baja y queda por debajo de MTP en esa tarea).
- La precisión media a R = 3 es ligeramente inferior a la del motor oficial (78,2 % frente a 79,2 %), atribuida a diferencias en los kernels de GPU empleados por 2DSD.
- El drafter MTP incluido en el checkpoint oficial solo soporta R = 3; este drafter cubre R = 3, 4 y 5, pero no se documentan profundidades superiores.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación propios; estas propiedades dependen del modelo objetivo.
- El uso comercial está permitido por la licencia Apache 2.0, pero el drafter se entrenó sobre salidas de TML-d24-varloop-research y no incluye sus pesos.
- Los datos de benchmarks se obtuvieron con concurrencia 1 y decodificación greedy en H100 NVL; el rendimiento en otros entornos puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-inkling-2-mini-varloop-dflash-drafter
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio de código: https://github.com/SqueezeAILab/2DSD
- Paper: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
