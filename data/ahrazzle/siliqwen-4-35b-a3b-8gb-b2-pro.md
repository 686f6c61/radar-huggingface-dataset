# ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro

## Resumen

SiliQwen-4-35B-A3B-8GB-B2-Pro es una derivacion cuantizada del modelo Qwen/Qwen4-35B-A3B, desarrollada por Moissanite Labs / Foundation-0 (usuario ahrazzle) mediante su stack propio de cuantizacion por reticulos (lattice quantization) denominado SiliQuant. El objetivo es claro y ambicioso: comprimir un modelo MoE hibrido de 35.040 millones de parametros de texto (55.520 millones empaquetados, incluyendo 20.480 millones de embeddings n-gram por capa) hasta un archivo de 14,67 GiB capaz de ejecutarse en una GPU de consumo con solo 8 GiB de VRAM, manteniendo una perplejidad de 10,700 en WikiText-2 frente a los 10,339 del profesor BF16.

El modelo base es un transformer hibrido de 40 capas que combina atencion GDN/QSA con una mezcla de expertos de 256 expertos y embeddings por capa (PLE) en la capa 1. La receta B2-Pro aplica equilibrado PostTrain-KN, un plegado de blanqueamiento GL(128)^16 sobre los PLE, cuantizacion esferica D4 desplazada a 2,125 bpw para los PLE, E8 a 4,125 bpw para proyecciones densas y MXFP8 a 8,25 bpw para routers e indexadores, mas un sidecar LoRA de recuperacion de 10,66 MiB.

Es relevante ahora porque demuestra que tecnicas de cuantizacion por reticulos de alta dimensionalidad pueden llevar modelos de clase 35B a hardware de consumo sin colapso de calidad, aunque a costa de un stack de inferencia completamente personalizado y no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de 40 capas: GDN/QSA (atencion) + MoE de 256 expertos + PLE en capa 1 |
| Parametros totales | 56,82B upstream (55,52B empaquetados de texto; 1,305B ViT+MTP excluidos) |
| Parametros activos | 35,04B nucleo texto (MoE/dense hibrido) + 20,48B PLE |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Lattice: D4_SHIFT256+H64 a 2,125 bpw (PLE), E8+H64 a 4,125 bpw (densas), MXFP8 a 8,25 bpw (routers/QSA/PLE proj); bitrate efectivo 2,2696 bpw |
| Idiomas soportados | Ingles, chino, arabe, multilingue |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.slqw v4` (archivo binario) + `lora_k1_recovery.safetensors` (sidecar LoRA BF16 rank-16) + tokenizer y config.json upstream |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer hibrido de 40 capas que combina mecanismos de atencion GDN y QSA con una capa MoE de 256 expertos y una capa de Per-Layer Embeddings (PLE) en la capa 1 que aporta 20.480 millones de parametros de embeddings n-gram. SiliQwen no reentrena el modelo base: aplica un pipeline de post-entrenamiento de cuantizacion sobre los pesos preentrenados (revision 849378c8db0d4537b7c6731738147378729d8920).

La receta B2-Pro consta de varias etapas. Primero, un equilibrado diagonal PostTrain-KN con 5.518.080 grados de libertad. Despues, un plegado de blanqueamiento GL(128)^16 sobre los 128 shards de PLE (262.144 grados de libertad, verificado en FP64 con delta maxima de 2,72e-15), que permite aplicar cuantizacion esferica D4 desplazada de 256 puntos a 2,125 bpw con error de round-trip cero. Las proyecciones densas usan reticulos E8 a 4,125 bpw y routers/indexadores QSA usan MXFP8 a 8,25 bpw. Finalmente, un sidecar LoRA rank-16 BF16 de 10,66 MiB, entrenado con destilacion KL sobre tokens de validacion disjuntos, recupera la perplejidad de 15,521 (zero-shot) a 10,700. La cobertura es total: 1.102 de 1.102 tensores de texto cuantizados.

## Capacidades

- Generacion de texto y conversacion multirretorno con contexto conversacional.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B.
- Soporte multilingue: ingles, chino, arabe y otros idiomas de la familia multilingue.
- Capacidad de mezcla de expertos con 256 expertos enrutados, con 184 de 256 expertos "calientes" residentes en GPU (98,13% de tasa de acierto en calibracion) y 72 expertos frios en CPU.
- Ejecucion determinista verificada: 3 ejecuciones greedy con SHA-256 identico de tokens y logits.
- Capacidades de vision y MTP (multimodal) no disponibles en esta variante: los 1,305B parametros de ViT y MTP fueron excluidos.
- Tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: ejecutar un modelo de clase 35B en una RTX 3080 Laptop de 8 GiB con 31 GiB de RAM de host, habilitando asistentes locales sin dependencia de la nube.
- Despliegue en estaciones de trabajo con VRAM limitada: el perfil de 7,16 GiB de VRAM pico permite convivir con otras cargas en GPUs de 8-12 GiB.
- Prototipado e investigacion de cuantizacion: el stack SiliQuant y el formato `.slqw v4` sirven como referencia reproducible para estudiar lattice quantization y PLE compression.
- Generacion de texto multilingue (ingles, chino, arabe) en entornos con restricciones de memoria, aprovechando la herencia del modelo base.
- Servicio de chat conversacional de bajo coste: con 14,67 GiB de archivo y mmap de CPU para tensores frios, se puede servir en hardware modesto con throughput limitado pero funcional.
- Auditoria y validacion de tecnicas de recuperacion LoRA: el sidecar de 10,66 MiB y las metricas de KL/perplejidad documentadas permiten reproducir experimentos de destilacion post-cuantizacion.

## Benchmarks y rendimiento

| Metrica | SiliQwen-4-35B-A3B-8GB-B2-Pro | Qwen4-35B-A3B BF16 (profesor) |
|---|---|---|
| Perplejidad WikiText-2 (held-out) | 10,700 | 10,339 |
| Delta NLL vs. profesor | +0,0344 (+3,50% PPL) | referencia |
| Perplejidad zero-shot (sin LoRA) | 15,521 | no aplica |
| Top-64 KL (LoRA recovery) | 0,3617 | no aplica |
| SQNR PLE (D4_SHIFT256+H64) | 9,92-10,01 dB | no aplica |
| SQNR densas (E8+H64) | 10,012 dB (vs. 9,315 dB de D4_4D4) | no aplica |
| VRAM pico asignada (RTX 3080 Laptop 8 GiB) | 7,1561 GiB | no aplica |
| VRAM post-carga | 6,8828 GiB | no aplica |
| Compresion vs. BF16 texto (103,41 GiB) | 7,05x | 1x |
| Bitrate efectivo | 2,2696 bpw | 16 bpw |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas reportadas son de compresion, perplejidad y VRAM.

## Requisitos de hardware

- VRAM estimada: 7,16 GiB pico asignada (7,19 GiB reservada) en inferencia; 6,87 GiB post-carga.
- RAM de host necesaria: aproximadamente 31 GiB para los tensores mmap de CPU (5,07 GiB de PLE + 2,73 GiB de expertos frios + embed_tokens).
- GPU verificada: NVIDIA GeForce RTX 3080 Laptop GPU de 8 GiB (7,71 GiB de VRAM usable por CUDA).
- GPU recomendadas: RTX 3080/3090, RTX 4070/4080/4090, A100, H100 (con holgura creciente segun VRAM).
- Cabe en GPU de consumo: si, en GPUs de 8 GiB o mas, siempre que se disponga de RAM de host suficiente.
- Opciones de despliegue: exclusivamente el stack custom-cuda del autor (libreria `custom-cuda`), con formato `.slqw v4`. No compatible con vLLM, llama.cpp, Ollama ni TGI en el momento de la publicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada. El determinismo esta verificado (3 ejecuciones greedy identicas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | VRAM minima |
|---|---|---|---|---|---|
| SiliQwen-4-35B-A3B-8GB-B2-Pro | 55,52B empaquetados (35,04B nucleo) | no disponible | `.slqw v4` custom | Apache-2.0 | 8 GiB |
| Qwen4-35B-A3B (base) | 56,82B totales | no disponible | safetensors BF16 | Apache-2.0 | no disponible |
| Alternativas GGUF/AWQ de clase 35B | no disponible | no disponible | GGUF, AWQ | variable | no disponible |

La comparativa directa con otras tecnicas de cuantizacion (GPTQ, AWQ, GGUF Q4) no esta disponible en la informacion proporcionada. La ventaja diferencial de SiliQwen es el perfil de 8 GiB de VRAM para un modelo de 35B, a cambio de un ecosistema de inferencia propietario.

## Limitaciones y advertencias

- Stack de inferencia no estandar: requiere la libreria `custom-cuda` y el formato `.slqw v4`; no es compatible con herramientas estandar del ecosistema.
- Perdida de calidad medible: +3,50% de perplejidad frente al profesor BF16 y delta NLL de +0,0344; la recuperacion LoRA no alcanza paridad exacta.
- Capacidades multimodales eliminadas: los parametros de vision (ViT) y MTP fueron excluidos, por lo que no hay soporte de imagen ni de prediccion multi-token.
- Dependencia de RAM de host: los tensores frios (expertos no calientes y PLE) viven en CPU via mmap, lo que introduce latencia adicional y requiere 31 GiB de RAM.
- Tasa de acierto de expertos calientes del 98,13%: un 1,87% de las activaciones recaen en expertos frios en CPU, con impacto en latencia.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion agresiva a 2,2696 bpw puede amplificarlo en dominios poco representados.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base Qwen4-35B-A3B.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el formato y el stack de inferencia son especificos del autor; verificar compatibilidad en produccion.
- Idiomas: solo ingles, chino, arabe y multilingue declarados; el castellano no figura explicitamente.
- Estado "[BLINDED PASS]": la auditoria citada es del propio autor; no se dispone de validacion independiente externa en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-4-35B-A3B-8GB-B2-Pro
- Coleccion SiliQuant Flagships: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
- Dataset PLE & TokenPage: https://huggingface.co/datasets/ahrazzle/qwen4-linguistic-tokenpage-ple
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliqwen
- Licencia Apache-2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
