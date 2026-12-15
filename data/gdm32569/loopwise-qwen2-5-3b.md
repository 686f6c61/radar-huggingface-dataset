# gdm32569/loopwise-qwen2.5-3b

## Resumen

loopwise-qwen2.5-3b es un adaptador experimental publicado por el usuario gdm32569 que convierte el modelo base Qwen/Qwen2.5-3B en un transformer con bucle (looped transformer) mediante profundidad recurrente y comparticion de pesos. La transformacion conserva las primeras 14 capas y las ultimas 12 del modelo original, y sustituye las 10 capas intermedias por un nucleo compartido de 2 capas que se ejecuta 5 veces. El resultado tiene un 19 % menos de parametros que el original (2511,0 M frente a 3085,9 M).

El adaptador se distribuye como un repositorio de 0,2 GB que contiene unicamente los parametros del bucle (167 MB), una LoRA de rango 64 por iteracion y una inyeccion de entrada con compuerta. No carga con `peft` ni con `transformers` por separado: requiere la libreria `loopwise`, disponible en GitHub bajo Apache 2.0. El modelo base Qwen2.5-3B se descarga aparte y mantiene su licencia original.

Su relevancia es fundamentalmente investigadora: demuestra que es posible reducir parametros y memoria en un LLM de 3B mediante profundidad recurrente, a costa de un aumento moderado de la perplejidad, y permite variar el numero de iteraciones en tiempo de inferencia como control entre calidad y velocidad. No es un modelo para produccion: es un artefacto de investigacion con una sola ejecucion de entrenamiento y evaluacion limitada a WikiText-2 en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer), profundidad recurrente y comparticion de pesos; 14 capas iniciales + nucleo compartido de 2 capas x 5 iteraciones + 12 capas finales |
| Parametros totales | 2511,0 M (modelo con adaptador); 3085,9 M (Qwen2.5-3B original) |
| Parametros activos | No aplica (no es MoE); el nucleo compartido de 2 capas se reutiliza 5 veces |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible; la model card solo reporta evaluacion en fp16 |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Qwen Research License Agreement (uso no comercial: investigacion o evaluacion); el adaptador y el modelo base estan sujetos a ella |
| Formato de pesos | Parametros del bucle en el repositorio (167 MB, formato no especificado); requiere `loopwise` para cargar, no `peft` ni `transformers` |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen2.5-3B y aplica una transformacion de profundidad recurrente: se mantienen las 14 primeras capas y las 12 ultimas, y las 10 capas centrales se reemplazan por un nucleo compartido de 2 capas que se ejecuta 5 veces. El nucleo compartido se inicializa como la media de las capas que sustituye y permanece congelado durante el entrenamiento. Solo se entrenan los parametros del bucle: una LoRA de rango 64 por cada iteracion y una inyeccion de entrada con compuerta. El numero de iteraciones (`num_iters`) puede cambiarse en inferencia.

El entrenamiento se hizo por destilacion desde el Qwen2.5-3B original, combinando destilacion de logits, destilacion de trayectoria de estados ocultos y una perdida de modelado de lenguaje con peso 0,1. Los datos son el split de entrenamiento de `wikitext-103-raw-v1` (Salesforce/wikitext). Se realizaron 1000 pasos con lotes de 32 secuencias de 512 tokens, en una unica NVIDIA T4 (16 GB, nivel gratuito de Kaggle) en fp16. El metodo sigue trabajos previos como Relaxed Recursive Transformers (arXiv:2410.20672).

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de Qwen2.5-3B.
- Control de calidad y coste en inferencia mediante el parametro `num_iters` (1, 3 o 5 iteraciones medidas).
- Reduccion de parametros (19 % menos) y de memoria pico en GPU (4,78 GB frente a 5,87 GB en fp16) respecto al modelo base.
- No es un modelo de chat: es un modelo base sin ajuste conversacional.
- No se ha evaluado en benchmarks downstream, ni en otros dominios, idiomas o codigo.
- No hay datos sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Investigacion sobre profundidad recurrente y comparticion de pesos: el adaptador permite experimentar con el numero de iteraciones en tiempo de inferencia para estudiar el compromiso entre perplejidad, latencia y memoria en un transformer de 3B.
- Estudio de destilacion de modelos: sirve como caso practico de destilacion de logits y de trayectoria de estados ocultos sobre un modelo base conocido, con un pipeline reproducible en una T4.
- Evaluacion de eficiencia en hardware limitado: con 4,78 GB de memoria pico en fp16 cabe en GPUs consumer de 8 GB (verificado en RTX 2070 SUPER), lo que permite medir latencia y throughput en entornos de gama media.
- Prototipado de tecnicas de adaptacion ligera: el repositorio de 167 MB con LoRA de rango 64 por iteracion y compuerta de inyeccion sirve de plantilla para aplicar adaptadores de bucle a otros modelos de la familia Qwen2.5.
- Docencia y reproduccion de resultados: la configuracion (1000 pasos, lotes de 32x512, una T4) es lo bastante sencilla para reproducir el experimento en un entorno gratuito de Kaggle.
- Analisis de perplejidad en dominio Wikipedia: util para comparar curvas de perplejidad en WikiText-2 con distintas iteraciones y contrastar con el modelo original.

## Benchmarks y rendimiento

WikiText-2 test, perplejidad sobre 100k tokens, longitud de secuencia 512, fp16, medido en una NVIDIA T4 (16 GB). Perplejidades reproducidas en una RTX 2070 SUPER (8 GB), tambien en fp16.

| Modelo | Parametros | Perplejidad | ms por token generado | Memoria pico GPU |
|---|---|---|---|---|
| Qwen2.5-3B (original) | 3085,9 M | 10,44 | 51,6 | 5,87 GB |
| Este adaptador, 1 iteracion | 2511,0 M | 13,27 | 43,4 | 4,78 GB |
| Este adaptador, 3 iteraciones | 2511,0 M | 12,63 | 53,3 | 4,78 GB |
| Este adaptador, 5 iteraciones | 2511,0 M | 12,47 | 63,1 | 4,78 GB |

No se han publicado resultados de benchmarks downstream (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,78 GB de memoria pico en fp16 para el adaptador (frente a 5,87 GB del Qwen2.5-3B original); en el repositorio solo se ocupan 167 MB de parametros del bucle, pero hay que cargar el modelo base.
- GPU verificadas: NVIDIA T4 (16 GB) y NVIDIA RTX 2070 SUPER (8 GB), ambas en fp16.
- Cabe en GPU consumer de 8 GB; no hay datos para GPUs de 6 GB o menos.
- Opciones de despliegue: la model card solo documenta la carga mediante la libreria `loopwise` (`LoopedModel.from_pretrained`) junto con `transformers` para el tokenizador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el adaptador no carga con `peft` ni con `transformers` por separado.
- Latencia y throughput: 43,4 ms/token con 1 iteracion, 53,3 ms/token con 3 iteraciones y 63,1 ms/token con 5 iteraciones, frente a 51,6 ms/token del modelo original, medidos en una T4. Con 5 iteraciones es mas lento que el original; con 1 iteracion es mas rapido, a costa de un 27 % mas de perplejidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loopwise-qwen2.5-3b (5 iteraciones) | 2511,0 M | No disponible | 12,47 | Qwen Research (no comercial) | Hugging Face, requiere `loopwise` |
| Qwen2.5-3B (original) | 3085,9 M | No disponible en la informacion | 10,44 | Qwen Research (no comercial) | Hugging Face, `transformers` |
| loopwise-qwen2.5-3b (1 iteracion) | 2511,0 M | No disponible | 13,27 | Qwen Research (no comercial) | Hugging Face, requiere `loopwise` |

No se dispone de datos de otros modelos comparables de la misma categoria (transformers con bucle o profundidad recurrente) en la informacion proporcionada.

## Limitaciones y advertencias

- Una sola ejecucion de entrenamiento: no hay estimacion de la varianza de los resultados si se repite el entrenamiento.
- Evaluacion solo en dominio: el adaptador se entreno y evaluo con texto de Wikipedia en ingles; no se han medido otros dominios, idiomas ni codigo.
- Es un modelo base, no de chat: hereda los sesgos y limitaciones de Qwen2.5-3B y no se ha realizado ninguna evaluacion de seguridad.
- Licencia no comercial: el adaptador y el modelo base estan bajo Qwen Research License Agreement, solo para investigacion o evaluacion; el uso comercial requiere una licencia de Alibaba Cloud.
- Dependencia de una libreria externa: no carga con `peft` ni con `transformers` por separado; requiere instalar `loopwise` desde GitHub.
- Cambios en los pesos base: las capas intermedias se sustituyen por un nucleo compartido y se entrenan parametros nuevos; los pesos base no se redistribuyen en este repositorio.
- Con 5 iteraciones el modelo es mas lento por token que el original (63,1 frente a 51,6 ms/token en T4); solo con 1 iteracion es mas rapido, con un 27 % mas de perplejidad.
- Artefacto de investigacion no afiliado ni respaldado por el equipo de Qwen ni por Alibaba Cloud.
- Riesgo de alucinacion no evaluado; no hay datos de cuantizacion ni de despliegue en motores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/gdm32569/loopwise-qwen2.5-3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Libreria loopwise: https://github.com/demartinogiuseppe/loopwise
- Lista de trabajos previos (prior art): https://github.com/demartinogiuseppe/loopwise#prior-art
- Paper Relaxed Recursive Transformers: https://arxiv.org/abs/2410.20672
- Paper Pointer Sentinel Mixture Models (WikiText): https://arxiv.org/abs/1609.07843
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
