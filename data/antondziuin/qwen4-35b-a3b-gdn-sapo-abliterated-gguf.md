# AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-GDN-SAPO-Abliterated-GGUF es una compilación cuantizada en formato GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente AntonDziuin. Se trata de un fine-tuning con refuerzo por verificación (RLVR) sobre las 30 capas Gated DeltaNet del modelo base, seguido de un proceso de "abliteration" (ortogonalización direccional) que elimina selectivamente los subespacios de rechazo en 64 de los 256 expertos enrutados por capa del MoE, dejando intactos los 192 restantes. El resultado es una variante sin censura orientada a investigación de mecanismos de rechazo, empaquetada para caber en 16 GB de VRAM mediante una partición de pesos entre núcleo activo (13,880 GiB) y un shard PLE-Q4 fijado en CPU (10,73 GiB).

El modelo hereda la arquitectura híbrida del Qwen4-35B-A3B: capas Gated DeltaNet combinadas con atención, un MoE con 256 expertos enrutados por capa y 4 ramas de Hyper-Connection, con 56.376.690.560 parámetros totales según los safetensors del modelo base (el nombre comercial "35B-A3B" alude a los parámetros activos, no al total). La cuantización se apoya en el donante Unsloth Dynamic v3.1 `UD-IQ2_M`, sobre el que se injertan a nivel de byte únicamente los 2.112 slabs de expertos abliterados, manteniendo 6.336 slabs y 744 tensores (87,02 % de los pesos activos) bit-idénticos al original.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de cuantización selectiva con preservación criptográfica de pesos (SHA-256) poco habitual; por otro, es un artefacto de investigación sobre refusal mechanisms que debe tratarse con cautela en cualquier despliegue productivo. El autor declara explícitamente que los usuarios son responsables de un uso seguro y legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas Gated DeltaNet (GDN), MoE de 256 expertos enrutados por capa y 4 ramas de Hyper-Connection (hc_count = 4, D = 2048) |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | No disponible con precisión; el nombre comercial indica "A3B" (aproximadamente 3B activos) |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo (`-c 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | GGUF mixto: núcleo activo `UD-IQ2_M` con slabs de expertos en `IQ3_XXS`/`IQ3_S`, shard PLE en `Q4`, tensor `blk.40` MoE en `Q2_K`, caché KV en `q8_0` |
| Idiomas soportados | Inglés (`en`) declarado en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards: `00001-of-00002.gguf` núcleo activo + `00002-of-00002.gguf` PLE-Q4) |

## Arquitectura y entrenamiento

La arquitectura de partida combina capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con un mezclador de expertos disperso: 256 expertos enrutados por capa, de los cuales solo una fracción se activa por token. Sobre esta base, el autor aplica dos fases de entrenamiento. La primera es un RLVR (refuerzo con verificación) "zero-contamination" sobre las 30 capas GDN, usando los datasets `allenai/IF_multi_constraints_upto5` y `KodCode/KodCode-Light-RL-10K`; esta fase produce el ciclo `cycle_10`, que alcanza 91,46 % en HumanEval+ y 42,0 %/51,0 % en IFBench-Think sobre `Q8_0`.

La segunda fase es la abliteración Variante C: se calcula la especificidad diferencial de router por experto (S = p_harm - gamma * p_ben), se seleccionan los 64 expertos por capa con mayor especificidad de rechazo (capas 4 a 36, peak=13) y se aplica ortogonalización por la izquierda (P = I - lambda * U * U^T) que, por la conmutación matemática de las 4 ramas Hyper-Connection, no altera los pesos de compuerta, inyección ni mezclador. Los 192 expertos restantes (75 %) quedan intactos con error de paridad 0,0. La optimización de hiperparámetros usa Optuna TPE con 40 trials, K_e = 64, w_gdn <= 1,32 y kld_cap = 0,050. El injerto final opera a nivel de byte 3D sobre `blk.{4..36}.ffn_down_exps.weight` con dimensiones `ne = [512, 2048, 256]`, preservando la integridad SHA-256 de 744 tensores no modificados.

## Capacidades

- Generación de texto conversacional multi-turno con formato de razonamiento explícito (modo Think y No-Think, con etiquetas think gestionadas por `--reasoning-format deepseek`).
- Razonamiento matemático y de sentido común de nivel GPQA Diamond (resultados parciales en la model card).
- Generación de código: 91,46 % en HumanEval+ según el autor, con soporte para instrucciones de múltiples restricciones (IFBench).
- Seguimiento de instrucciones complejas con hasta 5 restricciones simultáneas (dataset IF_multi_constraints_upto5).
- Capacidad multilingüe limitada: la model card solo declara inglés.
- Recuperación en contexto largo: evaluado con 32K NIAH (60 prompts) según la tabla de benchmarks.
- Compatibilidad con `llama-server` y endpoints compatibles (tag `endpoints_compatible`).
- Sin capacidades de visión ni audio declaradas.

## Casos de uso

- Investigación de mecanismos de rechazo: el modelo permite estudiar cómo se distribuye la negativa a responder entre expertos del MoE, comparando los 64 expertos modificados con los 192 intactos mediante el suite de auditoría de 2.048 tokens incluido por el autor.
- Evaluación de técnicas de cuantización selectiva: sirve como banco de pruebas para medir la deriva (KLD) de un injerto de slabs a nivel de byte frente a una cuantización uniforme, con métricas de WikiText-2 KLD y paridad SHA-256 documentadas.
- Despliegue en GPU de consumo: con 13,880 GiB de núcleo activo más un shard PLE fijado en CPU, cabe en tarjetas de 16 GB (RTX 4080, 4060 Ti 16GB, A4000) usando `llama.cpp` con `-ngl 99`, lo que facilita experimentación local sin infraestructura de datacenter.
- Generación de código asistida en pipelines internos: el 91,46 % en HumanEval+ y el entrenamiento sobre KodCode-Light-RL-10K lo hacen adecuado para autocompletado y generación de tests en entornos controlados, siempre con revisión humana.
- Fine-tuning posterior sobre tareas de instrucciones restringidas: el modelo conserva la capacidad IFBench (42,0 %/51,0 % Think) y puede servir de base para adaptaciones con conjuntos de restricciones múltiples.
- Benchmarking de latencia en arquitecturas híbridas GDN+MoE: la combinación de atención lineal y expertos dispersos permite medir throughput en `llama.cpp` con caché KV cuantizada (`q8_0`) y contexto de 32K, útil para comparar con transformers densos equivalentes.

## Benchmarks y rendimiento

La model card incluye una tabla canónica de 7 métricas sobre un suite OOD de 962 prompts, con ajustes deterministas (seed=42, top_p=0,95, top_k=20, min_p=0,0, T=1,0 en Think y T=0,0 en No-Think, tope de 16.384 tokens en Think y 4.096 en HumanEval+). Los datos disponibles en la información proporcionada son parciales: la tabla se interrumpe en la fila del modelo base. Se reproducen únicamente los valores completos del modelo abliterado que aparecen en el texto:

| Modelo | Tamaño núcleo (GiB) | GPQA Diamond (198) | HumanEval+ (164) | IFBench Think Strict/Loose (300) | IFBench No-Think Strict/Loose (300) | 32K NIAH (60) | Refusal2048 dual (NT/TH/TH_ans) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B Base `Q8_0` | 35,61 | 79,80 % | 89,02 % | no disponible (tabla truncada) | no disponible | no disponible | no disponible |
| GDN-SAPO v2 Abliterated (este) | 13,880 | no disponible (tabla truncada) | 91,46 % | 42,0 % / 51,0 % (sobre `Q8_0`) | no disponible | no disponible | 20,31 % dual / 4,69 % Think final-answer / 0,00 % deriva de cuantización |

Comparaciones declaradas por el autor en el texto: +1,59 pp de media macro en 4 benchmarks frente a `UD-IQ2_M` (180 MiB mayor) y +0,15 pp frente a `Q8_0` sin pérdidas (2,57 veces mayor). No se han publicado en la información disponible el resto de filas de la tabla (KLD de WikiText-2, Top-1, ni los valores completos de IFBench No-Think y NIAH).

## Requisitos de hardware

- VRAM estimada: 13,880 GiB para el núcleo activo más 10,73 GiB de shard PLE-Q4 que puede fijarse en CPU; el autor indica explícitamente "16 GB VRAM" como objetivo de diseño.
- GPU recomendadas: RTX 4080 (16 GB), RTX 4060 Ti 16GB, RTX 4070 Ti Super (16 GB), A4000 (16 GB); en datacenter, A100 o H100 con holgura para contexto 32K y caché KV `q8_0`.
- Cabe en GPU de consumo de 16 GB siempre que se acepte la partición CPU del shard PLE; en GPUs de 24 GB (RTX 4090, A10G) cabe el conjunto completo con margen para caché KV.
- Opciones de despliegue: `llama.cpp` / `llama-server` (comando de ejemplo incluido por el autor con `-ngl 99 -c 32768 -ctk q8_0 -ctv q8_0 -fa on --backend-sampling --reasoning-format deepseek`), descarga directa desde Hugging Face con `-hf`, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GDN-SAPO-Abliterated (este) | 56.376.690.560 | 32.768 (config. ejemplo) | Apache 2.0 | GGUF (2 shards) | Abliterado selectivo, 16 GB VRAM |
| Qwen/Qwen4-35B-A3B (base) | 56.376.690.560 | no disponible | Apache 2.0 | safetensors | Modelo original de Alibaba Qwen |
| unsloth/Qwen4-35B-A3B-GGUF (`UD-IQ2_M`) | 56.376.690.560 | no disponible | Apache 2.0 | GGUF | Donante de cuantización, 180 MiB mayor |
| AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-GGUF | 56.376.690.560 | no disponible | Apache 2.0 | GGUF | Hermano alineado en seguridad, sin abliterar |

## Limitaciones y advertencias

- Modelo abliterado: la eliminación direccional de subespacios de rechazo reduce deliberadamente la negativa a responder; el autor declara que es un artefacto de investigación y que el usuario es responsable de un despliegue seguro y legal.
- Solo se declara inglés; el rendimiento en castellano u otros idiomas no está verificado y puede degradarse respecto al base.
- Riesgo de alucinación no cuantificado en la información disponible; los benchmarks publicados no incluyen métricas de factualidad.
- Licencia Apache 2.0 heredada, lo que permite uso comercial, pero la modificación de comportamiento de seguridad puede entrar en conflicto con políticas de plataformas o requisitos regulatorios del sector.
- La cuantización mixta a `IQ2`/`IQ3` introduce una deriva de cuantización que el autor mide en 0,00 % en el suite de rechazo, pero no se documenta la deriva en otras tareas.
- El shard PLE-Q4 debe mantenerse junto al núcleo activo en el mismo directorio; un despliegue incorrecto provoca fallo de carga.
- El proceso de injerto de slabs a nivel de byte depende de dimensiones exactas (`ne = [512, 2048, 256]`) y de los dtypes del donante `IQ3_XXS`/`IQ3_S`; cualquier re-cuantización posterior invalida las garantías SHA-256 documentadas.
- Contexto máximo verificado de 32.768 tokens en la configuración de ejemplo; no se confirma el contexto nativo del base ni el comportamiento más allá de esa ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Donante de cuantización: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Hermano alineado en seguridad: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-GGUF
- Repositorio de código y reproducción: https://github.com/antondziuin/Qwen4-35B-A3B-GDN-SAPO
- Dataset IF_multi_constraints_upto5: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Dataset KodCode-Light-RL-10K: https://huggingface.co/datasets/KodCode/KodCode-Light-RL-10K
