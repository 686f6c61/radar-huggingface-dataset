# aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus-SpecDecoder

## Resumen

Qwen-SEA-LION-v5-397B-A17B-Plus-SpecDecoder es un modelo borrador (draft model) disenado especificamente para decodificacion especulativa junto al modelo objetivo aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus. Lo desarrolla el AI Products Pillar de AI Singapore, con financiacion de la National Research Foundation de Singapur, dentro de la familia SEA-LION (Southeast Asian Languages In One Network) orientada a las lenguas del sudeste asiatico. No es un modelo generativo autonomo: propone bloques de tokens que el modelo objetivo verifica, de modo que solo tiene sentido desplegado en pareja con este ultimo.

Su innovacion principal es la combinacion de un backbone de difusion de bloques ligero (DFlash), que propone un bloque completo de tokens en una sola pasada paralela, con un refinador causal XPress que restaura las dependencias entre los tokens del bloque antes de que el modelo objetivo los verifique. Con 1.472.325.120 parametros reales en safetensors y un repositorio de 2,9 GB, actua como acelerador de inferencia para un modelo MoE de gran tamano (397B totales, 17B activos segun la nomenclatura del modelo objetivo).

La relevancia actual reside en que la decodificacion especulativa se ha consolidado como la via practica para reducir la latencia en modelos de gran escala sin degradar la calidad de salida, y este borrador esta optimizado para nueve idiomas (ingles, chino, birmano, indonesio, filipino, malayo, tamil, tailandes y vietnamita) con licencia MIT, lo que facilita su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa: difusion de bloques DFlash con refinador causal XPress |
| Parametros totales | 1.472.325.120 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles, chino, birmano, indonesio, filipino, malayo, tamil, tailandes, vietnamita |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa que combina dos componentes. El backbone DFlash es un modelo de difusion de bloques ligero que propone un bloque entero de tokens en una unica pasada forward paralela, en lugar de generar token a token. Sobre el se aplica una cabeza XPress, un refinador causal que restaura las dependencias entre los tokens del bloque propuesto antes de que el modelo objetivo los verifique. El backbone DFlash se inicializo (warm-start) a partir de z-lab/Qwen3.5-397B-A17B-DFlash y se extendio con las convoluciones de DFlash2 de Inco-AI y la cabeza XPress, siguiendo la arquitectura descrita por Wang et al. (arXiv:2608.02438).

Los datos de entrenamiento provienen de tres conjuntos: aisingapore/SEA-Instruct-2602, nvidia/Nemotron-SFT-Math-v4 y nvidia/Nemotron-SFT-Competitive-Programming-v2. La model card no detalla el volumen de tokens ni la composicion exacta del dataset, ni menciona fases de RLHF o DPO. La innovacion tecnica destacable es la propuesta paralela por bloques con refinado causal, que incrementa la longitud de aceptacion frente a borradores autoregresivos convencionales.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa: propone hasta 15 tokens por paso (configuracion recomendada en la model card) que el modelo objetivo verifica.
- Propuesta de bloques de tokens en una sola pasada paralela gracias al backbone de difusion DFlash.
- Refinado causal intra-bloque mediante la cabeza XPress, que restaura las dependencias entre tokens propuestos.
- Soporte de generacion con modo thinking habilitado, segun la configuracion de evaluacion del autor.
- Cobertura multilingue en nueve idiomas del sudeste asiatico mas ingles y chino.
- Integracion con servidores OpenAI-compatibles a traves del fork de vLLM indicado por el autor, con parsers de razonamiento y de tool calling de Qwen.
- No soporta de forma autonoma generacion de texto, vision, audio ni tool calling: todas esas capacidades dependen del modelo objetivo.

## Casos de uso

- Despliegue de produccion del modelo objetivo con baja latencia: servir aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus con este borrador en vLLM permite elevar el throughput de 117 a 340 tokens por segundo en gsm8k a concurrencia 1, lo que reduce el coste por peticion en servicios interactivos.
- Asistentes conversacionales multilingues para el sudeste asiatico: el borrador mantiene longitudes de aceptacion de 3,4 a 4,7 tokens en birmano, filipino, malayo, tamil, tailandes y vietnamita, por lo que acelera chatbots en estos idiomas donde los borradores genericos rinden peor.
- Generacion de codigo asistida: en humaneval y mbpp alcanza 247,0 y 292,9 tokens por segundo con longitudes de aceptacion de 4,557 y 5,440, adecuado para autocompletado en IDE y pipelines de CI/CD que invocan al modelo objetivo.
- Razonamiento matematico en produccion: en gsm8k y math500 logra 340,3 y 327,8 tokens por segundo, util para tutoria automatica o verificacion de calculos con modo thinking.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia para medir el impacto de borradores por difusion frente a MTP o borradores autoregresivos en un mismo hardware.
- Servicio de inferencia multi-tenant con vLLM: el fork indicado soporta tensor parallelism de 8 y expert parallelism, lo que permite desplegar el modelo objetivo en clústeres multi-GPU con el borrador como acelerador.
- Investigacion en decodificacion especulativa para lenguas de bajos recursos: la model card publica resultados por idioma que permiten estudiar como varia la aceptacion segun la lengua y el prompt.

## Benchmarks y rendimiento

Resultados del autor a concurrencia 1, expresados como throughput (tokens por segundo) / longitud de aceptacion. Maximo de 4096 tokens generados, temperatura 1,0, top_k 20, top_p 0,95 y thinking habilitado. Para MTP se usaron 4 tokens especulativos; para ambos borradores por difusion, 15.

| Dataset | Baseline | con MTP | con borrador z-lab | con este SpecDecoder |
|---|---|---|---|---|
| gsm8k | 117,2 | 279,1/3,813 | 287,3/5,100 | 340,3/6,334 |
| math500 | 117,0 | 283,9/3,869 | 298,1/5,290 | 327,8/6,079 |
| humaneval | 116,8 | 256,0/3,521 | 228,2/3,985 | 247,0/4,557 |
| mbpp | 117,2 | 274,1/3,734 | 275,7/4,838 | 292,9/5,440 |
| mt-bench | 116,9 | 247,9/3,349 | 201,6/3,457 | 225,8/4,099 |
| birmano | 116,5 | 253,4/3,465 | 139,1/2,332 | 259,1/4,742 |
| filipino | 116,9 | 239,5/3,222 | 154,6/2,585 | 235,1/4,219 |
| indonesio | 116,9 | 228,1/3,076 | 156,4/2,619 | 198,1/3,551 |
| malayo | 116,8 | 241,4/3,269 | 170,8/2,891 | 222,9/4,033 |
| tamil | 116,9 | 245,5/3,292 | 138,6/2,297 | 245,0/4,377 |
| tailandes | 116,8 | 229,4/3,109 | 145,7/2,442 | 196,8/3,530 |
| vietnamita | 117,0 | 226,2/3,031 | 148,6/2,485 | 193,1/3,444 |

El borrador propio supera al de z-lab en todos los conjuntos y a MTP en throughput en gsm8k, math500, mbpp y birmano, con longitudes de aceptacion superiores en todos los casos. En humaneval, mt-bench y varios idiomas del sudeste asiatico, MTP logra mayor throughput pese a menor aceptacion. La model card incluye ademas una seccion de concurrencia cuyo contenido no esta completo en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: 2,9 GB de pesos en safetensors, por lo que en precision nativa requiere aproximadamente 3 GB adicionales a los del modelo objetivo.
- El modelo objetivo (397B totales, 17B activos) requiere un clúster multi-GPU; la configuracion de referencia usa tensor parallelism de 8 con expert parallelism.
- GPU recomendadas para el conjunto: H100 o A100 en nodos multiples para el modelo objetivo; el borrador en si cabe en cualquier GPU consumer con 4 GB o mas de VRAM libre.
- No es viable en una GPU consumer de forma aislada porque depende del modelo objetivo, que no cabe en hardware de consumo.
- Despliegue: fork de vLLM en la rama `prod` (github.com/nagarajankarthik/vllm/tree/prod) con `--speculative-config` indicando el metodo dflash, `num_speculative_tokens` 15, backend flash_attn y parsers qwen3 y qwen3_coder.
- Throughput medido a concurrencia 1: entre 193 y 340 tokens por segundo segun dataset, frente a los 116-117 del baseline sin decodificacion especulativa.
- Latencia y throughput a concurrencia superior: no disponibles en la informacion proporcionada (la seccion de concurrencia de la model card esta truncada).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Longitud de aceptacion (gsm8k) | Throughput (gsm8k) | Licencia |
|---|---|---|---|---|---|
| Qwen-SEA-LION-v5-397B-A17B-Plus-SpecDecoder | Borrador DFlash + XPress | 1,47B | 6,334 | 340,3 tok/s | MIT |
| z-lab/Qwen3.5-397B-A17B-DFlash | Borrador DFlash | no disponible | 5,100 | 287,3 tok/s | no disponible |
| MTP del modelo objetivo | Multi-token prediction | no disponible | 3,813 | 279,1 tok/s | la del modelo objetivo |
| Sin decodificacion especulativa (baseline) | Generacion autoregresiva | no aplica | 1,0 (sin especulacion) | 117,2 tok/s | MIT (modelo objetivo) |

El borrador propio ofrece la mayor longitud de aceptacion de la comparativa en todos los conjuntos evaluados. Frente a MTP, la ventaja en throughput no es uniforme: MTP supera a este borrador en humaneval, mt-bench, filipino, indonesio, tailandes y vietnamita, aunque con menor aceptacion.

## Limitaciones y advertencias

- No es un modelo autonomo: solo propone tokens y requiere siempre aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus como verificador.
- La calidad, los sesgos y la seguridad de las salidas son los del modelo objetivo; deben consultarse en su model card.
- La ganancia de velocidad depende del prompt, del idioma y de la concurrencia, y no es uniforme: en varios idiomas del sudeste asiatico MTP obtiene mayor throughput.
- La longitud de contexto no esta documentada en la informacion disponible.
- No se detallan tipos de cuantizacion soportados ni el volumen exacto de datos de entrenamiento.
- Requiere un fork especifico de vLLM (rama `prod`), lo que limita la portabilidad a otras pilas de inferencia y anade riesgo de mantenimiento.
- El repositorio tiene 92 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es muy limitada.
- Licencia MIT permite uso comercial, pero la del modelo objetivo debe verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus-SpecDecoder
- Modelo objetivo: https://huggingface.co/aisingapore/Qwen-SEA-LION-v5-397B-A17B-Plus
- Coleccion SEA-LION v5: https://huggingface.co/collections/aisingapore/sea-lion-v5
- Sitio de SEA-LION: https://sea-lion.ai
- Fork de vLLM (rama prod): https://github.com/nagarajankarthik/vllm/tree/prod
- Paper de referencia (Wang et al.): https://arxiv.org/abs/2608.02438
- Backbone DFlash de origen: https://huggingface.co/z-lab/Qwen3.5-397B-A17B-DFlash
- Blog de DFlash2 (Inco-AI): https://inco.ai/blog/dflash2/
- Dataset SEA-Instruct-2602: https://huggingface.co/datasets/aisingapore/SEA-Instruct-2602
- Dataset Nemotron-SFT-Math-v4: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Math-v4
- Dataset Nemotron-SFT-Competitive-Programming-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Competitive-Programming-v2
- Licencia MIT: https://mit-license.org/
