# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp es un modelo derivado de la familia Qwen4, en concreto un merge de una arquitectura MoE (Mixture of Experts) de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, segun la nomenclatura `35B-A3B`. Lo publica el usuario CreeJee en Hugging Face y esta pensado para ejecutarse en Apple Silicon mediante MLX, con la pila de runtime oMLX y Splash.

El modelo combina una base cuantizada en 8 bits (`mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp`) con pesos BF16 procedentes de `ukisai/Swift-Qwen4-35B-A3B` y dos LoRA de correccion multilungue: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (tronco, rango 16) y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` (cabeza `lm_head`, rango 37). El resultado es un modelo multimodal texto-imagen a texto con soporte de decodificacion especulativa nativa (MTP), pensado para aplicaciones conversacionales en varios idiomas con especial atencion al coreano.

Su relevancia actual radica en que ofrece un build de 8 bits de un MoE de 35B ejecutable en equipos de escritorio con Apple Silicon de memoria unificada, reduciendo el residuo de RAM a unos 36,3 GiB con offload SSD de los expertos N-gram, y aportando recetas de merge verificadas con metricas de fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados, hiper-conexiones, expertos compartidos, indice disperso y MTP nativo) |
| Parametros totales | Aprox. 35.000 millones (segun nomenclatura y recuento sin verificar en Hugging Face) |
| Parametros activos | Aprox. 3.000 millones (segun nomenclatura `A3B`) |
| Longitud de contexto | 131.072 tokens (configurado como `max_context_window=131072` en la verificacion) |
| Tipos de cuantizacion | 8 bits (`oQ8e`), `group_size=64` en tronco y `lm_head`, `group_size=32` en PLE N-gram; sin doble cuantizacion; escalas y sesgos en BF16 |
| Idiomas soportados | Multilingue; el autor destaca correccion especifica para coreano; lista completa no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); 13 shards; sin tensores float16 |

Otros datos tecnicos de la model card: 3.260 tensores en 13 shards; almacenamiento del repo ~62,1 GB; archivo de configuracion con `quantization` y `quantization_config` sincronizados; `tokenizer-compat/` y `chat_template.jinja` incluidos.

## Arquitectura y entrenamiento

El modelo parte de un esqueleto MoE Qwen4 (`qwen4_moe`) ya cuantizado en 8 bits por `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp`. Ese esqueleto incluye expertos enrutados en 8 bits (`group_size=64`), PLE N-gram en 8 bits (`group_size=32`), hiper-conexiones, experto compartido, indice disperso, embeddings y un modulo MTP de borrador. El merge no reentrena nada: transplantath en BF16 los pesos de razonamiento del modelo de `ukisai/Swift-Qwen4-35B-A3B` (190 proyecciones de atencion y DeltaNet: `linear_attn.{in_proj_qkv,in_proj_z,out_proj,in_proj_a,in_proj_b}` y `self_attn.{q,k,v,o}_proj`, mas `lm_head`).

Sobre ese tronco en BF16 se fusionan en `float32` dos LoRA: `Baguvics` (`r=16`, `alpha=16`, `trunk_scale=1.0`) y `LPFchan v3.2` (`r=37`, `alpha=37`, `head_scale=0.80` en `lm_head`). Despues se aplica una cuantizacion unica en 8 bits (`group_size=64`, afin, escalas/sesgos en bfloat16). El autor reporta metricas de fidelidad del merge: ratio de proyeccion direccional de 0.993436 de media (minimo 0.951279) en los 190 modulos del tronco, similitud coseno en subespacio de entrada de 0.982399 de media (minimo 0.917876), similitud coseno de pesos completa de 0.999946 de media y 0.998790 de similitud coseno por fila en las 223.789 filas activas de `lm_head`.

La arquitectura incluye un modulo MTP nativo para decodificacion especulativa, y el runtime Splash oMLX aplica adicionalmente `DFlash2` y offload SSD de expertos N-gram. No se ofrecen detalles sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multilingue, con correccion especifica orientada a coreano.
- Razonamiento y generacion de codigo (heredados de los pesos de `ukisai/Swift-Qwen4-35B-A3B` y de la base Qwen4).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Decodificacion especulativa mediante MTP (Multi-Token Prediction) para reducir latencia.
- Contexto conversacional de hasta 131.072 tokens.
- Soporte de plantilla de chat (`chat_template.jinja`) para formatos de dialogo estandar.
- Compatibilidad con el runtime oMLX (version verificada 0.8.6rc1) y Splash (1.7.6).
- Uso mediante offload SSD de expertos N-gram para reducir memoria RAM residente.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, razonamiento multi-paso tipo agente, ni etiquetas think; debe considerarse no confirmado.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede ejecutarse con offload SSD y un objetivo de 36,3 GiB de RAM residente, lo que permite mantener conversaciones multilingues en un portatil o sobremesa con memoria unificada de 64 GB.
- Aplicaciones con foco en coreano: las dos LoRA de correccion multiplengua (tronco y cabeza) estan disenadas para reducir fugas de idioma y mejorar la calidad en coreano, por lo que encaja en productos de atencion al cliente o traduccion hacia y desde coreano.
- Flujos multimodales de imagen y texto: el pipeline `image-text-to-text` permite tareas como descripcion de imagenes, respuesta a preguntas visuales o indexacion de contenido, ejecutables en local.
- Prototipado de agentes conversacionales de contexto largo: la ventana de 131.072 tokens permite mantener historiales extensos o documentos completos en contexto para tareas de recuperacion y sintesis.
- Investigacion sobre decodificacion especulativa y cuantizacion: el modelo incluye MTP nativo y una receta de merge con metricas de fidelidad publicadas (`merged-hybrid.json`), lo que facilita experimentos de comparacion entre variantes (`oQ6e-mtp` frente a `oQ8e-mtp`).
- Despliegue de bajo coste en macOS: al ser un formato MLX con runtime oMLX/Splash y soporte de offload SSD, se puede servir localmente sin depender de GPUs CUDA.
- Evaluacion de tecnicas de merge de LoRA: los datos de fidelidad publicados (similitudes coseno por modulo y por fila) sirven como referencia para estudios de fusion de LoRA en modelos MoE cuantizados.

## Benchmarks y rendimiento

La model card indica una seccion de "Verified Benchmarks" en Apple M5 Max 64 GB con oMLX 0.8.6rc1, Splash 1.7.6 y DFlash2, con `qwen4_ple_ssd_offload=true`, `max_context_window=131072` y ajustes de muestreo recomendados (`temperature=0.75, top_p=0.90, top_k=20, repetition_penalty=1.05, presence_penalty=0.7`), pero no se han transcrito resultados numericos de MMLU, HumanEval, GSM8K ni otros en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

Metricas disponibles (fidelidad de merge, no de calidad):

| Componente | Metrica | Media | Minimo |
|---|---|---|---|
| 190 modulos del tronco (Baguvics r=16, escala 1.0, a 8 bits) | Ratio de proyeccion direccional | 0.993436 | 0.951279 |
| 190 modulos del tronco | Similitud coseno en subespacio de entrada 16-D | 0.982399 | 0.917876 |
| 190 modulos del tronco | Similitud coseno de pesos completa (fp32 vs 8 bits) | 0.999946 | 0.999883 |
| `language_model.lm_head` (LPFchan v3.2 r=37, escala 0.80) | Similitud coseno por fila (223.789 filas activas) | 0.998790 | no disponible |

## Requisitos de hardware

- VRAM / memoria unificada para inferencia: almacenamiento de pesos del repo ~62,1 GB y ~57,8 GiB en los 13 shards; RAM residente estimada en ~36,3 GiB si se activa offload SSD de expertos N-gram.
- Alternativa mas ligera de la misma familia: `oQ6e-mtp` ocupa ~45,4 GiB en disco y ~28,7 GiB residentes con offload SSD activado.
- Hardware verificado por el autor: Apple M5 Max con 64 GB de memoria unificada, oMLX 0.8.6rc1, Splash 1.7.6 y DFlash2.
- Cabe en Apple Silicon consumer de gama alta (configuraciones de 64 GB o superiores); no se documenta ejecucion en GPUs CUDA ni en consumer GPU de NVIDIA.
- Opciones de despliegue: runtime MLX con oMLX y Splash; los tags incluyen `mlx`, `omlx`, `oq8e`, `mtp`. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no aparecen soportados en la informacion disponible.
- Existen variantes GGUF y ROCm del mismo linaje publicadas por el mismo autor (`Unified-Radiance` para ROCm; hubs GGUF como `Multilingual-Fix-GSQ-RCO-GGUF` y `Multilingual-Fix-Unsloth-UD-GGUF`) para despliegues fuera de MLX.
- Latencia y throughput: no disponibles de forma numerica; el autor recomienda ajustes anti-bucle (`temperature=0.75`, `top_p=0.90`, `top_k=20`, `repetition_penalty=1.05`, `presence_penalty=0.7`).
- El uso de `qwen4_ple_ssd_offload=true` es la palanca principal para reducir la memoria residente, a cambio de depender del rendimiento del SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| **Este repo: Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp** | ~35B totales / ~3B activos | 131.072 | 8 bits (oQ8e) | Apache 2.0 | safetensors MLX |
| `CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp` | ~35B totales / ~3B activos | no disponible | 6 bits (expertos) + 8 bits (tronco) | Apache 2.0 | safetensors MLX |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp` (base) | ~35B totales / ~3B activos | no disponible | 8 bits | Apache 2.0 | safetensors MLX |
| `ukisai/Swift-Qwen4-35B-A3B` | ~35B totales / ~3B activos | no disponible | BF16 | no disponible | safetensors |

En cuanto a rendimiento comparado, no se han publicado resultados de benchmarks en la informacion disponible para ninguno de los cuatro modelos; solo se documentan metricas de fidelidad del merge y diferencias de almacenamiento y memoria residente.

## Limitaciones y advertencias

- El recuento de parametros de Hugging Face figura como no verificado; no se debe inferir tamano de pesos ni VRAM exactos a partir de la etiqueta `35B-A3B`.
- No hay benchmarks de calidad publicados (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible; el rendimiento real en tareas especificas no esta validado por el autor.
- El modelo es un merge de modelos de terceros y LoRA; puede heredar sesgos y comportamientos de las bases (`ukisai`, `mlx-community`, `Baguvics`, `LPFchan`) y de Qwen4.
- Riesgo de alucinacion propio de modelos generativos; el autor recomienda parametros de muestreo anti-bucle, lo que sugiere que en condiciones por defecto puede haber repeticiones o bucles.
- El modelo solo ha sido verificado en Apple Silicon (M5 Max 64 GB) con oMLX 0.8.6rc1 y Splash 1.7.6; el comportamiento en otros runtimes o hardware no esta documentado.
- La ejecucion requiere activar offload SSD de expertos N-gram para bajar a ~36,3 GiB residentes; sin esa opcion se necesitan ~57,8 GiB, lo que excluye Macs de 32 GB.
- La lista completa de idiomas soportados no esta disponible; solo se menciona de forma explicita el coreano y la correccion multilengua.
- El pipeline es `image-text-to-text`, pero no se documentan metricas de calidad multimodal.
- Licencia Apache 2.0 declarada; pese a ello, el modelo arrastra las condiciones de las bases de terceros, cuya licencia no queda detallada en la informacion disponible.
- El repo incluye enlaces externos y llamadas a donaciones (Buy Me a Coffee) que no forman parte del uso tecnico del modelo.
- La fecha de creacion (diciembre de 2026) y las versiones de runtime indicadas son recientes; conviene verificar compatibilidad del runtime antes de llevar el modelo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Base MLX 8 bits: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ8e-mtp
- Base BF16 de razonamiento: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA de correccion de tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA de correccion de cabeza: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Variante 6 bits de la misma familia: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Portfolio unificado Apple Silicon (oMLX): https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Portfolio AMD ROCm: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- GGUF Heretic: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Multilingual-Fix-GGUF
- GGUF Heretic-Cyber: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Variante Strata: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Variante Basalt: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Basalt
- Enlace de apoyo al autor (Buy Me a Coffee): https://buymeacoffee.com/creejee
