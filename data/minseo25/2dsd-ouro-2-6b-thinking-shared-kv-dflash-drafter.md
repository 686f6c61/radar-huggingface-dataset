# minseo25/2dsd-ouro-2.6b-thinking-shared-kv-dflash-drafter

## Resumen

El modelo `2dsd-ouro-2.6b-thinking-shared-kv-dflash-drafter` es un drafter (modelo borrador) para decodificacion especulativa en dos dimensiones (2DSD) asociado al modelo objetivo Ouro-2.6B-Thinking con comparticion de KV en el ultimo bucle. Lo publica el usuario `minseo25` como parte del proyecto SqueezeAILab/2DSD, orientado a acelerar la inferencia de modelos de lenguaje con arquitectura de bucles (looped language models).

El drafter no es un modelo generativo autonomo: es un componente auxiliar que propone tokens candidatos que el modelo objetivo verifica, reduciendo el numero de pasos autorregresivos. Con 378.561.792 parametros y 0.8 GB de repo, esta disenado para combinarse con el target `minseo25/2dsd-ouro-2.6b-thinking-shared-kv` y ofrece, segun la model card, una aceleracion media geometrica de 8,45x en throughput de decodificacion sobre siete tareas de razonamiento y codigo en una H100 NVL.

Su relevancia radica en que la decodificacion especulativa es una de las tecnicas practicas mas efectivas para reducir latencia en produccion, y este drafter cubre todos los niveles de bucle del target (r = 1..4) con un unico modelo, lo que simplifica el despliegue frente a esquemas que requieren un drafter por profundidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 5 capas y ancho oculto 2048 (drafter DFlash; el target es un modelo con bucles) |
| Parametros totales | 378.561.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter DFlash consta de 5 capas Transformer con el ancho oculto del target (2048) y un tamano de bloque k = 16. Un unico drafter sirve para todas las profundidades de bucle r = 1, ..., R con R = 4. Como entradas de contexto de bucle utiliza caracteristicas de cinco capas del target por bucle (indices 0-based 1, 12, 23, 34 y 45 de 48): al redactar en el bucle r, el contexto combina caracteristicas del bucle R de los tokens confirmados con caracteristicas del bucle r de los tokens en vuelo. Reutiliza los embeddings congelados y la LM head del target, mientras que el embedding de mascara es aprendido.

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas con tamano de bloque 16, muestreando las profundidades de entrenamiento r en {1, 2, 3, 4} con probabilidades (0.5, 0.125, 0.125, 0.25). El modelo se deriva de Ouro-2.6B-Thinking de ByteDance y se entrena sobre las salidas del target, ademas de incluir una copia de su LM head. La decodificacion es greedy por defecto y admite muestreo con `--temperature 0.6 --top-p 0.95`; 2DSD verifica con el ultimo bucle, por lo que conserva las salidas greedy y la distribucion de muestreo del target.

## Capacidades

- Decodificacion especulativa en dos dimensiones para modelos con bucles: propone bloques de hasta 16 tokens candidatos que el target verifica.
- Cobertura de los cuatro niveles de bucle del target (R = 4) con un unico drafter.
- Preservacion de la distribucion de salida del target (greedy y muestreo).
- Soporte de contexto de bucle mediante caracteristicas de cinco capas del target.
- No es un modelo generativo autonomo: no realiza generacion de texto, codigo, matematicas, vision ni tool calling por si mismo.
- Capacidades multilingues: no disponible (dependen del target).

## Casos de uso

- Aceleracion de inferencia en produccion: integrar el drafter con el target compartido mediante el repositorio 2DSD para reducir la latencia de decodificacion en tareas de razonamiento y codigo, aprovechando la aceleracion media de 8,45x reportada.
- Servicio de pregunta-respuesta matematica: usar el par drafter-target en pipelines que responden consultas de GSM8K, MATH-500 o AIME, donde la model card reporta entre 6,36x y 9,64x de speedup.
- Generacion de codigo asistida: desplegar el par en entornos de autocompletado o generacion de funciones, con speedups de 8,15x en HumanEval+ y 10,20x en MBPP+.
- Evaluacion de razonamiento cientifico: emplear el par en tareas tipo GPQA-Diamond (8,32x) u OlympiadBench (9,49x) donde se requiere alta velocidad de decodificacion sin perder fidelidad al target.
- Investigacion en decodificacion especulativa: usar este drafter como referencia reproducible para comparar esquemas DFlash frente a DFlash-2 (el repositorio incluye ambos) en condiciones controladas.
- Despliegue con concurrencia baja: escenarios de concurrency 1 y decodificacion greedy, que son las condiciones bajo las que se midieron los resultados de throughput en H100 NVL.

## Benchmarks y rendimiento

La model card reporta throughput de decodificacion en tokens de salida por segundo (speedup frente a autorregresivo), con respuestas repetitivas filtradas, media geometrica sobre siete tareas, concurrencia 1, decodificacion greedy, R = 4 y GPU H100 NVL. El baseline autorregresivo es el modelo base Ouro-2.6B-Thinking (KV por bucle) en vLLM; 2DSD ejecuta el target con KV compartida con r1 = 1 y r2 = 2.

| Tarea | Autorregresivo (tok/s) | 2DSD (tok/s) | Speedup |
|---|---:|---:|---:|
| GSM8K | 64,3 | 409,2 | 6,36x |
| MATH-500 | 60,6 | 462,1 | 7,62x |
| HumanEval+ | 63,6 | 518,6 | 8,15x |
| MBPP+ | 62,7 | 639,9 | 10,20x |
| AIME24/25 | 49,7 | 479,0 | 9,64x |
| GPQA-Diamond | 52,6 | 437,6 | 8,32x |
| OlympiadBench | 53,5 | 507,8 | 9,49x |
| Media | 57,9 | 488,9 | 8,45x |

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K) para el drafter en la informacion disponible; las cifras anteriores miden exclusivamente throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 0,8 GB en safetensors y el drafter tiene 378,5 M de parametros, por lo que su huella en precision completa es del orden de 0,8 GB, a lo que hay que sumar la del target Ouro-2.6B-Thinking.
- GPU recomendadas: H100 NVL es la GPU usada en las mediciones de la model card.
- Cabe en GPU consumer: no disponible (no se reportan pruebas en RTX 4090 u otras).
- Opciones de despliegue: repositorio SqueezeAILab/2DSD con `scripts/generate.py`, seleccionando `--model ouro-2.6b-thinking --drafter-type dflash`; el baseline autorregresivo se ejecuta en vLLM.
- Latencia y throughput estimados: 488,9 tok/s de media geometrica en H100 NVL con concurrencia 1 y decodificacion greedy (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2dsd-ouro-2.6b-thinking-shared-kv-dflash-drafter | 378,5 M | no disponible | 8,45x speedup medio en H100 NVL | Apache 2.0 | Hugging Face (67 descargas) |
| 2dsd-ouro-2.6b-thinking-shared-kv-dflash2-drafter | no disponible | no disponible | no disponible | no disponible | Hugging Face (drafter DFlash-2 del mismo target) |
| Ouro-2.6B-Thinking (ByteDance) | 2,6 B (segun nombre) | no disponible | baseline autorregresivo (57,9 tok/s medio en la tabla) | Apache 2.0 | Hugging Face |

El drafter DFlash-2 es la alternativa mas directa del mismo proyecto y target; la model card indica que el repositorio usa DFlash-2 por defecto si no se especifica `--drafter-type dflash`. No se dispone de datos comparativos de parametros, contexto o rendimiento para DFlash-2 en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona acoplado al target `minseo25/2dsd-ouro-2.6b-thinking-shared-kv` y al codigo del repositorio 2DSD.
- Las mediciones de throughput se realizaron unicamente en H100 NVL con concurrencia 1 y decodificacion greedy; el rendimiento en otros entornos no esta verificado.
- La model card filtra respuestas repetitivas en las mediciones, lo que puede inflar el speedup frente a cargas reales con salidas repetitivas.
- Al derivarse de Ouro-2.6B-Thinking, hereda sus sesgos y riesgos de alucinacion (no detallados en la informacion disponible).
- Idiomas soportados y longitud de contexto no disponibles; dependen del target.
- Licencia Apache 2.0: permite uso comercial, pero el modelo incluye una copia de la LM head del target y se entrena sobre sus salidas, por lo que conviene revisar tambien los terminos del modelo base.
- El modelo tiene 0 likes y 67 descargas en el momento de la consulta; es un artefacto de investigacion con poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-shared-kv-dflash-drafter
- Modelo base: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-shared-kv
- Drafter DFlash-2: https://huggingface.co/minseo25/2dsd-ouro-2.6b-thinking-shared-kv-dflash2-drafter
- Repositorio de codigo: https://github.com/SqueezeAILab/2DSD
- Paper: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Modelo original Ouro-2.6B-Thinking: https://huggingface.co/ByteDance/Ouro-2.6B-Thinking
