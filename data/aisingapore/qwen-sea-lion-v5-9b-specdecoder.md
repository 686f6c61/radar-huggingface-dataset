# aisingapore/Qwen-SEA-LION-v5-9B-SpecDecoder

## Resumen

Qwen-SEA-LION-v5-9B-SpecDecoder es un modelo borrador (draft model) disenado especificamente para decodificacion especulativa sobre el modelo objetivo aisingapore/Qwen-SEA-LION-v5-9B. Lo desarrolla el AI Products Pillar de AI Singapore, con financiacion del National Research Foundation Singapore, y forma parte de la coleccion SEA-LION v5, orientada a lenguas del sudeste asiatico. No es un modelo generativo autonomo: propone secuencias de tokens candidatos que el modelo objetivo verifica en una sola pasada, de modo que solo tiene sentido desplegado junto a dicho modelo.

Tecnicamente implementa EAGLE-4, una cabeza borradora autorregresiva de una sola capa que lee los estados ocultos de tres capas del modelo objetivo y construye un arbol de tokens candidatos. El repositorio declara 2.385.342.464 parametros en safetensors, aunque esa cifra corresponde al conjunto de pesos empaquetados y no a un transformer denso convencional de ese tamano. La relevancia practica esta en la aceleracion: segun la evaluacion del autor, el decodificador eleva el throughput de unos 195 tokens por segundo en linea base hasta 526 en gsm8k y 601 en filipino, con longitudes de aceptacion de hasta 4,9 tokens.

La licencia MIT y el soporte de nueve idiomas (birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita) lo hacen atractivo para equipos que ya sirven Qwen-SEA-LION-v5-9B y quieren reducir coste de inferencia sin cambiar de modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EAGLE-4: cabeza borradora autorregresiva de una capa con arbol de borrador, sobre estados ocultos de tres capas del modelo objetivo |
| Parametros totales | 2.385.342.464 (según safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo aisingapore/Qwen-SEA-LION-v5-9B) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes, vietnamita |
| Licencia | MIT |
| Formato de pesos | safetensors; arquitectura llama |
| Modelo objetivo | aisingapore/Qwen-SEA-LION-v5-9B |
| Tamano del repo | 4,8 GB |
| Configuracion de decodificacion | node_top_k = 4, tree_depth = 14, max_verify_width = 16 |

## Arquitectura y entrenamiento

El borrador es una cabeza EAGLE-4: un modelo autorregresivo de una sola capa que consume los estados ocultos de tres capas del modelo objetivo y genera un arbol de tokens candidatos. El modelo objetivo verifica ese arbol en una unica pasada, aceptando el prefijo valido y descartando el resto. La configuracion recomendada usa node_top_k = 4, tree_depth = 14 y max_verify_width = 16, lo que equilibra cobertura del arbol y coste de verificacion.

El entrenamiento consta de dos etapas. En la primera se entrena el backbone EAGLE-4 con pesos inicializados aleatoriamente junto con una LM head inicializada a partir de la del modelo objetivo. En la segunda se entrena una LM head eficiente inicializada mediante descomposicion en valores singulares (SVD) de la LM head de la primera etapa, lo que reduce el coste del borrador. Los datos de entrenamiento provienen de aisingapore/SEA-Instruct-2602 y de los conjuntos nvidia/Nemotron-SFT-Math-v4 y nvidia/Nemotron-SFT-Competitive-Programming-v2, lo que explica el buen comportamiento observado en tareas de matematicas y codigo. No se documenta en la informacion disponible el numero de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa con arbol de candidatos verificado por el modelo objetivo.
- Borrador sobre estados ocultos de tres capas del modelo objetivo, con una unica capa autorregresiva.
- Cobertura multilingue en nueve idiomas del sudeste asiatico y asiaticos: birmano, chino, ingles, indonesio, filipino, malayo, tamil, tailandes y vietnamita.
- Mejora medida en tareas de razonamiento matematico (gsm8k, math500), generacion de codigo (humaneval, mbpp) y dialogo (mt-bench).
- Integracion con el fork EAGLE-4 de vLLM y exposicion mediante servidor compatible con la API de OpenAI.
- Soporte de reasoning parser qwen3, tool calling automatico y parser de tool calls qwen3_coder, heredados de la configuracion de servicio del modelo objetivo.
- No genera contenido de forma autonoma: la calidad, sesgos y seguridad de la salida son los del modelo objetivo.

## Casos de uso

- Servicio de Qwen-SEA-LION-v5-9B en produccion con menor coste por token: desplegar el par objetivo-borrador en vLLM con la configuracion EAGLE-4 reduce el tiempo de generacion hasta 2,7 veces en gsm8k y 3,1 veces en filipino respecto a la linea base, sin cambiar el modelo que decide la salida.
- Asistentes multilingues para el sudeste asiatico: el borrador mantiene longitudes de aceptacion de 3,5 a 4,9 tokens en birmano, filipino, indonesio, malayo, tamil, tailandes y vietnamita, por lo que un chatbot de atencion al cliente en esos idiomas se beneficia de la aceleracion en cada turno.
- Generacion de codigo en pipelines de CI/CD: con 485,7 tokens por segundo y aceptacion de 3,95 en humaneval, el par es adecuado para autocompletado y revision de parches en herramientas internas que ya usan el modelo objetivo con tool calling.
- Razonamiento matematico interactivo: en math500 el throughput sube a 536,8 tokens por segundo con aceptacion de 4,47, util para tutores o evaluadores que generan cadenas de razonamiento largas con thinking habilitado.
- Despliegue en entornos con GPU limitadas: al reducir el numero de pasos del modelo objetivo por token generado, permite atender mas peticiones concurrentes con el mismo hardware, lo que abarata servir el modelo de 9B en infraestructura existente.
- Evaluacion comparativa de tecnicas de aceleracion: sirve como referencia EAGLE-4 frente a MTP y borradores de difusion como z-lab/Qwen3.5-9B-DFlash en pruebas internas de throughput y aceptacion por idioma y tarea.

## Benchmarks y rendimiento

Resultados del autor a concurrencia 1, expresados como throughput en tokens por segundo / longitud de aceptacion. Generacion maxima de 4096 tokens, temperatura 1.0, top_k 20, top_p 0.95 y thinking habilitado. Para MTP se usaron 4 tokens especulativos; para el borrador de difusion, 15.

| Dataset | Baseline | con MTP | con DFlash | con SpecDecoder |
|---|---|---|---|---|
| gsm8k | 195,2 | 357,2 / 3,032 | 415,2 / 3,532 | 526,2 / 4,456 |
| math500 | 195,4 | 368,5 / 3,113 | 464,6 / 3,858 | 536,8 / 4,469 |
| humaneval | 194,9 | 326,6 / 2,755 | 380,2 / 3,129 | 485,7 / 3,953 |
| mbpp | 194,2 | 331,5 / 2,801 | 388,8 / 3,228 | 474,4 / 3,861 |
| mt-bench | 195,3 | 335,5 / 2,837 | 372,2 / 3,066 | 441,5 / 3,487 |
| birmano | 194,7 | 370,5 / 3,071 | 320,5 / 2,645 | 557,6 / 4,523 |
| filipino | 195,2 | 378,7 / 3,136 | 423,5 / 3,497 | 601,1 / 4,926 |
| indonesio | 194,9 | 329,1 / 2,727 | 336,6 / 2,777 | 457,6 / 3,598 |
| malayo | 195,2 | 349,7 / 2,900 | 370,6 / 3,060 | 497,1 / 3,982 |
| tamil | 194,6 | 358,4 / 2,970 | 346,5 / 2,857 | 537,0 / 4,319 |
| tailandes | 195,0 | 341,6 / 2,833 | 291,7 / 2,412 | 465,8 / 3,706 |
| vietnamita | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible |

## Requisitos de hardware

- El borrador anade 4,8 GB de pesos sobre el modelo objetivo; la VRAM total depende de Qwen-SEA-LION-v5-9B y de su cuantizacion, no solo del decodificador.
- GPU recomendadas: A100 o H100 para produccion con concurrencia alta; el modelo objetivo de 9B cabe en RTX 4090 con cuantizacion, pero el borrador EAGLE-4 requiere el fork EAGLE-4 de vLLM y los backends CUSTOM y flashinfer_cutedsl, lo que limita el despliegue en consumer.
- Cabe en GPU consumer solo si el modelo objetivo se sirve cuantizado y el fork de vLLM soporta el hardware; no hay datos publicados de VRAM exacta ni de compatibilidad con GPUs domesticas.
- Opciones de despliegue: fork EAGLE-4 de vLLM (github.com/eagle-hq/vllm) con --speculative-config method eagle_harness; servidor compatible con OpenAI. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Throughput medido a concurrencia 1: entre 441,5 y 601,1 tokens por segundo segun tarea o idioma, frente a unos 195 en linea base. La latencia y el throughput a concurrencia mayor no estan disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (gsm8k) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| aisingapore/Qwen-SEA-LION-v5-9B-SpecDecoder | Borrador EAGLE-4 | 2,39 B (repo) | no disponible | 526,2 tok/s / 4,456 | MIT | Hugging Face |
| z-lab/Qwen3.5-9B-DFlash | Borrador de difusion | no disponible | no disponible | 415,2 tok/s / 3,532 | no disponible | Hugging Face |
| MTP del modelo objetivo | Multi-token prediction | no disponible | no disponible | 357,2 tok/s / 3,032 | MIT (modelo objetivo) | Integrado en el modelo |
| aisingapore/Qwen-SEA-LION-v5-9B (sin borrador) | Modelo objetivo | 9 B (nominal) | no disponible | 195,2 tok/s | MIT | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: solo propone tokens y el modelo objetivo decide la salida; usarlo sin Qwen-SEA-LION-v5-9B no tiene sentido.
- La aceleracion depende del prompt, del idioma y de la concurrencia; los datos publicados son a concurrencia 1 y con una configuracion concreta de arbol.
- Los sesgos, riesgos y calidad de salida son los del modelo objetivo; consultar su model card.
- Requiere el fork EAGLE-4 de vLLM y backends especificos (CUSTOM, flashinfer_cutedsl), lo que reduce la portabilidad frente a despliegues estandar.
- No se documentan tipos de cuantizacion ni longitud de contexto propia; ambos dependen del modelo objetivo.
- La licencia MIT permite uso comercial, pero el cumplimiento de licencias de terceros y de los datasets de entrenamiento debe verificarse por separado.
- El rendimiento en vietnamita no aparece completo en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-9B-SpecDecoder
- Modelo objetivo: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-9B
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Sitio de SEA-LION: https://sea-lion.ai
- Fork EAGLE-4 de vLLM: https://github.com/eagle-hq/vllm
- Quickstart EAGLE-4 para vLLM: https://github.com/eagle-hq/EAGLE-4/blob/main/docs/quickstart-vllm.md
- Fork de vLLM usado para lineas base y MTP: https://github.com/nagarajankarthik/vllm/tree/qwen4_exp_dflash_merge
- Dataset SEA-Instruct-2602: https://huggingface.co/datasets/aisingapore/SEA-Instruct-2602
- Dataset Nemotron-SFT-Math-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Dataset Nemotron-SFT-Competitive-Programming-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Competitive-Programming-v2
- Licencia MIT: https://mit-license.org/
