# Jakevin/Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-GGUF

## Resumen
Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B-loop-MiMiMo, un transformer de tipo MoE con "expert tying" construido por el usuario Jakevin sobre una base Qwen4 (35B totales, A3B activos). Su rasgo principal es una arquitectura "looped": el trunk se desenrolla de 40 a 48 capas mediante un bucle de expertos ligados (inspirado en MiMiMo, arXiv:2612.13385), junto con una cabeza MTP nativa para decodificacion especulativa.

El modelo esta empaquetado para ejecutarse sin parches en `llama.cpp` (build b12973+) y se distribuye partido en dos shards GGUF con una tabla PLE cuantizada a Q1_0, un proyector de vision BF16 separado (mmproj) e imatrix para mejorar la cuantizacion. La ficha se centra en la variante GGUF publicada; el modelo base BF16 (117 GB) y una version MLX (16 GB) estan en repositorios separados.

Por sus tamanos (18,18 GB de pesos en dos shards, 63,2 mil millones de parametros en metadatos del Hub) y su soporte nativo en llama.cpp y llama-mtmd, es relevante para quien busque un modelo MoE multimodal de tamano medio-alto ejecutable en hardware de consumo con cuantizacion agresiva y decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con looped-LLM y expert tying (48 capas desenrolladas), cabeza MTP nativa |
| Parametros totales | 63.175.741.952 (metadatos del Hub; el nombre del repo indica 35B-A3B) |
| Parametros activos | ~3B (segun nomenclatura A3B del repositorio; dato no confirmado en la model card) |
| Longitud de contexto | No disponible (referencia en los comandos de uso con `-c 8192`, solo ejemplo de ejecucion) |
| Tipos de cuantizacion | Q1_0 (tabla PLE), Q8_0, IQ2_S, IQ2_XS, IQ3_XXS, Q4_K, Q5_K, Q8_0, BF16/F32 en proyector y capas de router; imatrix |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards), proyector de vision mmproj en BF16 GGUF |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura MoE tipo Qwen4 (denominada 35B-A3B) en la que el trunk se desenrolla en 48 capas mediante un mecanismo de bucle de bloques expertos ligados. Los bloques `blk.0..23` son las capas base del trunk Speed-D3 v2; los bloques `blk.24..31` contienen pesos de paso 2 (dense/router/norm/GDN/QSA) afinados con `gate = 1.0` a partir de `L16..23` (checkpoint `sidecar/mimimo_optB_gate1_48L_best_bf16.safetensors`, paso 25), combinados con copias "tied" byte a byte de los expertos enrutados de `blk.16..23`. Los bloques `blk.32..47` reutilizan las capas base `blk.24..39`, y `blk.48` es una cabeza MTP nativa. La tabla PLE se cuantiza a Q1_0 y se reparte en un segundo shard de 2,88 GB.

La cuantizacion Speed-D3 v2 recurre a una receta mixta (Q1_0, IQ2_S, IQ2_XS, IQ3_XXS, Q4_K, Q5_K, Q8_0) con imatrix y un proyector de vision BF16 (902,8 MB) para la via multimodal. La model card no detalla el numero de tokens de entrenamiento, la composicion del corpus ni si se aplico RLHF o DPO. Se menciona un modelo de referencia en FP8 en Colab para validar el efecto del desenrollado: en wikitext-2 (20 contextos) la perplejidad pasa de 7,0813 en stock T=1 a 6,5152 con el desenrollado 48L gate=1.0 (-8,00 %).

## Capacidades
- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Razonamiento en dominios STEM y resolucion de preguntas de opcion multiple (evaluado con MMLU-STEM-200 y ARC-C-200).
- Codigo y matematicas: herencia de la base Qwen4, pero sin metricas dedicadas publicadas en la model card.
- Multimodalidad texto-imagen mediante el proyector `mmproj-BF16.gguf` y `llama-mtmd-cli`.
- Decodificacion especulativa nativa con cabeza MTP (`--spec-type draft-mtp --spec-draft-n-max 1`), que aporta una mejora de velocidad de decodificacion de +5,9 % segun la model card.
- Soporte nativo en `llama.cpp` build b12973+, sin parches C++.
- Etiquetas think: la model card no menciona el modo thinking; no disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Idiomas: no disponibles en la model card (los benchmarks incluyen eval_zh.txt y eval en ingles, lo que sugiere cobertura al menos EN/ZH, sin garantia formal).

## Casos de uso
- Ejecucion local en Apple Silicon: con 18,18 GB de pesos en dos shards y decodificacion medida a 43,50 tok/s (mas 45,96 tok/s con MTP n=1) en un M4 Pro de 64 GB, es adecuado para asistentes personales y prototipos offline en un portatil de gama alta.
- Asistencia conversacional de texto: modelo de tipo instructivo (tag `conversational`) con MoE de ~3B activos que permite generar respuestas a velocidad interactiva manteniendo un perfil de computo reducido por token.
- Analisis de imagenes con texto: el proyector BF16 habilita tareas de descripcion de imagenes, VQA o extraccion de informacion de pantallazos y documentos mediante `llama-mtmd-cli` o servidores multimodales de llama.cpp.
- Razonamiento STEM en entornos academicos: los valores medidos de 73,00 % en MMLU-STEM-200 y 92,50 % en ARC-C-200 lo hacen utilizable para tutoria o generacion de ejercicios de ciencias y matematicas en contextos con restricciones de hardware.
- Experimentacion en investigacion sobre looped-LLMs: la model card documenta todos los pesos y recetas de cuantizacion (speed_d3_v2_tensor_types.txt, eval_receipt.json), lo que facilita reproducir y comparar desenrollados con `gate = 1.0`.
- Servidor de inferencia en llama.cpp: el soporte de `llama-server`, imatrix, MTP nativo y split por dos ficheros permite desplegar un endpoint local HTTP con soporte de API compatible con OpenAI.
- Evaluacion de tecnicas de cuantizacion mixta: la combinacion Q1_0 para PLE, IQ2/IQ3 para expertos y Q8_0 para capas densas permite estudiar el compromiso entre compression y perplejidad (los benchmarks comparan un modelo 40L de 15,74 GB con el 48L de 18,18 GB, con mejoras del 10,67 % en EN WT-2 y 16,54 % en ZH).

## Benchmarks y rendimiento
Datos publicados en la model card, medidos con el mismo binario `llama-b12973` en un Apple M4 Pro de 64 GB y datasets held-out alineados:

| Modelo | EN WT-2 20c PPL | ZH 10c PPL | MMLU-STEM-200 | ARC-C-200 | pp512 | tg128 | MTP n=1 decode |
|---|---|---|---|---|---|---|---|
| SpeedD3-v2-16GB-GGUF (40L, 15,74 GB) | 8,4498 ± 0,321 | 10,9989 ± 0,688 | — | — | 608,73 tok/s | 51,24 tok/s | 57,51 tok/s (78,7 %) |
| loop-MiMiMo-SpeedD3-v2-48L (48L, 18,18 GB) | 7,5479 ± 0,264 (-10,67 %) | 9,1800 ± 0,515 (-16,54 %) | 73,00 % (146/200) | 92,50 % (185/200) | 505,87 tok/s | 43,50 tok/s | 45,96 tok/s (65,6 %) |

Referencia FP8 en Colab: stock T=1, WT-2 20c = 7,0813; unrolled 48L gate=1.0, WT-2 20c = 6,5152 (-8,00 %).

## Requisitos de hardware
- VRAM estimada: al menos 18-20 GB si se cargan completamente en GPU (dos shards GGUF de 15,30 GB + 2,88 GB, mas proyector de 0,9 GB). Con offload parcial a CPU es viable con menos VRAM, a costa de throughput.
- GPU recomendadas: RTX 4090/5090 (24-32 GB) y superiores; A100/H100 con amplio margen. En consumer GPU de 24 GB es ajustado si se activa la via multimodal; en 32 GB entra con holgura.
- Consumer GPU: cabe en RTX 3090/4090 (24 GB) solo si se omite el proyector multimodal o se reduce el contexto; en GPUs de 16 GB no cabe completo y requiere offload o cuantizacion adicional (la model card no publica una variante GGUF por debajo de 18 GB).
- Apple Silicon: medido en M4 Pro de 64 GB con decodificacion de 43,50 tok/s (`tg128`) y 45,96 tok/s con MTP.
- Opciones de despliegue: `llama.cpp` b12973+ (`llama-server`, `llama-cli`, `llama-mtmd-cli`). Tambien existe una version MLX de 16 GB en repositorio separado. vLLM, TGI y Ollama no estan confirmados en la informacion disponible.
- Latencia/throughput: en M4 Pro 64 GB, prefill `pp512` de 505,87 tok/s y decodificacion de 43,50 tok/s (45,96 tok/s con MTP). No hay mediciones en GPU dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-48L GGUF (este) | 63,17 B totales (metadatos), ~3 B activos | No disponible | EN WT-2 PPL 7,5479; ZH PPL 9,1800; MMLU-STEM-200 73,00 %; ARC-C-200 92,50 % | Apache-2.0 | Hugging Face (GGUF, 2 shards + mmproj) |
| SpeedD3-v2-16GB-GGUF (40L, mismo autor) | No disponible | No disponible | EN WT-2 PPL 8,4498; ZH PPL 10,9989; sin MMLU/ARC-C publicados | Apache-2.0 (heredada) | Hugging Face (mismo autor) |
| Qwen4-35B-A3B-loop-MiMiMo-BF16 (base) | 117 GB en BF16 | No disponible | Referencia en FP8 Colab: WT-2 20c = 6,5152 (48L gate=1.0) | Apache-2.0 | Hugging Face (BF16) |
| Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-16GB-MLX | No disponible (16 GB) | No disponible | No disponible | Apache-2.0 | Hugging Face (formato MLX) |
| Variante uncensored MLX 16 GB | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face (formato MLX) |

No se han publicado comparativas frente a otros modelos MoE de la misma categoria (por ejemplo, los Qwen3-MoE o Mixtral oficiales) en la informacion disponible.

## Limitaciones y advertencias
- Repositorio de terceros: el autor (Jakevin) no es el equipo oficial de Qwen, por lo que la calidad y el soporte dependen del publicador; la model card indica que el build minimo de llama.cpp es b12973.
- La model card no documenta datos de entrenamiento ni si hubo RLHF/DPO, lo que limita la evaluacion de sesgos y de alineacion.
- Riesgo de alucinacion: no se publican evaluaciones de factualidad; los benchmarks se limitan a perplejidad y opciones multiples.
- La tabla de benchmarks es muy reducida (una sola suite de 200 items en STEM y ARC-C) y se ejecuto solo en Apple Silicon, por lo que la extrapolacion a otras cargas no esta respaldada.
- Contexto maximo no documentado; los ejemplos usan `-c 8192`, que es una eleccion del usuario, no el limite real.
- Idiomas soportados no confirmados; los unicos indicios son las evaluaciones en EN y ZH.
- La cuantizacion Q1_0 de la tabla PLE y los IQ2/IQ3 de los expertos introducen perdida frente al BF16; la comparativa FP8 con BF16 muestra diferencias de perplejidad no compensadas en todas las metricas.
- La licencia Apache-2.0 permite uso comercial, pero la existencia de una variante "uncensored" en otro repositorio hace recomendable verificar que el checkpoint concreto cumple las politicas internas de contenido.
- El proyector multimodal es BF16 (0,9 GB), no cuantizado; si se omite, la funcionalidad de vision no estara disponible.
- El repositorio muestra 0 descargas y 0 likes en el momento de la ficha, lo que sugiere una comunidad minima y poca validacion externa.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-GGUF
- Modelo base BF16 (117 GB): https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16
- Variante MLX 16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-16GB-MLX
- Variante uncensored MLX 16 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-16GB-MLX
- Paper de referencia MiMiMo: arXiv:2612.13385 (https://arxiv.org/abs/2612.13385)
- Ficheros internos del repo: `speed_d3_v2_tensor_types.txt`, `eval_receipt.json`, `mmproj-BF16.gguf`
