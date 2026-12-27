# minseo25/2dsd-inkling-2-mini-varloop-dspark-drafter

## Resumen

El 2DSD DSpark drafter para TML-d24-varloop-research es un modelo ligero de decodificación especulativa (draft model) diseñado para acelerar la inferencia del modelo objetivo Inkling 2 Mini en su variante varloop, desarrollado por Minseo Kim y colaboradores (SqueezeAILab) para el método 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models). Con 541,8 millones de parámetros, su función es proponer bloques de tokens candidatos que el modelo objetivo verifica, reduciendo el número de pasos autorregresivos necesarios. Combina un backbone DFlash de cinco capas Transformer con cabeceras Markov y de confianza, y un tamaño de bloque k = 8.

Su relevancia radica en que sirve simultáneamente a todos los niveles de loop r = 1, ..., R del modelo objetivo sin reentrenamiento, algo poco común en drafters especulativos. Según los datos publicados por el autor, reporta un throughput promedio de 327,1 tokens/s frente a los 92,4 tokens/s del modo autorregresivo del engine oficial (2,77× del MTP incluido), con una ligera degradación de precisión (78,2 % frente a 79,2 %). Se publica bajo licencia Apache 2.0 y requiere su carga explícita junto al modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash: backbone Transformer de 5 capas con ancho oculto 2304, cabecera Markov (rango 256) y cabecera de confianza |
| Parámetros totales | 541.880.065 (~541,8 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter sigue la arquitectura DSpark: un backbone DFlash de cinco capas Transformer con la anchura oculta del objetivo (2304), una cabecera Markov de rango 256 y una cabecera de confianza, con tamaño de bloque k = 8. Recibe como contexto las salidas ocultas de cinco capas del objetivo (las capas con índice base cero 2, 7, 12, 17 y 22 de las 24 totales) por cada loop. Al redactar en el loop r, el contexto combina características del loop R de los tokens confirmados con características del loop r de los tokens en vuelo. Utiliza los embeddings y la cabecera LM congelados del checkpoint objetivo, y el embedding de máscara se aprende.

Se entrenó sobre rollouts de 13.000 prompts durante diez épocas con tamaño de bloque 8, muestreando las profundidades de entrenamiento r en {1, 2, 3} con probabilidades (0,5, 0,25, 0,25). Un único drafter sirve a todos los niveles de loop r = 1, ..., 3 (y, según el autor, funciona sin reentrenamiento con R = 4 y R = 5). El proceso de verificación de 2DSD usa el último loop, por lo que conserva la distribución de muestreo y las salidas greedy del objetivo.

## Capacidades

- No es un modelo generativo autónomo: es un drafter especulativo que propone tokens candidatos para el modelo objetivo thinkingmachines/TML-d24-varloop-research.
- Propuesta de bloques de hasta k = 8 tokens por paso, verificados por el modelo objetivo.
- Reutilización en múltiples profundidades de loop (r = 1, ..., R) con un único juego de pesos.
- Compatible con decodificación greedy (por defecto) y con muestreo configurable (por ejemplo, temperature 0,6 y top-p 0,95).
- Cabecera Markov para modelar dependencias entre tokens del bloque y cabecera de confianza para ponderar las propuestas.
- No soporta tool calling, visión, audio ni capacidades de agente por sí mismo; estas dependen del modelo objetivo.
- No dispone de modo de razonamiento propio ni de¹ etiquetas think.

## Casos de uso

- Servicio de inferencia de alto throughput: al ser un drafter de decodificación especulativa, cualquier despliegue del modelo objetivo con bucles (razonamiento iterativo) puede incorporarlo para acelerar la generación de forma consistente (hasta 4,78× en HumanEval+ según el autor).
- Evaluación y benchmarking de métodos de decodificación especulativa: sirve como caso de estudio reproducible para comparar 2DSD, MTP y decodificación autorregresiva con los mismos prompts y H100 NVL.
- Despliegue en entornos con presupuesto de latencia ajustado: la ventana de ganancia se mantiene al aumentar el número de loops (R = 4 y R = 5), donde la diferencia entre 2DSD y el modo autorregresivo es mayor (4,04× y 4,21×).
- Investigación sobre drafters multiloop: permite estudiar la transferencia de un drafter entrenado a R = 3 hacia R = 4 y R = 5 sin reentrenamiento.
- Prototipado académico con hardware de modelo pequeño: el drafter es de 541,8 M de parámetros, por lo que la mayor parte del coste computacional recae en el modelo objetivo; resulta útil para experimentos con cupos de GPU limitados si el objetivo se cuantiza.
- Integración en pipelines de generación con modelos TML varloop: el repositorio oficial 2DSD expone el script generate.py con el argumento --drafter, lo que facilita incluirlo en una prueba controlada junto a --model inkling-2-mini-varloop.
- Aplicaciones de razonamiento matemático y de código con verificación: los benchmarks informados incluyen GSM8K, MATH-500, AIME24/25, HumanEval+, MBPP+, GPQA-Diamond y OlympiadBench, tareas donde el drafter se demuestra en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión intrínsecos del modelo objetivo en la información disponible; los datos siguientes son de throughput de decodificación (tokens/s de salida) y precisión agregada del sistema completo, publicados por el autor.

| Tarea | Autorregresivo (engine oficial) | MTP (engine oficial) | 2DSD |
|---|---:|---:|---:|
| GSM8K | 93,1 | 225,1 (2,42×) | 306,0 (3,29×) |
| MATH-500 | 92,8 | 243,7 (2,63×) | 356,0 (3,84×) |
| HumanEval+ | 93,0 | 298,5 (3,21×) | 387,7 (4,17×) |
| MBPP+ | 93,0 | 284,5 (3,06×) | 339,5 (3,65×) |
| AIME24/25 | 91,8 | 257,9 (2,81×) | 328,5 (3,58×) |
| GPQA-Diamond | 91,8 | 240,2 (2,62×) | 276,2 (3,01×) |
| OlympiadBench | 91,5 | 250,4 (2,74×) | 308,2 (3,37×) |
| Promedio | 92,4 | 256,1 (2,77×) | 327,1 (3,54×) |

Condiciones: concurrencia 1, decodificación greedy, R = 3, H100 NVL, respuestas repetitivas filtradas; el promedio es la media geométrica sobre las siete tareas. 2DSD usa r1 = 1 y r2 = 2.

| Tarea | Autorregresivo (R = 4) | 2DSD (R = 4) | Autorregresivo (R = 5) | 2DSD (R = 5) |
|---|---:|---:|---:|---:|
| GSM8K | 73,6 | 280,9 (3,82×) | 60,7 | 228,3 (3,76×) |
| MATH-500 | 73,3 | 338,9 (4,62×) | 60,5 | 270,5 (4,47×) |
| HumanEval+ | 73,4 | 350,9 (4,78×) | 60,5 | 255,0 (4,21×) |
| MBPP+ | 73,4 | 315,5 (4,30×) | 60,6 | 256,2 (4,23×) |
| AIME24/25 | 72,6 | 313,6 (4,32×) | 60,0 | 259,6 (4,33×) |
| GPQA-Diamond | 72,6 | 264,5 (3,64×) | 59,9 | 206,3 (3,44×) |
| OlympiadBench | 72,4 | 296,8 (4,10×) | 59,7 | 236,2 (3,96×) |
| Promedio | 73,0 | 307,4 (4,21×) | 60,3 | 243,7 (4,04×) |

2DSD emplea r1 = 2 en R = 4, y r1 = 2 y r2 = 4 en R = 5. El drafter MTP incluido solo soporta R = 3.

Precisión media (%) sobre las siete tareas, decodificación greedy:

| Loops | Autorregresivo (engine oficial) | MTP (engine oficial) | 2DSD |
|---|---:|---:|---:|
| R = 3 | 79,2 | 79,7 | 78,2 |
| R = 4 | 79,9 | – | 80,0 |
| R = 5 | 79,0 | – | 80,1 |

Las diferencias pequeñas frente al engine oficial se atribuyen a las distintas rutas de kernels GPU empleadas por 2DSD.

## Requisitos de hardware

- VRAM del drafter: 541,8 M de parámetros; el repo ocupa 1,1 GB en safetensors. Una carga en bf16 ronda 1,1 GB de pesos, más activaciones y cache KV del modelo objetivo.
- El coste dominante es el modelo objetivo (TML-d24-varloop-research) con R = 3 por defecto; no se dispone de cifras de VRAM para el objetivo en la información proporcionada.
- Los datos de throughput se midieron en H100 NVL con concurrencia 1.
- No hay datos sobre si el drafter cabe en GPU de consumo (RTX 4090, etc.) junto al objetivo; por su tamaño sí podría cargarse en una GPU consumer, pero el objetivo varloop no ha sido dimensionado aquí.
- Opciones de despliegue: el repositorio oficial SqueezeAILab/2DSD (scripts/generate.py). El modo autorregresivo y MTP usan vLLM (imagen oficial de Inkling 2). 2DSD no se describe como distribución compatible con llama.cpp, Ollama o TGI en la información disponible.
- Throughput medido: 327,1 tokens/s de promedio (R = 3), 307,4 (R = 4) y 243,7 (R = 5) en H100 NVL. Latencia por token no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Uso | Throughput medio (R = 3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD DSpark drafter (este) | 541,8 M | Drafter especulativo multiloop (r = 1..3, extensiones hasta R = 5) | 327,1 tok/s | Apache 2.0 | Hugging Face, repo 2DSD |
| MTP (drafter incluido en el checkpoint) | No disponible | Drafter especulativo para R = 3 | 256,1 tok/s | Apache 2.0 (según el modelo base) | Incluido en el checkpoint objetivo |
| Decodificación autorregresiva (sin drafter) | Objetivo TML-d24-varloop-research | Inferencia estándar | 92,4 tok/s | Apache 2.0 | vLLM oficial |
| No disponible: otros drafters DSpark o EAGLE para este objetivo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generalista: solo funciona emparejado con thinkingmachines/TML-d24-varloop-research bajo el runtime 2DSD; carece de la funcionalidad de un modelo de lenguaje por sí solo.
- Requiere el runtime y los scripts del repositorio oficial SqueezeAILab/2DSD; el motor vLLM oficial no ejecuta este drafter.
- Ligera pérdida de precisión respecto al engine oficial en R = 3 (78,2 % frente a 79,2 %), atribuida por el autor a las rutas de kernels GPU distintas; en R = 4 y R = 5 no se observa esa degradación.
- El drafter MTP incluido en el checkpoint solo funciona con R = 3; este drafter 2DSD es el único que admite R = 3, 4 y 5 sin reentrenamiento.
- No se documentan sesgos, idiomas soportados, cuantización ni longitud de contexto; la evaluación se limita a siete tareas de matemáticas y código.
- Los benchmarks se midieron a concurrencia 1 en H100 NVL y con respuestas repetitivas filtradas; el rendimiento en producción con concurrencia superior no está documentado.
- La licencia Apache 2.0 cubre los pesos del drafter, pero el uso comercial debe atenerse también a la licencia del modelo objetivo y al uso permitido por 2DSD.
- El estado de mantenimiento y la reproducibilidad del runtime 2DSD (versión vLLM, kernels) pueden afectar a los resultados; conviene verificar compatibilidad con la versión del objetivo.
- La información del README ha sido extraída de la model card del autor y no ha sido verificada de forma independiente; los números de throughput y precisión deben considerarse autodeclarados.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-inkling-2-mini-varloop-dspark-drafter
- Modelo objetivo: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio 2DSD: https://github.com/SqueezeAILab/2DSD
- Paper (PDF): https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Referencia arXiv: arXiv:2612.35772 (2DSD: Two-Dimensional Speculative Decoding for Looped Language Models)
