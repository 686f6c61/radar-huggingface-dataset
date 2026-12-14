# minseo25/2dsd-inkling-2-mini-varloop-dspark-drafter

## Resumen

`minseo25/2dsd-inkling-2-mini-varloop-dspark-drafter` es un modelo drafter de decodificacion especulativa bidimensional (2DSD) desarrollado por Minseo Kim y colaboradores (SqueezeAILab, UC Berkeley) para acelerar la inferencia de modelos de lenguaje con bucles ("looped language models"). No es un modelo generativo autonomo: es un componente auxiliar que propone tokens candidatos que el modelo objetivo `thinkingmachines/TML-d24-varloop-research` (la variante de bucle variable de Inkling 2 Mini) verifica en el ultimo bucle, preservando la distribucion de salida del objetivo.

El drafter se apoya en un backbone DFlash de 5 capas Transformer con ancho oculto 2304, una cabeza Markov de rango 256 y una cabeza de confianza, con tamano de bloque k = 8. Un unico drafter sirve para todos los niveles de bucle r = 1, ..., R (R = 3), y se entrena sobre rollouts de 13.000 prompts durante diez epocas. Con 541,88 millones de parametros y licencia Apache 2.0, el modelo es relevante porque demuestra una aceleracion de hasta 3,23x sobre decodificacion autoregresiva en tareas de razonamiento y codigo, superando al drafter MTP oficial (2,15x de media).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash backbone de 5 capas Transformer con ancho oculto 2304, cabeza Markov de rango 256 y cabeza de confianza (drafter de decodificacion especulativa) |
| Parametros totales | 541.880.065 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter emplea un backbone DFlash de 5 capas Transformer con el mismo ancho oculto que el modelo objetivo (2304), acompanado de una cabeza Markov de rango 256 y una cabeza de confianza, con tamano de bloque k = 8. Como entradas de contexto por bucle utiliza las salidas de cinco capas del objetivo (las entradas de las capas con indice base 2, 7, 12, 17 y 22 de un total de 24). Al redactar en el bucle r, el contexto combina caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en vuelo. Reutiliza los embeddings congelados y la cabeza LM del checkpoint objetivo, mientras que el embedding de mascara es aprendido.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante diez epocas con tamano de bloque 8, muestreando las profundidades de entrenamiento r en {1, 2, 3} con probabilidades (0,5, 0,25, 0,25). Un unico drafter sirve para todos los niveles de bucle r = 1, ..., R (R = 3), y el mismo modelo entrenado a R = 3 funciona sin reentrenamiento para el objetivo ejecutado con R = 4 y R = 5. La verificacion 2DSD se realiza en el ultimo bucle, por lo que se conservan las salidas greedy y la distribucion de muestreo del modelo objetivo.

## Capacidades

- Decodificacion especulativa para modelos de lenguaje con bucles: propone bloques de k = 8 tokens candidatos que el objetivo verifica en el ultimo bucle.
- Servicio multi-bucle: un unico drafter cubre los niveles de bucle r = 1, ..., R (R = 3) y generaliza sin reentrenamiento a R = 4 y R = 5.
- Preservacion de la distribucion del objetivo: al verificar en el ultimo bucle mantiene las salidas greedy y la distribucion de muestreo del modelo objetivo.
- Compatibilidad con decodificacion greedy y con muestreo (temperatura 0,6 y top-p 0,95 en los ejemplos de la model card).
- No es un modelo generativo autonomo: no genera texto por si solo, sino que acelera el modelo objetivo.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues propias del drafter.

## Casos de uso

- Aceleracion de inferencia en produccion para modelos con bucles: integrar el drafter en el repositorio 2DSD mediante `--drafter minseo25/2dsd-inkling-2-mini-varloop-dspark-drafter` para reducir la latencia de decodificacion del objetivo `TML-d24-varloop-research` en un factor de hasta 3,23x en HumanEval+.
- Despliegue de codigo asistido de baja latencia: usar el drafter para acelerar la generacion de codigo del objetivo en tareas HumanEval+ y MBPP+, donde la decodificacion especulativa alcanza 387,7 y 339,5 tokens/s frente a 120,0 y 121,2 tokens/s en autoregresivo.
- Razonamiento matematico interactivo: acelerar la resolucion de problemas de GSM8K, MATH-500, AIME24/25 y OlympiadBench en aplicaciones de tutoria o evaluacion, con velocidades de 306,0 a 356,0 tokens/s a R = 3.
- Servicio de preguntas y respuestas cientificas: emplear el drafter en pipelines de GPQA-Diamond para reducir el tiempo de respuesta manteniendo la precision del objetivo.
- Evaluacion de modelos con bucles a distintos profundidades: aprovechar que el mismo drafter sirve para R = 3, 4 y 5 sin reentrenamiento para comparar configuraciones de bucles en entornos de investigacion.
- Investigacion en decodificacion especulativa: reproducir los experimentos del paper 2DSD con el drafter publicado y comparar con el drafter MTP oficial en el motor vLLM.
- Inferencia con muestreo controlado: usar el drafter con temperatura 0,6 y top-p 0,95 en aplicaciones que requieren diversidad de salidas preservando la distribucion del objetivo.

## Benchmarks y rendimiento

Rendimiento de decodificacion en tokens de salida por segundo (speedup frente a autoregresivo), con respuestas repetitivas filtradas, concurrencia 1, decodificacion greedy, R = 3 y GPU H100 NVL:

| Tarea | Autoregresivo | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| GSM8K | 121,3 | 225,1 (1,86x) | 306,0 (2,52x) |
| MATH-500 | 120,2 | 243,7 (2,03x) | 356,0 (2,96x) |
| HumanEval+ | 120,0 | 298,5 (2,49x) | 387,7 (3,23x) |
| MBPP+ | 121,2 | 284,5 (2,35x) | 339,5 (2,80x) |
| AIME24/25 | 117,1 | 257,9 (2,20x) | 328,5 (2,81x) |
| GPQA-Diamond | 116,9 | 240,2 (2,05x) | 276,2 (2,36x) |
| OlympiadBench | 116,4 | 250,4 (2,15x) | 308,2 (2,65x) |
| Media | 119,0 | 256,1 (2,15x) | 327,1 (2,75x) |

Generalizacion a otras profundidades de bucle sin reentrenamiento:

| Tarea | Autoregresivo (R = 4) | 2DSD (R = 4) | Autoregresivo (R = 5) | 2DSD (R = 5) |
|---|---:|---:|---:|---:|
| GSM8K | 96,2 | 280,9 (2,92x) | 79,8 | 228,3 (2,86x) |
| MATH-500 | 95,4 | 338,9 (3,55x) | 79,1 | 270,5 (3,42x) |
| HumanEval+ | 95,3 | 350,9 (3,68x) | 79,0 | 255,0 (3,23x) |
| MBPP+ | 96,3 | 315,5 (3,28x) | 79,7 | 256,2 (3,22x) |
| AIME24/25 | 93,0 | 313,6 (3,37x) | 77,1 | 259,6 (3,37x) |
| GPQA-Diamond | 93,1 | 264,5 (2,84x) | 77,0 | 206,3 (2,68x) |
| OlympiadBench | 92,7 | 296,8 (3,20x) | 77,0 | 236,2 (3,07x) |
| Media | 94,6 | 307,4 (3,25x) | 78,4 | 243,7 (3,11x) |

Precision media (%) sobre las siete tareas con decodificacion greedy:

| Bucles | Autoregresivo (motor oficial) | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| R = 3 | 79,2 | 79,7 | 78,2 |
| R = 4 | 79,9 | – | 80,0 |
| R = 5 | 79,0 | – | 80,1 |

Speedup sobre decodificacion autoregresiva en el motor vLLM oficial: 3,54x, 4,21x y 4,04x para R = 3, 4 y 5 respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el drafter tiene 541,88 millones de parametros y el repositorio ocupa 1,1 GB, por lo que en precision nativa requiere aproximadamente 1,1 GB de pesos mas las estructuras de cache y verificacion.
- GPU recomendadas: H100 NVL es la GPU empleada en las mediciones publicadas (concurrencia 1, R = 3). No se publican mediciones en otras GPU.
- Cabe en GPU consumer: no disponible; no se han publicado pruebas en RTX 4090 u otras GPU consumer.
- Opciones de despliegue: repositorio 2DSD (`scripts/generate.py --model inkling-2-mini-varloop --drafter minseo25/2dsd-inkling-2-mini-varloop-dspark-drafter`). El drafter MTP comparativo se ejecuta en el motor vLLM oficial de Inkling 2. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 327,1 tokens/s de media con 2DSD a R = 3 en H100 NVL (frente a 119,0 tokens/s autoregresivo y 256,1 tokens/s con MTP), con speedup de 3,54x a R = 3, 4,21x a R = 4 y 4,04x a R = 5 en el motor vLLM oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| 2DSD DSpark drafter (este modelo) | Drafter especulativo 2DSD | 541,88 M | no disponible | 327,1 tok/s de media a R = 3 (2,75x) | Apache 2.0 | Hugging Face |
| MTP drafter oficial de Inkling 2 | Drafter especulativo MTP | no disponible | no disponible | 256,1 tok/s de media a R = 3 (2,15x); solo soporta R = 3 | no disponible | Motor vLLM oficial de Inkling 2 |
| TML-d24-varloop-research | Modelo objetivo con bucles | no disponible | no disponible | 119,0 tok/s autoregresivo a R = 3 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo `thinkingmachines/TML-d24-varloop-research` y el repositorio 2DSD para funcionar.
- Sesgos conocidos: no disponibles; el drafter hereda las caracteristicas de las salidas del objetivo sobre el que se entrena.
- Riesgo de alucinacion: la verificacion en el ultimo bucle preserva las salidas greedy y la distribucion de muestreo del objetivo, por lo que el riesgo de alucinacion es el del modelo objetivo, no el del drafter.
- Limitaciones de contexto o idioma: no se documentan la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0, la misma que el modelo objetivo; el drafter no incluye pesos del objetivo, solo se entrena sobre sus salidas.
- Caveats para produccion: las pequenas diferencias de precision frente al motor oficial (78,2 frente a 79,2 a R = 3) provienen de las distintas rutas de kernels GPU que utiliza 2DSD. El drafter MTP oficial solo soporta R = 3, mientras que este drafter cubre R = 3, 4 y 5.
- Las mediciones publicadas se limitan a H100 NVL con concurrencia 1; no hay datos de rendimiento en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-inkling-2-mini-varloop-dspark-drafter
- Modelo objetivo: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Codigo 2DSD: https://github.com/SqueezeAILab/2DSD
