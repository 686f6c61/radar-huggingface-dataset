# Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF

## Resumen

Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF es una cuantizacion extrema de Qwen/Qwen4-35B-A3B, un modelo MoE de la familia Qwen4 publicado por Jakevin. El autor comprime el modelo base de 56,38B parametros totales hasta 11,032 GB (10,274 GiB) mediante poda de expertos (de 256 a 192 por capa, -25%), cuantizacion mixta IQ2_XXS para los expertos enrutados y Q1_0 para la tabla PLE de 20B parametros. El objetivo es que todos los pesos, incluida la tabla PLE de 2,880 GB, quepan en una GPU de 12 GB de VRAM sin offload a CPU.

La relevancia de esta ficha radica en que demuestra una tecnica de compresion agresiva con preservacion multilingue: en lugar de podar solo con calibracion en ingles, el autor combina tres pasadas de llama-imatrix (ingles, chino y codigo Python) para retener el 97,23% de la energia de activacion en ingles, el 96,11% en chino y el 97,28% en codigo. Ademas, el repo incluye un solver adaptativo de tres marchas (--auto-gear) que mejora el MMLU-570 de 75,09% a 88,95% sin reentrenamiento.

La model card reporta que el modelo es solo texto (sin proyector de vision), con la capa MTP eliminada (block_count=40), y requiere llama.cpp b12973 o posterior. Se trata de una build experimental orientada a hardware muy limitado, no de una version de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con DeltaNet/QSA y Hyper-Connections) |
| Parametros totales | 56,38B en el modelo base; 47.459.759.232 segun metadatos del Hub |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso emplea -c 4096 |
| Tipos de cuantizacion | IQ2_XXS (expertos enrutados), Q1_0 (PLE), Q4_K (DeltaNet/QSA/Shared Expert/token_embd), Q5_K (lm_head), Q8_0 (Hyper-Connections y ssm_beta_alpha) |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: 8.152.087.712 y 2.880.064.704 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos por capa, capas DeltaNet/QSA, Hyper-Connections y una tabla PLE (per-layer token embedding) de 20B parametros. Esta build de Jakevin aplica una poda de expertos de 256 a 192 por capa (-25%), seleccionando los expertos con la metrica max(p_en, p_zh, p_code) + 0,25 * mean sobre tres calibraciones de llama-imatrix (ingles 230 KB, chino 495 KB, codigo Python 261 KB). El campo qwen4exp.expert_count se actualiza a 192 en los metadatos GGUF, sin necesidad de fork de llama.cpp.

La cuantizacion es mixta y guiada por el imatrix multidominio: IQ2_XXS (2,06 bpw) para expertos enrutados, Q1_0 (1,125 bpw) para la tabla PLE de 2,880 GB, Q4_K y Q5_K para el resto, y Q8_0 para las capas sensibles (hc_* y ssm_beta_alpha). Se omite el proyector de vision (mmproj) y se elimina la capa blk.40 (MTP), dejando block_count=40. No se reporta entrenamiento adicional: es una compresion post-entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino (tradicional y simplificado).
- Razonamiento con modo thinking (etiquetas think) y CoT conciso, segun el solver --auto-gear de la model card.
- Generacion de codigo Python: la model card reporta pruebas unitarias ejecutadas con exec() sobre is_prime (8/8 aserciones) y two_sum O(n) (2/2 aserciones).
- Matematicas de problemas verbales: resuelve "7 manzanas + 7 naranjas = $35" en las pruebas de humo.
- Explicaciones tecnicas fluidas en chino tradicional.
- Bloqueo de chino tradicional (--tw-lock) con 0,00% de fuga a simplificado, segun la model card.
- No incluye vision (proyector mmproj omitido) ni audio.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de 12 GB: el modelo cabe completo en una RTX 3060 12GB, RTX 4070 12GB o similar, con ~1,5 GiB de margen para KV cache (11,773 GiB de RSS maximo medido en evaluacion de 20 chunks WT-2). Adecuado para entornos donde no se puede hacer offload a CPU.
- Generacion de codigo Python en local: las pruebas de humo muestran que ejecuta correctamente funciones sencillas (is_prime, two_sum) con temp=0 y enable_thinking=false, util para asistentes de codigo offline en equipos modestos.
- Atencion al cliente en chino e ingles: soporta conversaciones multi-turno en ambos idiomas con la ventana de contexto configurada (-c 4096 en el ejemplo), y el bloqueo --tw-lock evita mezclar chino tradicional y simplificado.
- Evaluacion de tecnicas de compresion: el repo incluye keep192_multidomain.json y tensor_types.txt, utiles para investigadores que quieran reproducir la poda multidominio o comparar con la variante EN-only.
- Razonamiento con presupuesto adaptativo: el solver --auto-gear escala a CoT conciso solo en el 6,3% de items disputados, lo que permite obtener 88,95% en MMLU-570 con coste computacional bajo (0,68 s/pregunta en la configuracion base).
- Prototipado de agentes en hardware consumer: al caber en 12 GB y requerir solo llama.cpp b12973, sirve para probar pipelines de agentes antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Evaluado en Apple M4 Pro con llama.cpp b12973, WikiText-2 test chunks 0-19 (-c 512, PPL de referencia Q8_0 = 7,2608) y un conjunto disjunto de 10 chunks de Wikipedia en chino tradicional:

| Variante | Tamano (GB / GiB) | WT-2 PPL (EN) | Mean KL | Same Top-1 | ZH PPL (10c) | pp512 / tg128 |
|---|---|---|---|---|---|---|
| SpeedD3-Q1PLE (256E + MTP, ref) | 19,52 / 18,18 | 7,8069 | 0,2433 | 82,43% | — | 587,26 / 48,23 tok/s |
| Pure IQ1_S (256E, sin poda) | 11,12 / 10,35 | 13,1275 | 0,9540 | 62,33% | 23,8766 | 611,56 / 52,12 tok/s |
| IQ2_XXS + poda EN-only 192E | 11,03 / 10,27 | 9,1834 | 0,5390 | 72,59% | 21,4112 | 623,44 / 53,22 tok/s |
| Este modelo (2B-Multi, IQ2_XXS + 192E 3 dominios) | 11,03 / 10,27 | 9,8891 | 0,6197 | 70,18% | 12,7581 (-40,4%) | 617,86 / 53,22 tok/s |

Resultados del solver --auto-gear (sin reentrenamiento):

| Configuracion | MMLU-570 | Hard-8 STEM |
|---|---|---|
| Base (<16 GB GGUF v2) | 75,09% | 57,5% |
| + permutacion ciclica 4-way | 81,23% (+6,14 pp) | — |
| + CoT conciso y thinking en 6,3% de items | 88,95% (+13,86 pp, McNemar p < 1e-6) | 93,8% |
| MLX v2 (<16 GB) base | 78,60% | 62,5% |
| MLX v2 + auto-gear | 87,02% (+8,42 pp) | 92,5% |

## Requisitos de hardware

- VRAM estimada: 10,274 GiB de pesos; ~1,5 GiB de margen para KV cache con -c 4096. Maximo RSS medido de 11,773 GiB durante evaluacion de 20 chunks WT-2.
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM (RTX 3060 12GB, RTX 4070 12GB, RTX 4070 Ti, RTX 4080, RTX 4090, A100, H100). El autor indica que con >=20 GB de VRAM conviene usar la variante SpeedD3-GGUF (256 expertos + MTP + mmproj-BF16).
- Cabe en GPU consumer: si, en las de 12 GB enumeradas, sin offload a CPU.
- Opciones de despliegue: llama.cpp b12973 o posterior (obligatorio por qwen4exp). El ejemplo de la model card es llama-server -m ... -ngl 99 -c 4096. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 617,86 tok/s en pp512 y 53,22 tok/s en tg128 medidos en Apple M4 Pro con llama.cpp b12973. No se reportan cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WT-2 PPL (EN) | ZH PPL (10c) | Licencia | Tamano |
|---|---|---|---|---|---|---|
| Este modelo (Jakevin, 192E multi-dominio) | 47,46B (metadatos Hub) | No disponible | 9,8891 | 12,7581 | Apache-2.0 | 11,03 GB |
| Qwen4-35B-A3B SpeedD3-GGUF (Jakevin, 256E + MTP) | No disponible | No disponible | 7,8069 | — | Apache-2.0 | 19,52 GB |
| Pure IQ1_S (256E, sin poda) | No disponible | No disponible | 13,1275 | 23,8766 | Apache-2.0 | 11,12 GB |
| IQ2_XXS + poda EN-only 192E | No disponible | No disponible | 9,1834 | 21,4112 | Apache-2.0 | 11,03 GB |

La comparativa se limita a las variantes del mismo autor presentes en la model card; no se proporcionan datos de modelos de otros autores.

## Limitaciones y advertencias

- La combinacion de poda del 25% de expertos con IQ2_XXS (2,06 bpw) es una compresion extrema; la model card advierte de degradacion en razonamiento algorithmicamente complejo y en recuperacion factual de nicho.
- El modelo es solo texto: el proyector de vision (mmproj) se omite y la capa MTP (blk.40) se elimina.
- Idiomas soportados limitados a ingles y chino; no se garantiza rendimiento en castellano ni en otros idiomas.
- Requiere llama.cpp b12973 o posterior por el campo qwen4exp.expert_count; versiones anteriores no cargaran el modelo correctamente.
- El solver --auto-gear y el bloqueo --tw-lock son utilidades incluidas en el repo, no capacidades nativas del modelo base; su comportamiento depende de la implementacion del autor.
- Riesgo de alucinacion: no se reportan tasas especificas, pero la cuantizacion a 2 bits incrementa el riesgo en tareas factuales.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado.
- No se han publicado datos de tool calling, agentes ni contexto maximo en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante SpeedD3-GGUF (256E + MTP): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Coleccion Speed-D3 & Uncensored: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
