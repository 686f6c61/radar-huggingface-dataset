# LuzginDev/Qwen4-35B-A3B-Hadamard-Q2_H_Q3_H-GGUF

## Resumen

LuzginDev/Qwen4-35B-A3B-Hadamard-Q2_H_Q3_H-GGUF es una cuantización GGUF de precisión mixta y personalizada de Qwen/Qwen4-35B-A3B, un modelo de lenguaje de arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, capacitado para entradas de texto e imagen (pipeline image-text-to-text) y con soporte de decodificación especulativa mediante MTP (multi-token prediction). Lo desarrolla el usuario LuzginDev, que parte del empaquetado denso y de los pesos MTP/Engram de kaitchup/Qwen4-35B-A3B-dondon-GGUF y del modelo base de Qwen.

Lo relevante de esta ficha es que no es una cuantización GGUF estándar: emplea dos tipos de tensor personalizados, GGML_TYPE_Q2_H (144) y GGML_TYPE_Q3_H (145), con rotación Hadamard en línea FWHT-256 y una asignación de bits guiada por sensibilidad KL hacia la salida BF16. El resultado ocupa 13,873 GB (2,467 bits por peso efectivos) en el shard 1, con 79 tensores Q2_H y 41 Q3_H sobre los expertos enrutados de 40 capas con 256 expertos cada una y top-8.

El propósito de la cuantización es llevar un MoE de 35B a un presupuesto de memoria que cabe en GPU de 16 GB (unos 11,94 GB en GPU excluyendo token_embd y MTP) manteniendo una divergencia KL frente a BF16 de 0,09174 (eval[:16], KL@10 a 32K tokens) y una perplexidad de 5,0506 frente a 4,9489 del Q5_K_S de referencia, un +2,06%. Requiere compilar una rama específica de llama.cpp, por lo que su uso no es directo con lanzamientos oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer con MTP y tablas Engram/PLE; capas enrutadas con 256 expertos y top-8 en 40 capas |
| Parametros totales | 35B (según nombre del modelo base; no se detalla el desglose en la información disponible) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 32768 tokens (valor usado en las evaluaciones y en el ejemplo de inferencia; no se confirma en la model card como límite máximo) |
| Tipos de cuantizacion | GGML_TYPE_Q2_H (2,125 bpw), GGML_TYPE_Q3_H (3,125 bpw), media 2,467 bpw; tensores densos en Q2_K_S, token_embd en BF16, lm_head en Q6_K, shared_expert en Q8_0, bloques MTP (blk.40) en Q8_0 |
| Idiomas soportados | Bundes: inglés (en), ruso (ru), ucraniano (uk) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards; el shard 2 corresponde a la tabla Engram/PLE, no incluida en el repo) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE con 35B parámetros totales y 3B activos. Este repo no entrena el modelo: redistribuye el presupuesto de bits de los expertos enrutados. Los 40 bloques con 256 expertos y top-8 se cuantizan con una tubería específica: escalado por canal AWQ por experto, rotación Hadamard FWHT-256 en línea, cuantización vectorizada con Hessiano tipo Qronos, asignación exacta de bits con múltiples restricciones de mochila (MCKP) guiada por sensibilidad KL (KL-RCO) y refinamiento de escalas con AdamW sobre las puertas SwiGLU (Joint SwiGLU) en las 40 de 40 capas.

La asignación v2 usa 79 tensores Q2_H y 41 Q3_H, con 14 de gate_exps, 11 de up_exps y 16 de down_exps en Q3_H (frente a 1 down_exps en la v1). Sobre 32K tokens de validación (Web, Code, Math y agentic en RU-UK-EN, archivo eval_32k.pt), la v2 con escalas AdamW alcanza KL@10 = 0,10805 en eval[:8] y 0,09174 en eval[:16], frente a 0,11256 y 0,09563 de la versión anterior, una mejora del 4,1% en la divergencia KL respecto a BF16. Los tensores densos, embeddings y pesos MTP se heredan de kaitchup/Qwen4-35B-A3B-dondon-GGUF, incluida la tabla Engram/PLE, que en la generación de prueba se toma de ese repo.

## Capacidades

- Generación de texto multilingüe en inglés, ruso y ucraniano.
- Entrada de imagen y texto (pipeline image-text-to-text declarado); no se detallan tareas concretas de visión en la model card.
- Razonamiento de varios pasos y agentes, con evaluación específica en un subconjunto agentic RU-UK-EN.
- Métricas de matemáticas y código evaluadas en el conjunto de validación de 32K tokens (Web, Code, Math).
- Decodificación especulativa con MTP: el ejemplo de uso activa `--spec-type draft-mtp --spec-draft-n-max 2` usando los pesos MTP blk.40 en Q8_0.
- Soporte de plantillas de conversación mediante `--jinja` en llama-server.
- Ejecución con expertos enrutados en GPU y token_embd / per_layer_token_embd desplazados a CPU mediante `-ot`.
- No se menciona soporte de tool calling ni function calling en la información disponible.

## Casos de uso

- Inferencia local en GPU de 16 GB: el shard 1 son 13,873 GB (12,920 GiB), unos 11,94 GB en GPU excluyendo token_embd y MTP, lo que permite cargar el modelo completo con `-ngl 999` y `--ple` en tarjetas como RTX 4080/4090 de 16 GB o 24 GB con margen para contexto.
- Servicio de chat con contexto de 32K: el ejemplo oficial levanta `llama-server -c 32768` con plantilla Jinja, válido para conversaciones multi-turno largas y documentos de hasta 32K tokens.
- Despliegue con decodificación especulativa MTP: añadir `--spec-type draft-mtp --spec-draft-n-max 2` aprovecha los pesos MTP en Q8_0 para reducir la latencia por token en generación autoregresiva.
- Atención al cliente en ruso y ucraniano: la validación incluye un subconjunto agentic RU-UK-EN y los tres idiomas están declarados explícitamente, por lo que es utilizable en asistentes de idiomas eslavos orientales.
- Evaluación comparativa de métodos de cuantización: la model card publica métricas reproducibles (KL@10, PPL, Mean KLD, Same top-1, llama-bench) frente a dondon-Q5_K_S y dondon-Q2_K_S, apropiadas para estudios de tasa de bits frente a degradación.
- I+D sobre cuantización MoE con rotación Hadamard: el repositorio incluye `bit_plan.json` con el reparto por tensor (Q3_H en gate_exps, up_exps y down_exps), útil como referencia para reproducir o alterar el mapa de bits.
- Prototipado de pipelines multimodal texto-imagen: aunque la model card no detalla benchmarks de visión, el pipeline declarado es image-text-to-text y puede probarse como base para escenarios de descripción de imagen y captioning.

## Benchmarks y rendimiento

PyTorch, validación completa frente a BF16 sobre `eval_32k.pt` (32K tokens en Web, Code, Math y agentic RU-UK-EN):

| Variante | eval[:8] KL@10 | eval[:16] KL@10 |
|---|---:|---:|
| v1 Qronos (Raw RCO) | 0,12355 (85,12%) | 0,10487 (86,95%) |
| v1 + Scales AdamW | 0,11256 (86,16%) | 0,09563 (87,77%) |
| v2 Qronos (KL-RCO) | 0,11557 (85,47%) | 0,09838 (87,23%) |
| v2 + Scales AdamW (actual) | 0,10805 (86,16%) | 0,09174 (87,80%) |

llama.cpp CUDA, medido con la rama `Q2+Q3_hadamard` (commit 3b844ed), `-ngl 999 -fa on -ot per_layer_token_embd=CPU`, 24 chunks de `-c 512`, referencia dondon-Q5_K_S con PPL = 4,9489:

| Métrica | dondon-Q2_K_S | Q2_H_Q3_H-GSQ (v1) | Q2_H_Q3_H-GSQ (v2) |
|---|---:|---:|---:|
| Tamaño shard 1 | 13,927 GB | 13,873 GB | 13,873 GB |
| PPL | 5,0661 (+2,37%) | 5,0268 (+1,57%) | 5,0506 (+2,06%) |
| Mean Δp | -0,806 ± 0,103% | -0,005 ± 0,111% | -0,204 ± 0,112% |
| Max KLD | 12,9006 | 9,0570 | 7,3306 |
| Mean KLD | 0,1013 ± 0,0038 | 0,1162 ± 0,0038 | 0,1145 ± 0,0037 |
| Same top-1 | 87,761 ± 0,419% | 86,716 ± 0,434% | 86,944 ± 0,431% |
| llama-bench pp512 (A100-40GB) | 180,07 ± 1,20 tok/s | no disponible | 185,74 ± 4,05 tok/s |
| llama-bench tg128 (A100-40GB) | 69,17 ± 0,46 tok/s | no disponible | 74,79 ± 1,14 tok/s |

En A100-SXM4-80GB con los mismos 79 Q2_H + 41 Q3_H, la model card indica lecturas previas de pp512 = 4480,18 ± 101,76 tok/s frente a 3784,97 ± 269,03 tok/s y tg128 = 131,37 ± 0,40 tok/s frente a 115,02 ± 0,12 tok/s. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidades en la información disponible; todas las métricas publicadas son de fidelidad de cuantización (KL, PPL, KLD, top-1) y de rendimiento de llama-bench.

## Requisitos de hardware

- VRAM: shard 1 de 13,873 GB (12,920 GiB); aproximadamente 11,94 GB en GPU excluyendo token_embd y MTP, que se pueden desplazar a CPU con `-ot token_embd.weight=CPU -ot per_layer_token_embd=CPU`. La tabla Engram/PLE del shard 2 se carga aparte con `--ple`.
- Cabe en GPU de consumo: 16 GB (RTX 4080/4080 Super/4060 Ti de 16 GB, RTX 5070 Ti) con margen estrecho para contexto y caché KV; 24 GB (RTX 4090, RTX 3090) con holgura.
- GPU de datacenter recomendadas para rendimiento: A100-40GB (185,74 tok/s en pp512 y 74,79 tok/s en tg128) y A100-SXM4-80GB (mencionada con lecturas de 4480,18 tok/s en pp512 y 131,37 tok/s en tg128).
- Motor: no funciona con llama.cpp oficial; es obligatorio compilar la rama `Q2+Q3_hadamard` de LuzginDev/llama.cpp-faster-MoE con `-DGGML_CUDA=ON`. No se mencionan vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: los datos anteriores son llama-bench; para generación real con decodificación especulativa MTP no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad de motor |
|---|---|---|---|---|---|
| Q2_H_Q3_H-GSQ (este repo) | 35B totales, 3B activos, MoE | 32768 tokens en pruebas | PPL 5,0506; Mean KLD 0,1145; Same top-1 86,944%; 74,79 tok/s tg128 en A100-40GB | Apache-2.0 | Solo con llama.cpp-servidor de la rama `Q2+Q3_hadamard`; requiere shard 2 Engram aparte |
| dondon-Q2_K_S | Mismo base 35B-A3B | 32768 tokens en pruebas | PPL 5,0661; Mean KLD 0,1013; Same top-1 87,761%; 69,17 tok/s tg128 en A100-40GB | Apache-2.0 (base) | llama.cpp estándar, empaquetado completo |
| dondon-Q5_K_S (referencia) | Mismo base 35B-A3B | 32768 tokens en pruebas | PPL 4,9489 (referencia de las métricas) | Apache-2.0 (base) | llama.cpp estándar; mayor tamaño en disco |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | BF16, referencia KL de la validación | Apache-2.0 | Transformers y cuantizaciones estándar |

La ventaja de este repo es el rendimiento en A100-40GB frente a dondon-Q2_K_S (+3,1% en pp512 y +8,1% en tg128), con un tamaño casi idéntico (13,873 frente a 13,927 GB); la desventaja es que no es ejecutable con llama.cpp oficial y exige obtener la tabla Engram/PLE de otro repositorio.

## Limitaciones y advertencias

- Requiere una compilación modificada de llama.cpp (`LuzginDev/llama.cpp-faster-MoE`, rama `Q2+Q3_hadamard`) con los tipos GGML_TYPE_Q2_H (144) y GGML_TYPE_Q3_H (145); las versiones oficiales de llama.cpp, Ollama o TGI no pueden cargarlo.
- El repositorio contiene solo el shard 1; el shard 2 de la tabla Engram/PLE debe descargarse de otro repositorio (por ejemplo, IQ4_NL de kaitchup/Qwen4-35B-A3B-dondon-GGUF, o Q8_0/BF16 de Unsloth o ISTA-DASLab) y pasarse con `--ple`.
- Fidelidad inferior a la referencia Q5_K_S en perplexidad (+2,06%) y divergencia KL (Mean KLD 0,1145 frente a 0,1013 del Q2_K_S), aunque mejora el peor caso (Max KLD 7,3306 frente a 12,9006).
- La alineación de distribuciones de token a 2,467 bits por peso puede degradar tareas de razonamiento y código de forma no caracterizada: no hay benchmarks de MMLU, HumanEval ni GSM8K.
- Idiomas declarados solo en, ru y uk; no se garantiza calidad en castellano ni en otros idiomas.
- La cuantización no elimina sesgos ni alucinaciones del modelo base; no se ha publicado ninguna evaluación de sesgo o seguridad.
- El mapa de bits v2 reduce Mean KLD y Max KLD pero empeora ligeramente la perplexidad frente a la v1 (5,0506 frente a 5,0268); conviene validar la elección de versión según el caso de uso.
- El ejemplo de inferencia fija `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0`; no se justifica en la model card la idoneidad de estos parámetros para otras tareas.

## Enlaces

- Repositorio: https://huggingface.co/LuzginDev/Qwen4-35B-A3B-Hadamard-Q2_H_Q3_H-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor fork (rama `Q2+Q3_hadamard`): https://github.com/LuzginDev/llama.cpp-faster-MoE/tree/Q2+Q3_hadamard
- Empaquetado denso, MTP y Engram de referencia: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Cuantizaciones GGUF alternativas: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
