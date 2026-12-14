# minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash2-drafter

## Resumen

El modelo `2dsd-nanbeige4.2-3b-shared-kv-dflash2-drafter` es un modelo borrador (drafter) de decodificacion especulativa desarrollado por Minseo Kim y colaboradores en el contexto del proyecto 2DSD (Two-Dimensional Speculative Decoding for Looped Language Models), vinculado a SqueezeAILab. No es un modelo generativo autonomo: es un componente auxiliar que acelera la inferencia del modelo objetivo Nanbeige4.2-3B cuando este opera con comparticion de KV entre bucles (W = 64). Su funcion es proponer tokens candidatos que el modelo objetivo verifica, reduciendo el coste de la generacion autoregresiva.

La arquitectura DFlash-2 combina un backbone de 5 capas Transformer con la anchura oculta del objetivo (3072), convoluciones causales dentro de bloque y un selector de candidatos (rango 256, top 16 tokens) con tamano de bloque k = 16. Un unico drafter sirve para todas las profundidades de bucle r = 1, ..., R con R = 2. El modelo reutiliza los embeddings congelados y la LM head del modelo objetivo, y solo aprende el mask embedding.

Es relevante porque la decodificacion especulativa es una de las tecnicas mas extendidas para reducir latencia en produccion, y este drafter esta especializado en modelos con bucles de razonamiento (looped language models), un regimen donde los drafters convencionales rinden peor. El autor reporta una aceleracion media de 2,58x en throughput de decodificacion sobre H100 NVL, con un maximo de 3,05x en MATH-500.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2: 5 capas Transformer con anchura 3072, convoluciones causales intra-bloque y selector de candidatos (rango 256, top 16) |
| Parametros totales | 1.382.839.552 (~1,38 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo objetivo | minseo25/2dsd-nanbeige4.2-3b-shared-kv (Nanbeige4.2-3B con comparticion de KV del ultimo bucle, W = 64) |
| Tamano de bloque (k) | 16 |
| Profundidades de bucle soportadas | R = 2 (r en {1, 2}) |
| Capas del objetivo usadas como contexto | 5 (indices 0-based 1, 6, 10, 14 y 19 de 22) |
| Tamano del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

El drafter es un modelo DFlash-2 con un backbone de 5 capas Transformer que iguala la anchura oculta del modelo objetivo (3072). Incorpora convoluciones causales dentro de cada bloque y un selector de candidatos de rango 256 que elige los 16 tokens mas probables por bloque de 16 posiciones. Una sola instancia del drafter sirve para todas las profundidades de bucle del objetivo (r = 1, ..., R con R = 2), lo que evita mantener un drafter distinto por profundidad.

Las entradas de contexto de bucle se construyen a partir de cinco capas del objetivo por bucle (indices 1, 6, 10, 14 y 19 de 22): al generar en el bucle r, el contexto combina caracteristicas del bucle R de los tokens ya confirmados con caracteristicas del bucle r de los tokens en vuelo. El modelo reutiliza los embeddings congelados y la LM head del objetivo, y solo el mask embedding es aprendido. El entrenamiento se realizo sobre rollouts de 13.000 prompts durante veinte epocas con tamano de bloque 16, muestreando uniformemente profundidades r en {1, 2}. La verificacion se hace con el ultimo bucle, de modo que se preservan las salidas greedy y la distribucion de muestreo del objetivo.

## Capacidades

- Generacion especulativa de tokens candidatos para el modelo objetivo Nanbeige4.2-3B con comparticion de KV; no genera texto de forma autonoma.
- Aceleracion de decodificacion en regimen greedy y en muestreo (temperatura 0,6 y top-p 0,95 en el ejemplo de la model card).
- Soporte de multiples profundidades de bucle (r = 1 y r = 2) con un unico drafter.
- Preservacion de la distribucion del objetivo gracias a la verificacion con el ultimo bucle.
- Integracion con el repositorio 2DSD mediante el flag `--model nanbeige4.2-3b`.
- No dispone de tool calling, capacidades de agente, vision ni audio por si mismo; hereda el comportamiento del objetivo a traves de la verificacion.

## Casos de uso

- Servicio de inferencia de razonamiento matematico: desplegar el objetivo Nanbeige4.2-3B con este drafter para responder consultas de tipo GSM8K o MATH-500, donde la model card reporta 403,9 y 476,2 tok/s respectivamente frente a 158,1 y 156,3 en autoregresivo.
- Generacion de codigo en produccion: acelerar pipelines que resuelven problemas tipo HumanEval+ y MBPP+ (453,1 y 392,7 tok/s reportados) manteniendo las salidas greedy del objetivo.
- Evaluacion de modelos con bucles de razonamiento: usar el drafter como banco de pruebas para medir el impacto de la comparticion de KV y de la decodificacion especulativa bidimensional en modelos looped.
- Reduccion de coste en GPU en entornos con H100 NVL: el aumento de throughput de 2,58x de media permite atender mas peticiones por GPU sin cambiar la calidad de salida.
- Investigacion en decodificacion especulativa: servir de referencia reproducible para comparar drafters especializados en bucles frente a drafters convencionales.
- Despliegue de asistentes de razonamiento de baja latencia: al conservar la distribucion del objetivo, es apto para aplicaciones interactivas donde la latencia por token es critica.

## Benchmarks y rendimiento

Throughput de decodificacion en tokens de salida por segundo (aceleracion frente a autoregresivo), con respuestas repetitivas filtradas. Media geometrica sobre siete tareas, concurrencia 1, decodificacion greedy, R = 2, H100 NVL.

| Tarea | Autoregresivo | 2DSD |
|---|---:|---:|
| GSM8K | 158,1 | 403,9 (2,55x) |
| MATH-500 | 156,3 | 476,2 (3,05x) |
| HumanEval+ | 159,5 | 453,1 (2,84x) |
| MBPP+ | 159,7 | 392,7 (2,46x) |
| AIME24/25 | 146,8 | 401,1 (2,73x) |
| GPQA-Diamond | 148,6 | 304,8 (2,05x) |
| OlympiadBench | 145,4 | 367,7 (2,53x) |
| Media | 153,4 | 396,4 (2,58x) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K en exactitud) en la informacion disponible; los datos anteriores son exclusivamente de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 2,8 GB en safetensors y el modelo tiene ~1,38 B de parametros, por lo que en fp16 requeriria del orden de 2,8 GB solo para pesos, mas el coste del modelo objetivo y del cache KV.
- GPU de referencia en las mediciones: H100 NVL (concurrencia 1, greedy).
- Cabe en GPU consumer: no confirmado en la informacion disponible; por tamano de pesos seria viable en tarjetas con 8-16 GB, pero no hay validacion publicada.
- Opciones de despliegue: el repositorio 2DSD (`SqueezeAILab/2DSD`) mediante `scripts/generate.py --model nanbeige4.2-3b`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para el drafter; la comparacion autoregresiva usa vLLM con el modelo base.
- Latencia y throughput: 396,4 tok/s de media en H100 NVL con R = 2 y decodificacion greedy (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2dsd-nanbeige4.2-3b-shared-kv-dflash2-drafter | ~1,38 B | no disponible | Drafter especulativo para Nanbeige4.2-3B shared-KV | Apache 2.0 | Hugging Face (minseo25) |
| Nanbeige4.2-3B (objetivo) | ~3 B (no confirmado) | no disponible | Modelo generativo con bucles de razonamiento | Apache 2.0 | Hugging Face (Nanbeige) |
| 2dsd-nanbeige4.2-3b-shared-kv | no disponible | no disponible | Objetivo con comparticion de KV del ultimo bucle (W = 64) | Apache 2.0 | Hugging Face (minseo25) |

No se dispone de datos de otros drafters comparables (por ejemplo, EAGLE o Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona acoplado al objetivo `minseo25/2dsd-nanbeige4.2-3b-shared-kv` y al codigo de 2DSD; no puede usarse con otros modelos ni con frameworks genericos sin adaptacion.
- Solo soporta profundidades de bucle R = 2; fuera de ese regimen su comportamiento no esta documentado.
- La model card no detalla sesgos, idiomas soportados ni riesgos de alucinacion; estos dependen del modelo objetivo y de la verificacion con el ultimo bucle.
- La licencia Apache 2.0 se hereda de Nanbeige4.2-3B, del que deriva; incluye una copia de la LM head del objetivo, por lo que conviene revisar los terminos del modelo base para uso comercial.
- Los datos de throughput estan medidos en H100 NVL con concurrencia 1 y decodificacion greedy; el rendimiento en otros entornos, con batching o en GPU consumer no esta validado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.
- No se documentan tipos de cuantizacion soportados ni longitud de contexto, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-shared-kv-dflash2-drafter
- Modelo objetivo: https://huggingface.co/minseo25/2dsd-nanbeige4.2-3b-shared-kv
- Modelo base original: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Repositorio de codigo: https://github.com/SqueezeAILab/2DSD
