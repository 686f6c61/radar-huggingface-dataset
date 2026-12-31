# gzmo/Dory1.0-4B-RL-v4-GGUF

## Resumen

Dory1.0-4B-RL-v4-GGUF es una recuantizacion y post-entrenamiento de un modelo de 4B parametros desarrollado originalmente por NVIDIA (Nemotron Labs) y adaptado por el usuario gzmo. Se trata de un transformer "looped" (nGPT, Normalized GPT) con 72 subcapas fisicas organizadas en 16 de entrada, 40 recurrentes y 16 de salida, lo que permite reutilizar parametros en profundidad y ejecutar un numero variable de bucles de recurrencia (`num_loops`) en tiempo de inferencia.

La relevancia de esta version GGUF radica en dos aspectos practicos: (1) un post-entrenamiento conciso con `enable_thinking=False` combinado con profundidad auto-destilada y RL on-policy (DAPO/GRPO) sobre `openai/gsm8k`, que mejora instrucciones y matematicas sin degradar codigo, y (2) una cuantizacion mixta "zero-BF16" con `--imatrix` y Scale-QAD que elimina todos los tensores BF16 y mantiene las 217 escalas 1-D del nGPT en F32, permitiendo ejecucion nativa en GPUs antiguas como GTX 1070 (Pascal) ademas de Ampere/Ada/Blackwell.

El modelo se distribuye como dos ficheros GGUF (uno primario de 4,1 GB de alta fidelidad y otro rapido de 3,5 GB para edge) y requiere un fork de `llama.cpp` con soporte para el parametro `dory.num_loops` y el modo de cache KV recurrente `last_loop`. Su licencia es OpenMDW 1.1 y esta orientado principalmente a idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Normalized GPT (nGPT), transformer recurrente; 72 subcapas fisicas (16 input + 40 recurrent + 16 output), numero de bucles configurable en inferencia (`num_loops`) |
| Parametros totales | 3.975.229.440 (~4B) |
| Parametros activos | no disponible (no es MoE; el numero de parametros activos varia con los bucles ejecutados) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de `llama-server` con `-c 32768`) |
| Tipos de cuantizacion | Primario: recurrentes `Q8_0` + input/output `Q5_K_M` + `--imatrix` + Scale-QAD; rapido: `Q5_K_M` uniforme; embeddings/cabeza en `F16`, escalas 1-D en `F32`, sin tensores BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 (`license: other`) |
| Formato de pesos | GGUF (safetensors BF16 solo en el modelo base) |

## Arquitectura y entrenamiento

El modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16` es un nGPT de 4B parametros con 72 subcapas fisicas divididas en 16 de entrada, 40 recurrentes y 16 de salida. Las esta internas del nGPT estan normalizadas (de ahi "Normalized GPT"), con 217 vectores de escala 1-D que el autor preserva en `F32` durante toda la cuantizacion. El numero de loops de recurrencia de las subcapas centrales es configurable en inferencia (`num_loops=2` es la configuracion evaluada) y el modo de cache KV recurrente es `last_loop`.

El post-entrenamiento RL-v4 del autor introduce tres fases: LoRA multi-etapa sobre proyecciones lineales (`r=16, alpha=32`, con las 217 escalas 1-D congeladas durante SFT/DPO/RL), auto-destilacion de profundidad, y RL on-policy con DAPO/GRPO sobre el split de entrenamiento publico de `openai/gsm8k` (200 grupos de rollout no saturados, 50 pasos de optimizador, `kl_beta=0.01`, `mean_kl <= 0.0016`). El objetivo declarado es `enable_thinking=False` (salida concisa), sin optimizar el modo thinking-on con cadenas de razonamiento largas.

La cuantizacion combina precisión mixta (recurrentes Q8_0, entrada/salida Q5_K_M con matriz de importancia), eliminacion completa de BF16 y una fase de Scale-QAD posterior a la cuantizacion (`lr <= 2e-6`) que recalibra solo los 217 vectores de escala 1-D frente al profesor BF16. Se incluye tambien decodificacion auto-especulativa `L=1 → L=4` sin VRAM adicional de pesos.

## Capacidades

- Generacion de texto en ingles con salida concisa (`enable_thinking=False`).
- Razonamiento matematico: entrenamiento RL sobre GSM8K, con mejora medible en el benchmark (92,04%).
- Seguimiento de instrucciones: mejora significativa en IFEval estricto y laxo respecto al upstream congelado.
- Generacion de codigo funcional (HumanEval, MBPP) con rendimiento estadisticamente plano respecto al upstream.
- Tool calling / function calling: evaluado en BFCL v3 Simple (90,25%).
- Ajuste por numero de bucles (`num_loops`) para intercambiar calidad por latencia.
- Decodificacion auto-especulativa (`--spec-dory-draft-loops`), que acelera ~1,47x a L=4 con aceptacion del 76,31%.
- No dispone de vision, audio ni soporte multilingue declarado (solo `en`).
- Modo thinking-on no es objetivo de optimizacion de esta release; el chat template incluye etiquetas think pero se recomienda desactivarlo con `--reasoning-budget 0` y `chat_template_kwargs` con `enable_thinking: false`.

## Casos de uso

- Atencion al cliente automatizada en ingles: con 32K de contexto y salida concisa (`enable_thinking=False`), el modelo puede gestionar conversaciones multi-turno sin gastar presupuesto de tokens en cadenas de razonamiento largas.
- Asistente de matematicas basicas y problemas de aritmetica: el post-entrenamiento RL sobre GSM8K aporta 92,04% en este benchmark, adecuado para tutoria interactiva o resolucion de problemas escolares.
- Pipelines con llamadas a funciones y herramientas: BFCL v3 Simple en 90,25% permite integrar el modelo como motor de agentes sencillos con function calling en `llama-server` con `--jinja`.
- Inferencia en hardware legacy (GTX 1070, Pascal `sm_61`): al eliminar tensores BF16, la variante primaria ocupa 6,05 GiB de VRAM a `-c 32768` con cache KV F16, habilitando despliegues en GPUs consumer antiguas.
- Despliegue edge de alta eficiencia energetica: la variante `opt-v2 Q5_K_M` alcanza 153,9 tok/s a L=1 en RTX 5070 Ti, indicada para entornos con presupuesto de energia restringido.
- Servicio de bajo coste via `llama-server`: se expone como endpoint HTTP compatible con OpenAI, con alias (`--alias dory`) util para sustituir modelos mayores en tareas de generacion sencilla.
- Generacion de codigo en tareas acotadas: HumanEval 82,93% y MBPP 69,26% permiten asistencia de codigo en IDE o autocompletado de funciones simples (no es un modelo de codigo especializado, pero mantiene rendimiento respecto al upstream).
- Aceleracion de inferencia en produccion mediante auto-especulacion: con `--spec-dory-draft-loops 1 --spec-draft-n-max 6` se obtiene 1,473x de speedup y -32,03% de energia RAPL de GPU en RTX 5070 Ti respecto a L=4 vanilla.

## Benchmarks y rendimiento

Evaluados sobre `NVIDIA GeForce RTX 5070 Ti` con `llama.cpp` Dory fork, `num_loops=2`, `recurrent_kv_cache_mode=last_loop`, `temperature=0`, `--reasoning-budget 0`, `n = 2.681` en total. Significancia estadistica con McNemar bilateral exacto y bootstrap pareado con 10.000 remuestreos.

| Benchmark (`n`) | Upstream frozen Q5_K_M | RL-v4 RecQ8-IOQ5-QAD | Delta vs frozen | p-value McNemar |
|---|---:|---:|---:|---:|
| IFEval strict prompt (541, thinking off) | 74,49% (403/541) | 80,78% (437/541) | +6,28 pp (IC95 [+2,77; +9,80]) | 0,00059 |
| IFEval loose prompt (541, thinking off) | 77,63% (420/541) | 82,62% (447/541) | +4,99 pp (IC95 [+1,29; +8,50]) | 0,00796 |
| GSM8K (1.319) | 89,08% (1.175/1.319) | 92,04% (1.214/1.319) | +2,96 pp | significativo |
| BFCL v3 Simple (400) | 89,25% (357/400) | 90,25% (361/400) | +1,00 pp | no regresivo |
| MBPP (257) | 70,04% (180/257) | 69,26% (178/257) | -0,78 pp | no regresivo |
| HumanEval (164) | 83,54% (137/164) | 82,93% (136/164) | -0,61 pp | no regresivo |

Observaciones adicionales reportadas:

- Truncamientos por longitud en IFEval (`max_tokens=4096`, thinking off): reducidos un 40% (40 → 24), con 0 respuestas vacias.
- Auto-especulacion `L=1 → L=4`: 80,21 tok/s frente a 54,45 tok/s con L=4 vanilla (1,473x de speedup, -32,03% de energia RAPL de GPU, aceptacion del 76,31% en RTX 5070 Ti).
- Throughput de la variante rapida: 153,9 tok/s a L=1 en RTX 5070 Ti.

## Requisitos de hardware

- VRAM para la variante primaria (`RecQ8-IOQ5-imatrix-qad`, 4,1 GB en disco): 6,05 GiB en `-c 32768` con cache KV F16 y `last_loop`, medido en una GTX 1070 de 8 GiB (`sm_61`).
- VRAM para la variante `opt-v2 Q5_K_M` (3,5 GB en disco): no disponible el pico exacto, pero al ser de menor tamano es previsiblemente inferior a la primaria.
- GPUs compatibles: funciona sin BF16 nativo, por lo que soporta GTX 1070/1080 (Pascal), Turing, Ampere (RTX 30xx), Ada (RTX 40xx) y Blackwell (RTX 50xx). Recomendada al menos 8 GiB para la primaria a contexto completo.
- Cabe en GPUs consumer: si, en cualquier GPU con >=6 GiB en la primaria a 32K; con contexto reducido o la variante rapida cabe previsiblemente en GPUs de 6-8 GiB sin problema.
- No requiere GPUs de datacenter (A100/H100) aunque puede ejecutarse en ellas si el fork Dory de `llama.cpp` lo soporta.
- Opciones de despliegue: exclusivamente via `llama.cpp` con fork Dory (por ejemplo `brianchmielNV/llama.cpp`), usando `llama-server` o `llama-cli`. vLLM, TGI, Ollama o llama.cpp upstream sin fork no estan soportados por las extensiones `dory.num_loops` y `dory.recurrent_kv_cache_mode`.
- Latencia y throughput: 153,9 tok/s a L=1 (variante rapida) y 80,21 tok/s con auto-especulacion L=4 en RTX 5070 Ti; 54,45 tok/s con L=4 vanilla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory1.0-4B-RL-v4-GGUF (esta ficha) | ~4B (looped nGPT) | 32K | GSM8K 92,04%, IFEval strict 80,78%, HumanEval 82,93% | OpenMDW 1.1 | GGUF en Hugging Face |
| nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16 (upstream) | ~4B | no disponible | GSM8K 89,08%, IFEval strict 74,49%, HumanEval 83,54% | no disponible en la informacion | BF16 en Hugging Face |
| gzmo/GZ-Dory2-4B-GGUF (nueva version citada por el autor) | ~4B | no disponible | no disponible | no disponible en la informacion | GGUF en Hugging Face |
| Otros 4B transformers densos (Llama 3.2 3B, Qwen2.5 3B) | ~3-4B | 128K / 32K | no evaluados en esta informacion | Llama / Apache-2.0 (fuera de la informacion) | disponibles en Hugging Face |

Nota: los datos comparativos de modelos ajenos a la informacion proporcionada no se han medido aqui; la comparativa se limita a los tres modelos Dory conocidos y a alternativas generales de categoria similar sin cifras verificadas.

## Limitaciones y advertencias

- Evaluado principalmente en `enable_thinking=False` (`--reasoning-budget 0`) a `L=2`; el comportamiento en modo thinking-on con cadenas de razonamiento largas no es objetivo de la release y puede degradar el rendimiento.
- Idiomas: solo ingles declarado; no hay garantias en castellano ni en otros idiomas.
- Codigo: HumanEval y MBPP son estadisticamente planos frente al upstream; no se debe esperar una mejora en generacion de codigo.
- Requiere un fork especifico de `llama.cpp` (rama Dory) para los parametros `num_loops` y `recurrent_kv_cache_mode`; no funciona en despliegues estandar con Ollama, vLLM o TGI sin integracion adicional.
- Licencia OpenMDW 1.1 (`license: other`): conviene revisar los terminos exactos en https://openmdw.ai/license/1-1/ antes de uso comercial, especialmente las clausulas sobre redistribucion.
- Riesgo de alucinacion propio de un modelo de 4B: las mejoras de RL en GSM8K e IFEval no eliminan el riesgo en tareas abiertas, por lo que conviene verificar salidas en dominios sensibles.
- Sesgos derivados del dataset de entrenamiento publico (`openai/gsm8k` y datos del upstream NVIDIA) que el autor no documenta en detalle.
- La cuantizacion Scale-QAD calibra solo las 217 escalas 1-D frente al profesor BF16; errores residuales de cuantizacion pueden existir aunque los benchmarks reportados no muestren regresion.
- Cache KV recurrente solo probado en modo `last_loop`; no hay datos de otros modos.
- El modelo ha sido re-versionado a `gzmo/GZ-Dory2-4B-GGUF`; esta ficha corresponde a RL-v4, no a la nueva generacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/gzmo/Dory1.0-4B-RL-v4-GGUF
- Modelo base BF16 (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Nueva version citada: https://huggingface.co/gzmo/GZ-Dory2-4B-GGUF
- Modelo predecesor GGUF: https://huggingface.co/gzmo/GZ-Dory1-4B-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Fork Dory de `llama.cpp` (mencionado en la model card): https://github.com/brianchmielNV/llama.cpp
- Dataset de entrenamiento RL: https://huggingface.co/datasets/openai/gsm8k
- Forge / pagina del autor: https://gzmo.at
- VRAM Picker (utilidad del autor): https://gzmo.at/#foundry
