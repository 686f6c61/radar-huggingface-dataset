# gdm32569/loopwise-qwen2.5-0.5b

## Resumen

loopwise-qwen2.5-0.5b es un adaptador de investigacion publicado por el usuario gdm32569 que convierte el modelo Qwen/Qwen2.5-0.5B en un transformer con bucles (looped transformer) mediante profundidad recurrente y comparticion de pesos. La transformacion conserva las 8 primeras capas y las 10 ultimas del modelo original, y sustituye las 6 capas intermedias por un nucleo compartido de 2 capas que se ejecuta 3 veces. El resultado es un modelo de 444,8M de parametros frente a los 494,0M del original (un 10% menos), con una perplejidad un 4% superior en WikiText-2.

El adaptador se entrena por destilacion del Qwen2.5-0.5B original e incorpora parametros de bucle entrenables (LoRA de rango 64 por iteracion e inyeccion de entrada con compuerta). Su relevancia es fundamentalmente metodologica: demuestra que se puede reducir el numero de parametros de un modelo pequeno a costa de una penalizacion moderada de calidad, manteniendo el mismo pico de memoria GPU. No es un modelo de produccion: es un artefacto de investigacion con una unica ejecucion de entrenamiento y evaluacion limitada a texto de Wikipedia en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer), profundidad recurrente y comparticion de pesos; 8 capas iniciales + nucleo compartido de 2 capas ejecutado 3 veces + 10 capas finales |
| Parametros totales | 444,8M (frente a 494,0M del Qwen2.5-0.5B original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B) |
| Tipos de cuantizacion | No disponible; el autor reporta mediciones en fp16 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Parametros de bucle en el repositorio (42 MB); los pesos base se descargan de Qwen/Qwen2.5-0.5B. Libreria propia `loopwise` (no carga con `peft` ni con `transformers` por separado) |

## Arquitectura y entrenamiento

El adaptador reemplaza las 6 capas intermedias del Qwen2.5-0.5B por un nucleo compartido de 2 capas que se ejecuta de forma recurrente 3 veces, manteniendo intactas las 8 primeras y las 10 ultimas capas. El nucleo compartido se inicializa como la media de las capas que sustituye y permanece congelado durante el entrenamiento. Los unicos parametros entrenados son los del bucle: un LoRA de rango 64 por cada iteracion y una inyeccion de entrada con compuerta. El numero de iteraciones (`num_iters`) es configurable en inferencia.

El entrenamiento se realiza por destilacion del Qwen2.5-0.5B original combinando tres perdidas: destilacion de logits, destilacion de trayectoria de estados ocultos y una perdida de modelado de lenguaje con peso 0,1. Los datos son el split de entrenamiento de `wikitext-103-raw-v1` (Salesforce/wikitext). Se ejecutaron 1000 pasos y despues 4000 pasos adicionales desde ese checkpoint, con lotes de 32 secuencias de 512 tokens, en una unica NVIDIA RTX 2070 SUPER en fp16. El metodo sigue el trabajo previo de Relaxed Recursive Transformers (arXiv:2410.20672).

## Capacidades

- Generacion de texto autoregresiva en ingles, con calidad medida unicamente por perplejidad en WikiText-2.
- Razonamiento y codigo: no evaluados; el modelo hereda las capacidades del Qwen2.5-0.5B base pero no se han medido.
- Soporte de tool calling / function calling: no disponible (es un modelo base, no un modelo de chat).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no; la model card declara solo ingles y no se han medido otros idiomas.
- Capacidad especial: numero de iteraciones del bucle configurable en inferencia (`num_iters`), lo que permite intercambiar calidad por velocidad.

## Casos de uso

- Investigacion sobre comparticion de pesos y profundidad recurrente: el adaptador sirve como banco de pruebas reproducible para estudiar el compromiso entre parametros, perplejidad y latencia en transformers con bucles.
- Experimentos de destilacion de modelos pequenos: permite comparar estrategias de destilacion (logits, trayectoria de estados ocultos) sobre un modelo base de 0,5B con recursos de una sola GPU consumer.
- Estudio de eficiencia de memoria en inferencia: con 0,85 GB de pico de memoria GPU frente a 0,94 GB del original, es util para analizar reduccion de huella de parametros en entornos con VRAM limitada.
- Evaluacion de iteraciones variables en tiempo de inferencia: el parametro `num_iters` permite trazar curvas de calidad frente a coste computacional (de 32,1 ms/token con 1 iteracion a 49,1 ms/token con 4) sin reentrenar.
- Docencia y formacion en arquitecturas recurrentes: el codigo de ejemplo de la model card (carga con `LoopedModel.from_pretrained` y generacion con `num_iters=3`) sirve para ilustrar el funcionamiento de un transformer con bucles en un caso real.
- Prototipado de generacion de texto en ingles sobre CPU o GPU de gama baja: al necesitar solo 0,85 GB de memoria en fp16, puede ejecutarse en equipos muy modestos para tareas de generacion exploratoria, aunque sin garantias de calidad fuera del dominio de Wikipedia.

## Benchmarks y rendimiento

Resultados reportados por el autor en WikiText-2 test (100k tokens, longitud de secuencia 512, fp16, una NVIDIA RTX 2070 SUPER de 8 GB):

| Modelo | Parametros | Perplejidad | ms por token generado | Pico de memoria GPU |
|---|---|---|---|---|
| Qwen2.5-0.5B (original) | 494,0M | 16,93 | 36,6 | 0,94 GB |
| Adaptador, 1 iteracion | 444,8M | 18,48 | 32,1 | 0,85 GB |
| Adaptador, 2 iteraciones | 444,8M | 17,93 | 37,4 | 0,85 GB |
| Adaptador, 3 iteraciones | 444,8M | 17,61 | 43,7 | 0,85 GB |
| Adaptador, 4 iteraciones | 444,8M | 17,76 | 49,1 | 0,85 GB |

No se han publicado resultados de benchmarks downstream (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0,85 GB de pico de memoria GPU en fp16 segun las mediciones del autor (frente a 0,94 GB del original).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el autor midio en una NVIDIA RTX 2070 SUPER (8 GB). No hay datos para A100, H100 ni otras GPU de datacenter.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, e incluso en equipos con poca VRAM.
- Opciones de despliegue: la libreria `loopwise` (instalable con `pip install git+https://github.com/demartinogiuseppe/loopwise`) y `transformers` para el tokenizador y la carga de los pesos base. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 32,1 ms/token con 1 iteracion, 37,4 ms/token con 2, 43,7 ms/token con 3 y 49,1 ms/token con 4, medidos en RTX 2070 SUPER. El autor indica que el adaptador ahorra memoria, no tiempo: con 3 iteraciones es mas lento por token que el original (43,7 frente a 36,6 ms/token).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B (original) | 494,0M | No disponible en la informacion | 16,93 | Apache 2.0 | Hugging Face |
| loopwise-qwen2.5-0.5b (3 iteraciones) | 444,8M | No disponible en la informacion | 17,61 | Apache 2.0 | Hugging Face (adaptador de 42 MB + pesos base) |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion disponible en la informacion proporcionada es frente al propio modelo base Qwen2.5-0.5B. No se han facilitado datos de otros modelos de tamano similar.

## Limitaciones y advertencias

- Una unica ejecucion de entrenamiento: no hay estimacion de la varianza que se obtendria al repetir el entrenamiento.
- Evaluacion limitada al dominio: solo perplejidad en texto de Wikipedia en ingles; no se han ejecutado benchmarks downstream ni medido otros dominios, idiomas o codigo.
- Mas de 3 iteraciones no mejora la perplejidad (con 4 iteraciones empeora a 17,76 frente a 17,61 con 3).
- Es un modelo base, no un modelo de chat: hereda los sesgos y limitaciones de Qwen2.5-0.5B y no se ha realizado ninguna evaluacion de seguridad.
- Restriccion de licencia: el adaptador es Apache 2.0 y el modelo base Qwen2.5-0.5B tambien es Apache 2.0 (Copyright 2024 Alibaba Cloud), por lo que el uso comercial esta permitido; los datos de entrenamiento (WikiText) se distribuyen bajo CC BY-SA y GFDL, pero no se redistribuyen en el repositorio.
- Dependencia de una libreria propia: el adaptador no carga con `peft` ni con `transformers` por separado; requiere `loopwise` y descargar los pesos base de Qwen/Qwen2.5-0.5B.
- Es un artefacto de investigacion no afiliado ni respaldado por el equipo de Qwen ni por Alibaba Cloud.
- El autor advierte que el adaptador ahorra memoria pero no tiempo: con 3 iteraciones es mas lento por token que el modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/gdm32569/loopwise-qwen2.5-0.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Libreria loopwise: https://github.com/demartinogiuseppe/loopwise
- Trabajo previo (Relaxed Recursive Transformers): https://arxiv.org/abs/2410.20672
- Paper de WikiText (Pointer Sentinel Mixture Models): https://arxiv.org/abs/1609.07843
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
