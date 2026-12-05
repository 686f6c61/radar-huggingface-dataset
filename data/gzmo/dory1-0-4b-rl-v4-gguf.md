# gzmo/Dory1.0-4B-RL-v4-GGUF

## Resumen

Dory1.0-4B-RL-v4-GGUF es una distribucion cuantizada en formato GGUF del modelo NVIDIA Nemotron-Labs-Dory1.0-4B-BF16, publicada por el usuario gzmo. El modelo base es un transformer con arquitectura Looped Normalized-GPT (nGPT) de aproximadamente 4.000 millones de parametros, con 72 subcapas fisicas organizadas en tres bloques: 16 de entrada, 40 recurrentes y 16 de salida. La innovacion principal radica en el bucle recurrente, que reutiliza las mismas capas varias veces durante la inferencia para aumentar la profundidad efectiva sin incrementar el numero de parametros.

Esta version concreta anade un post-entrenamiento en varias fases (LoRA, DPO y RL con DAPO/GRPO sobre el split de entrenamiento de GSM8K) orientado a mejorar el seguimiento de instrucciones y el razonamiento matematico en modo conciso, es decir, con el modo de razonamiento desactivado. Ademas, se distribuye en dos cuantizaciones mixtas sin tensores BF16, lo que permite ejecutar el modelo en GPUs antiguas como la GTX 1070 (sm_61) sin necesidad de soporte nativo para BF16.

El modelo resulta relevante para desarrolladores que quieran desplegar un modelo de 4B con buen rendimiento en matematicas e instrucciones en hardware modesto, con un consumo de VRAM de aproximadamente 6 GiB para un contexto de 32.768 tokens. La licencia OpenMDW 1.1 permite uso comercial con condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Normalized-GPT (nGPT), 72 subcapas fisicas (16 input + 40 recurrent + 16 output) |
| Parametros totales | 3.975.229.440 (aproximadamente 4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia en llama.cpp) |
| Tipos de cuantizacion | RecQ8-IOQ5-imatrix-qad (Q8_0 en bloques recurrentes, Q5_K_M en input/output, F16 en embeddings y LM head, F32 en escalares 1-D); Q5_K_M uniforme (opt-v2) |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW License Agreement 1.1 |
| Formato de pesos | GGUF (dos variantes: 4,1 GB y 3,5 GB) |

## Arquitectura y entrenamiento

El modelo base es un nGPT con bucle recurrente: las 40 subcapas recurrentes se ejecutan de forma iterativa, y el numero de iteraciones (loops) se controla mediante el parametro `dory.num_loops`. En la configuracion de referencia se emplean 2 loops, lo que equivale a una profundidad efectiva mayor que la de un transformer convencional del mismo tamano. Incluye 217 vectores de escala 1-D propios de la normalizacion nGPT, que se mantienen en F32 para preservar la fidelidad numerica.

El post-entrenamiento de esta version (RL-v4) sigue un pipeline de varias etapas: LoRA sobre todas las proyecciones lineales (r=16, alpha=32) manteniendo congelados los 217 vectores de escala, seguido de DPO y de RL on-policy con DAPO/GRPO (200 grupos de rollout no saturados, 50 pasos de optimizador, kl_beta=0.01, mean_kl <= 0.0016) sobre el split de entrenamiento publico de `openai/gsm8k`. La cuantizacion se realiza con `--imatrix` y un proceso de Scale-QAD (learning rate <= 2e-6) que calibra unicamente los 217 vectores de escala contra el profesor BF16, eliminando por completo los tensores BF16 del artefacto final.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico: entrenamiento RL especifico sobre GSM8K, con mejora de 2,96 puntos porcentuales frente al modelo upstream congelado.
- Seguimiento de instrucciones estrictas (IFEval strict y loose), con mejoras de 6,28 y 4,99 puntos porcentuales respectivamente.
- Generacion de codigo (HumanEval, MBPP), con rendimiento estadisticamente equivalente al modelo base.
- Tool calling / function calling: evaluado en BFCL v3 Simple con 90,25 por ciento de acierto.
- Modo de razonamiento conciso (`enable_thinking=False`) optimizado mediante post-entrenamiento especifico.
- Decodificacion especulativa propia del modelo (self-speculative): permite usar 1 loop como borrador y 4 como verificador, con 1,473x de aceleracion y 32 por ciento de reduccion de energia.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para historiales largos y documentacion de soporte inyectada en el prompt.
- Razonamiento matematico en produccion: adecuado para sistemas de resolucion de problemas aritmeticos y de enunciado verbal, con un 92,04 por ciento en GSM8K, util en herramientas educativas o de calculo asistido.
- Agentes con tool calling: el 90,25 por ciento en BFCL v3 Simple permite integrarlo en pipelines de agentes que invocan APIs, consultan bases de datos o ejecutan funciones externas.
- Generacion de codigo en entornos con recursos limitados: puede desplegarse en una GTX 1070 de 8 GiB para autocompletado o generacion de fragmentos, con rendimiento en HumanEval del 82,93 por ciento.
- Despliegue en hardware heredado (Pascal/Turing): la ausencia total de tensores BF16 permite ejecutar el modelo en GPUs sin soporte BF16 nativo, ampliando la base de hardware compatible en entornos industriales o de investigacion con equipos antiguos.
- Procesamiento por lotes con eficiencia energetica: la variante opt-v2 alcanza 153,9 tokens por segundo a L=1 en una RTX 5070 Ti, adecuada para tareas de generacion masiva donde el coste energetico por token es critico.
- Servicios de inferencia con contexto largo: con 6,05 GiB de VRAM a 32.768 tokens, permite servir sesiones de contexto extendido en GPUs de 8 GiB.

## Benchmarks y rendimiento

Evaluados en NVIDIA GeForce RTX 5070 Ti con llama.cpp (fork Dory), `num_loops=2`, `recurrent_kv_cache_mode=last_loop`, temperatura 0, `n = 2.681`.

| Benchmark (n) | Upstream congelado Q5_K_M | RL-v4 RecQ8-IOQ5-QAD | Delta | Significacion (McNemar) |
|---|---:|---:|---:|---|
| IFEval Strict Prompt (541, thinking off) | 74,49% | 80,78% | +6,28 pp | p = 0,00059 |
| IFEval Loose Prompt (541, thinking off) | 77,63% | 82,62% | +4,99 pp | p = 0,00796 |
| GSM8K (1.319) | 89,08% | 92,04% | +2,96 pp | significativo |
| BFCL v3 Simple (400) | 89,25% | 90,25% | +1,00 pp | no regresivo |
| MBPP (257) | 70,04% | 69,26% | -0,78 pp | no regresivo |
| HumanEval (164) | 83,54% | 82,93% | -0,61 pp | no regresivo |

Datos adicionales de rendimiento:
- Truncamientos por longitud en IFEval reducidos un 40 por ciento (de 40 a 24, sin respuestas vacias).
- Huella de VRAM: 6,05 GiB a contexto de 32.768 tokens con KV en f16/f16 y modo `last_loop` en una GTX 1070 de 8 GiB.
- Decodificacion especulativa L=1 a L=4: 80,21 tok/s frente a 54,45 tok/s del modo vanilla L=4 (1,473x de aceleracion), con 32,03 por ciento menos de energia RAPL y 76,31 por ciento de tasa de aceptacion.
- Variante opt-v2 Q5_K_M: 153,9 tok/s a L=1 en RTX 5070 Ti.

## Requisitos de hardware

- VRAM estimada: 6,05 GiB para contexto de 32.768 tokens (KV en f16/f16) con la variante primaria; la variante opt-v2 de 3,5 GB requiere menos.
- GPU recomendadas: RTX 5070 Ti para maximo throughput; GTX 1070 (sm_61) validada para la variante primaria; compatible con Ampere, Ada y Blackwell.
- Cabe en GPUs de consumo: si, en tarjetas de 8 GiB o superiores (GTX 1070, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: llama.cpp con el fork Dory (por ejemplo, rama `brianchmielNV/llama.cpp`), mediante `llama-server`; requiere los parches del grafo looped-nGPT (`dory.num_loops`, `dory.recurrent_kv_cache_mode`).
- Throughput: 153,9 tok/s a L=1 en RTX 5070 Ti (opt-v2); 80,21 tok/s con decodificacion especulativa L=1 a L=4 en la variante primaria.
- Energia: reduccion del 32,03 por ciento con decodificacion especulativa respecto a L=4 vanilla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | IFEval Strict | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| Dory1.0-4B-RL-v4 (este) | 3,97B | 32.768 | 92,04% | 80,78% | OpenMDW 1.1 | GGUF |
| Dory1.0-4B upstream (Q5_K_M) | 3,97B | 32.768 | 89,08% | 74,49% | OpenMDW 1.1 | BF16 / GGUF |
| Alternativas de 4B comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos de tamano similar en la informacion proporcionada para establecer una comparativa externa fiable.

## Limitaciones y advertencias

- Evaluado principalmente en modo `enable_thinking=False` (`--reasoning-budget 0`) a L=2; el comportamiento con razonamiento largo (etiquetas think) no fue el objetivo de optimizacion de esta version.
- Los benchmarks de codigo (HumanEval, MBPP) son estadisticamente planos respecto al modelo upstream; las mejoras significativas se concentran en IFEval y GSM8K.
- Requiere un build de llama.cpp con los parches del grafo looped-nGPT; el llama.cpp estandar no soporta la arquitectura sin ellos.
- Soporte linguistico limitado al ingles segun la model card; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en dominios fuera de matematicas e instrucciones.
- Sesgos conocidos: no documentados en la informacion disponible; se recomienda evaluacion propia antes de uso en produccion.
- Licencia OpenMDW 1.1: permite uso comercial con condiciones; revisar los terminos completos antes del despliegue.
- El modelo se distribuye sin garantias y con 0 descargas en el momento de la consulta, lo que limita la validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/gzmo/Dory1.0-4B-RL-v4-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory1.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Fork de llama.cpp con soporte Dory: https://github.com/brianchmielNV/llama.cpp (rama Dory)
