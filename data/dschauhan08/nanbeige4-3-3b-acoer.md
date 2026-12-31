# dschauhan08/Nanbeige4.3-3B-ACOER

## Resumen

Nanbeige4.3-3B-ACOER es un ajuste fino (post-entrenamiento) del modelo base Nanbeige/Nanbeige4.3-3B, desarrollado por el usuario dschauhan08. Se trata de un transformer con recurrencia de profundidad ("looped-depth"): 22 capas fisicas que se ejecutan dos veces por token, lo que da 44 capas logicas efectivas, con pesos compartidos ("weight-tied") y un vocabulario no atado de 166.144 tokens.

El modelo se ha post-entrenado en dos fases: primero un SFT (Stage-1) sobre un dataset curado de 8.000 filas orientado a depuracion con Codex CLI y explicaciones financieras, y despues una fase de RLVR ("reinforcement learning with verifiable rewards") on-policy con el algoritmo DAPO-ACOER, realizada integramente en dos GPU Tesla T4 de 14,56 GiB de gama gratuita. El objetivo del proyecto es mejorar la eficiencia del razonamiento: reducir la longitud de las trazas de pensamiento manteniendo o mejorando la precision en matematicas.

Su relevancia actual radica precisamente en ese angulo: el modelo busca demostrar que se puede comprimir el razonamiento (hasta un 26,1 % menos de tokens think que el base en la evaluacion emparejada de 60 preguntas) y aumentar la precision por cada 1.000 tokens de pensamiento (1,62x respecto al base), todo con recursos de hardware muy limitados y con licencia Apache 2.0. El repositorio incluye pesos BF16 fusionados, una suite complementaria de 25 cuantizaciones GGUF y los checkpoints de LoRA rsLoRA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NanbeigeForCausalLM (transformer con recurrencia de profundidad, "looped-depth", pesos compartidos; requiere `trust_remote_code=True`) |
| Parametros totales | 4.169.800.704 (~4,17 B) |
| Parametros activos | no disponible (no es un modelo MoE; en cada pasada se ejecutan los mismos 22 capas fisicas dos veces) |
| Longitud de contexto | 524.288 tokens (`max_position_embeddings`, `rope_theta = 120.000.000`) |
| Tipos de cuantizacion | BF16 en este repositorio; suite companion GGUF con 25 variantes (`BF16`, `F16`, `Q8_0`, `UD-Q4_K_XL`, `AUTO-6.50bpw`, `UD-Q6_K_XL`, `IQ4_XS-imat`, entre otras) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16 fusionado, dos shards: `model-00001-of-00002` y `model-00002-of-00002`, ~8,34 GB) |

Otras especificaciones de arquitectura:

| Propiedad | Valor |
|---|---|
| Recurrencia | 22 capas fisicas x `num_loops = 2` = 44 capas logicas |
| Hidden size | 3072 |
| Intermediate size (FFN) | 10752 |
| Cabeceras | 48 de consulta / 8 de clave-valor (GQA), `head_dim = 128` |
| Vocabulario | 166.144 tokens, `tie_word_embeddings = false` |
| Muestreo por defecto | `temperature = 0.6`, `top_p = 0.95`, `top_k = 20` |
| Tamano del repositorio | 8,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `NanbeigeForCausalLM` del base: un transformer con recurrencia de profundidad en el que 22 capas fisicas se ejecutan dos veces por token (`num_loops = 2`), lo que equivale a 44 capas logicas sin duplicar el numero de parametros almacenados. Emplea embeddings no atados con un vocabulario de 166.144 tokens, atencion con GQA (48 cabeceras de consulta y 8 de clave-valor, `head_dim` de 128) y RoPE con `rope_theta` de 120.000.000 sobre una ventana maxima declarada de 524.288 tokens.

El post-entrenamiento consta de dos fases. La Stage-1 es un SFT sobre el dataset `dschauhan08/nanbeige4.3-3b-frontier-curated-8k` (`stage1_sft_8k.parquet`, 4.102 filas), orientado a depuracion con Codex CLI y explicaciones financieras. La Stage-2 es un RLVR on-policy con DAPO-ACOER sobre 6.000 prompts de RL (`stage2_rl_prompts.parquet`); los pesos publicados corresponden al checkpoint `stage2_rl_step_0070`, en el que se fusionaron los 154 pares LoRA rsLoRA (154/154). Todo el entrenamiento se realizo en dos Tesla T4 de 14,56 GiB. No se dispone de informacion sobre el numero total de tokens de preentrenamiento del modelo base, la composicion completa del dataset ni el uso de RLHF o DPO en fases previas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento explicito mediante trazas de pensamiento (etiquetas think) con un modo de razonamiento mas corto y eficiente que el modelo base.
- Razonamiento matematico, con evaluaciones especificas en AIME 2026, GPQA Diamond y un conjunto retenido de 60 problemas de matematicas.
- Soporte de tool calling / function calling: no disponible (no se documenta en la informacion proporcionada).
- Capacidades de agente y razonamiento multi-paso: parcialmente cubiertas a traves de las trazas de razonamiento; el SFT incluye tareas de depuracion con Codex CLI, pero no se documenta un protocolo de agentes formal.
- Capacidades plurilingues: limitadas al ingles (`en`).
- Capacidad especial: modo de razonamiento con trazas think comprimidas y mejor relacion precision/tokens de pensamiento que el base; el modelo esta disenado para RLVR con recompensas verificables.

## Casos de uso

- Resolucion de problemas matematicos con razonamiento acotado: el modelo genera trazas think mas cortas que el base (2.485,6 frente a 3.363,4 tokens en la evaluacion retenida de 60 preguntas, un 26,1 % menos) con mayor precision (20,0 % frente a 16,67 %), lo que resulta adecuado para entornos donde el presupuesto de tokens de pensamiento esta limitado o se factura por token de salida.
- Despliegue local en hardware de gama media: con ~4,17 B de parametros y cuantizaciones GGUF (recomendadas `UD-Q4_K_XL`, `AUTO-6.50bpw`, `UD-Q6_K_XL` o `IQ4_XS-imat`), puede ejecutarse en GPU de consumo, lo que lo hace viable para prototipos, investigacion academica y desarrollo sin acceso a clusters.
- Evaluacion e investigacion en RLVR: el repositorio publica checkpoints intermedios, `training_metrics.jsonl` y resultados de evaluacion retenida, lo que permite reproducir o comparar tecnicas DAPO-ACOER sobre un modelo pequeno con presupuesto de dos T4.
- Asistencia en depuracion de codigo por linea de comandos: el Stage-1 SFT incluye tareas de depuracion con Codex CLI, por lo que el modelo puede emplearse como asistente conversacional para diagnosticar errores en sesiones de terminal dentro de su ventana de contexto.
- Explicaciones de contenido financiero: la segunda parte del dataset de SFT cubre explicaciones financieras, lo que apoya su uso en asistentes de divulgacion o resumenes de conceptos financieros en ingles.
- Banco de pruebas de compresion de razonamiento: el modelo puede integrarse en pipelines de evaluacion que midan precision por 1.000 tokens think, comparando variantes cuantizadas de la suite GGUF frente al checkpoint BF16 y al base.

## Benchmarks y rendimiento

Evaluacion retenida de 60 preguntas de matematicas, en 4 bits NF4 con decodificacion greedy (`T=0.0`, limite de 4096 tokens):

| Checkpoint | Precision (n=60) | Media de tokens think | Variacion vs. base | Precision por 1k tokens think | % formato | % bucle | Respuestas ausentes |
|---|---|---|---|---|---|---|---|
| Base (Nanbeige4.3-3B) | 16,67 % (10/60) | 3.363,4 | — | 4,96 (1,00x) | 21,7 % | 50,0 % | 34 |
| Stage-1 SFT (step 257) | 10,00 % (6/60) | 2.589,7 | -23,0 % | 3,86 (0,78x) | 30,0 % | 53,3 % | 24 |
| Stage-2 RL step 50 | 16,67 % (10/60) | 2.484,1 | -26,1 % | 6,71 (1,35x) | 38,3 % | 50,0 % | 19 |
| **Stage-2 RL step 70 (este repo)** | **20,00 % (12/60)** | 2.485,6 | **-26,1 %** | **8,05 (1,62x)** | 30,0 % | 55,0 % | 21 |
| Stage-2 RL final (step 78) | 18,33 % (11/60) | 2.372,6 | -29,5 % | 7,73 (1,56x) | 35,0 % | 48,3 % | 18 |

Comparativa frente al GGUF oficial `Q6_K_XL` (120 preguntas emparejadas, benchmark GGUF de 2 bucles, `T=0.6`, hasta 53.000 tokens):

| Metrica | ACOER (este repo) | Q6_K_XL oficial | Diferencia |
|---|---|---|---|
| Tokens think, mediana | 4.200 | 7.944 | -47,1 % |
| Tokens think, media | 9.194 | 12.477 | -26,3 % |
| Perplejidad WikiText-2 | 27,78 | 31,18 | -3,40 |
| Precision por 1k tokens think | 1,27x | 1,00x | +27 % |
| GPQA Diamond | 17/20 (85 %) | 16/20 (80 %) | +5,0 pp (con -51,3 % de tokens think) |
| Precision global | 70/120 (58,33 %) | 75/120 (62,50 %) | -4,17 pp (McNemar p = 0,442; empate estadistico) |

Otras cifras:

| Evaluacion | Resultado |
|---|---|
| AIME 2026 FP16 (`T=0.6`, limite 8K a 12K) | 71,7 % avg@2 (43/60); 72,9 % excluyendo un timeout; 83,3 % pass@2 (25/30); 35/36 (97,2 %) en rollouts completados dentro de 8K |

## Requisitos de hardware

- Inferencia en BF16: los pesos ocupan ~8,34 GB, por lo que se necesita al menos una GPU con 10-12 GB de VRAM libre; una T4 de 16 GB o una RTX 3060 de 12 GB son el minimo practico.
- Cuantizaciones GGUF: la suite companion ofrece 25 variantes; la recomendacion del autor incluye `UD-Q4_K_XL`, `AUTO-6.50bpw`, `UD-Q6_K_XL` e `IQ4_XS-imat`. Una cuantizacion de 4 bits reduce el peso a alrededor de 2-2,5 GB, lo que permite ejecucion en GPU de consumo (RTX 3060, RTX 4060, RTX 4070, RTX 4090) o incluso en CPU con llama.cpp/Ollama.
- Entrenamiento: el autor realizo tanto el SFT como el RLVR (DAPO-ACOER) en dos Tesla T4 de 14,56 GiB, lo que confirma que el ajuste fino es viable en hardware de gama gratuita con cuantizacion y LoRA rsLoRA.
- Despliegue: disponible en `transformers` (con `trust_remote_code=True`), y en GGUF para llama.cpp u Ollama; el repositorio de evaluacion menciona vCLM/vLLM (las trazas FP16 se generaron con vLLM). Soporte en TGI: no disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; la metrica publica es el numero de tokens think generados, no tiempos de pared.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Precision / rendimiento relevante | Disponibilidad |
|---|---|---|---|---|---|---|
| Nanbeige4.3-3B-ACOER (este repo) | ~4,17 B (22 capas x 2 bucles) | 524.288 | Apache 2.0 | Ingles | 20,0 % en 60 preguntas de matematicas; 71,7 % avg@2 en AIME 2026 FP16 | HF: safetensors BF16 + suite GGUF |
| Nanbeige4.3-3B (base) | ~4,17 B | 524.288 | Apache 2.0 (upstream; verificar) | Ingles | 16,67 % en el mismo test retenido; 3.363 tokens think de media | HF: `Nanbeige/Nanbeige4.3-3B` |
| Nanbeige4.3-3B GGUF oficial `Q6_K_XL` (`maternion/Nanbeige4.3-3B-GGUF`) | 3,52 GiB (7,25 bpw) | 524.288 | Apache 2.0 (upstream) | Ingles | 75/120 (62,50 %) en benchmark emparejado; 7.944 tokens think de mediana | HF: GGUF |
| Otras alternativas del mismo tamano (~3-4 B de parametros) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: en el benchmark emparejado de 120 preguntas, el modelo ACOER queda estadisticamente empatado en precision global con el GGUF oficial `Q6_K_XL` (58,33 % frente a 62,50 %, p = 0,442), pero con trazas de pensamiento sustancialmente mas cortas y mejor precision en GPQA Diamond.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; el modelo solo soporta ingles, lo que restringe su uso en otros idiomas.
- Riesgo de alucinacion: inherente a un modelo de ~4 B con ventana larga; las respuestas ausentes (metrica `pnone`) son frecuentes en la evaluacion retenida (21 de 60 con el checkpoint publicado, frente a 34 del base), lo que indica que en algunos casos el modelo no llega a cerrar la respuesta dentro del presupuesto de tokens.
- Bucles de generacion: en decodificacion greedy (`T=0.0`) se observa un 48-55 % de bucles segun el checkpoint, por lo que la decodificacion greedy no es recomendada; el propio autor emplea `temperature = 0.6`, `top_p = 0.95`, `top_k = 20`.
- La evaluacion retenida es pequena (n=60 problemas); una diferencia de 10/60 a 12/60 es un cambio de dos problemas, por lo que la conclusion robusta es la compresion de trazas (-26 % a -29,5 %) y no la ganancia puntual de precision.
- El checkpoint publicado es el paso 70 del RL, no el final (paso 78), que obtiene menos precision pero trazas aun mas cortas y menos respuestas ausentes; la seleccion de checkpoint debe hacerse segun el compromiso deseado.
- La atencion en un contexto declarado de 524.288 tokens no ha sido validada a esa longitud en la informacion disponible; los benchmarks usan limites de 4K, 8K-12K y hasta 53K tokens.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo de terceros del repositorio; conviene auditar `modeling_*.py` antes de uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base Nanbeige/Nanbeige4.3-3B y de la suite de cuantizaciones companion.
- Las cifras de AIME 2026, GPQA y el test retenido provienen del autor del repositorio; no hay evaluacion independiente publicada.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/dschauhan08/Nanbeige4.3-3B-ACOER
- Suite de cuantizaciones GGUF: https://huggingface.co/dschauhan08/Nanbeige4.3-3B-ACOER-GGUF
- Checkpoints LoRA rsLoRA y logs: https://huggingface.co/dschauhan08/Nanbeige4.3-3B-Compressed-ACOER-LoRA
- Dataset de entrenamiento: https://huggingface.co/datasets/dschauhan08/nanbeige4.3-3b-frontier-curated-8k
- Trazas de evaluacion FP16 (AIME 2026): https://huggingface.co/datasets/dschauhan08/nanbeige4.3-3b-acoer-eval-results
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficial `Q6_K_XL` empleado como linea base: https://huggingface.co/maternion/Nanbeige4.3-3B-GGUF
- Resultados de evaluacion retenida: https://huggingface.co/dschauhan08/Nanbeige4.3-3B-Compressed-ACOER-LoRA/blob/main/heldout_eval_results.json
- Paper tecnico: no disponible
- Blog del autor: no disponible
- Demo publica: no disponible
