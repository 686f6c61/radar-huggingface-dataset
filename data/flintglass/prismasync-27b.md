# flintglass/PrismAsync-27B

## Resumen

PrismAsync-27B es un adaptador LoRA de tipo PEFT publicado por flintglass que especializa el modelo base Qwen/Qwen3.8-27B (27.000 millones de parametros, arquitectura densa) en programacion concurrente con `asyncio` en Python. El adaptador se entrena sobre el corpus sintetico flintglass/PrismAsync-Hard-Corpus y su rasgo distintivo es que cada implementacion generada se ejecuta en vivo contra arneses de prueba (visibles y ocultos adversariales) que verifican limites reales de concurrencia, propagacion de cancelacion, gestion de timeouts, backpressure y ausencia de tareas en segundo plano filtradas.

El modelo resuelve un problema muy concreto: los asistentes de codigo genericos producen soluciones de concurrencia que compilan pero fallan en condiciones de carrera, fugas de tareas o cancelaciones mal propagadas. PrismAsync-27B sube el Pass@1 en la suite All-Async de 40,60% (base identico) a 52,00%, con una reduccion del 8,8% en tokens de salida medios, segun la evaluacion del autor sobre n=500.

Es relevante por su enfoque de verificacion por ejecucion en un dominio estrecho y por su licencia Apache-2.0 en todo el pipeline (corpus, entrenamiento y modelo base). El repositorio ocupa 0,7 GB, coherente con un adaptador LoRA y no con pesos completos; para despliegue standalone el autor publica un GGUF Q4_K_M de 15,59 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B) con adaptador LoRA PEFT |
| Parametros totales | 27.000 millones (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF standalone publicado por el autor); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF Q4_K_M en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parametros. El adaptador se distribuye en formato PEFT con pesos safetensors y requiere cargar el modelo base para su uso. El autor publica ademas una version GGUF cuantizada a Q4_K_M (15,59 GB) para llama.cpp y Ollama.

El entrenamiento se realiza exclusivamente sobre flintglass/PrismAsync-Hard-Corpus, un corpus sintetico generado con google/gemma-4-26b-a4b-it (Apache-2.0) y verificado dos veces mediante ejecucion en vivo sobre Python 3.10 con `asyncio`. La seleccion de checkpoint es estricta sobre validacion (`best_epoch=2`). No se indica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica principal es la verificacion por ejecucion: cada solucion se valida contra arneses que comprueban semantica de concurrencia real (cancelacion, timeouts, backpressure, fugas de tareas), no solo correccion sintactica. Los benchmarks son autocontenidos en memoria, sin sockets externos, E/S de disco ni hilos del sistema operativo.

## Capacidades

- Generacion de codigo Python especializado en concurrencia con `asyncio`: tareas, cancelacion, timeouts, backpressure y limpieza de tareas en segundo plano.
- Razonamiento sobre sistemas y ejecucion concurrente verificado en tiempo de ejecucion.
- Generacion de texto general y razonamiento heredados del modelo base Qwen/Qwen3.8-27B.
- Soporte de tool calling y function calling: no disponible (no se documenta en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: el autor declara una tasa de "higiene" del 93,0% en las soluciones generadas (metrica propia, sin definicion detallada); no se documentan modos de razonamiento extendido, vision ni audio.

## Casos de uso

- Revision de codigo asincrono en integracion continua: el modelo puede analizar pull requests con `asyncio` y detectar tareas no canceladas, timeouts ausentes o backpressure mal implementada, porque su entrenamiento valida precisamente esos patrones contra arneses de ejecucion.
- Generacion de clientes HTTP concurrentes: util para escribir codigo con `asyncio.gather`, limites de concurrencia y reintentos con timeout, donde el modelo reduce errores de propagacion de cancelacion.
- Migracion de codigo sincrono a `asyncio`: puede reescribir funciones bloqueantes en corrutinas con control de concurrencia y limpieza de recursos, con un promedio de 854,8 tokens de salida por solucion.
- Formacion y evaluacion de desarrolladores: sirve como generador de soluciones de referencia y de casos adversariales de concurrencia, dado que el corpus cubre arneses visibles y ocultos.
- Implementacion de procesadores por lotes con backpressure: adecuado para pipelines que limitan tareas simultaneas y necesitan garantizar que no quedan tareas huérfanas al finalizar.
- Automatizacion de tareas de sistemas: generacion de scripts de orquestacion de corrutinas para servicios internos, con verificacion de que el codigo no deja tareas en segundo plano.
- Banco de pruebas para evaluar otros modelos: el autor publica resultados comparativos sobre la misma suite All-Async, por lo que el modelo puede servir como referencia en evaluaciones internas de generacion de codigo concurrente.

## Benchmarks y rendimiento

El autor publica resultados sobre `hard_test` (n=500) con el mismo arnes para todos los modelos:

| Modelo | All-Async Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismAsync-27B (27B denso) | 52,00% | 93,0% | 71,2% | 52,0% | 854,8 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 51,20% | 98,0% | 70,6% | 51,2% | 898,2 |
| Base identico (Qwen/Qwen3.8-27B) | 40,60% | 93,6% | 59,2% | 40,6% | 937,6 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 39,20% | 94,6% | 58,6% | 39,2% | 963,9 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 31,80% | 90,0% | 51,2% | 31,8% | 1414,3 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 25,20% | 84,0% | 44,4% | 25,2% | 1370,7 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 19,80% | 80,2% | 35,8% | 19,8% | 1312,2 |

Mejora respecto al base identico: +11,40 puntos en All-Async Pass@1 (40,60% a 52,00%), con un 8,8% menos de tokens de salida (937,6 a 854,8). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador LoRA: depende del modelo base Qwen/Qwen3.8-27B; en BF16 el modelo base de 27B requiere aproximadamente 54 GB de pesos, no disponible como dato oficial del autor.
- Version GGUF Q4_K_M de 15,59 GB: cabe en una GPU consumer de 24 GB (RTX 4090, RTX 3090) con margen para la cache KV, cuyo consumo depende de la longitud de contexto (no disponible).
- GPU recomendadas: para BF16 completo, A100 80 GB o H100; para cuantizacion Q4_K_M, RTX 4090 o superior.
- Opciones de despliegue: llama.cpp y Ollama mediante el GGUF publicado; PEFT con transformers para el adaptador; soporte de vLLM y TGI no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Async Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismAsync-27B | 27B denso | no disponible | 52,00% | Apache-2.0 | Hugging Face (adaptador LoRA + GGUF Q4_K_M) |
| Gemma-4-31B-IT | 31B (no especificado) | no disponible | 51,20% | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B denso | no disponible | 40,60% | no disponible | Hugging Face |
| GPT-OSS-120B | 120B | no disponible | 31,80% | no disponible | Hugging Face |

La comparativa se limita a la suite propia del autor (All-Async). En parametros de contexto y rendimiento general (MMLU, HumanEval) no hay datos publicados para ninguno de los modelos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento se basa en un corpus sintetico generado por un modelo concreto (gemma-4-26b-a4b-it), lo que puede introducir sesgos de estilo y de patron de codigo.
- Riesgo de alucinacion: el Pass@1 en la suite oculta es del 52,0%, de modo que cerca de la mitad de las soluciones fallan los arneses ocultos; en produccion es imprescindible ejecutar las pruebas de concurrencia antes de desplegar el codigo generado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados; la especializacion es en Python con `asyncio` y los benchmarks excluyen sockets, E/S de disco y hilos, por lo que la transferencia a esos escenarios no esta verificada.
- Restricciones de licencia: Apache-2.0 permite uso comercial; conviene verificar la licencia del modelo base Qwen/Qwen3.8-27B, no disponible en la informacion proporcionada.
- Caveats para produccion: el adaptador requiere cargar el modelo base; el repositorio solo contiene el adaptador (0,7 GB). La metrica de higiene (93,0%) es propia del autor, sin definicion publicada. Las cifras de benchmarks son autoinformadas y no han sido replicadas de forma independiente; el modelo tiene 0 descargas y 0 likes en el momento de la ficha.
- El corpus y los benchmarks son sinteticos y autocontenidos, lo que puede sobreestimar el rendimiento en entornos reales con red, disco y contencion del sistema operativo.

## Enlaces

- Modelo (adaptador LoRA): https://huggingface.co/flintglass/PrismAsync-27B
- GGUF Q4_K_M: https://huggingface.co/flintglass/PrismAsync-27B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAsync-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Otros enlaces: no disponible
