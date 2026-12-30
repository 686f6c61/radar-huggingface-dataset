# gzmo/GZ-Dory1-4B-GGUF

## Resumen

GZ-Dory1-4B-GGUF es una publicacion de pesos cuantizados en formato GGUF del modelo nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16, un transformer de tipo "looped" (nGPT, normalized GPT) de aproximadamente 4.000 millones de parametros desarrollado por NVIDIA Nemotron Labs y redistribuido por el usuario gzmo. El modelo base emplea 72 subcapas fisicas (16 de entrada, 40 recurrentes y 16 de salida) que se ejecutan en bucle con un numero configurable de iteraciones (L), lo que permite escalar la profundidad computacional en inferencia sin aumentar el numero de pesos. Este release aplica un post-entrenamiento propio (LoRA multi-etapa, destilacion de profundidad y RL con DAPO/GRPO sobre openai/gsm8k) y una cuantizacion mixta sin tensores BF16 orientada a ejecucion en llama.cpp.

La relevancia practica del release es doble. Por un lado, elimina todos los tensores BF16 (mantiene las 217 escalas 1-D del nGPT en F32), de modo que el modelo puede ejecutarse nativamente en GPUs Pascal y Turing antiguas, como una GTX 1070 de 8 GiB, ademas de Ampere, Ada y Blackwell. Por otro lado, el autor reporta mejoras estadisticamente significativas frente a la version upstream congelada en IFEval (strict prompt, 541 items; +6,28 pp, p=0,00059) y GSM8K (1.319 items; +2,96 pp), con el modo "thinking off" (`enable_thinking=False`) como objetivo de optimizacion. No obstante, hay que tener en cuenta que la arquitectura Dory requiere un fork especifico de llama.cpp, por lo que no es un GGUF estandar ejecutable en cualquier build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (nGPT, normalized GPT) con 72 subcapas fisicas: 16 de entrada, 40 recurrentes y 16 de salida; inferencia en bucle con numero de iteraciones L configurable |
| Parametros totales | 3.975.229.440 (aproximadamente 4B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Hasta 32.768 tokens segun el ejemplo de despliegue del autor (`-c 32768`); la longitud de contexto nativa del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | Dos variantes GGUF: (1) mixta `RecQ8-IOQ5-imatrix-qad` (bloques recurrentes blk.16..55 en Q8_0, bloques de entrada/salida en Q5_K_M con imatrix, embeddings y LM head en F16, 217 escalas 1-D en F32) y (2) uniforme `Q5_K_M` (opt-v2) con embeddings/head en F16 y escalas 1-D en F32; ambas con cero tensores BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | openmdw-1.1 (etiquetada como `other` en el Hub; enlace: https://openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (libreria `gguf`), dos ficheros: 4,1 GB y 3,5 GB |

## Arquitectura y entrenamiento

El modelo base es un nGPT (normalized GPT) de tipo looped transformer: en lugar de apilar decenas de capas distintas, dispone de 72 subcapas fisicas divididas en 16 de entrada, 40 recurrentes y 16 de salida, y aplica las subcapas recurrentes en bucle un numero variable de veces (L). El release evalua por defecto con L=2 y cache KV recurrente en modo `last_loop`, y soporta decodificacion especulativa propia (`--spec-dory-draft-loops 1`, `--spec-draft-n-max 6`) que reutiliza las iteraciones bajas del bucle como borrador sin VRAM adicional de pesos. El modelo incorpora 217 vectores de escala 1-D caracteristicos de nGPT, que en esta cuantizacion se conservan en F32 y se recalibran tras la cuantizacion mediante un procedimiento de Scale-QAD con tasa de aprendizaje <= 2e-6 contra el profesor BF16.

Sobre el modelo base, el autor aplica un post-entrenamiento en varias etapas: LoRA sobre todas las proyecciones lineales (r=16, alpha=32) con las 217 escalas 1-D congeladas, seguido de DPO y, finalmente, RL on-policy con DAPO/GRPO (200 grupos de rollouts no saturados, 50 pasos de optimizador, kl_beta=0,01, KL medio <= 0,0016) sobre el split de entrenamiento publico de openai/gsm8k. Tambien se menciona destilacion de profundidad auto-dirigida. El objetivo del post-entrenamiento es el modo conciso con `enable_thinking=False` y presupuesto de razonamiento cero.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de plantilla de chat (`--jinja`) y modo conciso sin razonamiento explicito (`enable_thinking=False`).
- Razonamiento matematico de varios pasos: GSM8K con 92,04% de acierto segun los benchmarks del autor.
- Generacion de codigo: HumanEval (82,93%) y MBPP (69,26%) en los resultados publicados.
- Seguimiento de instrucciones con restricciones verificables: IFEval strict prompt 80,78% y loose prompt 82,62%.
- Tool calling / function calling: evaluado con BFCL v3 Simple (90,25%), con ejemplo de despliegue en modo tool-calling mediante `--reasoning-budget 0`.
- Numero de iteraciones del bucle configurable (L) para intercambiar profundidad computacional y latencia.
- Decodificacion especulativa auto-generada por el propio bucle (`--spec-dory-draft-loops`), con 76,31% de aceptacion reportada en RTX 5070 Ti.
- Capacidades multilingues limitadas: solo ingles declarado.
- No se documentan capacidades de vision, audio ni razonamiento extendido (thinking) como objetivo de este release.

## Casos de uso

- Asistente conversacional en ingles en hardware antiguo: con 6,05 GiB de VRAM a contexto de 32.768 tokens y KV en f16/f16, el modelo cabe en una GTX 1070 de 8 GiB (sm_61) al no contener tensores BF16, lo que permite servir un chatbot local en GPUs que no soportan BF16 de forma nativa.
- Automatizacion de tareas con instrucciones estrictas: el 80,78% en IFEval strict prompt y la reduccion del 40% de truncamientos por longitud (de 40 a 24 con max_tokens=4096) lo hacen adecuado para pipelines que exigen formato de salida verificable, como extraccion estructurada o generacion de informes con plantillas.
- Atencion al cliente automatizada: el soporte de conversacion multi-turno con ventana de hasta 32K tokens y modo `enable_thinking=False` permite respuestas breves y de baja latencia, con despliegue via `llama-server` y API compatible con endpoints.
- Generacion de codigo asistida en entornos con recursos limitados: 82,93% en HumanEval y 69,26% en MBPP permiten autocompletado y generacion de funciones en portatiles o estaciones con GPU consumer, especialmente con la variante opt-v2 Q5_K_M de 3,5 GB.
- Integracion de agentes con tool calling: 90,25% en BFCL v3 Simple y la opcion `--jinja` con `--reasoning-budget 0` permiten llamadas a funciones dentro de flujos de agente de un solo paso o cadenas cortas, con menor consumo de tokens de razonamiento.
- Resolucion de problemas matematicos de nivel escolar: 92,04% en GSM8K tras el RL con DAPO/GRPO sobre el propio dataset, util para tutoria automatizada o comprobacion de ejercicios aritmeticos en modo offline.
- Inferencia de bajo consumo energetico: el autor reporta 153,9 tok/s con L=1 en RTX 5070 Ti para la variante opt-v2 y una reduccion del 32,03% de energia RAPL de GPU con decodificacion especulativa (80,21 tok/s frente a 54,45 tok/s con L=4), adecuado para despliegues en edge con presupuesto termico o electrico restringido.
- Servicio local autoalojado con llama.cpp: el fichero principal permite levantar `llama-server` con alias propio y exposicion HTTP, sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

Evaluado por el autor en suites externas selladas con `L=2`, `--reasoning-budget 0` y `n = 2,681` sobre NVIDIA GeForce RTX 5070 Ti (llama.cpp fork Dory, `num_loops=2`, `recurrent_kv_cache_mode=last_loop`, `temperature=0`):

| Benchmark (`n`) | Upstream frozen Q5_K_M | RL-v4 RecQ8-IOQ5-QAD | Delta | McNemar exacto (p) |
|---|---:|---:|---:|---:|
| google/IFEval strict prompt (541, thinking off) | 74,49% (403/541) | 80,78% (437/541) | +6,28 pp (IC95 [+2,77; +9,80]) | 0,00059 |
| google/IFEval loose prompt (541, thinking off) | 77,63% (420/541) | 82,62% (447/541) | +4,99 pp (IC95 [+1,29; +8,50]) | 0,00796 |
| GSM8K (1.319) | 89,08% (1.175/1.319) | 92,04% (1.214/1.319) | +2,96 pp (+1,29 pp frente a opt-v2, p=0,0241) | significativo |
| BFCL v3 Simple (400) | 89,25% (357/400) | 90,25% (361/400) | +1,00 pp | no regresivo |
| MBPP (257) | 70,04% (180/257) | 69,26% (178/257) | -0,78 pp | no regresivo |
| HumanEval (164) | 83,54% (137/164) | 82,93% (136/164) | -0,61 pp | no regresivo |

Otros datos reportados por el autor: truncamientos de longitud en IFEval con max_tokens=4096 reducidos en un 40% (de 40 a 24, con 0 respuestas vacias); huella de 6,05 GiB de VRAM a contexto 32.768 con KV f16/f16 en modo `last_loop`; decodificacion especulativa `L=1 -> L=4` con 80,21 tok/s frente a 54,45 tok/s en L=4 sin especulacion (1,473x de aceleracion, -32,03% de energia RAPL de GPU, 76,31% de aceptacion); y 153,9 tok/s a L=1 en RTX 5070 Ti con la variante opt-v2. No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 6,05 GiB a contexto de 32.768 tokens con KV en f16/f16 y `recurrent_kv_cache_mode=last_loop` (medido en GTX 1070 de 8 GiB). Los ficheros pesan 4,1 GB (variante principal) y 3,5 GB (variante opt-v2), por lo que el pico real queda por encima del tamano del fichero segun contexto y KV.
- GPU probadas o mencionadas por el autor: NVIDIA GeForce GTX 1070 (8 GiB, Pascal, sm_61) y NVIDIA GeForce RTX 5070 Ti (benchmarks de rendimiento). Al no contener tensores BF16, tambien es compatible con Ampere, Ada y Blackwell.
- Cabe en GPU consumer: si, en tarjetas de 8 GiB o mas en la configuracion descrita; no hay datos de consumo para tarjetas de menos de 8 GiB.
- Opciones de despliegue: exclusivamente `llama.cpp` con soporte Dory (por ejemplo, la rama Dory de `brianchmielNV/llama.cpp`), tanto `llama-server` como, presumiblemente, `llama-cli`. No hay informacion sobre soporte en vLLM, Ollama, TGI u otros motores, y las opciones `--override-kv "dory.num_loops=int:2,dory.recurrent_kv_cache_mode=str:last_loop"` son especificas del fork.
- Latencia y throughput: 153,9 tok/s a L=1 en RTX 5070 Ti con la variante opt-v2; 80,21 tok/s con decodificacion especulativa (L=1 como borrador, hasta 6 tokens de borrador) frente a 54,45 tok/s en L=4 sin especulacion.
- Nota de compatibilidad: al requerir un fork de llama.cpp, el despliegue en produccion exige compilar o mantener esa rama y no funciona en builds estandar de llama.cpp revisados antes del soporte Dory.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GZ-Dory1-4B-GGUF (RL-v4, RecQ8-IOQ5-QAD) | ~4B, looped nGPT (72 subcapas fisicas) | hasta 32.768 tokens en el ejemplo de despliegue | IFEval strict 80,78%; GSM8K 92,04%; HumanEval 82,93%; BFCL v3 Simple 90,25% | openmdw-1.1 | GGUF en Hugging Face, requiere llama.cpp fork Dory |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 (upstream) | ~4B, misma arquitectura | no disponible en la informacion proporcionada | IFEval strict 74,49%; GSM8K 89,08%; HumanEval 83,54%; BFCL v3 Simple 89,25% (cifras como referencia congelada Q5_K_M en la tabla del autor) | no disponible en la informacion proporcionada | BF16 en Hugging Face |
| GZ-Dory1-4B-GGUF opt-v2 Q5_K_M | ~4B, misma arquitectura | no disponible | +1,29 pp por debajo del RL-v4 en GSM8K; 153,9 tok/s a L=1 en RTX 5070 Ti | openmdw-1.1 | GGUF en Hugging Face (3,5 GB) |

No hay en la informacion disponible resultados de benchmarks de otros modelos de ~4B (por ejemplo, familias Qwen, Llama o Phi) con los que comparar de forma directa; la unica comparacion emparejada publicada es frente al checkpoint upstream de Dory1.0-4B y a la variante opt-v2 del propio autor. El autor indica ademas la existencia de una version mas reciente, `gzmo/GZ-Dory2-4B-GGUF`, sin datos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado y evaluado principalmente en modo `enable_thinking=False` (`--reasoning-budget 0`) con L=2; el comportamiento con razonamiento extendido (etiquetas think activadas) no es el objetivo de este release y no esta validado.
- Los benchmarks de codigo (HumanEval y MBPP) son estadisticamente planos respecto al Dory1.0-4B upstream congelado (-0,61 pp y -0,78 pp); las mejoras significativas se concentran en IFEval y GSM8K.
- Solo se declara soporte de ingles (`en`); no hay garantias de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a un modelo de ~4B: la ficha no documenta evaluaciones de factualidad ni de tasas de alucinacion, por lo que en produccion conviene validar hechos criticos con herramientas externas.
- Sesgos conocidos: no se dispone de informacion sobre evaluaciones de sesgo, toxicidad o seguridad en la documentacion del release.
- Licencia openmdw-1.1: las condiciones de uso comercial no estan detalladas en la informacion disponible; es obligatorio revisar el texto completo en https://openmdw.ai/license/1-1/ antes de desplegar en produccion.
- Dependencia de un fork especifico de llama.cpp (Dory): las opciones `dory.num_loops`, `dory.recurrent_kv_cache_mode` y `--spec-dory-draft-loops` no existiran en builds estandar; esto afecta a reproducibilidad y mantenimiento.
- Los benchmarks son autoinformados por el autor del release, con metodologia y hardware concretos (RTX 5070 Ti, temperatura 0, `last_loop`); no se han verificado de forma independiente.
- La cuantizacion mantiene todas las escalas 1-D de nGPT en F32 y recalibra con Scale-QAD contra el profesor BF16; cualquier modificacion posterior de los ficheros invalida el hash SHA-256 publicado y las cifras de rendimiento.
- Existe una version mas reciente (`gzmo/GZ-Dory2-4B-GGUF`) indicada en la model card, por lo que conviene comprobar si esta release seguira recibiendo mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gzmo/GZ-Dory1-4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Version mas reciente: https://huggingface.co/gzmo/GZ-Dory2-4B-GGUF
- Fork de llama.cpp con soporte Dory: rama Dory de `brianchmielNV/llama.cpp` (el enlace completo no aparece en la informacion proporcionada)
- Dataset de entrenamiento RL: https://huggingface.co/datasets/openai/gsm8k
- Sitio y herramientas del autor: https://gzmo.at y selector de VRAM en https://gzmo.at/#foundry
- Apoyo al autor: https://ko-fi.com/gzmo_ai
