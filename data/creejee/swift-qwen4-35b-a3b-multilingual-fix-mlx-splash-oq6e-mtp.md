# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp es un merge experimental del modelo Swift-Qwen4-35B-A3B, una familia de Mixture-of-Experts (MoE) de Qwen4 con capacidades de vision-texto y arquitectura híbrida, optimizado para inferencia en Apple Silicon mediante la libreria MLX. El autor, CreeJee, parte del esqueleto cuantizado `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` (6 bits en expertos enrutados MoE y PLE de N-gram, 8 bits en el tronco no experto) y le aplica dos LoRA de correccion multilingue (Baguvics y LPFchan v3.2) mediante transplantacion quirurgica en BF16 por un solo paso.

El resultado es un modelo de pesos ~45.4 GiB distribuidos en 10 shards safetensors, con 191 proyecciones modificadas (190 proyecciones del tronco + el lm_head) fusionadas sin doble cuantizacion. Su relevancia radica en que combina el rendimiento de un MoE de 35B parametros totales y 3B activos con compresion agresiva oQ6e (6/8 bits) para ejecutarse en equipos Apple Silicon con 64 GB de memoria unificada, aprovechando el offload a SSD y la decodificacion especulativa nativa (MTP). Ademas, incorpora un pipeline image-text-to-text y correcciones especificas para coreano y otros idiomas afectados por langleak/leakage en el modelo base.

Los principales elementos diferenciadores son: la fusion verificada numericamente (cosseno medio 0.999946 en el tronco, 0.998790 fila a fila en el lm_head), la inclusion de assets de runtime Splash y oMLX, y la preservacion del MTP Draft nativo para decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (Qwen4 MoE con DeltaNet/linear attention + MTP Draft nativo) |
| Parametros totales | 35B (segun nomenclatura; no verificados por el recuento) |
| Parametros activos | 3B (segun nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e mixta: 6 bits expertos MoE y PLE N-gram (group_size=32); 8 bits tronco no experto (group_size=64, affine) |
| Idiomas soportados | no disponibles (mencion explicita de coreano y correccion multilingue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, 10 shards, ~45.4 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4 MoE: una arquitectura Mixture-of-Experts con capas de attention lineal tipo DeltaNet combinadas con self_attn clasica, ademas de un modulo MTP (Multi-Token Prediction) usado como draft nativo para decodificacion especulativa. El checkpoint cuantizado `oQ6e-mtp` emplea precision mixta: 6 bits en expertos enrutados MoE y N-gram PLE (group_size=32), y 8 bits en hyper-connections, shared expert, sparse indexer, embeddings, tronco no experto (group_size=64) y el draft MTP nativo. En total son 3,260 tensores repartidos en 10 shards.

El merge añade dos correcciones LoRA: `Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA` (r=16, alpha=16, trunk_scale=1.0) aplicada sobre las 190 proyecciones del tronco (attention y DeltaNet) en BF16, y `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.2 (r=37, alpha=37, head_scale=0.80) sobre el lm_head. Ambas se fusionan en float32 y luego se cuantizan en un solo paso a 8 bits con group_size=64 y escalas/sesgos en bfloat16, evitando doble cuantizacion. La fidelidad medida es alta: similitud coseno media 0.999946 (min 0.999883) en pesos del tronco, ratio de proyeccion direccional 0.993436 (min 0.951279), y similitud coseno por fila del lm_head de 0.998790 en 223,789 filas activas. No se informa del dataset de entrenamiento ni del proceso de alineacion (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto, razonamiento y matematicas propias de la familia Qwen4 (capacidades inferidas por arquitectura; no verificadas en documentacion).
- Procesamiento image-text-to-text (pipeline_tag `image-text-to-text`), incluyendo vision segun la arquitectura base.
- Razonamiento de varios pasos y modo thinking, segun la nomenclatura de la familia Swift-Qwen4 (etiquetas think segun model cards base; no confirmado en esta ficha).
- Capacidades multilingues reforzadas por las dos LoRA de "Multilingual-Fix" y "langleak-fix", con mencion explicita de coreano.
- Decodificacion especulativa nativa via MTP Draft embebido en el checkpoint.
- Compatible con tool calling / function calling y agentes segun la base (no verificado en esta ficha).
- Compatible con el runtime Splash 1.7.6 y oMLX 0.8.6rc2, con assets de tokenizer y chat template incluidos.

## Casos de uso

- Inferencia local en Apple Silicon de alta calidad: se ejecuta en equipos como M5 Max 64GB con offload a SSD (`qwen4_ple_ssd_offload=true`), empleando ~28.7 GiB residentes; adecuado para desarrolladores que quieren un modelo MoE de 35B sin GPU dedicada.
- Generacion de codigo y asistencia de programacion en local: el modelo conserva las capacidades del tronco Swift-Qwen4 y el lm_head fusionado, apto para tareas de autocompletado y explicacion de codigo en flujos de trabajo en portatil.
- Aplicaciones conversacionales multilingues que requieren refuerzo de coreano y correccion de fugas de idioma, gracias a las LoRA Multilingual-Fix y langleak-fix."""
- Analisis de imagenes con encoder multimodal: el pipeline image-text-to-text permite captions, QA visual y extraccion de informacion, ejecutable en MLX local sin servidor externo.
- Prototipado rapido y evaluacion de merges: interesante para investigadores que quieran comparar el efecto de las LoRA sobre el base oQ6e-mtp, dado que el autor publica metricas de fidelidad del merge y variantes oQ8e y GGUF.
- Servicio de inferencia en Mac Studio con cuantizacion 6/8 bits y MTP para reducir latencia en generacion larga, aprovechando la decodificacion especulativa nativa.
- Base para fine-tuning LoRA posterior: al conservar el tronco en 8 bits con escalas BF16 y el lm_head corregido, sirve como punto de partida para adaptaciones especificas en idiomas minoritarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas de fidelidad del merge (similitud coseno 0.999946 en tronco, 0.998790 en lm_head, ratios de proyeccion 0.993436/0.951279, y 223,789 filas activas del vocabulario) verificadas en Apple M5 Max 64GB con oMLX 0.8.6rc1 y Splash 1.7.6 + DFlash2, pero no resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- Almacenamiento: ~45.4 GiB en disco (10 shards safetensors).
- VRAM/memoria unificada residente: ~28.7 GiB con SSD offload activado (`qwen4_ple_ssd_offload=true`).
- Plataforma objetivo: Apple Silicon con MLX; verificado en Apple M5 Max 64 GB. No aplicable a GPU NVIDIA con este formato.
- Opciones de despliegue: runtime oMLX (0.8.6rc2) + Splash (1.7.6), con decodificacion especulativa DFlash2/MTP. Existen hubs paralelos GGUF del autor para llama.cpp/Unsloth, y variantes ROCm para GPU AMD.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer? No en formato MLX; para NVIDIA se recomienda usar los repos GGUF del mismo autor o el hub ROCm.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Este repo (`oQ6e-mtp`) | 35B/3B activos | 6/8 bits mixta | Apache-2.0 | Apple Silicon MLX | ~45.4 GiB; ~28.7 GiB residentes |
| `Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp` | 35B/3B | 8/8 bits | Apache-2.0 | Apple Silicon MLX | ~57.8 GiB; ~36.3 GiB residentes; mayor fidelidad |
| `mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp` (esqueleto) | 35B/3B | 6/8 bits | Apache-2.0 | MLX | Base sin LoRA multilingue |
| `ukisai/Swift-Qwen4-35B-A3B` | 35B/3B | BF16 | Apache-2.0 | general | Fuente BF16 de las LoRA del tronco |
| `CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance` | 35B/3B | IQ2/IQ3/IQ4 | Apache-2.0 | AMD ROCm | Variantes para GPU AMD (PEFT LoRA) |

## Limitaciones y advertencias

- Modelo experimental y merge no oficial: los parametros (35B/3B) no estan verificados por recuento del repositorio; el tamano de pesos y las necesidades de VRAM deben calcularse desde el repo (~45.4 GiB), no desde la nomenclatura.
- Riesgo de alucinacion generico de un MoE 35B en 6 bits, agravado por la cuantizacion agresiva de expertos (group_size=32); el autor recomienda anti-loop sampling (`temperature` baja y penalizacion de repeticion segun el README, truncado en la ficha).
- Solo ejecutable en MLX/Apple Silicon para esta variante; en GPU conviene usar los repos GGUF o ROCm publicados por el mismo autor.
- Efectos de las LoRA aplicadas con escalas (trunk_scale=1.0, head_scale=0.80): la correccion puede introducir deriva en dominios no observados pese a la alta similitud coseno del merge.
- Tokenizer y chat template personalizados incluidos (`tokenizer-compat/`, `chat_template.jinja`); requiere clientes compatibles o usar el runtime Splash/oMLX.
- Licencia Apache-2.0 permite uso comercial; hereda las condiciones del modelo base Qwen4 original, que conviene revisar.
- No se dispone de benchmarks externos publicados ni de informacion sobre el dataset de entrenamiento, lo que limita la evaluacion objetiva.
- El autor recomienda el runtime `oMLX 0.8.6rc2` y `Splash 1.7.6`; versiones anteriores pueden fallar con los tensores conv1d y cuantizacion mixta.

## Enlaces

- Repo Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ6e-mtp
- Variante oQ8e: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-oQ8e-mtp
- Hubs GGUF: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF · https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Hubs Heretic/Strata/Basalt (locale en el README, adyacentes al repo)
- Variante ROCm: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Portfolio oMLX: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Esqueleto oQ6e-mtp: https://huggingface.co/mlx-community/Swift-Qwen4-35B-A3B-oQ6e-mtp
- Base BF16 Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- LoRA tronco: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- LoRA lm_head: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Apoyo al autor: https://buymeacoffee.com/creejee
