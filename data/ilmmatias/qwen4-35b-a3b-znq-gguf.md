# ilmmatias/Qwen4-35B-A3B-ZNQ-GGUF

## Resumen

Qwen4-35B-A3B-ZNQ-GGUF es un conjunto de cuantizaciones dinámicas GGUF del modelo Qwen4-35B-A3B (Qwen, 35.037.607.040 parametros), elaborado por el usuario ilmmatias. Incluye diez niveles de cuantizacion ZNQ (de ZNQ7_L a ZNQ2_L), una matriz de importancia de covarianza de rango 32, logits de referencia BF16 precalculados (formato .kld) y artefactos auxiliares: cabecera MTP, proyector de vision (mmproj) y embeddings por capa (PLE) separados en un shard propio.

El modelo base es un MoE hibrido de 40 capas que combina Gated Delta Net y atencion completa, con 256 expertos enrutados. La propuesta de esta publicacion es ofrecer cuantizaciones de alta fidelidad con metricas verificables de calidad (KLD y perplejidad frente a BF16) y un diseno de shards que reduce la huella en RAM/VRAM al mantener el PLE fuera de la memoria activa.

Es relevante porque permite ejecutar un MoE de 35B en hardware de consumo o en servidores con VRAM limitada, con perdidas de top-1 del orden del 3% en los niveles de 7 bits y del 9,5% en los de 2 bits, y porque exige un build especifico de llama.cpp con soporte ZNQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido de 40 capas: Gated Delta Net + atencion completa, 256 expertos enrutados |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible (el nombre indica A3B, dato no confirmado en la informacion) |
| Longitud de contexto | no disponible (evaluado a -c 8192) |
| Tipos de cuantizacion | ZNQ7_L, ZNQ6_L, ZNQ5_L, ZNQ5_M, ZNQ4_L, ZNQ4_M, ZNQ3_L, ZNQ3_M, ZNQ2_L; PLE en ZNQ7_S; MTP y mmproj en ZNQ6_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con shards separados de PLE, MTP y mmproj) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida de 40 capas que alterna Gated Delta Net con atencion completa y enruta hacia 256 expertos. Los pesos nativos estan en BF16. La publicacion no detalla datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO), por lo que esa informacion queda como no disponible.

La innovacion de esta ficha es el proceso de cuantizacion: ZNQ dinamico con una matriz de importancia de covarianza de rango 32 generada sobre 662 chunks x 8.192 tokens del corpus imatrix-5M-chatml.txt. Se separan los Per-Layer Embeddings en un shard propio (ple-ZNQ7_S, 16,69 GiB frente a 41,0 GiB en BF16), de modo que pueden quedar offloadados o mapeados en disco sin ocupar RAM/VRAM. Tambien se incluye una cabecera MTP cuantizada (4,52 BPW) y un proyector de vision (mmproj) para entrada multimodal. La evaluacion de calidad se hace con llama-perplexity --kl-divergence a -c 8192 sobre 540.672 tokens de eval-500K-chatml.txt frente a logits de referencia BF16.

## Capacidades

- Generacion de texto conversacional en formato ChatML.
- Razonamiento y generacion de codigo: capacidades del modelo base, sin benchmarks publicados en esta informacion.
- Entrada multimodal mediante el proyector de vision incluido (mmproj-ZNQ6_M), aunque no se detallan tareas concretas de vision.
- Decodificacion especulativa mediante la cabecera MTP cuantizada.
- Gestion de contexto largo: soporte nativo del modelo base no disponible, evaluado a 8.192 tokens.
- Capacidades multilingues: no disponibles.
- Tool calling y uso como agente: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en equipos con 24-32 GB de VRAM: usar ZNQ4_M o ZNQ3_L con el shard PLE en disco permite ejecutar un MoE de 35B en una RTX 4090 o RTX 5090 sin saturar la memoria.
- Servidores de bajo presupuesto: ZNQ2_L (13,92 GiB) entra en GPUs de 16 GB y mantiene un 90,47% de coincidencia top-1 frente a BF16, adecuado para prototipos y pruebas de concepto.
- Despliegues multiusuario con llama.cpp: al separar el PLE en un shard mmap, varios procesos pueden compartir los embeddings sin duplicar 17 GB de RAM por instancia.
- Aplicaciones multimodales ligeras: el mmproj-ZNQ6_M (0,53 GiB) permite anadir entrada de imagen a un pipeline de texto ya existente con un coste de memoria minimo.
- Aceleracion de generacion con MTP: integrar la cabecera mtp-ZNQ6_M en llama.cpp para decodificacion especulativa y reducir la latencia por token en entornos interactivos.
- Reproduccion de evaluaciones de cuantizacion: los archivos imatrix-5M-chatml.txt, eval-500K-chatml.txt y BF16.kld permiten a un equipo verificar KLD y perplejidad de sus propias cuantizaciones contra la referencia.

## Benchmarks y rendimiento

Evaluacion con llama-perplexity --kl-divergence a -c 8192 (540.672 tokens), referencia BF16 + ple-BF16 con PPL(base) = 3,455223 ± 0,015057.

| Cuantizacion | Tamano principal (GiB) | PPL | Delta PPL (%) | KLD medio | Top-1 igual |
|---|---:|---:|---:|---:|---:|
| BF16 + ple-BF16 (referencia) | 65,32 | 3,4552 | 0,000% | 0,00000 | 100,00% |
| ZNQ7_L | 32,73 | 3,4595 | +0,125% | 0,00976 | 96,73% |
| ZNQ6_L | 28,48 | 3,4583 | +0,090% | 0,01044 | 96,63% |
| ZNQ5_L | 25,08 | 3,4575 | +0,067% | 0,01224 | 96,32% |
| ZNQ5_M | 23,20 | 3,4578 | +0,074% | 0,01464 | 95,96% |
| ZNQ4_L | 20,96 | 3,4579 | +0,079% | 0,01875 | 95,47% |
| ZNQ4_M | 19,36 | 3,4584 | +0,092% | 0,02496 | 94,81% |
| ZNQ3_L | 17,17 | no disponible | no disponible | 0,03663 | 93,68% |
| ZNQ3_M | 15,48 | no disponible | no disponible | 0,05838 | 92,04% |
| ZNQ2_L | 13,92 | no disponible | no disponible | 0,08496 | 90,47% |

Comparacion con cuantizaciones externas en el mismo corpus (tamano principal en GiB / KLD medio / top-1): Unsloth UD-Q6_K_XL 28,36 / 0,01292 / 96,24%; Unsloth UD-Q5_K_XL 25,93 / 0,01418 / 96,08%; Unsloth UD-Q4_K_XL 23,37 / 0,01702 / 95,69%; Unsloth UD-Q4_K_M 22,04 / 0,01908 / 95,43%; Unsloth UD-IQ4_XS 19,11 / 0,02695 / no disponible; AtomicChat AD-Q6-NoMTP 31,28 / 0,01229 / 96,41%; AtomicChat AD-Q5-NoMTP 25,15 / 0,01476 / 95,96%; AtomicChat AD-Q4-NoMTP 22,00 / 0,01885 / 95,45%; GSQ-RCO Q4_K_S 19,49 / 0,02565 / 94,60%.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos principales, sin PLE): entre 13,9 GiB (ZNQ2_L) y 32,7 GiB (ZNQ7_L); los niveles intermedios ZNQ4_M (19,4 GiB) y ZNQ5_M (23,2 GiB) son los mas habituales para GPUs de consumo.
- El shard PLE (16,69 GiB en ZNQ7_S) puede residir en disco y mapearse, de modo que no cuenta contra la VRAM activa.
- GPUs recomendadas: A100 80GB o H100 para ZNQ7_L y ZNQ6_L con contexto completo; RTX 4090 / RTX 5090 (24 GB) para ZNQ4_M, ZNQ4_L y ZNQ3_L; GPUs de 16 GB para ZNQ2_L.
- Opciones de despliegue: llama.cpp con build habilitado para ZNQ (repositorio ilmmatias/llama.cpp), carga mediante --shard Qwen4-35B-A3B-ple-ZNQ7_S.gguf. Otros motores (vLLM, TGI, Ollama) no se mencionan en la informacion proporcionada y podrian no soportar ZNQ.
- Latencia y throughput: no disponible; solo se documenta la decodificacion especulativa via cabecera MTP, sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo / cuantizacion | Tamano principal | KLD medio | Top-1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B ZNQ5_L (esta) | 25,08 GiB | 0,01224 | 96,32% | Apache 2.0 | GGUF en este repo |
| Unsloth UD-Q5_K_XL | 25,93 GiB | 0,01418 | 96,08% | Apache 2.0 | GGUF externo |
| AtomicChat AD-Q5-NoMTP | 25,15 GiB | 0,01476 | 95,96% | Apache 2.0 | GGUF externo |
| Qwen4-35B-A3B ZNQ4_M (esta) | 19,36 GiB | 0,02496 | 94,81% | Apache 2.0 | GGUF en este repo |
| GSQ-RCO Q4_K_S | 19,49 GiB | 0,02565 | 94,60% | Apache 2.0 | GGUF externo |

## Limitaciones y advertencias

- Requiere un build de llama.cpp con soporte ZNQ (fork ilmmatias/llama.cpp); los binarios oficiales de llama.cpp no cargaran estos pesos.
- Los niveles ZNQ3 y ZNQ2 tienen perdidas notables de fidelidad: ZNQ2_L baja al 90,47% de coincidencia top-1 y KLD 0,08496, insuficiente para tareas sensibles a la precision.
- El shard PLE ocupa 16,69 GiB en disco: quien quiera el modelo completo necesita espacio para pesos + PLE + mmproj + MTP (el repositorio suma 786,8 GB por incluir todos los niveles).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener terminos propios no detallados aqui; conviene revisar la ficha original.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion del modelo base.
- Las cifras de KLD/PPL se midieron solo con ventana de 8.192 tokens sobre un corpus ChatML en ingles; el comportamiento fuera de ese regimen no esta verificado.
- No se han publicado benchmarks de tareas (MMLU, HumanEval, GSM8K) que avalen la calidad funcional de las cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ilmmatias/Qwen4-35B-A3B-ZNQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de llama.cpp con soporte ZNQ: https://github.com/ilmmatias/llama.cpp
