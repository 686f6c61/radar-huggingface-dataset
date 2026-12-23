# minseo25/2dsd-inkling-2-mini-varloop-dflash-drafter

## Resumen

El modelo `minseo25/2dsd-inkling-2-mini-varloop-dflash-drafter` es un drafter de decodificacion especulativa DFlash disenado para el modelo objetivo `thinkingmachines/TML-d24-varloop-research`, la variante de bucle variable de Inkling 2 Mini. Lo publica el usuario minseo25 en el marco del proyecto 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models), desarrollado por SqueezeAILab, y su proposito es acelerar la generacion autoregresiva de modelos con arquitectura de bucles (looped language models) manteniendo la distribucion de salida del modelo objetivo.

El drafter consta de 5 capas Transformer con la misma anchura oculta que el objetivo (2304), opera con un tamano de bloque k = 8 y reutiliza los embeddings congelados y la LM head del checkpoint objetivo, mientras que el embedding de mascara es entrenado. Su rasgo distintivo es que un unico drafter sirve para todos los niveles de bucle r = 1, ..., R (R = 3), combinando caracteristicas de bucle-R de los tokens confirmados con caracteristicas de bucle-r de los tokens en vuelo a partir de cinco capas del objetivo (capas 2, 7, 12, 17 y 22 de 24).

Es relevante porque logra una aceleracion media de 3,00x frente a la decodificacion autoregresiva en siete tareas de razonamiento y codigo con R = 3, y mantiene la aceleracion (3,42x con R = 4 y 3,28x con R = 5) sin reentrenar, algo que el drafter MTP incluido con el checkpoint no soporta mas alla de R = 3. Se publica bajo licencia Apache 2.0 y con 439.447.808 parametros totales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (5 capas, anchura oculta 2304), drafter de decodificacion especulativa DFlash |
| Parametros totales | 439.447.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un Transformer de 5 capas con anchura oculta 2304, igual que la del modelo objetivo, y se ejecuta con un tamano de bloque k = 8 durante la inferencia (entrenado con bloque de tamano 16). Recibe como entrada caracteristicas de contexto de bucle extraidas de cinco capas del objetivo (las entradas de las capas 0-indexadas 2, 7, 12, 17 y 22 de las 24 totales): al redactar en el bucle r, el contexto combina caracteristicas de bucle-R de los tokens ya confirmados con caracteristicas de bucle-r de los tokens en curso. Reutiliza los embeddings congelados y la LM head del checkpoint objetivo, y aprende unicamente el embedding de mascara. Un solo drafter cubre todos los niveles de bucle r = 1, ..., R, con R = 3 por defecto.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas con tamano de bloque 16, muestreando las profundidades de entrenamiento r en {1, 2, 3} con probabilidades (0,5, 0,25, 0,25). La verificacion de 2DSD se hace con el ultimo bucle, de modo que se preservan las salidas greedy y la distribucion de muestreo del objetivo. El drafter entrenado con R = 3 generaliza a objetivos ejecutados con R = 4 y R = 5 sin reentrenamiento, usando r1 = 2 en R = 4 y r1 = 2, r2 = 4 en R = 5.

## Capacidades

- Decodificacion especulativa para modelos de lenguaje con bucles (looped language models): acelera la generacion del objetivo `thinkingmachines/TML-d24-varloop-research`.
- Un unico drafter sirve para todos los niveles de bucle r = 1, ..., R (R = 3), y ademas generaliza a R = 4 y R = 5 sin reentrenar.
- Preserva las salidas greedy y la distribucion de muestreo del modelo objetivo gracias a la verificacion en el ultimo bucle.
- Compatible con decodificacion greedy (por defecto) y con muestreo (`--temperature 0.6 --top-p 0.95`).
- No es un modelo autonomo: no genera texto por si mismo, requiere el modelo objetivo y el repositorio 2DSD.
- No dispone de soporte documentado de tool calling, agentes, vision, audio ni capacidades multilingues propias.

## Casos de uso

- Aceleracion de inferencia de modelos con bucles en produccion: el drafter se acopla al objetivo `TML-d24-varloop-research` mediante el repositorio 2DSD y reduce el coste de decodificacion hasta 3,00x de media con R = 3, lo que permite servir el mismo modelo con menor latencia por token.
- Razonamiento matematico de alto coste: en tareas como GSM8K, MATH-500, AIME24/25 y OlympiadBench, donde las respuestas son largas y repetitivas, el drafter alcanza entre 2,75x y 3,28x de aceleracion con R = 3, manteniendo la precision media del objetivo (78,2 % frente a 79,2 % autoregresivo).
- Generacion de codigo: en HumanEval+ y MBPP+ el drafter logra 3,56x y 3,14x respectivamente con R = 3, adecuado para pipelines de generacion de codigo donde la latencia por respuesta es critica.
- Servicio con presupuesto de computo variable: al generalizar a R = 4 y R = 5 sin reentrenar, permite ajustar el numero de bucles del objetivo segun el presupuesto de calidad/latencia y seguir obteniendo aceleraciones de 3,42x y 3,28x.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible para comparar 2DSD frente a MTP y decodificacion autoregresiva en el mismo objetivo y hardware.
- Investigacion sobre drafters universales por profundidad de bucle: el diseno de un unico drafter para todos los r permite estudiar el compromiso entre coste de entrenamiento y cobertura de configuraciones de inferencia.

## Benchmarks y rendimiento

Rendimiento en throughput de decodificacion (tokens de salida por segundo y speedup frente a autoregresivo), con respuestas repetitivas filtradas, concurrencia 1, decodificacion greedy, R = 3 y GPU H100 NVL:

| Tarea | Autoregresivo (motor oficial) | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| GSM8K | 93,1 | 225,1 (2,42x) | 255,8 (2,75x) |
| MATH-500 | 92,8 | 243,7 (2,63x) | 304,5 (3,28x) |
| HumanEval+ | 93,0 | 298,5 (3,21x) | 331,4 (3,56x) |
| MBPP+ | 93,0 | 284,5 (3,06x) | 292,2 (3,14x) |
| AIME24/25 | 91,8 | 257,9 (2,81x) | 280,1 (3,05x) |
| GPQA-Diamond | 91,8 | 240,2 (2,62x) | 226,4 (2,47x) |
| OlympiadBench | 91,5 | 250,4 (2,74x) | 265,6 (2,90x) |
| Media (media geometrica) | 92,4 | 256,1 (2,77x) | 277,6 (3,00x) |

Generalizacion del mismo drafter (entrenado con R = 3) a objetivos con R = 4 y R = 5:

| Tarea | Autoregresivo (R = 4) | 2DSD (R = 4) | Autoregresivo (R = 5) | 2DSD (R = 5) |
|---|---:|---:|---:|---:|
| GSM8K | 73,6 | 222,5 (3,02x) | 60,7 | 181,2 (2,99x) |
| MATH-500 | 73,3 | 277,7 (3,79x) | 60,5 | 221,8 (3,67x) |
| HumanEval+ | 73,4 | 284,7 (3,88x) | 60,5 | 210,5 (3,48x) |
| MBPP+ | 73,4 | 260,1 (3,54x) | 60,6 | 202,1 (3,34x) |
| AIME24/25 | 72,6 | 258,5 (3,56x) | 60,0 | 215,6 (3,60x) |
| GPQA-Diamond | 72,6 | 209,6 (2,89x) | 59,9 | 163,2 (2,72x) |
| OlympiadBench | 72,4 | 244,0 (3,37x) | 59,7 | 195,4 (3,27x) |
| Media | 73,0 | 249,7 (3,42x) | 60,3 | 197,6 (3,28x) |

Precision media (%) sobre las siete tareas con decodificacion greedy:

| Bucles | Autoregresivo (motor oficial) | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| R = 3 | 79,2 | 79,7 | 78,2 |
| R = 4 | 79,9 | no disponible | 80,0 |
| R = 5 | 79,0 | no disponible | 80,1 |

Las pequenas diferencias frente al motor oficial se atribuyen a las distintas rutas de kernels GPU que emplea 2DSD.

## Requisitos de hardware

- El drafter tiene 439.447.808 parametros (tamano de repo 0,9 GB en safetensors), pero requiere cargar tambien el modelo objetivo `thinkingmachines/TML-d24-varloop-research` y sus embeddings y LM head congelados.
- Los datos de throughput publicados se midieron en H100 NVL con concurrencia 1.
- No se dispone de datos de VRAM estimada, GPUs consumer compatibles ni cuantizaciones para este drafter.
- Opciones de despliegue: el drafter se ejecuta con el repositorio 2DSD (`scripts/inkling-python scripts/generate.py --model inkling-2-mini-varloop --drafter minseo25/2dsd-inkling-2-mini-varloop-dflash-drafter`); las referencias autoregresiva y MTP se midieron con el motor vLLM oficial de Inkling 2. No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 277,6 tok/s de media con 2DSD en H100 NVL con R = 3, frente a 92,4 tok/s autoregresivo y 256,1 tok/s con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media tok/s, R = 3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD DFlash drafter (este modelo) | 439,4 M | no disponible | 277,6 (3,00x) | Apache 2.0 | Hugging Face + repo 2DSD |
| Drafter MTP incluido en el checkpoint | no disponible | no disponible | 256,1 (2,77x) | Apache 2.0 (heredada del objetivo) | Incluido en el checkpoint objetivo |
| Decodificacion autoregresiva (motor vLLM oficial) | objetivo completo | no disponible | 92,4 (1,00x) | Apache 2.0 | Motor vLLM de Inkling 2 |

El drafter MTP solo soporta R = 3, mientras que el drafter 2DSD cubre R = 3, 4 y 5 sin reentrenamiento. No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo `thinkingmachines/TML-d24-varloop-research` y el repositorio 2DSD no puede generar texto.
- La precision media con R = 3 es ligeramente inferior a la autoregresiva (78,2 % frente a 79,2 %), atribuida a diferencias en los kernels GPU; en GPQA-Diamond el throughput de 2DSD (226,4 tok/s) es inferior al de MTP (240,2 tok/s).
- El drafter MTP incluido en el objetivo solo soporta R = 3; no ocurre asi con este drafter, que generaliza a R = 4 y R = 5.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni limitaciones de contexto propias del drafter.
- La licencia Apache 2.0 se hereda del modelo objetivo, sobre cuyas salidas se entrena; el drafter no incluye pesos del objetivo.
- Los datos de rendimiento se limitan a concurrencia 1, decodificacion greedy y GPU H100 NVL; no hay datos para otros escenarios de despliegue.
- Uso en produccion: requiere integrar el repositorio 2DSD, que no dispone de soporte documentado en motores de inferencia estandar como vLLM, llama.cpp o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-inkling-2-mini-varloop-dflash-drafter
- Modelo objetivo: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio 2DSD: https://github.com/SqueezeAILab/2DSD
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
