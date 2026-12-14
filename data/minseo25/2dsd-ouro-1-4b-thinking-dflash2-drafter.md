# minseo25/2dsd-ouro-1.4b-thinking-dflash2-drafter

## Resumen

2DSD DFlash-2 drafter para Ouro-1.4B-Thinking es un modelo auxiliar de decodificacion especulativa (speculative decoding) disenado para acelerar la inferencia del modelo objetivo ByteDance/Ouro-1.4B-Thinking, un transformer con arquitectura de bucles (looped language model). Lo desarrolla el equipo SqueezeAILab (Minseo Kim, Arnav Chavan, Minhyuk Seo y colaboradores) y se publica bajo licencia Apache 2.0. No es un modelo de proposito general: es un componente de aceleracion que propone tokens candidatos que el modelo objetivo verifica.

La innovacion clave es el enfoque bidimensional (2DSD): el drafter opera simultaneamente sobre la dimension temporal de la decodificacion y la dimension de profundidad de los bucles del modelo objetivo. Un unico drafter sirve para todos los niveles de bucle r = 1...4, lo que evita mantener un drafter distinto por profundidad. El resultado reportado es una aceleracion media de 6,20x en throughput de decodificacion frente a la inferencia autorregresiva estandar sobre H100 NVL.

El modelo es relevante para quienes despliegan Ouro-1.4B-Thinking en produccion y necesitan reducir latencia sin alterar la distribucion de salida del modelo objetivo. El drafter pesa aproximadamente 415 millones de parametros (0,8 GB en el repositorio) y conserva las salidas greedy y la distribucion de muestreo del objetivo, ya que la verificacion se realiza con el ultimo bucle del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash backbone de 5 capas Transformer con convoluciones causales intra-bloque y selector de candidatos (rango 256, top 16 tokens), block size k = 16 |
| Parametros totales | 414.819.584 (~415 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter es un backbone DFlash de 5 capas Transformer con el ancho oculto del modelo objetivo (2048). Incorpora convoluciones causales dentro de cada bloque y un selector de candidatos de rango 256 que filtra los 16 tokens mas probables por paso, con un tamano de bloque k = 16. Un unico drafter cubre todas las profundidades de bucle r = 1, 2, 3 y 4 del modelo objetivo (R = 4). El modelo reutiliza los embeddings congelados y el LM head del objetivo; solo el mask embedding es aprendido.

Las entradas de contexto de bucle se extraen de cinco capas del objetivo por cada bucle (indices 0-based 1, 6, 11, 16 y 21 de 24). Al generar en el bucle r, el contexto combina las caracteristicas del bucle R de los tokens ya confirmados con las del bucle r de los tokens en vuelo. El entrenamiento se realizo sobre rollouts de 13.000 prompts durante veinte epocas con block size 16, muestreando las profundidades r en {1, 2, 3, 4} con probabilidades (0,5; 0,125; 0,125; 0,25). No se reporta RLHF ni DPO; el objetivo es imitar las predicciones del modelo base.

## Capacidades

- Aceleracion de decodificacion especulativa para Ouro-1.4B-Thinking mediante propuesta de tokens candidatos verificados por el objetivo.
- Soporte de todos los niveles de bucle del modelo objetivo (r = 1 a 4) con un unico drafter.
- Preservacion de las salidas greedy y de la distribucion de muestreo del objetivo (la verificacion se hace con el ultimo bucle).
- Compatibilidad con decodificacion greedy (por defecto) y con muestreo (temperature 0.6, top-p 0.95 en los ejemplos del autor).
- No es un modelo generativo autonomo: no dispone de capacidades propias de razonamiento, codigo, vision, tool calling ni agentes; hereda las del modelo objetivo al que acelera.
- Capacidades multilingues: no disponibles de forma independiente; dependen del modelo base.

## Casos de uso

- Servicio de inferencia de Ouro-1.4B-Thinking con latencia reducida: desplegar el par drafter + objetivo con el repositorio 2DSD para obtener hasta 6,20x de throughput medio en decodificacion sobre H100 NVL, manteniendo la calidad de salida del objetivo.
- Razonamiento matematico en produccion: el drafter reporta 675,9 tok/s en MATH-500 y 607,3 tok/s en AIME24/25, adecuado para pipelines que resuelven problemas matematicos con verificacion estricta de la respuesta.
- Generacion de codigo a gran escala: con 830,6 tok/s en HumanEval+ y 1208,2 tok/s en MBPP+, resulta util en entornos de autocompletado o generacion masiva de tests donde el coste por token es critico.
- Evaluacion de modelos con bucles: usar el drafter en benchmarks internos para reducir el tiempo de evaluacion de Ouro-1.4B-Thinking sin modificar los resultados, gracias a que 2DSD conserva las salidas greedy.
- Investigacion en decodificacion especulativa: el codigo y el paper de 2DSD permiten reproducir el baseline DFlash-2 y comparar estrategias de aceleracion sobre modelos con arquitectura de bucles.
- Despliegue con recursos limitados: el drafter ocupa 0,8 GB en safetensors y se combina con un objetivo de 1,4B parametros, lo que permite servir el conjunto en una sola GPU de gama alta sin infraestructura adicional.

## Benchmarks y rendimiento

Throughput de decodificacion en tokens de salida por segundo (aceleracion frente a autorregresivo), con respuestas repetitivas filtradas. Media geometrica sobre siete tareas, concurrencia 1, decodificacion greedy, R = 4, H100 NVL. Autorregresivo es el modelo base en vLLM; 2DSD usa r1 = 1 y r2 = 2.

| Tarea | Autorregresivo (tok/s) | 2DSD (tok/s) | Aceleracion |
|---|---:|---:|---:|
| GSM8K | 127,0 | 583,1 | 4,59x |
| MATH-500 | 120,0 | 675,9 | 5,63x |
| HumanEval+ | 125,1 | 830,6 | 6,64x |
| MBPP+ | 121,7 | 1208,2 | 9,93x |
| AIME24/25 | 99,2 | 607,3 | 6,12x |
| GPQA-Diamond | 110,3 | 621,9 | 5,64x |
| OlympiadBench | 108,0 | 643,7 | 5,96x |
| Media | 115,5 | 715,7 | 6,20x |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval como metrica de acierto, etc.) en la informacion disponible; el modelo es un acelerador y no altera las predicciones del objetivo.

## Requisitos de hardware

- VRAM estimada para el drafter: aproximadamente 0,8 GB en safetensors (unos 415 M de parametros en precision de entrenamiento); debe sumarse la del modelo objetivo Ouro-1.4B-Thinking.
- VRAM estimada para el conjunto: no disponible de forma oficial; depende de la precision y del backend del objetivo.
- GPU de referencia en las mediciones: H100 NVL (concurrencia 1).
- Cabe en GPU de consumo: probablemente si, dado el tamano del drafter, pero no hay datos publicados que lo confirmen para el conjunto completo.
- Opciones de despliegue: repositorio SqueezeAILab/2DSD (`scripts/generate.py`, `scripts/benchmark.py`); el modelo base se ejecuta en vLLM segun la model card. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: 715,7 tok/s de media en decodificacion sobre H100 NVL con el par completo (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceleracion reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2DSD DFlash-2 drafter (este) | ~415 M | no disponible | 6,20x media (H100 NVL) | Apache 2.0 | Hugging Face + repo 2DSD |
| DFlash-2 baseline | no disponible | no disponible | baseline del paper 2DSD | no disponible | repo SqueezeAILab/2DSD |
| Drafter EAGLE / Medusa (genericos) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados en la informacion proporcionada para comparar con drafters alternativos de la misma categoria; la unica comparacion documentada es frente al baseline DFlash-2 y frente a la decodificacion autorregresiva del objetivo.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona acoplado a Ouro-1.4B-Thinking y al codigo de 2DSD; no puede usarse como generador independiente.
- Los benchmarks de throughput se midieron exclusivamente en H100 NVL con concurrencia 1; el rendimiento en otras GPU, con batching o con concurrencia mayor no esta documentado.
- La aceleracion varia fuertemente por tarea (de 4,59x en GSM8K a 9,93x en MBPP+); no debe asumirse el 6,20x medio en todos los dominios.
- Al reutilizar el LM head del objetivo, hereda los sesgos y riesgos de alucinacion de Ouro-1.4B-Thinking.
- Idiomas soportados no documentados de forma independiente; dependen del modelo base.
- No se publican datos de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos de bajo consumo.
- El repositorio se creo y actualizo el 2026-12-14 con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion externa.
- Aunque la licencia es Apache 2.0, el uso comercial debe respetar tambien la licencia del modelo base del que deriva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minseo25/2dsd-ouro-1.4b-thinking-dflash2-drafter
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B-Thinking
- Paper 2DSD: https://github.com/SqueezeAILab/2DSD/blob/main/paper/2DSD.pdf
- Codigo: https://github.com/SqueezeAILab/2DSD
