# minseo25/2dsd-inkling-2-mini-varloop-dspark-drafter

## Resumen

El modelo `minseo25/2dsd-inkling-2-mini-varloop-dspark-drafter` es un drafter de decodificacion especulativa bidimensional (2DSD) disenado para acelerar la inferencia de `thinkingmachines/TML-d24-varloop-research`, la variante de bucle variable de Inkling 2 Mini. Lo desarrolla el autor Minseo Kim (SqueezeAILab) y se publica bajo licencia Apache 2.0. No es un modelo de lenguaje autonomo, sino un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica, manteniendo exactamente la distribucion de salida del objetivo (greedy o muestreo).

El drafter emplea un backbone DFlash de 5 capas Transformer con ancho oculto 2304, una cabeza Markov de rango 256 y una cabeza de confianza, con tamano de bloque k = 8. Su innovacion principal es que un unico drafter sirve para todos los niveles de bucle r = 1, ..., R del modelo objetivo (R = 3 por defecto), combinando caracteristicas de contexto de bucle de cinco capas del objetivo (capas 2, 7, 12, 17 y 22 de 24). Con 541,88 millones de parametros y un repo de 1,1 GB, ofrece aceleraciones medias de 3,54x sobre decodificacion autoregresiva en H100 NVL, y llega a 4,21x y 4,04x cuando el objetivo se ejecuta con R = 4 y R = 5 sin reentrenar.

Su relevancia actual radica en que los modelos con bucles (looped language models) estan ganando traccion como alternativa a los transformers profundos, y la decodificacion especulativa clasica no se adapta bien a ellos porque el coste de verificacion depende del numero de bucles. 2DSD resuelve ese problema con un drafter consciente del bucle y una verificacion en el ultimo bucle, manteniendo la precision del objetivo (78,2 % frente a 79,2 % en R = 3, diferencias atribuidas a rutas de kernel GPU distintas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash: backbone de 5 capas Transformer con ancho oculto 2304, cabeza Markov (rango 256) y cabeza de confianza; tamano de bloque k = 8 |
| Parametros totales | 541.880.065 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo objetivo; el drafter usa contexto de bucle de 5 capas) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | thinkingmachines/TML-d24-varloop-research |
| Tamano del repositorio | 1,1 GB |
| Descargas / likes | 450 descargas, 5 likes |

## Arquitectura y entrenamiento

El drafter es un modelo DFlash de 5 capas Transformer con ancho oculto 2304, igual al del objetivo, acompanado de una cabeza Markov de rango 256 y una cabeza de confianza para decidir cuantos tokens candidatos proponer por paso. Usa los embeddings y la LM head congelados del checkpoint objetivo (leidos directamente del target) y una embedding de mascara aprendida. El tamano de bloque es k = 8. La clave del diseno es que un unico drafter sirve para todos los niveles de bucle r = 1, ..., R (R = 3 en configuracion por defecto): al redactar en el bucle r, el contexto combina caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en vuelo, extraidas de las entradas de las capas 2, 7, 12, 17 y 22 (indexadas desde 0) de las 24 capas del objetivo.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante 10 epocas con tamano de bloque 8, muestreando las profundidades de entrenamiento r en {1, 2, 3} con probabilidades (0,5, 0,25, 0,25). La verificacion en 2DSD se hace en el ultimo bucle, lo que preserva las salidas greedy y la distribucion de muestreo del objetivo. El mismo drafter, entrenado a R = 3, funciona como drafter para el objetivo ejecutado con R = 4 y R = 5 sin reentrenamiento, lo que reduce el coste de mantener drafters especificos por profundidad.

## Capacidades

- Decodificacion especulativa bidimensional para modelos con bucle variable: propone bloques de hasta 8 tokens candidatos que el objetivo verifica en el ultimo bucle.
- Un unico drafter para todos los niveles de bucle r = 1, ..., R del objetivo (R = 3 por defecto), con generalizacion sin reentrenamiento a R = 4 y R = 5.
- Preservacion de la distribucion del objetivo: mantiene las salidas greedy y el muestreo (por ejemplo, `--temperature 0.6 --top-p 0.95`) gracias a la verificacion en el ultimo bucle.
- Cabeza de confianza para controlar la longitud del bloque propuesto.
- No es un modelo generativo autonomo: no responde prompts por si solo, requiere el modelo objetivo y el repositorio 2DSD.
- Capacidades multilingues, de codigo o de razonamiento: heredadas del objetivo, no documentadas de forma independiente para el drafter.

## Casos de uso

- Aceleracion de inferencia de Inkling 2 Mini en produccion: integrar el drafter en el repositorio 2DSD con `--model inkling-2-mini-varloop --drafter minseo25/2dsd-inkling-2-mini-varloop-dspark-drafter` para obtener 3,54x de throughput medio (327,1 tok/s frente a 92,4 tok/s autoregresivo en H100 NVL) sin cambiar la distribucion de salida.
- Servicio de razonamiento matematico de baja latencia: en tareas como MATH-500 o AIME24/25, el drafter eleva el throughput a 356,0 y 328,5 tok/s (3,84x y 3,58x), adecuado para asistentes interactivos que resuelven problemas paso a paso.
- Generacion de codigo en pipelines de CI/CD: en HumanEval+ y MBPP+ alcanza 387,7 y 339,5 tok/s (4,17x y 3,65x), lo que reduce el tiempo de generacion de parches y tests en herramientas de desarrollo.
- Evaluacion de modelos con bucle variable: usar el mismo drafter para R = 3, 4 y 5 permite comparar precision y throughput entre profundidades de bucle sin entrenar drafters adicionales (4,21x y 4,04x de speedup medio en R = 4 y R = 5).
- Investigacion en decodificacion especulativa: el par objetivo mas drafter sirve como banco de pruebas reproducible para estudiar verificacion en el ultimo bucle y contextos de bucle combinados.
- Despliegue en clústeres con GPU Hopper: el rendimiento publicado se midio en H100 NVL con concurrencia 1 y decodificacion greedy, escenario tipico de servicios de inferencia dedicados con requisitos de latencia estrictos.
- Reduccion de coste por token en tareas de QA cientifica: en GPQA-Diamond el speedup es de 3,01x (276,2 tok/s), util para pipelines de evaluacion masiva de preguntas de posgrado.

## Benchmarks y rendimiento

Throughput de decodificacion en tokens de salida por segundo (speedup frente a autoregresivo), con respuestas repetitivas filtradas, concurrencia 1, decodificacion greedy, R = 3 y GPU H100 NVL:

| Tarea | Autoregresivo (motor oficial) | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| GSM8K | 93,1 | 225,1 (2,42x) | 306,0 (3,29x) |
| MATH-500 | 92,8 | 243,7 (2,63x) | 356,0 (3,84x) |
| HumanEval+ | 93,0 | 298,5 (3,21x) | 387,7 (4,17x) |
| MBPP+ | 93,0 | 284,5 (3,06x) | 339,5 (3,65x) |
| AIME24/25 | 91,8 | 257,9 (2,81x) | 328,5 (3,58x) |
| GPQA-Diamond | 91,8 | 240,2 (2,62x) | 276,2 (3,01x) |
| OlympiadBench | 91,5 | 250,4 (2,74x) | 308,2 (3,37x) |
| Media | 92,4 | 256,1 (2,77x) | 327,1 (3,54x) |

Generalizacion del mismo drafter (entrenado a R = 3) a R = 4 y R = 5:

| Tarea | Autoregresivo (R = 4) | 2DSD (R = 4) | Autoregresivo (R = 5) | 2DSD (R = 5) |
|---|---:|---:|---:|---:|
| GSM8K | 73,6 | 280,9 (3,82x) | 60,7 | 228,3 (3,76x) |
| MATH-500 | 73,3 | 338,9 (4,62x) | 60,5 | 270,5 (4,47x) |
| HumanEval+ | 73,4 | 350,9 (4,78x) | 60,5 | 255,0 (4,21x) |
| MBPP+ | 73,4 | 315,5 (4,30x) | 60,6 | 256,2 (4,23x) |
| AIME24/25 | 72,6 | 313,6 (4,32x) | 60,0 | 259,6 (4,33x) |
| GPQA-Diamond | 72,6 | 264,5 (3,64x) | 59,9 | 206,3 (3,44x) |
| OlympiadBench | 72,4 | 296,8 (4,10x) | 59,7 | 236,2 (3,96x) |
| Media | 73,0 | 307,4 (4,21x) | 60,3 | 243,7 (4,04x) |

Precision media (%) sobre las siete tareas, decodificacion greedy:

| Bucles | Autoregresivo (motor oficial) | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| R = 3 | 79,2 | 79,7 | 78,2 |
| R = 4 | 79,9 | – | 80,0 |
| R = 5 | 79,0 | – | 80,1 |

Las pequenas diferencias frente al motor oficial se atribuyen a rutas de kernel GPU distintas usadas por 2DSD.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 1,1 GB en fp16/bf16 (541,88 M de parametros), mas el peso del modelo objetivo, que domina el consumo total.
- Los benchmarks se midieron en H100 NVL con concurrencia 1 y decodificacion greedy; no se publican datos para otras GPU.
- GPU recomendadas: H100 NVL es la plataforma de referencia; no hay datos publicados para A100, RTX 4090 u otras consumer GPU.
- No se documenta si el par objetivo mas drafter cabe en GPU consumer; el tamano del objetivo (Inkling 2 Mini) no se especifica en la informacion disponible.
- Opciones de despliegue: el drafter se ejecuta con el repositorio 2DSD (`scripts/generate.py --model inkling-2-mini-varloop --drafter ...`). El motor oficial vLLM de Inkling 2 se usa para las lineas base autoregresiva y MTP, no para 2DSD. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: media de 327,1 tok/s en R = 3, 307,4 tok/s en R = 4 y 243,7 tok/s en R = 5 en H100 NVL (concurrencia 1, greedy).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Bucles soportados | Throughput medio (H100 NVL) | Precision media (R = 3) | Licencia |
|---|---|---:|---|---:|---:|---|
| 2DSD DSpark drafter (este modelo) | Drafter especulativo 2D | 541,88 M | R = 3, 4 y 5 sin reentrenar | 327,1 tok/s (3,54x) | 78,2 % | Apache 2.0 |
| MTP (drafter incluido en el checkpoint objetivo) | Drafter especulativo multi-token | No disponible | Solo R = 3 | 256,1 tok/s (2,77x) | 79,7 % | Apache 2.0 (heredada del objetivo) |
| Decodificacion autoregresiva (motor oficial vLLM) | Sin drafter | No disponible | R = 3, 4 y 5 | 92,4 tok/s (1,00x) | 79,2 % | Apache 2.0 (objetivo) |

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo `thinkingmachines/TML-d24-varloop-research` y el repositorio 2DSD no puede generar texto.
- El drafter incluido en el checkpoint (MTP) solo soporta R = 3; este drafter cubre R = 3, 4 y 5, pero para otras profundidades de bucle no hay datos.
- La precision media en R = 3 es 1,0 punto inferior a la autoregresiva (78,2 % frente a 79,2 %) y 1,5 puntos inferior a MTP (79,7 %), atribuido a diferencias en rutas de kernel GPU; conviene validar la precision en el entorno de despliegue concreto.
- Los benchmarks se limitan a siete tareas de razonamiento y codigo (GSM8K, MATH-500, HumanEval+, MBPP+, AIME24/25, GPQA-Diamond, OlympiadBench) con concurrencia 1; no hay datos de concurrencia alta, contextos largos ni otros dominios.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinacion especificos del drafter; estos dependen del modelo objetivo.
- El entrenamiento se hizo sobre rollouts de 13.000 prompts; no se detalla la composicion del dataset ni si hubo filtrado de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo objetivo tiene su propia licencia Apache 2.0 y el drafter no incluye pesos del objetivo; es necesario obtener el checkpoint objetivo por separado.
- El rendimiento publicado corresponde a H100 NVL; en GPU consumer o con cuantizacion no hay datos y el speedup puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-inkling-2-mini-varloop-dspark-drafter
- Modelo objetivo: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Repositorio de codigo 2DSD: https://github.com/SqueezeAILab/2DSD
