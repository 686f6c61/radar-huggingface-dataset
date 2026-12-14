# minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash-drafter

## Resumen

El modelo `minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash-drafter` es un draft model (drafter) de decodificacion especulativa disenado para acelerar la inferencia de `Ouro-1.4B-Thinking` con comparticion de KV del ultimo bucle (W = 64). Lo desarrolla el autor de Hugging Face `minseo25` en el marco del proyecto de investigacion 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models), asociado al laboratorio SqueezeAILab. Su proposito es servir como modelo auxiliar que propone multiples tokens por paso para que el modelo objetivo los verifique en paralelo, reduciendo la latencia de generacion sin alterar la distribucion de salida.

El drafter tiene 378.561.792 parametros y una arquitectura Transformer de 5 capas con la anchura oculta del objetivo (2048) y tamano de bloque k = 16. Un unico drafter sirve para todos los niveles de bucle r = 1, ..., R (con R = 4). Es relevante porque los modelos con bucles (looped language models) como Ouro presentan un coste de inferencia elevado al repetir el paso por la red varias veces; la decodificacion especulativa bidimensional de 2DSD logra aceleraciones de entre 4,5x y 9,2x segun la tarea, manteniendo las salidas greedy del modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (drafter DFlash de 5 capas, anchura oculta 2048, tamano de bloque k = 16) |
| Parametros totales | 378.561.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un Transformer de 5 capas que reutiliza las embeddings congeladas y la LM head del modelo objetivo `Ouro-1.4B-Thinking` (con comparticion de KV del ultimo bucle, W = 64), mientras que la embedding de mascara es aprendida. Recibe como entrada contextos de bucle procedentes de cinco capas del objetivo por cada bucle (indices 0-based 1, 6, 11, 16 y 21 de 24): al hacer drafting en el bucle r, el contexto combina caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en vuelo. Un unico drafter cubre todos los niveles de bucle r = 1, ..., R (R = 4).

El entrenamiento se realizo sobre rollouts de 13.000 prompts durante seis epocas con tamano de bloque 16, muestreando las profundidades de entrenamiento r en {1, 2, 3, 4} con probabilidades (0,5, 0,125, 0,125, 0,25). La verificacion en 2DSD se hace con el ultimo bucle, por lo que se preservan las salidas greedy y la distribucion de muestreo del modelo objetivo.

## Capacidades

- Generacion especulativa de tokens (drafting) para el modelo objetivo Ouro-1.4B-Thinking con comparticion de KV.
- Propuesta de bloques de hasta k = 16 tokens por paso de verificacion.
- Funcionamiento con un unico drafter para todos los niveles de bucle r = 1 a 4.
- Decodificacion greedy por defecto; soporta muestreo con temperatura y top-p (por ejemplo `--temperature 0.6 --top-p 0.95`).
- Preserva la distribucion de salida del modelo objetivo gracias a la verificacion con el ultimo bucle.
- No es un modelo de proposito general: no genera texto de forma autonoma, sino que acelera la inferencia del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion para Ouro-1.4B-Thinking: integrar el drafter mediante el repositorio 2DSD para reducir la latencia de generacion en tareas de razonamiento, con aceleraciones medidas de 4,5x a 9,2x segun la tarea.
- Servicio de generacion de codigo de baja latencia: en tareas como HumanEval+ y MBPP+ el sistema alcanza 854,4 y 1117,0 tokens/s respectivamente en H100 NVL, lo que resulta adecuado para asistentes de codigo interactivos.
- Razonamiento matematico en tiempo real: en MATH-500 y AIME24/25 se obtienen 665,7 y 665,3 tokens/s, permitiendo respuestas de cadenas de razonamiento largas con menor tiempo de espera.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: usar el drafter como referencia reproducible en experimentos de investigacion sobre decodificacion especulativa bidimensional en modelos con bucles.
- Despliegue en entornos con GPU de gama alta: el par objetivo + drafter cabe en una H100 NVL con concurrencia 1 y decodificacion greedy, escenario en el que se midieron los rendimientos publicados.
- Generacion con muestreo controlado: usar `--temperature 0.6 --top-p 0.95` para tareas creativas o diversas manteniendo la distribucion del objetivo gracias a la verificacion con el ultimo bucle.

## Benchmarks y rendimiento

Rendimiento de decodificacion en tokens de salida por segundo (aceleracion frente a autoregresivo), con respuestas repetitivas filtradas, concurrencia 1, decodificacion greedy, R = 4 y GPU H100 NVL. El modo autoregresivo corresponde al modelo base Ouro-1.4B-Thinking (KV por bucle) en vLLM; 2DSD ejecuta el objetivo con KV compartida con r1 = 1 y r2 = 2.

| Tarea | Autoregresivo (tok/s) | 2DSD (tok/s) | Aceleracion |
|---|---:|---:|---:|
| GSM8K | 127,0 | 573,3 | 4,52x |
| MATH-500 | 120,0 | 665,7 | 5,55x |
| HumanEval+ | 125,1 | 854,4 | 6,83x |
| MBPP+ | 121,7 | 1117,0 | 9,18x |
| AIME24/25 | 99,2 | 665,3 | 6,71x |
| GPQA-Diamond | 110,3 | 607,7 | 5,51x |
| OlympiadBench | 108,0 | 772,9 | 7,16x |
| Media (media geometrica) | 115,5 | 733,1 | 6,35x |

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K, etc.) del drafter en la informacion disponible; los datos anteriores miden exclusivamente throughput de decodificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo del drafter ocupa 0,8 GB en safetensors (378,5 M de parametros), por lo que en precision completa ronda 1,5 GB; debe sumarse la memoria del modelo objetivo Ouro-1.4B-Thinking con KV compartida.
- GPU recomendadas: los rendimientos publicados se midieron en una H100 NVL con concurrencia 1; no se han publicado datos para otras GPU.
- Cabe en GPU de consumo: no disponible (no se han publicado mediciones en RTX 4090 u otras GPU de consumo).
- Opciones de despliegue: el drafter se ejecuta con el repositorio SqueezeAILab/2DSD mediante `--model ouro-1.4b-thinking --drafter-type dflash`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 115,5 tok/s en autoregresivo frente a 733,1 tok/s con 2DSD (media geometrica en siete tareas, H100 NVL, greedy, R = 4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2dsd-ouro-1.4b-thinking-shared-kv-dflash-drafter (este) | 378,5 M | no disponible | 733,1 tok/s de media con 2DSD (6,35x) | Apache 2.0 | Hugging Face (90 descargas) |
| 2dsd-ouro-1.4b-thinking-shared-kv-dflash2-drafter | no disponible | no disponible | no disponible | no disponible | Hugging Face (drafter mas reciente del mismo objetivo) |
| Ouro-1.4B-Thinking (modelo objetivo) | 1,4 B (segun nombre) | no disponible | 115,5 tok/s autoregresivo en H100 NVL | Apache 2.0 | Hugging Face (ByteDance/Ouro-1.4B-Thinking) |

No se dispone de datos de otros drafters comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como drafter del objetivo Ouro-1.4B-Thinking con comparticion de KV del ultimo bucle (W = 64); no puede usarse para generacion directa.
- Requiere el repositorio 2DSD para su ejecucion; no se documenta integracion con frameworks de inferencia habituales como vLLM, llama.cpp u Ollama.
- Los rendimientos publicados se midieron unicamente en H100 NVL con concurrencia 1 y decodificacion greedy; el comportamiento en otros escenarios (mayor concurrencia, otras GPU, muestreo) no esta documentado.
- Depende de la LM head y las embeddings del modelo objetivo, por lo que hereda las limitaciones y sesgos de Ouro-1.4B-Thinking.
- El drafter se entreno con rollouts de 13.000 prompts y profundidades de bucle muestreadas de forma no uniforme (0,5 para r = 1), lo que puede afectar al rendimiento en profundidades poco representadas durante el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de Ouro-1.4B-Thinking y se entreno con salidas del objetivo; conviene revisar las condiciones del modelo base.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni cuantizaciones disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash-drafter
- Modelo base: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-shared-kv
- Drafter DFlash-2 del mismo objetivo: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-shared-kv-dflash2-drafter
- Repositorio de codigo: https://github.com/SqueezeAILab/2DSD
- Paper: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Modelo objetivo original: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
