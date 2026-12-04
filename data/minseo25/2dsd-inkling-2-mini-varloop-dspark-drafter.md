# minseo25/2dsd-inkling-2-mini-varloop-dspark-drafter

## Resumen

2DSD DSpark drafter es un modelo borrador (drafter) de decodificación especulativa diseñado específicamente para el modelo objetivo `thinkingmachines/TML-d24-varloop-research`, la variante de bucle variable de Inkling 2 Mini. Lo desarrolla minseo25 en el marco del proyecto 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models) de SqueezeAILab, y su función no es generar texto de forma autónoma, sino proponer tokens candidatos que el modelo objetivo verifica, acelerando la inferencia sin alterar la distribución de salida.

El modelo tiene 541,88 millones de parámetros y se apoya en una arquitectura DFlash de 5 capas Transformer con anchura oculta de 2304, una cabeza Markov de rango 256 y una cabeza de confianza, con tamaño de bloque k = 8. Su innovación principal es que un único drafter sirve para todas las profundidades de bucle del objetivo (r = 1, 2, 3), combinando características del bucle R de tokens ya confirmados con características del bucle r de tokens en curso.

Es relevante porque la decodificación especulativa en modelos con bucles internos (looped language models) era un problema abierto: el drafter debe adaptarse a distintas profundidades de cómputo. Este modelo logra aceleraciones medias de 3,54× sobre decodificación autorregresiva en H100 NVL, manteniendo la precisión del objetivo, y puede reutilizarse sin reentrenar con R = 4 y R = 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash: 5 capas Transformer con anchura 2304, cabeza Markov (rango 256) y cabeza de confianza; block size k = 8 |
| Parametros totales | 541.880.065 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un modelo condicionado por profundidad: una única red sirve para todos los niveles de bucle r = 1, ..., R del objetivo (R = 3). Recibe como entrada contexto de bucle procedente de cinco capas del objetivo por cada bucle (las entradas de las capas 0-based 2, 7, 12, 17 y 22 de 24). Al generar borradores en el bucle r, combina características del bucle R de los tokens ya confirmados con características del bucle r de los tokens en vuelo. Utiliza los embeddings y la LM head congelados del checkpoint objetivo (leídos directamente de él) y aprende únicamente un embedding de máscara.

El entrenamiento se realizó sobre rollouts de 13.000 prompts durante diez épocas con tamaño de bloque 8, muestreando profundidades de entrenamiento r en {1, 2, 3} con probabilidades (0,5; 0,25; 0,25). La verificación de 2DSD se hace con el último bucle, de modo que se preservan las salidas greedy y la distribución de muestreo del objetivo. El modelo no incluye pesos del objetivo; solo el drafter.

## Capacidades

- Generación de borradores de tokens (drafting) para decodificación especulativa sobre TML-d24-varloop-research.
- Servicio a múltiples profundidades de bucle con un solo modelo: r = 1, 2, 3 en entrenamiento; generaliza a R = 4 y R = 5 sin reentrenamiento.
- Preservación de la distribución del objetivo: la verificación con el último bucle mantiene salidas greedy y muestreo con temperatura y top-p.
- Aceleración de tareas de razonamiento matemático (GSM8K, MATH-500, AIME24/25, OlympiadBench), código (HumanEval+, MBPP+) y conocimiento (GPQA-Diamond).
- No es un modelo de propósito general: no genera texto de forma autónoma, no soporta tool calling ni agentes por sí mismo.
- Capacidades multilingües: no disponibles (heredadas del objetivo, no documentadas para el drafter).

## Casos de uso

- Aceleración de inferencia en producción para el objetivo Inkling 2 Mini varloop: desplegar el drafter junto al objetivo en el motor 2DSD para reducir la latencia de decodificación en un factor medio de 3,54× con R = 3, manteniendo la precisión (79,2 % autorregresivo frente a 78,2 % con 2DSD).
- Servicio de razonamiento matemático de alto throughput: en MATH-500 se alcanzan 356,0 tok/s frente a 92,8 autorregresivo (3,84×), adecuado para plataformas que resuelven problemas matemáticos a escala.
- Generación de código asistida: HumanEval+ pasa de 93,0 a 387,7 tok/s (4,17×), útil en IDE o pipelines de CI/CD que necesitan completar código con baja latencia.
- Evaluación de benchmarks a gran escala: reducir el coste de ejecutar suites como AIME24/25 u OlympiadBench (3,58× y 3,37× respectivamente) en experimentos de investigación.
- Despliegue con presupuesto de cómputo variable: reutilizar el mismo drafter cuando el objetivo se ejecuta con R = 4 o R = 5 (aceleraciones medias de 4,21× y 4,04×) sin reentrenar, ajustando el coste por consulta.
- Investigación en decodificación especulativa: servir como referencia reproducible para estudiar drafting condicionado por profundidad en modelos con bucles, con código y paper públicos.

## Benchmarks y rendimiento

Throughput de decodificación en tok/s de salida (aceleración frente a autorregresivo), concurrencia 1, greedy, R = 3, H100 NVL:

| Tarea | Autorregresivo | MTP | 2DSD |
|---|---:|---:|---:|
| GSM8K | 93,1 | 225,1 (2,42×) | 306,0 (3,29×) |
| MATH-500 | 92,8 | 243,7 (2,63×) | 356,0 (3,84×) |
| HumanEval+ | 93,0 | 298,5 (3,21×) | 387,7 (4,17×) |
| MBPP+ | 93,0 | 284,5 (3,06×) | 339,5 (3,65×) |
| AIME24/25 | 91,8 | 257,9 (2,81×) | 328,5 (3,58×) |
| GPQA-Diamond | 91,8 | 240,2 (2,62×) | 276,2 (3,01×) |
| OlympiadBench | 91,5 | 250,4 (2,74×) | 308,2 (3,37×) |
| Media | 92,5 | 257,2 (2,77×) | 328,9 (3,54×) |

Generalización a otras profundidades de bucle (sin reentrenar):

| Tarea | Autorregresivo (R = 4) | 2DSD (R = 4) | Autorregresivo (R = 5) | 2DSD (R = 5) |
|---|---:|---:|---:|---:|
| GSM8K | 73,6 | 280,9 (3,82×) | 60,7 | 228,3 (3,76×) |
| MATH-500 | 73,3 | 338,9 (4,62×) | 60,5 | 270,5 (4,47×) |
| HumanEval+ | 73,4 | 350,9 (4,78×) | 60,5 | 255,0 (4,21×) |
| MBPP+ | 73,4 | 315,5 (4,30×) | 60,6 | 256,2 (4,23×) |
| AIME24/25 | 72,6 | 313,6 (4,32×) | 60,0 | 259,6 (4,33×) |
| GPQA-Diamond | 72,6 | 264,5 (3,64×) | 59,9 | 206,3 (3,44×) |
| OlympiadBench | 72,4 | 296,8 (4,10×) | 59,7 | 236,2 (3,96×) |
| Media | 73,0 | 308,7 (4,21×) | 60,3 | 244,6 (4,04×) |

Precisión media (%) sobre las siete tareas, greedy:

| Bucles | Autorregresivo | MTP | 2DSD |
|---|---:|---:|---:|
| R = 3 | 79,2 | 79,7 | 78,2 |
| R = 4 | 79,9 | – | 80,0 |
| R = 5 | 79,0 | – | 80,1 |

## Requisitos de hardware

- VRAM estimada para el drafter: alrededor de 1,1 GB en precisión original (tamaño del repo); el objetivo TML-d24-varloop-research debe residir también en memoria, por lo que el requisito real lo domina el modelo objetivo.
- GPU de referencia en los benchmarks: H100 NVL (concurrencia 1, greedy).
- GPU recomendadas: H100 o A100 para producción; el drafter en sí cabe en GPU de consumo, pero el objetivo de 24 capas con bucles requiere memoria adicional.
- Cabe en GPU de consumo: el drafter sí; el conjunto objetivo + drafter depende del tamaño y cuantización del objetivo (no documentados).
- Opciones de despliegue: motor 2DSD del repositorio SqueezeAILab/2DSD (`scripts/generate.py --model inkling-2-mini-varloop --drafter ...`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI para este drafter; el MTP incluido en el checkpoint usa vLLM oficial.
- Latencia y throughput: 328,9 tok/s de media con R = 3 en H100 NVL (3,54× sobre autorregresivo); 308,7 tok/s con R = 4 y 244,6 tok/s con R = 5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Throughput medio (R = 3) | Precisión media (R = 3) | Licencia |
|---|---:|---|---:|---:|---|
| 2DSD DSpark drafter (este) | 541,9 M | no disponible | 328,9 tok/s (3,54×) | 78,2 % | Apache 2.0 |
| MTP incluido en el checkpoint | no disponible | no disponible | 257,2 tok/s (2,77×) | 79,7 % | Apache 2.0 |
| Decodificación autorregresiva (objetivo) | no disponible | no disponible | 92,5 tok/s (1×) | 79,2 % | Apache 2.0 |

No se dispone de datos de otros drafters comparables (EAGLE, Medusa, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona con el objetivo `thinkingmachines/TML-d24-varloop-research`; no es un modelo de propósito general ni genera texto de forma autónoma.
- Requiere el motor 2DSD; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Ligera pérdida de precisión con R = 3 (78,2 % frente a 79,2 % autorregresivo), atribuida a diferencias en los kernels de GPU de 2DSD.
- El MTP incluido en el checkpoint solo soporta R = 3; el drafter 2DSD cubre R = 3, 4 y 5.
- Sesgos, alucinaciones y comportamiento multilingüe: no documentados para el drafter; heredados del objetivo.
- Licencia Apache 2.0 permite uso comercial, pero el drafter se entrenó sobre salidas del objetivo y no incluye sus pesos; verificar los términos del objetivo para el despliegue conjunto.
- No se documentan tipos de cuantización ni longitud de contexto para el drafter.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-inkling-2-mini-varloop-dspark-drafter
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Código: https://github.com/SqueezeAILab/2DSD
