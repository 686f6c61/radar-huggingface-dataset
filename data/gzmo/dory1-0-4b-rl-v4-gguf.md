# gzmo/Dory1.0-4B-RL-v4-GGUF

## Resumen
Dory1.0-4B-RL-v4-GGUF es una version cuantizada en GGUF del modelo NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 publicado por el autor gzmo. Se trata de un transformer con arquitectura nGPT (Normalized-GPT) de tipo looped transformer, con 72 subcapas fisicas (16 de entrada, 40 recurrentes y 16 de salida) que se ejecutan en bucle un numero configurable de veces (L=2 por defecto en la evaluacion). Los pesos completos suman aproximadamente 3.975 millones de parametros, y el modelo esta orientado a generacion de texto en ingles.

El valor del release esta en el post-entrenamiento aplicado (SFT multi-etapa con LoRA mas RL on-policy con DAPO/GRPO sobre openai/gsm8k) y en la cuantizacion sin tensores BF16, con las 40 subcapas recurrentes en Q8_0 y las de entrada/salida en Q5_K_M, calibradas con imatrix y Scale-QAD. El resultado son mejoras significativas en IFEval (+6,28 pp estrictos, p=0,00059) y GSM8K (+2,96 pp, 92,04%), manteniendo el rendimiento en codigo practicamente plano.

Es relevante para desarrolladores que quieren servir un modelo de 4B con buena adherencia de instrucciones antes de los 8 GiB de VRAM (6,05 GiB a 32K de contexto con KV en F16 sobre una GTX 1070) y con decodificacion especulativa por lazo que acelera L=4 en 1,47x sin VRAM adicional de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer nGPT (Normalized-GPT) con 72 subcapas fisicas: 16 de entrada, 40 recurrentes, 16 de salida |
| Parametros totales | 3.975.229.440 (aprox. 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens en la configuracion de referencia (-c 32768) |
| Tipos de cuantizacion | RecQ8-IOQ5-imatrix-qad (blk.16..55 en Q8_0, entrada/salida Q5_K_M, embeddings y cabeza en F16, 217 vectores de escala en F32) y opt-v2 Q5_K_M uniforme |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW License Agreement 1.1 (campo license: other) |
| Formato de pesos | GGUF (llama.cpp, con parches de grafo Dory) |

## Arquitectura y entrenamiento
Dory1.0-4B se basa en nGPT, una variante de transformer en la que las representaciones se normalizan en la esfera unidad y los pesos se parametrizan por angulos. La estructura es un looped transformer: una pila de 40 subcapas recurrentes que se recorre varias veces (num_loops), flanqueada por 16 subcapas de entrada y 16 de salida. En la evaluacion se usa L=2 con cache KV compartida por lazo (recurrent_kv_cache_mode=last_loop), lo que mantiene la memoria baja. Este derivado conserva los 217 vectores de escala 1D del nGPT en F32, que actuan como parametros criticos para la fidelidad tras cuantizar.

El post-entrenamiento (RL-v4) combina tres fases: SFT y DPO con LoRA en todas las proyecciones lineales (r=16, alpha=32) manteniendo congelados los 217 vectores de escala, seguidas de RL on-policy con DAPO/GRPO (200 grupos de rollouts no saturados, 50 pasos de optimizador, kl_beta=0,01, mean_kl <= 0,0016) sobre el split de entrenamiento publico de openai/gsm8k. La optimizacion persigue respuestas concisas con enable_thinking=False. Despues, la cuantizacion se hace en precision mixta sin BF16, con --imatrix y un post-scale QAD transmitido en streaming que calibra solo los 217 vectores de escala contra el profesor BF16 (lr <= 2e-6), aislado al Top-128.

## Capacidades
- Generacion de texto en ingles, con modo conversacional y plantilla de chat Jinja.
- Sigue instrucciones con restricciones verificables: IFEval estricto 80,78% y laxo 82,62% en modo thinking off.
- Razonamiento matematico: 92,04% en GSM8K (1214/1319) a L=2 con presupuesto de razonamiento 0.
- Generacion de codigo funcional: HumanEval 82,93% y MBPP 69,26%.
- Tool calling y function calling: BFCL v3 Simple 90,25% (361/400).
- Escalonado de lazo (num_loops) y decodificacion especulativa por lazo (L=1 como borrador para L=4), con hasta 6 tokens draft por paso.
- Soporte de etiquetas think en la plantilla de chat, aunque no es el objetivo del release; en produccion se recomienda reasoning budget 0.

## Casos de uso
- Atencion al cliente automatizada: puede sostener conversaciones multi-turno con un contexto de hasta 32.768 tokens y una tasa de adherencia estricta a instrucciones del 80,78%, lo que reduce respuestas fuera de formato.
- Asistente de redaccion con restricciones: tareas de longitud, formato o exclusiones verificables, aprovechando el techo de IFEval estricto y la reduccion del 40% en truncamientos de longitud.
- Resolucion de problemas matematicos en lotes: su 92,04% en GSM8K lo hace adecuado para pipelines de clasificacion y calculo de problemas aritmeticos de enunciado corto.
- Agente con llamadas a herramientas: el 90,25% en BFCL v3 Simple permite orquestar APIs en flujos de varios pasos sobre un servidor llama-server compatible con OpenAI.
- Copiloto de codigo para relleno y pruebas unitarias: con HumanEval 82,93% y MBPP 69,26% es util en autocompletado y generacion de tests, aunque no supera al modelo base en esta tarea.
- Despliegue en GPUs antiguas o edge: la cuantizacion sin BF16 le permite correr en Pascal (GTX 1070, sm_61) y Turing, con 6,05 GiB a 32K; la variante opt-v2 alcanza 153,9 tok/s a L=1 en RTX 5070 Ti.
- Servicio de bajo consumo energetico: la especulacion por lazo reduce la energia GPU medida por RAPL en un 32,03%, util en nodos limitados por energia.

## Benchmarks y rendimiento

Evaluados en RTX 5070 Ti con llama.cpp Dory fork, L=2, reasoning budget 0, temperatura 0, n=2.681 en total; significancia con McNemar bilateral exacto y bootstrap emparejado de 10.000 remuestreos.

| Benchmark (n) | Base congelado Q5_K_M | RL-v4 RecQ8-IOQ5-QAD | Delta | p exacto |
|---|---:|---:|---:|---:|
| IFEval Strict Prompt (541) | 74,49% | 80,78% | +6,28 pp | 0,00059 |
| IFEval Loose Prompt (541) | 77,63% | 82,62% | +4,99 pp | 0,00796 |
| GSM8K (1.319) | 89,08% | 92,04% | +2,96 pp | significativo |
| BFCL v3 Simple (400) | 89,25% | 90,25% | +1,00 pp | no regresivo |
| MBPP (257) | 70,04% | 69,26% | -0,78 pp | no regresivo |
| HumanEval (164) | 83,54% | 82,93% | -0,61 pp | no regresivo |

Datos adicionales: truncamientos de longitud en IFEval max_tokens=4096 reducidos de 40 a 24 (-40%) sin respuestas vacias; velocidad L=1 en RTX 5070 Ti de 153,9 tok/s con la variante opt-v2; especulacion L=1 a L=4 a 80,21 tok/s frente a 54,45 tok/s vanilla (1,473x velocidad, 76,31% de aceptacion).

## Requisitos de hardware
- VRAM estimada: 6,05 GiB a 32.768 tokens de contexto con KV en F16 y cache last_loop, sobre 8 GiB de VRAM.
- Peso en disco: 4,1 GB (RecQ8-IOQ5) y 3,5 GB (opt-v2 Q5_K_M).
- Compatible con GPUs sin BF16: funcional en Pascal y Turing (GTX 1070, sm_61) ademas de Ampere, Ada y Blackwell.
- GPU de referencia en la evaluacion: NVIDIA GeForce RTX 5070 Ti; tambien probado en GTX 1070 de 8 GiB.
- Despliegue: llama-server de la rama Dory de llama.cpp (por ejemplo brianchmielNV/llama.cpp), con -ngl 999, -ctk f16, -ctv f16, -fa off, --no-context-shift, --jinja, --reasoning-budget 0 y overrides dory.num_loops y dory.recurrent_kv_cache_mode. No funciona en llama.cpp upstream sin los parches de grafo Dory.
- Rendimiento: 153,9 tok/s a L=1 (opt-v2) y 80,21 tok/s a L=4 con especulacion (1 -> 4) en RTX 5070 Ti.
- Latencia/throughput a L=2 sin especulacion: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Formato |
|---|---|---|---|---|---|
| Dory1.0-4B-RL-v4-GGUF (este) | 3,975B | 32.768 | GSM8K 92,04%, IFEval estricto 80,78%, HumanEval 82,93% | OpenMDW 1.1 | GGUF |
| NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 (base) | 3,975B | no disponible | GSM8K 89,08%, IFEval estricto 74,49%, HumanEval 83,54% (en Q5_K_M evaluado) | no disponible | safetensors BF16 |
| Dory2.0-4B-Wave14-DAPO-GGUF (sucesor del mismo autor) | no disponible | no disponible | no disponible | no disponible | GGUF |

La comparativa con otros modelos de 4B fuera de la familia Dory no esta disponible con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias
- Optimizado para enable_thinking=False (reasoning-budget 0) a L=2; el modo thinking-on con cadenas largas no es objetivo de este release y no se reportaron datos.
- Solo ingles: los tags declaran language en; no hay evaluacion multilingue.
- Las mejoras significativas son en IFEval y GSM8K; en codigo (HumanEval, MBPP) el rendimiento es estadisticamente plano frente al base congelado, con ligeras caidas no significativas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo de 4B sin evaluacion de factualidad reportada, el uso en dominios sensibles requiere verificacion.
- Requiere build de llama.cpp con parches Dory (dory.num_loops, dory.recurrent_kv_cache_mode); un llama.cpp estandar no carga la arquitectura correctamente.
- La licencia OpenMDW 1.1 tiene terminos propios y se clasifica como "other" en el Hub; conviene revisar el texto completo antes de uso comercial.
- Los datos de benchmark se obtuvieron con temperatura 0 y en modo conciso; el rendimiento en modo conversacional abierto puede diferir.
- Los 217 vectores de escala 1D se mantienen en F32; cuantizarlos degradaria la fidelidad tras Scale-QAD.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/gzmo/Dory1.0-4B-RL-v4-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset de RL: https://huggingface.co/datasets/openai/gsm8k
- Sucesor anunciado: https://huggingface.co/gzmo/Dory2.0-4B-Wave14-DAPO-GGUF
- Fork de llama.cpp con soporte Dory (mencionado en la model card): rama Dory de brianchmielNV/llama.cpp
