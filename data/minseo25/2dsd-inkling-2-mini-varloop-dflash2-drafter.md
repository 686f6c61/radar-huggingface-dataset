# minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter

## Resumen

El 2DSD DFlash-2 drafter para TML-d24-varloop-research es un modelo borrador (drafter) especializado en decodificacion especulativa para modelos de lenguaje con bucles de profundidad variables. Lo desarrolla Minseo Kim y colaboradores en el contexto del proyecto 2DSD (Two-Dimensional Speculative Decoding) del SqueezeAILab, y se publica como complemento del modelo objetivo thinkingmachines/TML-d24-varloop-research, la variante de bucle variable de Inkling 2 Mini. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica, acelerando la decodificacion sin alterar la distribucion de salida.

Tecnicamente es un transformer de 5 capas con anchura oculta de 2304 (la misma que el objetivo), convoluciones causales internas y un selector de candidatos de rango 256 y top 16, con tamano de bloque k = 8. Con 555,8 millones de parametros, reutiliza los embeddings y la LM head congelados del checkpoint objetivo y aprende solo un embedding de mascara. Su innovacion principal es que un unico drafter sirve para todos los niveles de bucle r = 1, ..., R del modelo objetivo, leyendo contexto de cinco capas intermedias por bucle.

Es relevante porque aborda un cuello de botella practico: los modelos con bucles iterativos de razonamiento son mas lentos por construccion, y este drafter logra aceleraciones de hasta 4,38x en decodificacion manteniendo la precision del objetivo. Ademas, el mismo drafter entrenado a R = 3 generaliza a R = 4 y R = 5 sin reentrenamiento, lo que simplifica el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DFlash de 5 capas con convoluciones causales y selector de candidatos |
| Parametros totales | 555.830.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un backbone DFlash de 5 capas Transformer con anchura oculta de 2304, igual que la del modelo objetivo. Incorpora convoluciones causales dentro de cada bloque y un selector de candidatos de rango 256 que elige entre los 16 tokens mas probables, con un tamano de bloque de decodificacion especulativa k = 8. Una sola instancia del drafter atiende todos los niveles de bucle r = 1, ..., R (R = 3 en el entrenamiento principal), lo que se consigue condicionando la entrada a la profundidad del bucle.

Las entradas de contexto de bucle provienen de cinco capas del objetivo por cada bucle (las entradas de las capas 0-based 2, 7, 12, 17 y 22 de 24). Al generar propuestas en el bucle r, el contexto combina caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en curso. El modelo usa los embeddings y la LM head congelados del checkpoint objetivo y solo aprende el embedding de mascara. Se entreno sobre rollouts de 13.000 prompts durante veinte epocas con tamano de bloque 8, muestreando las profundidades de entrenamiento r en {1, 2, 3} con probabilidades (0,5, 0,25, 0,25). La decodificacion es voraz por defecto, con opcion de muestreo (temperatura 0,6, top-p 0,95); la verificacion se realiza con el ultimo bucle, preservando la distribucion del objetivo.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa sobre el modelo objetivo TML-d24-varloop-research.
- Condicionamiento por profundidad de bucle: un unico drafter cubre r = 1, ..., R.
- Generalizacion a profundidades no vistas en entrenamiento: entrenado a R = 3, funciona a R = 4 y R = 5 sin reentrenamiento.
- Preservacion de la salida voraz y de la distribucion de muestreo del modelo objetivo gracias a la verificacion por ultimo bucle.
- No soporta tool calling, agentes ni capacidades multimodales por si mismo; hereda las del objetivo a traves de la verificacion.
- Capacidades multilingues: no disponibles (dependen del modelo objetivo).

## Casos de uso

- Aceleracion de inferencia en produccion para el modelo objetivo: desplegar el drafter junto a TML-d24-varloop-research reduce la latencia de decodificacion entre 3,1x y 4,4x segun la tarea, manteniendo la precision.
- Razonamiento matematico de alto volumen: en MATH-500 se alcanzan 377,7 tok/s frente a 92,8 del modo autorregresivo, adecuado para servicios que resuelven muchos problemas matematicos por minuto.
- Generacion de codigo en pipelines: en HumanEval+ se logra 407,9 tok/s (4,38x), lo que acelera tareas de autocompletado y generacion de tests en CI/CD.
- Servicio de preguntas y respuestas cientificas: en GPQA-Diamond se obtiene 3,12x de aceleracion, util para asistentes de investigacion con presupuesto de latencia ajustado.
- Despliegue con profundidades de bucle variables: como el drafter generaliza a R = 4 y R = 5, permite configurar el objetivo con mas bucles de razonamiento sin cambiar el drafter, manteniendo aceleraciones de 4,20x a 4,38x.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible frente a MTP (el drafter incluido en el checkpoint) usando el repositorio 2DSD.
- Investigacion en decodificacion especulativa para modelos con bucles: su diseno condicionado por profundidad es un caso de estudio para extender tecnicas de drafting a arquitecturas iterativas.

## Benchmarks y rendimiento

Throughput de decodificacion en tok/s de salida (aceleracion frente a autorregresivo), concurrencia 1, decodificacion voraz, R = 3, H100 NVL:

| Tarea | Autorregresivo | MTP | 2DSD |
|---|---:|---:|---:|
| GSM8K | 93,1 | 225,1 (2,42x) | 318,5 (3,42x) |
| MATH-500 | 92,8 | 243,7 (2,63x) | 377,7 (4,07x) |
| HumanEval+ | 93,0 | 298,5 (3,21x) | 407,9 (4,38x) |
| MBPP+ | 93,0 | 284,5 (3,06x) | 355,1 (3,82x) |
| AIME24/25 | 91,8 | 257,9 (2,81x) | 344,8 (3,76x) |
| GPQA-Diamond | 91,8 | 240,2 (2,62x) | 286,6 (3,12x) |
| OlympiadBench | 91,5 | 250,4 (2,74x) | 322,5 (3,52x) |
| Media | 92,5 | 257,2 (2,77x) | 344,7 (3,71x) |

Generalizacion del mismo drafter a R = 4 y R = 5:

| Tarea | Autorregresivo (R = 4) | 2DSD (R = 4) | Autorregresivo (R = 5) | 2DSD (R = 5) |
|---|---:|---:|---:|---:|
| GSM8K | 73,6 | 288,6 (3,92x) | 60,7 | 234,0 (3,86x) |
| MATH-500 | 73,3 | 356,3 (4,86x) | 60,5 | 283,0 (4,68x) |
| HumanEval+ | 73,4 | 364,2 (4,96x) | 60,5 | 263,4 (4,35x) |
| MBPP+ | 73,4 | 327,5 (4,46x) | 60,6 | 267,1 (4,41x) |
| AIME24/25 | 72,6 | 329,8 (4,54x) | 60,0 | 271,9 (4,54x) |
| GPQA-Diamond | 72,6 | 273,8 (3,77x) | 59,9 | 213,0 (3,55x) |
| OlympiadBench | 72,4 | 311,0 (4,30x) | 59,7 | 246,4 (4,13x) |
| Media | 73,0 | 321,6 (4,38x) | 60,3 | 254,1 (4,20x) |

Precision media (%) sobre las siete tareas, decodificacion voraz:

| Bucles | Autorregresivo | MTP | 2DSD |
|---|---:|---:|---:|
| R = 3 | 79,2 | 79,7 | 78,2 |
| R = 4 | 79,9 | – | 80,0 |
| R = 5 | 79,0 | – | 80,1 |

## Requisitos de hardware

- El drafter tiene 555,8 millones de parametros (repo de 1,1 GB en safetensors), por lo que su huella de memoria es pequena frente al modelo objetivo.
- Requiere cargar ademas el modelo objetivo TML-d24-varloop-research, que domina el consumo de VRAM; la VRAM total depende de la cuantizacion y del tamano del objetivo (no disponible en la informacion proporcionada).
- Los benchmarks se midieron en una GPU H100 NVL; no se documentan resultados en GPUs de consumo.
- Despliegue mediante el repositorio SqueezeAILab/2DSD con el script `scripts/generate.py` y las opciones `--model inkling-2-mini-varloop` y `--drafter`.
- El modo autorregresivo y MTP del objetivo se ejecutan en el motor oficial vLLM; 2DSD usa su propia implementacion con kernels distintos.
- Throughput medido: 344,7 tok/s de media a R = 3 y 321,6 tok/s a R = 4 en H100 NVL, con concurrencia 1.
- No se dispone de datos de latencia por peticion ni de throughput con concurrencia mayor que 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD DFlash-2 drafter (este) | 555,8 M | no disponible | Drafter especulativo condicionado por profundidad de bucle | Apache 2.0 | Hugging Face + repo 2DSD |
| MTP del checkpoint objetivo | no disponible | no disponible | Drafter especulativo incluido en el checkpoint, solo R = 3 | Apache 2.0 (heredada del objetivo) | Incluido en el checkpoint |
| Decodificacion autorregresiva | – | no disponible | Linea base sin drafting | – | Motor oficial vLLM |

El drafter 2DSD supera a MTP en todas las tareas medidas a R = 3 (media de 344,7 frente a 257,2 tok/s) y es el unico que generaliza a R = 4 y R = 5. La precision media a R = 3 es ligeramente inferior (78,2 frente a 79,2 autorregresivo y 79,7 MTP), diferencia atribuida a las distintas rutas de kernels de GPU.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona acoplado al objetivo TML-d24-varloop-research y al codigo del repositorio 2DSD.
- La precision a R = 3 es 1,0 punto inferior a la autorregresiva y 1,5 puntos inferior a MTP; a R = 4 y R = 5 la diferencia se invierte ligeramente a favor de 2DSD.
- El MTP incluido en el checkpoint solo soporta R = 3, por lo que no es una alternativa valida para profundidades mayores.
- Los resultados de throughput se midieron unicamente en H100 NVL con concurrencia 1 y decodificacion voraz; el rendimiento en otros entornos no esta documentado.
- El modelo se entreno sobre rollouts de 13.000 prompts; no se detalla la composicion del dataset ni posibles sesgos heredados del objetivo.
- Riesgo de alucinacion: el drafter no genera contenido final, pero las propuestas no verificadas podrian afectar a la eficiencia si la tasa de aceptacion cae en dominios fuera de distribucion.
- La licencia Apache 2.0 se aplica al drafter, que no incluye pesos del objetivo; el uso comercial del sistema completo depende de la licencia del modelo objetivo.
- Idiomas soportados y longitud de contexto no estan documentados para el drafter; dependen del objetivo.
- No se documentan tipos de cuantizacion compatibles ni requisitos minimos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter
- Modelo objetivo: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Repositorio de codigo: https://github.com/SqueezeAILab/2DSD
- Repositorio del proyecto (raiz): https://github.com/SqueezeAILab/2DSD
