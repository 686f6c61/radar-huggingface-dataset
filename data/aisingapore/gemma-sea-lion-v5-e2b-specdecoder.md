# aisingapore/Gemma-SEA-LION-v5-E2B-SpecDecoder

## Resumen

Gemma-SEA-LION-v5-E2B-SpecDecoder es un modelo borrador (draft model) disenado por AI Singapore para acelerar la inferencia del modelo objetivo aisingapore/Gemma-SEA-LION-v5-E2B mediante decodificacion especulativa. No es un modelo autonomo: propone bloques de tokens que el modelo objetivo verifica, de modo que solo tiene sentido desplegado junto a este. Forma parte de la coleccion SEA-LION v5, orientada a lenguas del sudeste asiatico.

Tecnicamente combina un backbone de difusion por bloques (DFlash), que genera un bloque completo de tokens en un unico forward pass paralelo, con un refinador causal XPress que restaura las dependencias entre los tokens del bloque antes de la verificacion. El modelo tiene 324.091.136 parametros y se distribuye en safetensors con un repositorio de 0,6 GB.

Su relevancia es practica: en las evaluaciones publicadas por el autor multiplica el throughput del modelo objetivo entre 2 y 4 veces segun el conjunto de datos, con longitudes de aceptacion de hasta 5,77 tokens por paso en math500. Esta publicado bajo licencia MIT y soporta nueve idiomas, con enfasis en el sudeste asiatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de decodificacion especulativa: difusion por bloques DFlash con refinador causal XPress |
| Parametros totales | 324.091.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, my, id, fil, ms, ta, th, vi |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El borrador se compone de dos piezas. El backbone DFlash es un modelo de difusion por bloques que propone un bloque entero de tokens en un solo paso paralelo, en lugar de generar token a token de forma autorregresiva. Sobre el se anade una cabeza XPress, un refinador causal que restaura las dependencias entre los tokens del bloque propuesto antes de que el modelo objetivo los verifique. La arquitectura sigue la propuesta de Wang et al. (arXiv:2608.02438). El backbone DFlash se inicializo a partir de rasyosef/gemma-4-E2B-it-dflash2 y se extendio con la cabeza XPress.

Los datos de entrenamiento provienen de tres conjuntos: aisingapore/SEA-Instruct-2602, nvidia/Nemotron-SFT-Math-v4 y nvidia/Nemotron-SFT-Competitive-Programming-v2. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. El modelo esta pensado para usarse con 15 tokens especulativos por paso (frente a los 7 del borrador del que parte), un valor que el autor justifica porque el modelo original solo fue entrenado para predecir 7 tokens.

## Capacidades

- No genera texto de forma autonoma: solo propone tokens candidatos que el modelo objetivo Gemma-SEA-LION-v5-E2B verifica y acepta o rechaza.
- Acelera la decodificacion del modelo objetivo en tareas de razonamiento matematico, generacion de codigo y conversacion multirretorno.
- Soporta los nueve idiomas del modelo objetivo: ingles, chino, birmano, indonesio, filipino, malayo, tamil, tailandes y vietnamita.
- Compatible con el modo de razonamiento (thinking) del modelo objetivo, segun la configuracion de evaluacion del autor.
- Se integra mediante vLLM con el metodo de decodificacion especulativa dflash y un servidor compatible con la API de OpenAI.
- Hereda las capacidades de tool calling y function calling del modelo objetivo a traves de los parsers gemma4 configurados en el servidor.

## Casos de uso

- Despliegue de bajo coste de Gemma-SEA-LION-v5-E2B en produccion: anadir este borrador al servidor vLLM reduce el coste por token generado al aumentar el throughput entre 2 y 4 veces, sin cambiar el modelo que decide la salida.
- Atencion al cliente en lenguas del sudeste asiatico: en birmano, filipino, indonesio, malayo, tamil, tailandes y vietnamita el borrador eleva el throughput de 294 tokens/s a cifras de 639-807 tokens/s, lo que permite servir mas conversaciones concurrentes con la misma GPU.
- Generacion de codigo asistida: en humaneval el throughput pasa de 295,3 a 974,8 tokens/s y en mbpp de 296,5 a 832,8, adecuado para autocompletado en IDE o pipelines de CI/CD que necesiten respuestas rapidas.
- Razonamiento matematico interactivo: en gsm8k y math500 el throughput supera los 1000 tokens/s con longitudes de aceptacion de 5,45 y 5,77 tokens, util para tutores o asistentes que resuelven problemas paso a paso.
- Evaluacion por lotes de modelos SEA-LION: al reducir el tiempo de generacion, abarata la ejecucion de suites de evaluacion sobre grandes volumenes de prompts en las nueve lenguas soportadas.
- Servicio de chat multilingue con API OpenAI: el servidor vLLM configurado con este borrador expone un endpoint compatible con OpenAI, lo que permite integrarlo en aplicaciones existentes sin reescribir el cliente.
- Prototipado con presupuesto de GPU limitado: al acelerar la decodificacion, un unico acelerador puede cubrir cargas que de otro modo requeririan varias GPU.

## Benchmarks y rendimiento

Resultados del autor medidos con la version `0e5943d85d` del fork de vLLM, a concurrencia 1, temperatura 1,0, top_k 64, top_p 0,95, thinking activado y 4096 tokens maximos generados. La tabla muestra throughput en tokens por segundo y longitud de aceptacion como throughput/aceptacion. El borrador propio usa 15 tokens especulativos; el de rasyosef, 7; MTP, 4.

| Dataset | Baseline (sin especulacion) | Con MTP | Con borrador rasyosef | Con este SpecDecoder |
|---|---|---|---|---|
| gsm8k | 278,7 | 755,3/3,608 | 993,9/4,374 | 1076,0/5,453 |
| math500 | 289,8 | 789,7/3,762 | 1008,5/4,349 | 1150,2/5,768 |
| humaneval | 295,3 | 739,5/3,525 | 864,8/3,733 | 974,8/4,912 |
| mbpp | 296,5 | 682,0/3,243 | 821,5/3,538 | 832,8/4,192 |
| mt-bench | 295,7 | 617,1/2,795 | 643,6/2,780 | 644,9/3,276 |
| Birmano | 294,1 | 606,4/2,836 | 479,3/2,076 | 807,2/4,071 |
| Filipino | 295,9 | 560,4/2,508 | 452,2/1,967 | 725,3/3,662 |
| Indonesio | 294,7 | 591,3/2,645 | 493,5/2,133 | 664,6/3,395 |
| Malayo | 296,1 | 634,3/2,839 | 553,6/2,392 | 749,3/3,787 |
| Tamil | 295,5 | 539,5/2,416 | 445,1/1,927 | 646,8/3,267 |
| Tailandes | 294,6 | 597,7/2,713 | 422,3/1,844 | 657,0/3,318 |
| Vietnamita | 295,9 | 568,5/2,543 | 430,7/1,863 | 639,1/3,224 |

El autor tambien publica el throughput del modelo objetivo sin decodificacion especulativa a distintas concurrencias: en gsm8k pasa de 278,7 tokens/s a concurrencia 1 hasta 6546,4 a concurrencia 64; en math500 de 289,8 a concurrencia 1. La tabla de concurrencia de la model card esta truncada en el material disponible.

## Requisitos de hardware

- El borrador suma 324 millones de parametros (0,6 GB en safetensors) a la memoria ocupada por el modelo objetivo; la VRAM total depende de este ultimo, no disponible en la informacion proporcionada.
- Requiere el fork de vLLM de nagarajankarthik (rama prod), backend de atencion flash_attn y el metodo de decodificacion especulativa dflash.
- GPU recomendadas: no disponibles de forma explicita; el despliegue con vLLM y flash_attn apunta a aceleradores de centro de datos (A100, H100) o GPUs consumer compatibles con flash_attn, pero la model card no detalla modelos concretos.
- No se especifican opciones de despliegue alternativas como llama.cpp, Ollama o TGI; la unica ruta documentada es vLLM con el fork citado.
- Latencia y throughput: ver la tabla de benchmarks; a concurrencia 1 el throughput oscila entre 639 y 1150 tokens/s segun el conjunto de datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput (gsm8k) | Aceptacion (gsm8k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este SpecDecoder | 324.091.136 | no disponible | 1076,0 tok/s | 5,453 | MIT | Hugging Face |
| rasyosef/gemma-4-E2B-it-dflash2 | no disponible | no disponible | 993,9 tok/s | 4,374 | no disponible | Hugging Face |
| google/gemma-4-E2B-it-assistant (MTP) | no disponible | no disponible | 755,3 tok/s | 3,608 | no disponible | Hugging Face |
| Baseline sin especulacion | no disponible | no disponible | 278,7 tok/s | 1,0 (sin especulacion) | no disponible | Hugging Face |

La comparativa se limita a los tres borradores evaluados por el autor; no se dispone de datos de otros modelos de decodificacion especulativa para lenguas del sudeste asiatico.

## Limitaciones y advertencias

- No es un modelo autonomo: solo propone tokens y depende por completo de aisingapore/Gemma-SEA-LION-v5-E2B para producir salidas validas.
- La calidad, los sesgos y la seguridad de las respuestas son los del modelo objetivo; la model card remite a su ficha para cualquier evaluacion de este tipo.
- La aceleracion depende del prompt, del idioma y de la concurrencia; en mt-bench la mejora es modesta (644,9 frente a 295,7 del baseline) y en algunas lenguas el borrador de rasyosef rinde peor que el baseline.
- El rendimiento a concurrencias altas no esta documentado en el material disponible; la tabla de concurrencia aparece truncada.
- Requiere un fork especifico de vLLM y el backend flash_attn, lo que limita la portabilidad a otros stacks de inferencia.
- La licencia MIT permite uso comercial, pero el modelo objetivo puede tener condiciones propias que deben revisarse por separado.
- No se documentan riesgos de alucinacion propios ni limitaciones de contexto especificas del borrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B-SpecDecoder
- Modelo objetivo: https://huggingface.co/aisingapore/Gemma-SEA-LION-v5-E2B
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Borrador base: https://huggingface.co/rasyosef/gemma-4-E2B-it-dflash2
- Dataset SEA-Instruct-2602: https://huggingface.co/datasets/aisingapore/SEA-Instruct-2602
- Dataset Nemotron-SFT-Math-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Dataset Nemotron-SFT-Competitive-Programming-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Competitive-Programming-v2
- Paper de referencia (Wang et al.): https://arxiv.org/abs/2608.02438
- Fork de vLLM (rama prod): https://github.com/nagarajankarthik/vllm/tree/prod
- Sitio de SEA-LION: https://sea-lion.ai
- Licencia MIT: https://mit-license.org/
