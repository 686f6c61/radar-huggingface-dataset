# minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter

## Resumen

El modelo `minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter` es un drafter de decodificacion especulativa entrenado para el modelo objetivo `thinkingmachines/TML-d24-varloop-research`, la variante de bucle variable de Inkling 2 Mini. Lo desarrolla el autor de Hugging Face minseo25 en el contexto del proyecto 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models) de SqueezeAILab, y su funcion es acelerar la generacion de texto del modelo objetivo mediante decodificacion especulativa en dos dimensiones.

El drafter cuenta con 555.830.528 parametros y un backbone DFlash de 5 capas Transformer con ancho oculto de 2304, convoluciones causales dentro de bloque y un selector de candidatos (rango 256, top 16 tokens) con tamano de bloque k = 8. Un unico drafter sirve para todas las profundidades de bucle r = 1, ..., R, con R = 3 durante el entrenamiento. La relevancia actual radica en que la decodificacion especulativa es una de las tecnicas mas efectivas para reducir la latencia de inferencia de modelos grandes, y este drafter logra aceleraciones de hasta 3,71x de media sobre el motor autoregresivo oficial en H100 NVL.

El modelo se distribuye bajo licencia Apache 2.0, no incluye pesos del modelo objetivo y se integra mediante el repositorio 2DSD de SqueezeAILab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash: backbone de 5 capas Transformer con ancho oculto 2304, convoluciones causales dentro de bloque y selector de candidatos (rango 256, top 16 tokens) |
| Parametros totales | 555.830.528 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter sigue la arquitectura DFlash-2: un backbone de 5 capas Transformer con el mismo ancho oculto que el modelo objetivo (2304), convoluciones causales dentro del bloque y un selector de candidatos de rango 256 que elige los 16 tokens mas probables, con tamano de bloque k = 8. Utiliza las embeddings y la LM head congeladas del modelo objetivo, leidas desde su checkpoint, mientras que la embedding de mascara es aprendida.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante veinte epocas con tamano de bloque 8, muestreando profundidades de entrenamiento r en {1, 2, 3} con probabilidades (0,5, 0,25, 0,25). Las entradas de contexto de bucle provienen de cinco capas del objetivo por bucle (las entradas de las capas 2, 7, 12, 17 y 22 de 24, con indexacion desde 0): al hacer drafting en el bucle r, el contexto combina caracteristicas del bucle R de los tokens confirmados con caracteristicas del bucle r de los tokens en vuelo. Un unico drafter sirve para todas las profundidades r = 1, ..., R con R = 3.

## Capacidades

- Decodificacion especulativa para el modelo objetivo `thinkingmachines/TML-d24-varloop-research` con R = 3, R = 4 y R = 5 bucles sin reentrenamiento.
- Generacion de borradores de tokens con tamano de bloque k = 8, verificados contra el modelo objetivo en el ultimo bucle.
- Preserva las salidas greedy y la distribucion de muestreo del modelo objetivo, ya que 2DSD verifica con el ultimo bucle.
- Soporte de decodificacion greedy por defecto y muestreo con temperatura y top-p (por ejemplo, `--temperature 0.6 --top-p 0.95`).
- Integracion con el repositorio 2DSD de SqueezeAILab mediante el flag `--drafter` y el modelo `--model inkling-2-mini-varloop`.
- No es un modelo de proposito general: no genera texto de forma autonoma ni soporta tool calling, agentes o capacidades multilingues propias.

## Casos de uso

- Aceleracion de inferencia en produccion para el modelo objetivo: el drafter se integra en el motor 2DSD para reducir la latencia de generacion en tareas de razonamiento y codigo, logrando una media de 3,71x de speedup sobre el motor autoregresivo oficial con R = 3.
- Servicio de matematicas y razonamiento con baja latencia: en tareas como GSM8K, MATH-500 o AIME24/25, el drafter alcanza entre 3,42x y 4,07x de aceleracion, adecuado para aplicaciones interactivas donde el tiempo de respuesta es critico.
- Generacion de codigo asistida: en HumanEval+ y MBPP+, las aceleraciones de 4,38x y 3,82x respectivamente permiten integrar el modelo objetivo en asistentes de codigo o pipelines de CI/CD con requisitos de latencia estrictos.
- Despliegue con presupuesto de computo ajustado: al servir el drafter para R = 3, 4 y 5 sin reentrenamiento, un unico checkpoint acelera el modelo objetivo en configuraciones de distinto numero de bucles, simplificando el mantenimiento de infraestructura.
- Evaluacion de tecnicas de decodificacion especulativa: investigadores pueden reproducir los experimentos del paper 2DSD comparando el drafter DFlash-2 con el drafter MTP incluido en el checkpoint oficial.
- Benchmarking de motores de inferencia: el drafter permite medir el rendimiento de 2DSD frente a vLLM en las siete tareas del paper (GSM8K, MATH-500, HumanEval+, MBPP+, AIME24/25, GPQA-Diamond y OlympiadBench) bajo condiciones controladas.

## Benchmarks y rendimiento

Throughput de decodificacion en tokens de salida por segundo (speedup frente a autoregresivo), con respuestas repetitivas filtradas, concurrencia 1, decodificacion greedy, R = 3, H100 NVL:

| Tarea | Autoregresivo (motor oficial) | MTP (motor oficial) | 2DSD |
|---|---:|---:|---:|
| GSM8K | 93,1 | 225,1 (2,42x) | 318,5 (3,42x) |
| MATH-500 | 92,8 | 243,7 (2,63x) | 377,7 (4,07x) |
| HumanEval+ | 93,0 | 298,5 (3,21x) | 407,9 (4,38x) |
| MBPP+ | 93,0 | 284,5 (3,06x) | 355,1 (3,82x) |
| AIME24/25 | 91,8 | 257,9 (2,81x) | 344,8 (3,76x) |
| GPQA-Diamond | 91,8 | 240,2 (2,62x) | 286,6 (3,12x) |
| OlympiadBench | 91,5 | 250,4 (2,74x) | 322,5 (3,52x) |
| Media | 92,4 | 256,1 (2,77x) | 342,7 (3,71x) |

El mismo drafter, entrenado con R = 3, tambien funciona con R = 4 y R = 5 sin reentrenamiento:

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

Las pequenas diferencias respecto al motor oficial provienen de las distintas rutas de kernels GPU que utiliza 2DSD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el drafter pesa 555,8 millones de parametros (repo de 1,1 GB en safetensors) y debe ejecutarse junto al modelo objetivo, cuyo requisito de VRAM no se detalla en la informacion disponible.
- GPU recomendadas: el rendimiento publicado se midio en H100 NVL; no se han publicado mediciones en otras GPU.
- Cabe en GPU de consumo: no disponible; el modelo objetivo es el que condiciona el requisito de memoria.
- Opciones de despliegue: exclusivamente mediante el repositorio 2DSD de SqueezeAILab (`scripts/inkling-python scripts/generate.py --model inkling-2-mini-varloop --drafter minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter`). No hay soporte indicado para vLLM, llama.cpp, Ollama o TGI con este drafter.
- Latencia y throughput estimados: 342,7 tok/s de media con R = 3, 320,1 tok/s con R = 4 y 253,1 tok/s con R = 5 en H100 NVL, concurrencia 1 y decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput medio (R = 3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD DFlash-2 drafter (este modelo) | 555,8 M | no disponible | 342,7 tok/s (3,71x) | Apache 2.0 | Hugging Face + repo 2DSD |
| MTP drafter oficial de Inkling 2 | no disponible | no disponible | 256,1 tok/s (2,77x) | Apache 2.0 (heredada del objetivo) | incluido en el checkpoint oficial, motor vLLM |
| Decodificacion autoregresiva (motor oficial vLLM) | no disponible | no disponible | 92,4 tok/s (1x) | Apache 2.0 | motor vLLM oficial de Inkling 2 |

El drafter DFlash-2 supera al MTP oficial en todas las tareas con R = 3 (342,7 frente a 256,1 tok/s de media) y es el unico que soporta R = 4 y R = 5, mientras que el MTP incluido solo admite R = 3. La precision media es ligeramente inferior con 2DSD en R = 3 (78,2 frente a 79,7 del MTP), pero superior en R = 4 y R = 5.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter del modelo objetivo `thinkingmachines/TML-d24-varloop-research` y no genera texto por si mismo.
- Dependencia de infraestructura: requiere el repositorio 2DSD y sus scripts; no hay integracion documentada con motores estandar como vLLM, llama.cpp u Ollama.
- Precision ligeramente inferior en R = 3: 78,2 % frente a 79,2 % del autoregresivo y 79,7 % del MTP, atribuida a las distintas rutas de kernels GPU.
- El drafter MTP oficial solo soporta R = 3, por lo que las comparativas en R = 4 y R = 5 no tienen contraparte MTP.
- Sesgos conocidos: no disponibles; al heredar las embeddings y la LM head del modelo objetivo, cualquier sesgo de este se traslada al drafter.
- Riesgo de alucinacion: no disponible de forma especifica; la verificacion con el ultimo bucle de 2DSD preserva las salidas greedy y la distribucion de muestreo del objetivo.
- Restricciones de licencia: Apache 2.0, compatible con uso comercial, pero el modelo no incluye pesos del objetivo y su uso requiere obtener el checkpoint objetivo por separado.
- Idiomas soportados: no disponibles en los metadatos del Hub.
- Longitud de contexto: no disponible.
- Datos de entrenamiento: 13.000 prompts con rollouts durante veinte epocas; no se detalla la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-inkling-2-mini-varloop-dflash2-drafter
- Modelo objetivo: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Repositorio de codigo 2DSD: https://github.com/SqueezeAILab/2DSD
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
