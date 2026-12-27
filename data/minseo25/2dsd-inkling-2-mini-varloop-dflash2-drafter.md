# minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter

## Resumen

El modelo `minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter` es un drafter de decodificacion especulativa (draft model) de 555,8 millones de parametros, desarrollado por Minseo Kim y colaboradores en el marco del proyecto 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models). No es un modelo de proposito general, sino un componente auxiliar que acelera la inferencia del modelo objetivo `thinkingmachines/TML-d24-varloop-research` (la variante de bucle variable de Inkling 2 Mini) mediante decodificacion especulativa de doble dimension: profundidad de bucle y posicion de token.

Su relevancia radica en que los modelos con arquitecturas de bucle (looped language models) reevaluan capas internas varias veces por token, lo que encarece la decodificacion autoregresiva. Este drafter predice bloques de 8 tokens (k = 8) que el modelo objetivo verifica en su ultimo bucle, manteniendo exactamente la distribucion de muestreo del objetivo. Segun el autor, alcanza una aceleracion media de 3,71x (342,7 tok/s frente a 92,4 tok/s del motor oficial) en siete tareas de razonamiento, matematicas y codigo con R = 3 bucles en una H100 NVL, sin perdida apreciable de precision (78,2% frente a 79,2% medi­da media en las mismas siete tareas).

La arquitectura se apoya en el tag `qwen3` del repositorio y en un backbone DFlash-2 de 5 capas Transformer con anchura oculta 2304, identica a la del modelo objetivo, del que reutiliza los embeddings congelados y la cabeza LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone DFlash-2 de 5 capas, anchura oculta 2304, convoluciones causales intra-bloque y selector de candidatos de rango 256 y top-16) |
| Parametros totales | 555.830.528 (555,8 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors con precision original; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales del Hub: repositorio de 1,1 GB, 151 descargas, 0 likes, creado el 29 de noviembre de 2026 y actualizado el 26 de diciembre de 2026. El pipeline no esta especificado.

## Arquitectura y entrenamiento

El drafter implementa la propuesta de 2DSD (arXiv:2612.35772) para modelos de lenguaje con bucles iterativos. Su backbone DFlash-2 tiene 5 capas Transformer con anchura oculta 2304, igual que la del objetivo, e incorpora convoluciones causales dentro de cada bloque y un selector de candidatos de rango 256 que filtra los 16 tokens mas probables por posicion, con un tamano de bloque k = 8 tokens especulados de una vez. Un unico drafter sirve para profundidades de bucle r = 1, ..., R (con R = 3 en el ajuste principal).

La entrada de contexto de bucle combina caracteristicas de cinco capas del objetivo por cada iteracion (salidas de las capas 2, 7, 12, 17 y 22 de 24, con indexacion desde 0): al generar borradores en el bucle r, el contexto fusiona caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en curso. El drafter reutiliza los embeddings y la cabeza LM congelados del checkpoint objetivo y aprende un embedding de mascara propio.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante 20 epocas con tamano de bloque 8, muestreando las profundidades de entrenamiento r en {1, 2, 3} con probabilidades (0,5; 0,25; 0,25). No se documentan datos sobre el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion especulativa de borradores de 8 tokens por paso para el modelo objetivo `thinkingmachines/TML-d24-varloop-research`.
- Compatibilidad con multiples profundidades de bucle: entrenado a R = 3, funciona sin reentrenamiento para R = 4 y R = 5.
- Verificacion exacta: al verificar en el ultimo bucle, preserva las salidas greedy y la distribucion de muestreo del modelo objetivo (temperatura y top-p configurables).
- No es un modelo autonomo: no genera texto por si solo ni tiene capacidades de tool calling, agentes, vision o audio documentadas.
- No se documentan capacidades multilingues especificas.

## Casos de uso

- Servir modelos de razonamiento con bucles en produccion: usar el drafter para reducir la latencia de decodificacion de TML-d24-varloop-research en tareas como GSM8K, MATH-500 o AIME24/25, donde la decodificacion autoregresiva del modelo con bucles es el cuello de botella (91,5-93,1 tok/s frente a 286,6-407,9 tok/s con 2DSD).
- Generacion de codigo asistido de baja latencia: en tareas HumanEval+ y MBPP+, el drafter alcanza 407,9 y 355,1 tok/s (4,38x y 3,82x), adecuado para completar codigo en editores o pipelines de CI/CD donde la latencia por token domina la experiencia.
- Evaluacion de modelos de bucle variable en investigacion: permite barrer R = 3, 4 y 5 con un unico drafter, facilitando la comparacion entre precision y coste computacional en experimentos academicos.
- Inferencia greedy reproducible: cuando se requiere exactitud binaria respecto al objetivo (por ejemplo, para comparar resultados entre ejecuciones), la verificacion en el ultimo bucle garantiza la salida del modelo objetivo.
- Razonamiento matematico por lotes en pipelines internos: procesar grandes conjuntos de problemas tipo OlympiadBench o GPQA-Diamond con 3,52x y 3,12x de aceleracion respectivamente, amortizando coste de GPU.
- Prototipado de decodificacion especulativa para arquitecturas con bucles: el modelo sirve como caso de estudio reproducible (13.000 prompts, 20 epocas, k = 8) para desarrolladores que quieran adaptar 2DSD a otros modelos objetivo.

## Benchmarks y rendimiento

Rendimiento en tok/s de salida (aceleracion frente a autoregresivo) con concurrencia 1, decodificacion greedy, R = 3, GPU H100 NVL y respuestas repetitivas filtradas:

| Tarea | Autoregresivo (motor oficial) | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| GSM8K | 93,1 | 225,1 (2,42x) | 318,5 (3,42x) |
| MATH-500 | 92,8 | 243,7 (2,63x) | 377,7 (4,07x) |
| HumanEval+ | 93,0 | 298,5 (3,21x) | 407,9 (4,38x) |
| MBPP+ | 93,0 | 284,5 (3,06x) | 355,1 (3,82x) |
| AIME24/25 | 91,8 | 257,9 (2,81x) | 344,8 (3,76x) |
| GPQA-Diamond | 91,8 | 240,2 (2,62x) | 286,6 (3,12x) |
| OlympiadBench | 91,5 | 250,4 (2,74x) | 322,5 (3,52x) |
| Media (media geometrica) | 92,4 | 256,1 (2,77x) | 342,7 (3,71x) |

Con R = 4 y R = 5 (sin reentrenar el drafter):

| Tarea | Autoregresivo (R = 4) | 2DSD (R = 4) | Autoregresivo (R = 5) | 2DSD (R = 5) |
|---|---:|---:|---:|---:|
| GSM8K | 73,6 | 288,6 (3,92x) | 60,7 | 234,0 (3,86x) |
| MATH-500 | 73,3 | 356,3 (4,86x) | 60,5 | 283,0 (4,68x) |
| HumanEval+ | 73,4 | 364,2 (4,96x) | 60,5 | 263,4 (4,35x) |
| MBPP+ | 73,4 | 327,5 (4,46x) | 60,6 | 267,1 (4,41x) |
| AIME24/25 | 72,6 | 329,8 (4,54x) | 60,0 | 271,9 (4,54x) |
| GPQA-Diamond | 72,6 | 273,8 (3,77x) | 59,9 | 213,0 (3,55x) |
| OlympiadBench | 72,4 | 311,0 (4,30x) | 59,7 | 246,4 (4,13x) |
| Media | 73,0 | 320,1 (4,38x) | 60,3 | 253,1 (4,20x) |

Precision media (%) sobre las siete tareas, decodificacion greedy:

| Bucles | Autoregresivo (motor oficial) | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| R = 3 | 79,2 | 79,7 | 78,2 |
| R = 4 | 79,9 | – | 80,0 |
| R = 5 | 79,0 | – | 80,1 |

Las pequenas diferencias con el motor oficial se atribuyen a las diferentes rutas de kernels de GPU empleadas por 2DSD.

## Requisitos de hardware

- VRAM del drafter: no disponible de forma explicita. Con 555,8 M de parametros en precision FP16/BF16, los pesos ocupan aproximadamente 1,1 GB (coherente con el tamano del repositorio), a lo que hay que sumar activaciones y cache KV del modelo objetivo.
- El modelo objetivo TML-d24-varloop-research y las memorias de estado del 2DSD determinan el grueso del requisito de VRAM; no se publican cifras concretas.
- Hardware de referencia de los benchmarks: NVIDIA H100 NVL (80 GB), concurrencia 1.
- Cabe en GPU de consumo en lo relativo al drafter, pero la viabilidad conjunta depende del modelo objetivo, cuyos requisitos no se documentan.
- Despliegue: repositorio `SqueezeAILab/2DSD` con el script `scripts/generate.py` (opciones `--model inkling-2-mini-varloop --drafter minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter`). El autoregresivo y MTP de referencia usan la imagen oficial de vLLM publicada para Inkling 2. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 342,7 tok/s de media con R = 3 en H100 NVL (3,71x frente a 92,4 tok/s); hasta 407,9 tok/s en HumanEval+.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (media 7 tareas, tok/s) | Licencia |
|---|---|---:|---|---|---:|
| Este drafter (2DSD DFlash-2, R = 3) | Drafter especulativo | 555,8 M | No disponible | 342,7 (3,71x) | Apache 2.0 |
| MTP oficial de Inkling 2 (R = 3) | Drafter especulativo | No disponible | No disponible | 256,1 (2,77x) | No disponible (ligado al checkpoint objetivo) |
| Autoregresivo oficial de Inkling 2 (R = 3) | Motor sin especulacion | Objetivo + drafter no aplica | No disponible | 92,4 (1,00x) | No disponible |

Comparativa adicional: frente al MTP incluido en el checkpoint, este drafter mejora el throughput medio un 33,8% (342,7 frente a 256,1 tok/s) y mantiene compatibilidad con R = 4 y R = 5, mientras que el MTP oficial solo admite R = 3. La precision media es 0,5 puntos inferior en R = 3 (78,2 frente a 79,7) y equivalente en R = 4 y R = 5.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona emparejado con `thinkingmachines/TML-d24-varloop-research` y el motor 2DSD; no puede usarse como generador independiente ni con otros targets.
- No se han documentado sesgos, composicion del dataset de entrenamiento (13.000 prompts sin detallar origen) ni evaluaciones multilingues.
- Riesgo de alucinacion: al heredar la salida del modelo objetivo, cualquier alucinacion del objetivo se conserva; el drafter no la mitiga.
- Precisión: en R = 3 se observa una caida media de 1,0 punto porcentual (78,2 frente a 79,2) atribuida a diferencias en kernels de GPU, no a errores de verificacion.
- Restricciones de licencia: Apache 2.0, la misma que TML-d24-varloop-research; no se incluyen pesos del objetivo en el repositorio, por lo que el usuario debe obtener el objetivo por separado bajo su propia licencia.
- Rendimiento medido solo con concurrencia 1 en H100 NVL y decodificacion greedy; no hay datos de concurrencia alta, precision reducida o hardware consumer.
- El drafter depende de los embeddings y la cabeza LM del objetivo congelados; los cambios de version del checkpoint objetivo pueden invalidar su uso.
- Longitud de contexto, tipos de cuantizacion e idiomas no estan especificados; conviene tratar cualquier despliegue fuera del repositorio 2DSD como no soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio de codigo 2DSD: https://github.com/SqueezeAILab/2DSD
- Paper 2DSD (PDF): https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- arXiv: https://arxiv.org/abs/2612.35772
