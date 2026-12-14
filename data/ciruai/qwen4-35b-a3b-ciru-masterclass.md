# ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS

## Resumen

Qwen4-35B-A3B-Ciru-MASTERCLASS es una cuantizacion optimizada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario ciruai en Hugging Face bajo licencia Apache 2.0. Se distribuye como un paquete GGUF de 62,8 GB orientado especificamente a la inferencia en hardware AMD Strix Halo (arquitectura gfx1151), con un stack de servido propio denominado Loom y un conjunto de optimizaciones de decodificacion especulativa bautizadas como DFlash2 y MTP. El modelo es multimodal (image-text-to-text), por lo que acepta tanto texto como imagenes como entrada.

La propuesta de valor no reside en un nuevo entrenamiento, sino en una cadena de cuantizacion y calibracion muy agresiva: el autor afirma una perdida de 0 ULP (bit-exacta) respecto al modelo en BF16 en las pruebas que documenta, combinando Col-GPTQ exacto, calibracion Hessiana por experto (al tratarse de un modelo MoE), un `lm_head` especializado en codigo y un proyector de vision en BF16. Sobre esa base se anade un drafter de decodificacion especulativa de 285,5 MiB que acelera la generacion entre 1,65x y 3,60x segun la carga de trabajo.

Es relevante ahora porque demuestra que es posible servir un modelo de gran tamano con contexto de hasta 1M de tokens en una maquina de escritorio con memoria unificada (AMD Ryzen AI Max+ 395, 128 GB), alcanzando velocidades de generacion de 185 tok/s agregados y prefill de aproximadamente 3.900 tok/s, algo que tradicionalmente requeria GPUs de datacenter. La version 6.1 anade cache de prefijos para agentes, un preset de prefill de 8K y un modo opcional para equipos de 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con proyector de vision; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (aproximado por el nombre; metadatos del Hub reportan 395.158.784 parametros en los pesos publicados) |
| Parametros activos | 3B (aproximado por el sufijo A3B del nombre) |
| Longitud de contexto | Hasta 1M de tokens en el preset insignia; 256K por peticion en el modo de 64 GB |
| Tipos de cuantizacion | GGUF con mezcla: nucleo G4 (Col-GPTQ exacto), PLE en Q8_0, drafter hibrido Q4_K, proyector de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 62,8 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y aproximadamente 3B activos por token, segun indica el propio nombre del checkpoint. Sobre el, ciruai aplica una cadena de cuantizacion post-entrenamiento: cuantizacion Col-GPTQ exacta con descomposicion de Cholesky Hessiana (CD), calibracion especifica por experto enrutado para el MoE, un `lm_head` afinado para codigo y una tabla PLE (probablemente embedding posicional o de capas) en Q8_0 exacto. El proyector de vision se mantiene en BF16 para preservar la calidad multimodal.

La innovacion tecnica mas destacable es el sistema de decodificacion especulativa DFlash2, un drafter hibrido Q4_K con compuerta de rafaga (burst-gated) que pasa de B=8 a B=16, junto con una seleccion de ancho de verificacion mediante Dinkelbach logistica calibrada en 16 slots y una shortlist de `lm_head` de borrador Wave32 G4 de 98K. El autor documenta paridad bit-exacta (0 ULP) en la verificacion para M=1..16, es decir, que la salida acelerada es identica a la del modelo autoregresivo plano. Se mantiene tambien un drafter MTP-3 (multi-token prediction de 3 tokens) para escenarios de alta concurrencia. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) activable mediante `enable_thinking`.
- Generacion de codigo: los benchmarks internos incluyen tareas de refactorizacion, algoritmos (Dijkstra con `heapq`) y derivaciones matematicas.
- Razonamiento matematico: la prueba de derivacion Ridge alcanza 215,51 tok/s con el drafter DFlash2.
- Vision: pipeline image-text-to-text con proyector BF16, capaz de procesar imagenes junto a texto.
- Salida estructurada: prueba especifica de generacion de JSON (especificacion de cluster de 4 nodos).
- Contexto largo: recuperacion verificada sobre prompts de 8.539 tokens y soporte de hasta 1M de tokens en el preset insignia.
- Cache de prefijos para agentes: 16 slots por preset, con reanudacion dentro de 770 tokens del final del prompt anterior en una repeticion de agente de 12 turnos, y 79,8% de tokens de prompt servidos desde cache.
- Servicio concurrente: hasta c=32 peticiones con el preset `he-fast-c32` (615,4 tok/s en HumanEvalSweep).
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Asistencia de codigo en local: el modelo puede refactorizar clases completas (la prueba de `TokenBucketLimiter` alcanza 290,15 tok/s con DFlash2), lo que lo hace adecuado para un IDE o un agente de programacion que necesite respuestas rapidas sin salir de la maquina del desarrollador.
- Agentes conversacionales multi-turno: la cache de prefijos de 16 slots evita releer el historial completo en cada turno; en una repeticion de 12 turnos, el 79,8% de los tokens de prompt salieron de cache, lo que reduce coste y latencia en flujos de agente con historial largo.
- Analisis de documentos extensos con imagenes: el contexto de hasta 1M de tokens y el proyector de vision permiten procesar informes, contratos o articulos con figuras en una sola peticion, con prefill de aproximadamente 3.900 tok/s en el preset de 16K.
- Generacion de JSON y salidas estructuradas para integracion de sistemas: la prueba de especificacion de cluster en JSON a 178,47 tok/s sugiere su uso en pipelines que necesiten datos estructurados validables.
- Razonamiento matematico y derivaciones tecnicas: la velocidad en tareas de derivacion (215,51 tok/s) lo hace viable para asistentes de analisis que resuelven problemas paso a paso con modo de pensamiento activado.
- Despliegue en estaciones de trabajo con memoria unificada: con 128 GB de RAM unificada en un Ryzen AI Max+ 395 se sirven cuatro peticiones concurrentes de 95K a 123K tokens con un pico de 50,6 GiB, lo que permite montar un servidor de inferencia interno sin GPU dedicada.
- Recuperacion aumentada sobre corpus largos: la prueba de recuperacion sobre 8.539 tokens a 188,25 tok/s encaja en sistemas RAG que inyectan muchos fragmentos en el contexto.

## Benchmarks y rendimiento

Resultados internos del autor sobre AMD Strix Halo 128 GB con Loom 0.3.0, suite sellada de 6 prompts, `max_tokens=256`, `temperature=0`, `enable_thinking=False`, 1.530 tokens tras el primero. Todas las salidas verificadas 6/6 bit-exactas (0 ULP) frente a autoregresivo plano y MTP-3.

| Carga de trabajo | AR plano (`vision-ar`) | MTP-3 v5.7 (`vision-mtp-1m-c8`) | DFlash2 v6.0 (`vision-dflash-1m-c8`) | vs. v5.7 | vs. AR |
|---|---:|---:|---:|---:|---:|
| Codigo (Dijkstra con `heapq`) | 78,45 tok/s | 141,55 tok/s | 172,19 tok/s | +21,6% | 2,19x |
| Matematicas (derivacion Ridge) | 80,54 tok/s | 157,23 tok/s | 215,51 tok/s | +37,1% | 2,68x |
| JSON (cluster de 4 nodos) | 80,55 tok/s | 159,18 tok/s | 178,47 tok/s | +12,1% | 2,22x |
| Prosa (ensayo WHT PTQ) | 79,70 tok/s | 126,36 tok/s | 131,66 tok/s | +4,2% | 1,65x |
| Refactor (`TokenBucketLimiter`) | 80,55 tok/s | 174,45 tok/s | 290,15 tok/s | +66,3% | 3,60x |
| Contexto largo (recuperacion 8.539 tok) | 78,92 tok/s | 141,04 tok/s | 188,25 tok/s | +33,5% | 2,39x |
| Agregado 6 prompts (1.530 tok) | 79,78 tok/s | 148,36 tok/s | 185,16 tok/s | +24,8% | 2,32x |

Otros datos reportados:

| Metrica | Valor |
|---|---|
| Modo pensamiento (`enable_thinking=True`, greedy) | 212,23 tok/s (2,71x frente a AR plano) |
| Muestreo estocastico por defecto (T=1.0, top_p=0.95, top_k=20) | 170,78 tok/s |
| Concurrencia c=4 en `vision-dflash-1m-c8` | 201,68 tok/s agregados (65,98 / 69,39 / 67,57 / 55,13 tok/s) |
| Concurrencia c=32 con `he-fast-c32` | 615,4 tok/s en HumanEvalSweep |
| Prefill 16-20K tokens (16K chunks) | 3.941 tok/s |
| Prefill 33-45K tokens (16K chunks) | 3.920 tok/s |
| Prefill 66-79K tokens (16K chunks) | 3.868 tok/s |
| Prefill 16-20K tokens (8K chunks) | 3.893 tok/s |
| Prefill 33-45K tokens (8K chunks) | 3.830 tok/s |
| Prefill 66-79K tokens (8K chunks) | 3.756 tok/s |
| Prompt de 76K en modo 64 GB | 3.773 tok/s |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (gfx1151), concretamente el Ryzen AI Max+ 395 con 128 GB de memoria unificada.
- Modo de 64 GB: preset `vision-dflash-64gb` con `--memory_bytes=40802189312` (38 GiB de pool) y lectura de la tabla PLE de 20,3 GiB a traves de cache de ficheros; el servidor completo queda por debajo de 58,3 GiB.
- Mapeo de GPU: se recomienda que la GPU mapee al menos 40 GiB, por ejemplo con el parametro de kernel `ttm.pages_limit=10485760`.
- Memoria observada: cuatro peticiones concurrentes de 95K a 123K tokens alcanzaron un pico de 34,7 GiB de pool mas 15,9 GiB de PLE en cache (50,6 GiB totales).
- Despliegue: servidor Loom 0.3.0 (con parche de ciruai para checkpoints de prefijo) mediante `loom-serve`; se invoca con `--model=./ciru-masterclass/model.json`, un preset y `--device=amdgpu://?completion_spin_ns=4294967295`, `--pool_backing=elastic`, `--listen` y `--heartbeat_ms`.
- Presets disponibles: `vision-dflash-1m-c8` (insignia), `vision-dflash-1m-c8-prefill8k`, `vision-dflash-64gb`, `vision-mtp-1m-c8`, `he-fast-c32`, `he-fast-c64`, `vision-ar`.
- VRAM estimada en GPU dedicada: no disponible (el modelo esta empaquetado y optimizado para memoria unificada AMD; no se documentan requisitos para A100, H100 o RTX 4090).
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no documentadas en la informacion disponible.
- Latencia por paso reportada: 12,53 ms en AR plano dentro de la escalera de ablacion.

## Comparativa con modelos similares

No se dispone de datos de comparacion con modelos de la misma categoria en la informacion proporcionada. El propio autor compara contra las variantes internas del mismo modelo base (AR plano, MTP-3 v5.7 y DFlash2 v6.0), cuyos resultados figuran en la seccion de benchmarks. Para alternativas externas de 35B MoE con aproximadamente 3B activos, contexto largo y licencia permisiva, la informacion disponible no permite establecer una comparacion con cifras verificables, por lo que se indica "no disponible".

## Limitaciones y advertencias

- El modelo es una cuantizacion, no un entrenamiento nuevo: hereda los sesgos y limitaciones del Qwen4-35B-A3B original, sobre el que no se aporta informacion de composicion de datos ni de alineacion.
- La afirmacion de perdida 0 ULP se refiere a las pruebas internas del autor (6 prompts, 1.530 tokens, greedy, sin pensamiento); no constituye una garantia general de equivalencia bit-exacta en todas las entradas.
- El rendimiento reportado esta medido exclusivamente en AMD Strix Halo con Loom; no hay datos de latencia o throughput en GPUs NVIDIA ni en otros backends, por lo que extrapolar las cifras es arriesgado.
- El contexto de 1M de tokens solo esta disponible en el preset insignia; el modo de 64 GB limita cada peticion a 256K tokens.
- El preset de 64 GB no carga el drafter MTP-3 y excluye los presets de 8, 32 y 64 filas, de modo que las capacidades de concurrencia se reducen en ese modo.
- El uso de 8K de prefill reduce el rendimiento de prefill entre un 1% y un 3% y libera unos 11 GiB de memoria de trabajo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en produccion ni sobre la calidad de la cuantizacion en dominios distintos de los probados.
- No se documentan idiomas soportados, por lo que el comportamiento multilingue no puede verificarse a partir de la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la documentacion; es esperable el comportamiento tipico de un modelo de 35B MoE con 3B activos, especialmente en tareas de recuperacion con contexto muy largo.
- El stack de servido (Loom, DFlash2, parches de prefijo) es especifico del autor y no forma parte de ecosistemas estandar como vLLM o llama.cpp, lo que incrementa el coste de mantenimiento y limita la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ciruai/Qwen4-35B-A3B-Ciru-MASTERCLASS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de investigacion v5.2 a v6.0 con graficas: https://rcs.ciru.ai/research/ciru-masterclass
- Recibo de benchmarks v6.1 (Sozo): benchmarks/v61-cache-64gb-sozo.json (ruta relativa dentro del repositorio del modelo)
