# JMNI-Labs/Inkling-2-Mini-FLARE

## Resumen

Inkling-2-Mini-FLARE es un paquete de inferencia optimizado, no un modelo entrenado desde cero. Lo publica JMNI-Labs sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE y capas "looped" (24 capas fisicas que se recorren hasta 48 veces de forma logica), con capacidad de vision y uso de herramientas TML. El paquete empaqueta pesos y kernels especificos para servir el modelo en GPUs Blackwell de un solo dispositivo, junto con un drafter de decodificacion especulativa de 5 capas (incoai/Inkling-2-Mini-DFlash2) que propone 7 tokens por ronda.

La propuesta de valor esta en la eficiencia de despliegue: mantiene la precision del checkpoint original (BF16 en `lm_head`, MXFP8 en las capas L20-23 y expertos NVFP4), aplica cuantizacion NVFP4 a la cache KV, usa kernels propios (`b12x.moe.situ_moe` con escalas CSF inline) y decodificacion especulativa adaptativa. Con ello consigue servir un contexto de hasta 1M tokens en una RTX 5090 de 32 GiB (18,6 GiB de pesos, 9,77 GiB de cache KV) o en una DGX Spark GB10 de 121 GiB (82,6 GiB de cache KV).

Es relevante ahora porque demuestra que un modelo MoE con vision y contexto de un millon de tokens puede ejecutarse en hardware consumer de gama alta (RTX 5090, SM120) con throughput agregado superior a 1.500 tok/s a concurrencia 16, sin perder calidad medible en GSM8K (94,5%) frente a un control con KV en FP8. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas "looped" (24 fisicas, 48 logicas), atencion relativa 4D-TMA, vision y tool use TML |
| Parametros totales | no disponible (repo de 88,1 GB; pesos cargados 21,02 GiB en gb202-tp1) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | BF16 (`lm_head`), MXFP8 (capas L20-23), NVFP4 (expertos), NVFP4 `4o6k` (cache KV en gb202-tp1), FP8 nativo (KV en gb10-tp1), NVFP4 (cabezas del drafter) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | paquetes Flare (ramas `gb202-tp1` y `gb10-tp1`); safetensors/GGUF no disponible |
| Drafter de decodificacion especulativa | incoai/Inkling-2-Mini-DFlash2, 5 capas, 7 tokens draft por ronda |
| Hardware objetivo | 1x RTX 5090 (GB202, SM120, 32 GiB) o 1x DGX Spark (GB10, SM121, 121 GiB) |
| Concurrencia maxima | C16 en gb202-tp1; C32 en gb10-tp1 |
| Capacidad de imagenes | 4 imagenes |
| Chunk de prefill | 8.192 tokens |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atencion relativa 4D-TMA y un esquema de capas "looped": 24 capas fisicas que se ejecutan hasta 48 veces de forma logica, lo que permite profundidad efectiva sin duplicar pesos. Incluye un modulo de vision (pipeline image-text-to-text) y soporte de uso de herramientas TML. El paquete FLARE no reentrena el modelo: preserva la precision del checkpoint y sustituye el stack de inferencia por kernels propios.

Las innovaciones tecnicas del paquete se centran en el rendimiento: kernel `b12x.moe.situ_moe` con escalas CSF inline sin perdida (ahorra 0,6 GiB de VRAM y duplica la velocidad de prefill en gb10-tp1), atencion relativa 4D-TMA especifica para SM120, Split-K QKV en Tensor Cores, `VecResidualMixKernel`, commit de verificacion por lotes y poda de cubins. La decodificacion especulativa usa el drafter DFlash2 de 5 capas con ventana deslizante de 2.048 en gb10-tp1 (sin paginas KV globales para el draft) y verificacion estocastica fusionada en Triton. En gb202-tp1 el drafter va integrado en el nucleo con cuantizacion NVFP4 de las cabezas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con verificacion greedy exacta en pruebas de matematicas (MATH20 y HARD10 al 100%).
- Razonamiento matematico y resolucion de problemas tipo GSM8K (94,5% en prueba pareada de 200 items).
- Generacion de codigo: probado con flujos largos (juegos HTML) y benchmarks de coding con mediana de 509,7 tok/s.
- Vision: pipeline image-text-to-text con soporte de hasta 4 imagenes por peticion.
- Tool calling / function calling mediante el mecanismo TML del modelo base.
- Capacidades de agente y razonamiento multi-paso (multi-step reasoning).
- Contexto largo extremo: recuperacion exacta de passkey hasta 766K tokens en pruebas Needle-in-a-Haystack.
- Decodificacion especulativa adaptativa con 7 tokens draft por ronda y verificacion estocastica fusionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales completos de cliente y documentacion de producto en una sola ventana sin truncar; la concurrencia C16/C32 permite atender varias sesiones simultaneas con aislamiento verificado (8/8 sin fugas en prueba de cross-talk).
- Analisis de documentos extensos con imagenes: con pipeline image-text-to-text y 4 imagenes por peticion, se pueden procesar informes escaneados, graficos y tablas junto a texto largo; la ventana de 1M tokens cubre contratos o expedientes completos.
- Generacion de codigo en produccion: el soporte de tool calling y los 509,7 tok/s de mediana en coding permiten integrarlo en pipelines de CI/CD para generar parches, tests o documentacion, con verificacion de sintaxis mediante herramientas externas.
- Agentes autonomos con razonamiento multi-paso: el modelo puede planificar y ejecutar secuencias de llamadas a herramientas manteniendo el estado en contexto largo, adecuado para orquestacion de tareas y RPA cognitiva.
- Recuperacion aumentada sobre corpus masivos: la recuperacion exacta de passkeys hasta 766K tokens lo hace apto para sistemas RAG que necesitan inyectar grandes volumentes de contexto sin perder informacion en posiciones intermedias (probado a profundidades del 10%, 50% y 90%).
- Despliegue en estaciones de trabajo con una sola GPU: en una RTX 5090 de 32 GiB cabe el modelo completo con 917.504 tokens de cache KV, lo que permite prototipar y servir aplicaciones de contexto largo en hardware consumer de gama alta sin cluster.
- Servicio de inferencia de alta concurrencia en DGX Spark: con 121 GiB de VRAM y 5,17 millones de tokens de cache KV, puede servir hasta 32 peticiones concurrentes para equipos de investigacion que necesitan un endpoint local con vision y contexto de 1M.

## Benchmarks y rendimiento

Datos medidos por el autor en RTX 5090 32 GiB (SM120), LIL Bench v0.8.0, temperatura 1, duracion 20 s, max_tokens 2048.

Throughput agregado de decodificacion (tok/s):

| Contexto \ Concurrencia | C=1 | C=4 | C=8 | C=16 |
|---|---:|---:|---:|---:|
| 0 | 251,6 | 666,2 | 1.079,2 | 1.591,8 |
| 8k | 247,0 | 673,5 | 1.004,7 | 1.472,0 |
| 32k | 259,8 | 627,9 | 980,9 | 1.361,6 |

Coding Peak (5 ejecuciones secuenciales C=1):

| Metrica | Valor |
|---|---:|
| Mediana tok/s | 509,7 |
| Media tok/s | 516,3 |
| Maximo tok/s | 562,0 |
| Minimo tok/s | 494,6 |
| Ejecuciones con CJK | 0 |

Prefill (solicitudes Scout):

| Contexto | Tokens | TTFT (s) | Prefill cliente (tok/s) |
|---|---:|---:|---:|
| 8k | 8.191 | 0,50 | 16.308 (abbench en caliente: 23.446) |
| 32k | 32.291 | 1,51 | 21.413 (abbench en caliente: 22.957) |
| 64k | 64.433 | 3,16 | 20.395 |

Calidad y cualificacion (gb202-tp1):

| Prueba | Resultado | Notas |
|---|---|---|
| GSM8K pareado 200 items (t=0,0, C=16, seed=42) | 189/200 (94,5%) | +1,0 pp frente a control con KV en FP8 (187/200, McNemar exacto p=0,625); 2.051,7 tok/s agregados |
| MATH20 / HARD10 | 30/30 (100%) | Verificacion greedy exacta |
| Needle-in-a-Haystack (8K-766K, profundidades 10%/50%/90%) | 21/21 PASS | Recuperacion exacta de passkey hasta 766K tokens |
| Aislamiento de cross-talk (C=8) | 8/8 PASS | 0 fugas entre sesiones concurrentes |
| Suite de servidor y vision (test_inkling2_mini.py) | 5/5 PASS | Concurrencia, streaming |

Datos adicionales de `abbench` y `realwork` en gb202-tp1: media de 8 prompts a C=1 de 337,0 tok/s (math 563,0; json 469,9; code2 322,5), 620,2 tok/s a C=4 y 1.561,0 tok/s a C=16; coding realwork a C=1 de 443,4 tok/s y a C=4 de 1.091,4 tok/s; tres flujos largos de juegos HTML con medias de 384,5, 388,3 y 375,6 tok/s (pico 599 tok/s).

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18,6 GiB de pesos (21,02 GiB cargados) en gb202-tp1; cache KV de 9,77 GiB para 917.504 tokens con NVFP4 `4o6k` en RTX 5090. En gb10-tp1, 18,6 GiB de pesos y 82,6 GiB de cache KV para 5.171.200 tokens.
- GPU recomendadas: 1x NVIDIA RTX 5090 (GB202, SM120, 32 GiB) o 1x DGX Spark (GB10, SM121, 121 GiB). Los kernels estan compilados para SM120/SM121; no se menciona soporte para A100, H100 ni otras arquitecturas.
- Cabe en GPU consumer: si, en RTX 5090 de 32 GiB, con arranque en frio de 4,84 s y C16.
- Opciones de despliegue: exclusivamente mediante `flare run` (NVIDIA hyperflare-inference) con las revisiones `gb202-tp1` o `gb10-tp1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,50 s para 8k, 1,51 s para 32k y 3,16 s para 64k; decodificacion de 251,6 tok/s a C=1 y 1.591,8 tok/s agregados a C=16 en contexto vacio.
- Firma de produccion: todas las ramas estan firmadas por JMNI-Labs (huella de clave publica `db3c7645da6e0e04b4ca6dcc031286f476827d15d58b461d6db522f966f2d44d`); en scripts headless hay que pasar `--dangerously-accept-publisher JMNI-Labs --dangerously-approve-key <huella>` en el primer arranque.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento del modelo base ni de alternativas comparables de la misma categoria (MoE con vision y contexto de 1M). La comparativa interna entre las dos ramas del paquete es la siguiente:

| Aspecto | gb202-tp1 (RTX 5090) | gb10-tp1 (DGX Spark) |
|---|---|---|
| VRAM total | 32 GiB | 121 GiB |
| Pesos | 18,6 GiB (21,02 GiB cargados) | 18,6 GiB |
| Cache KV | 9,77 GiB / 917.504 tokens (NVFP4 4o6k) | 82,6 GiB / 5.171.200 tokens (FP8 nativo) |
| Concurrencia | C16 | C32 |
| Drafter | DFlash2 integrado, cabezas NVFP4 | DFlash2 ventana 2.048, verificacion Triton fusionada |
| Arranque en frio | 4,84 s | no disponible |
| Prefill | 16.308-23.446 tok/s | ~2x mas rapido que sin CSF (segun autor) |

## Limitaciones y advertencias

- No es un modelo nuevo: es un paquete de inferencia sobre thinkingmachines/Inkling-2-Mini. Los sesgos y riesgos de alucinacion del modelo base no se documentan en la informacion disponible.
- Idiomas soportados no disponibles; no se puede garantizar calidad fuera de los idiomas del modelo base.
- Dependencia total del runtime Flare (NVIDIA hyperflare-inference): no hay pesos en formato estandar (safetensors/GGUF) ni soporte para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- Los kernels estan compilados para SM120 (RTX 5090) y SM121 (DGX Spark); no se garantiza funcionamiento en A100, H100, RTX 4090 ni otras GPUs.
- La verificacion de firma del publicador exige en entornos headless el uso de flags `--dangerously-*` en el primer arranque, lo que introduce un paso manual y un riesgo operativo si se automatiza sin control.
- La cuantizacion NVFP4 de la cache KV puede degradar tareas sensibles a precision; el autor reporta una diferencia de +1,0 pp en GSM8K frente a FP8 KV, pero con p=0,625 (no significativa estadisticamente).
- Los benchmarks se han medido en una unica configuracion (RTX 5090, LIL Bench 0.8.0, temperatura 1, 20 s); no hay datos de otras cargas ni de produccion sostenida.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el drafter tienen sus propias condiciones que deben verificarse por separado.
- El contexto maximo anunciado es de 1M tokens, pero la recuperacion exacta solo se ha verificado hasta 766K tokens en Needle-in-a-Haystack.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JMNI-Labs/Inkling-2-Mini-FLARE
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime Flare (NVIDIA hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Rama gb202-tp1: https://huggingface.co/JMNI-Labs/Inkling-2-Mini-FLARE/tree/gb202-tp1
- Rama gb10-tp1: https://huggingface.co/JMNI-Labs/Inkling-2-Mini-FLARE/tree/gb10-tp1
