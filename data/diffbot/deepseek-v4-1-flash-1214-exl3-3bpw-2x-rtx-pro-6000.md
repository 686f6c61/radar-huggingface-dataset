# diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000 es un paquete de cuantizacion publicado por el usuario diffbot sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 218.691.507.682 parametros segun los metadatos del Hub. El paquete redistribuye los expertos enrutados en una cuantizacion EXL3 de 3 bits calibrada por el propio autor (metodo de coolbho3k), mientras que el resto de tensores conserva el formato FP8 original de DeepSeek, e incluye tablas Engram en int4 y un drafter DSpark con expertos tambien en EXL3 3 bits.

El objetivo del paquete es servir el modelo completo, con su ventana de contexto de 1 millon de tokens, en dos tarjetas RTX PRO 6000 Blackwell (sm_120, 96 GB cada una) mediante vLLM con tensor-parallel 2. Para ello, un tercio de los expertos enrutados permanece en RAM del host fijada (pinned), ejecutandose mediante kernels personalizados sm_120 en las GPU o, opcionalmente, en un runtime de CPU sobre un host grande con AVX-512. El autor reporta 309,2 tokens/s de salida en codificacion agentica multiturno con el runtime de CPU y 247,3 tokens/s decodificando frente a un prompt de codigo de 46K tokens.

La relevancia de esta publicacion radica en que demuestra una via practica para desplegar un MoE de mas de 200.000 millones de parametros con contexto de 1M en hardware de estacion de trabajo de gama alta (dos GPU de 96 GB) en lugar de en clusters de varios nodos, manteniendo una fidelidad alta respecto al checkpoint original (KL medio de 0,0068 nats en texto agentico y 98,38% de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer; el paquete incluye drafter DSpark y tablas Engram en int4 |
| Parametros totales | 218.691.507.682 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (ventana completa; cache KV FP8 de 1,07M tokens en 2,81 GiB) |
| Tipos de cuantizacion | EXL3 3 bits calibrada en expertos enrutados; FP8 de DeepSeek en el resto de tensores; int4 en tablas Engram; EXL3 3 bits en expertos del drafter DSpark |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, model-00001 a model-00048; repo de 331,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de DeepSeek en la linea V4.1-Flash (variante 1214). Esta ficha describe el paquete cuantizado, no el entrenamiento del modelo original: no se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La arquitectura MoE implica que solo una fraccion de los parametros se activa por token, lo que permite un modelo de ~218.700 millones de parametros totales con un coste de computo por token menor que el de un modelo denso del mismo tamano.

La innovacion tecnica del paquete es la estrategia de ajuste en memoria: los expertos enrutados se cuantizan a EXL3 de 3 bits con calibracion propia, mientras el resto de tensores mantiene el FP8 original para preservar calidad. Un tercio de los expertos enrutados se coloca en RAM del host fijada y se ejecuta con kernels personalizados para sm_120 (xmoe, xmoe_bulk, xmoe_do, xmoe_do_i8, fp8ar, rowtopk, sparse_mla_epilogue, mxfp8_pingpong) o con un runtime de CPU AVX-512 opcional. El paquete conserva la codificacion de prompt del modelo 1214, incluida su regla nueva para anclar tokens en argumentos de tool-call, y soporta decodificacion especulativa mediante el drafter DSpark incluido.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (la model card menciona etiquetas think; los benchmarks GSM8K-200 y HumanEval se midieron con thinking desactivado y decodificacion greedy).
- Generacion de codigo: HumanEval del 98,2% en el paquete cuantizado.
- Razonamiento matematico: GSM8K-200 del 98,5%.
- Tool calling / function calling: el paquete conserva la codificacion de prompt del 1214, incluida la regla de anclaje de tokens en argumentos de tool-call; en 78 turnos agenticos retenidos eligio la misma siguiente herramienta que el original en 76.
- Razonamiento agentico multiturno: evaluado con 104 turnos de 13 sesiones retenidas de codificacion agentica con tool calls (prompts de 10,65M tokens).
- Contexto largo de 1M tokens: prueba de aguja en pajar superada con un prompt de 1.032.034 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Entrada de imagen: la model card indica que la entrada de imagen solo se ha comprobado con una prueba de sondeo (probe-checked), no con evaluacion completa.

## Casos de uso

- Codificacion agentica multiturno en produccion: el paquete esta ajustado para sesiones largas con tool calls; el autor reporta 309,2 tokens/s de salida en una sesion agentica con el runtime de CPU y 127,2 tokens/s agregados con 4 sesiones concurrentes, lo que lo hace adecuado para agentes de codigo que encadenan decenas de turnos con definiciones de herramientas en cada peticion.
- Analisis de repositorios completos: con 1M tokens de contexto y 1,07M tokens de cache KV FP8, se puede cargar un codebase grande en un unico prompt; el autor reporta 15.016 tokens/s de prefill nuevo a 40K tokens y 91,7 s para prellenar 1.032.034 tokens.
- Asistentes de codigo con ventana de 46K tokens: el paquete decodifica a 247,3 tokens/s frente a un prompt de codigo de 46K, adecuado para autocompletado y edicion asistida en IDE con contexto de archivo amplio.
- Servicio de API compatible con OpenAI: el quick start levanta una API OpenAI-compatible en el puerto 8000 con el nombre de modelo deepseek-v4.1-flash, lo que permite integrarlo en pipelines existentes sin reescribir clientes.
- Evaluacion y benchmarking de cuantizaciones: el repo incluye scripts de KL, benchmarks y pruebas (needle-test.py, test-toolcall.py, test-image.py), util para investigadores que quieran medir el impacto de la cuantizacion EXL3 3 bits frente al checkpoint FP8 original.
- Razonamiento matematico y resolucion de problemas: con GSM8K-200 del 98,5% y HumanEval del 98,2%, es adecuado para tareas de matematicas y generacion de codigo en entornos donde no se requiere el checkpoint completo sin cuantizar.
- Despliegue en estacion de trabajo de dos GPU: para equipos con dos RTX PRO 6000 Blackwell de 96 GB, permite servir un MoE de ~218.700 millones de parametros con contexto de 1M sin cluster, con la opcion de activar el runtime de CPU AVX-512 para maximizar throughput.

## Benchmarks y rendimiento

Calidad (KL en nats, menor es mejor; acuerdo top-1 con el original 1214; GSM8K-200 y HumanEval con thinking desactivado y decodificacion greedy):

| Modelo | KL texto neutro | KL codigo | KL agentico | GSM8K-200 | HumanEval |
|---|---:|---:|---:|---:|---:|
| Original 1214, segunda ejecucion (suelo de ruido) | 0,0056 · 97,49% | 0,0041 · 98,40% | 0,0026 · 99,03% | — | — |
| Este paquete, runtime de CPU | 0,0377 · 93,76% | 0,0257 · 96,17% | 0,0068 · 98,38% | 98,5% | 98,2% |

Rendimiento (2× RTX PRO 6000 Blackwell Max-Q a 300 W, host AMD Threadripper PRO 9995WX):

| Configuracion | Codificacion agentica, 1 sesion | Codigo, 1 stream (prompt 46K) | Prefill nuevo (40K tokens) | Agregado bajo carga | Contexto |
|---|---:|---:|---:|---|---|
| Runtime de CPU (CPU_EXPERTS=1) | 309,2 tok/s | 247,3 tok/s | 15.016 tok/s | 4 sesiones agenticas 127,2; cuatro streams de 46K 483,3 | Ventana de 1M; cache KV FP8 de 1,07M tokens en 2,81 GiB |
| Solo GPU (por defecto) | 238,2 tok/s | 195,4 tok/s | 11.510 tok/s | 4 sesiones agenticas 110,6; cuatro streams de 46K 386,8 | Ventana de 1M; cache KV FP8 de 1,07M tokens |

A 1M tokens con runtime de CPU: un prompt de 1.032.034 tokens se prellena en 91,7 s (11.255 tokens/s), se encuentra la aguja y las tarjetas alcanzan picos de 95.179 y 94.771 MiB de 97.887 MiB. En 78 turnos agenticos de codificacion retenidos, el paquete eligio la misma siguiente herramienta que el original 1214 en 76.

## Requisitos de hardware

- VRAM: dos GPU sm_120 con 96 GB cada una; el autor indica que el plan de expertos en host asume dos tarjetas de 96 GB con ~2,5 GB por tarjeta ocupados por otro proceso. Picos medidos a 1M tokens: 95.179 y 94.771 MiB de 97.887 MiB.
- GPU recomendadas: 2× NVIDIA RTX PRO 6000 Blackwell (sm_120), con driver CUDA 13. No cabe en GPU de consumo (RTX 4090, etc.) por el tamano del paquete (332 GB) y la necesidad de dos tarjetas de 96 GB.
- RAM del host: ~260 GiB libres; disco: 340 GB.
- CPU del host: para el runtime de CPU opcional, se requiere un host x86_64 con AVX-512 (VNNI, VBMI, VBMI2) y muchos nucleos y canales de memoria; el runtime debe compilarse en la maquina de servicio y puede ser mas lento que solo GPU en CPU pequenas. El autor uso un AMD Threadripper PRO 9995WX.
- Opciones de despliegue: vLLM con tensor-parallel 2 (API OpenAI-compatible en el puerto 8000, modelo deepseek-v4.1-flash); Docker con NVIDIA container toolkit; kernels personalizados compilados con kernels/build.sh (~6 min); runtime de CPU opcional con cpuexp/build.sh y CPU_EXPERTS=1.
- Latencia y throughput: ver la tabla de benchmarks; 309,2 tokens/s de salida en codificacion agentica con runtime de CPU, 247,3 tokens/s con prompt de 46K, 15.016 tokens/s de prefill nuevo a 40K y 91,7 s para prellenar 1.032.034 tokens.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (original, FP8) | ~218,7 mil millones (metadatos del paquete) | 1M tokens | Referencia; KL 0,0026-0,0056 nats frente a si mismo (suelo de ruido) | no disponible en esta ficha | Hugging Face (deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| Este paquete (EXL3 3 bits, 2× RTX PRO 6000) | ~218,7 mil millones | 1M tokens | KL 0,0068-0,0377 nats; GSM8K-200 98,5%; HumanEval 98,2% | MIT | Hugging Face (diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de otros modelos de la misma categoria (mismo tamano o misma tarea), por lo que la comparativa se limita al checkpoint original frente a su cuantizacion.

## Limitaciones y advertencias

- Dos cambios de prefill son con perdida: all-reduce en 8 bits y kernel int8 decode-once; el autor indica que cada uno queda dentro del ruido de KL de la version anterior y que se pueden desactivar con DS41_FP8AR=0 / DO_INT8=0.
- La evidencia de calidad se limita a la tabla de KL, GSM8K-200, HumanEval, pruebas de tool-call y needle; no hay una suite completa de benchmarks. La entrada de imagen solo se ha comprobado con una prueba de sondeo.
- El plan de expertos en host asume dos tarjetas de 96 GB con ~2,5 GB por tarjeta ocupados por otro proceso y esta ajustado para codificacion agentica larga; cargas con enrutamiento distinto usan mas expertos en host.
- El runtime de CPU necesita una CPU AVX-512 grande, debe compilarse en el host de servicio y puede ser mas lento que solo GPU en CPU pequenas; el enrutamiento de filas de draft (draft-row routing) del runtime de CPU aparece truncado en la model card.
- La cuantizacion a 3 bits introduce degradacion medible frente al original: el KL en texto neutro pasa de 0,0056 a 0,0377 nats y el acuerdo top-1 baja del 97,49% al 93,76%.
- Riesgo de alucinacion: no se proporcionan datos especificos; aplican las advertencias habituales de un modelo de lenguaje de este tamano.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- La licencia del paquete es MIT, pero la del modelo base no se detalla en la informacion proporcionada; conviene verificar la licencia de deepseek-ai/DeepSeek-V4.1-Flash-1214 antes de uso comercial.
- El paquete depende de kernels personalizados sm_120 y de una imagen Docker concreta (dsv41-flash-1017-exl3-3bpw-sm120); no es portable a otras arquitecturas de GPU sin recompilar.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/diffbot/DeepSeek-V4.1-Flash-1214-EXL3-3bpw-2x-RTX-PRO-6000
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Documentacion interna del repo (referenciada en la model card): docs/HOW-IT-FITS.md, recipe/README.md, recipe/results/RESULTS.md, recipe/kl/README.md, recipe/plans/README.md, recipe/cpuexp/README.md, recipe/serve/serve.sh
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
