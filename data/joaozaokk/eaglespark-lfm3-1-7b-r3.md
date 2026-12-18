# JoaoZaokk/EagleSpark-LFM3-1.7B-R3

## Resumen

EagleSpark-LFM3-1.7B-R3 es un modelo borrador (drafter) para decodificacion especulativa construido sobre el modelo base congelado LiquidAI/LFM3-1.7B. Lo desarrolla JoaoZaokk y se publica bajo licencia Apache 2.0. Su funcion no es generar texto de forma autonoma, sino proponer varios tokens candidatos por paso para que el modelo objetivo los verifique en paralelo, reduciendo la latencia de inferencia sin alterar los pesos del modelo base (0 % de mutacion sobre LFM3-1.7B).

El borrador tiene 147.869.506 parametros (aproximadamente 296,95 MB en disco) y combina tres componentes: un backbone transformer P-EAGLE COD de 4 capas (113,45 M de parametros) que consume estados ocultos de las capas [2, 14, 22, 23] del modelo objetivo con S = 64 sinks fijados y una ventana deslizante W = 4096; una cabeza Markov secuencial con rango r = 256 y recogida top-64 en inferencia; y una cabeza de calibracion de confianza en FP32 que estima la probabilidad de aceptacion por posicion.

Su relevancia radica en que demuestra extrapolacion zero-shot a contextos largos (64K y 128K) con una tasa de aceptacion media de 5,4 tokens por ronda en modo greedy, y en que el checkpoint se distribuye junto al codigo Python completo y los JSON de evaluacion, lo que permite reproducir las mediciones en una unica RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer P-EAGLE COD de 4 capas + cabeza Markov secuencial + cabeza de calibracion de confianza FP32 |
| Parametros totales | 147.869.506 (backbone: 113,45 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con ventana deslizante W = 4096 y anclajes de offset U(64, 262144); evaluado zero-shot hasta 128K |
| Tipos de cuantizacion | no disponible (checkpoint en bf16 + cabeza de confianza en fp32) |
| Idiomas soportados | no disponibles (heredados del modelo base LFM3-1.7B, no declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (`eaglespark_best.pt`, 81 tensores en state_dict) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa que no modifica en absoluto los pesos de LiquidAI/LFM3-1.7B. El backbone P-EAGLE COD de 4 capas toma como entrada los estados ocultos congelados de las capas [2, 14, 22, 23] del modelo objetivo (d_model = 2048, vocab_size = 128000, partial_rotary_factor = 0.5, rope_theta = 1.000.000,0). Incorpora S = 64 sinks fijados, una ventana deslizante W = 4096 y una tecnica de invarianza posicional por anchor-offset con desplazamientos muestreados de forma uniforme en el rango U(64, 262144), lo que explica su capacidad de extrapolar a 64K y 128K sin reentrenamiento.

Sobre el backbone se anade una cabeza Markov secuencial de rango r = 256 con recogida top-64 en inferencia, dropout de token previo p_prev_drop = 0,20 y una perdida auxiliar KL contra el modelo base con peso w_base_aux = 0,6. La cabeza de calibracion de confianza (DSparkConfidenceHead) se mantiene en FP32 y predice la probabilidad de aceptacion de cada slot, con un Brier de 0,1157 y un 84,18 % de precision en decision binaria. El entrenamiento alcanzo el paso 5500 con 45.056.000 tokens vistos, evaluado sobre `eval_heldout.bin` con tamano de bloque K = 8 (tau maximo de 9,0). No se documentan datos sobre RLHF, DPO ni composicion del dataset de entrenamiento.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa sobre LFM3-1.7B con bloques de hasta K = 8 tokens.
- Aceptacion media en modo greedy de 5,0 tokens por ronda en contexto estandar y de 5,4 en extrapolacion zero-shot a 64K y 128K.
- Precision top-1 por posicion decreciente: 77,08 %, 73,44 %, 71,35 %, 66,15 %, 59,90 %, 60,94 %, 55,73 % y 48,44 % para k = 1..8.
- Modo de cabeza `eaglespark_topk64` (recogida top-64) con una aceleracion de 1,282x frente a la version densa a prefijo P = 256 y 1,269x a P = 2048.
- Calibracion de confianza por slot con Brier de 0,1041-0,1157 y precision binaria de aproximadamente 84 % en los tres regimenes de contexto.
- Rendimiento por dominio medido: tau de 3,0156 en codigo, 5,1875 en compactacion y 6,7969 en tool calling en contexto estandar; en 64K y 128K el tool calling sube a 8,15.
- No es un modelo de proposito general: no genera respuestas de usuario final, no tiene modo thinking propio y no declara capacidades multimodales, de audio ni de agente autonomo.

## Casos de uso

- Aceleracion de inferencia de LFM3-1.7B en produccion: el borrador se acopla a las capas congeladas [2, 14, 22, 23] del objetivo y reduce el numero de pasos de decodificacion al proponer hasta 8 tokens por ronda con una aceptacion media de 5,0 en greedy, sin tocar los pesos del modelo base.
- Servicio de tool calling y function calling de baja latencia: en contexto estandar el modelo alcanza un tau de 6,7969 en la categoria ToolCall, y de 8,15 en 64K y 128K, lo que lo hace adecuado para agentes que emiten llamadas estructuradas en pipelines con presupuesto de latencia ajustado.
- Procesamiento de documentos largos con compactacion: el tau de 5,1875 en contexto estandar y de 5,95-6,0 en 64K y 128K en la tarea de compactacion permite acelerar resumenes y reescrituras sobre ventanas extensas sin degradar la aceptacion.
- Asistencia de codigo en IDE o CI/CD: con un tau de 3,0156 en codigo, el borrador acelera la generacion de completados y parches sobre LFM3-1.7B, integrándose en un servidor de inferencia que combine el objetivo y el drafter.
- Despliegue en hardware de gama unica: el checkpoint ocupa 296,95 MB y las mediciones de latencia se realizaron en una sola RTX 3090 (2,88 ms de mediana a P = 256 y 3,24 ms a P = 2048), por lo que es viable en estaciones de trabajo con una GPU consumer de 24 GB.
- Investigacion en decodificacion especulativa: el paquete incluye el modulo Python completo (`eaglespark.py`, `common.py`, `dspark.py`, `peagle.py`, `losses.py`) y los JSON de evaluacion, lo que permite reproducir las cifras y experimentar con variantes de cabeza Markov o calibracion.
- Filtrado de candidatos por confianza: la cabeza DSparkConfidenceHead predice la probabilidad de aceptacion por slot con un 84 % de precision binaria, lo que permite descartar borradores poco fiables antes de la verificacion en el modelo objetivo.

## Benchmarks y rendimiento

Aceptacion en held-out (offset = 0, 192 rondas) y extrapolacion zero-shot a 64K y 128K (60 rondas cada uno), bloque K = 8:

| Regimen de contexto | Modo de cabeza | Greedy tau | Borrador aceptado | Top-1 k=1 | Racha 8/8 | T=0,6 E[tau] | Coding tau | Compaction tau | ToolCall tau |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Estandar (0) | eaglespark_topk64 | 5,0000 | 4,0000 | 77,08 % | 31,25 % | 4,7951 | 3,0156 | 5,1875 | 6,7969 |
| Estandar (0) | eaglespark_dense | 5,0052 | 4,0052 | 77,08 % | 31,77 % | 4,8052 | 3,0156 | 5,2031 | 6,7969 |
| Estandar (0) | eaglespark_base (sin Markov) | 4,5677 | 3,5677 | 77,08 % | 26,04 % | 4,5637 | 2,5938 | 4,6875 | 6,4219 |
| Zero-shot 64K | eaglespark_topk64 | 5,4000 | 4,4000 | 75,00 % | 38,33 % | 5,1490 | 2,1000 | 5,9500 | 8,1500 |
| Zero-shot 64K | eaglespark_dense | 5,4167 | 4,4167 | 75,00 % | 40,00 % | 5,3161 | 2,1000 | 6,0000 | 8,1500 |
| Zero-shot 128K | eaglespark_topk64 | 5,4167 | 4,4167 | 75,00 % | 40,00 % | 5,0235 | 2,1000 | 6,0000 | 8,1500 |
| Zero-shot 128K | eaglespark_dense | 5,4167 | 4,4167 | 75,00 % | 40,00 % | 5,2977 | 2,1000 | 6,0000 | 8,1500 |

Latencia de borrador con lote B = 1 en NVIDIA GeForce RTX 3090:

| Longitud de prefijo | Paridad de cache | topk64 mediana / media / P95 | dense mediana / P95 | base_only mediana | Aceleracion top-64 vs dense |
|---|---|---:|---:|---:|---:|
| P = 256 | exact = true | 2,8804 ms / 2,9766 ms / 3,5564 ms | 3,6922 ms / 4,3028 ms | 2,4072 ms | 1,282x |
| P = 2048 | exact = true | 3,2369 ms / 3,3092 ms / 4,0079 ms | 4,1073 ms / 4,7411 ms | 2,7986 ms | 1,269x |

Calibracion de confianza:

| Split | Slots | Prob. media predicha | Tasa de aceptacion empirica | Brier | Precision binaria |
|---|---:|---:|---:|---:|---:|
| Estandar (offset = 0) | 1.536 | 0,6541 | 0,6413 | 0,1157 | 84,18 % |
| Zero-shot 64K | 480 | 0,6427 | 0,6542 | 0,1043 | 84,17 % |
| Zero-shot 128K | 480 | 0,6418 | 0,6521 | 0,1041 | 84,38 % |

Puerta de falsacion frente a la ronda 2 (P-EAGLE tau = 3,9219; DSpark tau = 3,4167): 7 de 7 comprobaciones superadas, con +1,0781 de tau greedy sobre el maximo de la ronda 2, +0,9160 en T=0,6 E[tau], +0,5625 en Coding tau y +1,5938 en ToolCall tau. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,3 GB en bf16 para los pesos (296,95 MB), mas la cache KV del objetivo y del propio borrador, que crece con la longitud de contexto.
- El modelo objetivo LiquidAI/LFM3-1.7B debe residir en memoria al mismo tiempo; con cuantizacion del objetivo en 4 bits cabe en GPUs consumer de 8-12 GB, y en bf16 completo en GPUs de 16 GB o mas.
- GPU recomendadas: todas las mediciones publicadas se realizaron en una NVIDIA GeForce RTX 3090; el borrador cabe en cualquier GPU consumer con suficiente VRAM para el objetivo (RTX 3060 12 GB en adelante, RTX 4090, A100, H100).
- Opciones de despliegue: el paquete se distribuye como modulo Python de PyTorch (`models/eaglespark.py`), no como GGUF ni como checkpoint para llama.cpp u Ollama. La integracion con vLLM o TGI no esta documentada en la informacion disponible.
- Latencia del borrador: 2,8804 ms de mediana a prefijo P = 256 y 3,2369 ms a P = 2048 con B = 1 en RTX 3090; la latencia total del paso especulativo depende tambien de la verificacion en el modelo objetivo.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | tau / aceptacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EagleSpark-LFM3-1.7B-R3 | 147,87 M (borrador) | Hasta 128K zero-shot (ventana W = 4096) | Greedy tau = 5,00 (estandar); 5,40 (64K); 5,42 (128K) | Apache 2.0 | Hugging Face + GitHub |
| EagleSpark Ronda 2 P-EAGLE | no disponible | no disponible | Greedy tau = 3,9219 | no disponible | Referenciado en el informe |
| EagleSpark Ronda 2 DSpark | no disponible | no disponible | Greedy tau = 3,4167 | no disponible | Referenciado en el informe |
| EAGLE clasico (referencia metodologica) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las rondas anteriores del mismo proyecto, ya que no se dispone de datos de borradores alternativos para LFM3-1.7B ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Especificidad del objetivo congelado: el checkpoint se destilo para LiquidAI/LFM3-1.7B y espera los taps de las capas [2, 14, 22, 23] con d_model = 2048 y vocab_size = 128000; no es intercambiable con otros modelos sin reentrenamiento.
- No es un modelo autonomo: no produce respuestas finales por si mismo; requiere siempre el modelo objetivo para verificar los borradores.
- Riesgo de baja aceptacion fuera de dominio: en la categoria de codigo el tau baja a 3,0156 en contexto estandar y a 2,1000 en 64K y 128K, muy por debajo de los 5,0-5,4 globales.
- La precision top-1 por posicion cae del 77,08 % en k = 1 al 48,44 % en k = 8, por lo que los ultimos slots del bloque tienen menor fiabilidad.
- Idiomas no declarados: la model card no especifica el conjunto de idiomas soportados; se hereda del modelo base, pero no hay verificacion publicada.
- Sin benchmarks generales: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de sesgo o alucinacion, porque el modelo no genera texto independiente.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base LiquidAI/LFM3-1.7B debe cumplir su propia licencia al combinarse.
- La informacion de despliegue se limita a PyTorch; no hay soporte documentado para llama.cpp, Ollama, vLLM ni TGI, lo que anade trabajo de integracion en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/EagleSpark-LFM3-1.7B-R3
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio de codigo: https://github.com/JoaoZaokk/eagle-spark
- DOI del informe tecnico: https://doi.org/10.5281/zenodo.25133584
- Paquete companero: https://huggingface.co/JoaoZaokk/eagle-spark-lfm3-1.7b
