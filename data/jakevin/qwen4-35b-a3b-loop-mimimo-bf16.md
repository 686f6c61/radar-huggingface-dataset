# Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16

## Resumen

Qwen4-35B-A3B-loop-MiMiMo-BF16 es una variante experimental del modelo MoE Qwen/Qwen4-35B-A3B-FP8, publicada por el usuario Jakevin en Hugging Face. La modificacion principal consiste en un esquema de bucle de capas ("looped-llm") que amplia la profundidad efectiva de la red de 40 a 48 capas, junto con cabezas MTP v2 alineadas para decodificacion especulativa y un enrutador dinamico de profundidad ("RL-1 Contextual Bandit") que decide cuantas iteraciones del bucle ejecutar en funcion del contexto.

El modelo se distribuye en BF16 con code custom (requiere confiar en codigo remoto para cargarlo) e incluye sidecars de pesos adicionales, scripts y pesos del enrutador. El autor reporta mejoras de precision en tareas tipo GSM8K y MMLU en comparacion con el modelo base, asi como speedups con rutado dinamico, aunque estos resultados provienen unicamente de la model card y no han sido validados por terceros.

Es relevante ahora porque propone una tecnica poco comun (bucle de capas con control adaptativo por bandit contextual) sobre una arquitectura reciente (Qwen4 con atencion hibrida GDN+QSA y 4-HC), acompañada de articulos, repositorios y datos de investigacion abiertos. No obstante, el modelo tiene 0 likes y 417 descargas, por lo que su madurez y fiabilidad en produccion son limitadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (Looped-LLM) sobre atencion hibrida GDN+QSA+4-HC; cabezas MTP v2 |
| Parametros totales | 35B (segun nomenclatura del modelo base Qwen4-35B-A3B; datos no verificados) |
| Parametros activos | 3B (segun nomenclatura A3B; datos no verificados) |
| Longitud de contexto | Hasta 128K segun los recursos Loop-HKV v0.1.1 referenciados (no confirmado como contexto nativo del modelo) |
| Tipos de cuantizacion | BF16 en el repo; cuantizaciones cuantificadas (GGUF, MLX) mencionadas en los benchmarks del autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, repositorio de 118.6 GB), con sidecars adicionales en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B-FP8, una arquitectura MoE de 35B parametros totales y 3B activos con atencion hibrida GDN+QSA+4-HC. Sobre esa base, el autor introduce un bucle de capas que repite el tramo L16..23, pasando de 40 a 48 capas efectivas, un esquema de "expert-tied" y cabezas MTP v2 (multi-token prediction) alineadas para decodificacion especulativa. La model card reporta una mejora en el acuerdo de la cabeza MTP v2 de 85.94% a 87.86%, con tasas de aceptacion en GSM8K de 94.25% (Std) y 92.95% (Unc).

Ademas, el repositorio incluye un enrutador de profundidad RL-1 (bandit contextual con Exact-PG, 5-fold OOF) implementado en Python puro (`adaptive_loop_router.py` y `rl_bandit_router_weights.json`) que decide dinamicamente cuantas iteraciones del bucle ejecutar. El autor reporta resultados de entrenamiento y evaluacion sobre tres arquitecturas MoE (OLMoE-1B-7B, Qwen1.5-MoE-A2.7B y Qwen4-35B-A3B) con estudios multilla y diagnosticos RLVR. No se especifican los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B / 3B activos.
- Codigo y matematicas segun las evaluaciones de GSM8K referenciadas (tasas de aceptacion MTP).
- Decodificacion especulativa mediante cabezas MTP v2 alineadas.
- Profundidad de computo adaptativa por contexto con el enrutador RL-1 (reduccion de coste en nombres de banda que el autor cifra en hasta 1.539x de speedup en MLX).
- Extensibilidad a contexto largo mediante Loop-HKV v0.1.1 (paginacion NVMe de KV cache en Apple Silicon MLX), hasta 128K.
- Soporte de cuantizaciones GGUF y MLX, segun los benchmarks que el autor incluye.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Inferencia con coste adaptativo: el enrutador RL-1 decide cuantas iteraciones del bucle ejecutar segun el prompt; en tareas triviales reduce profundidad y en tareas complejas la aumenta, con speedups reportados de hasta 1.539x en MLX.
- Servicio de chat y razonamiento en produccion: el modelo MoE 35B/3B permite despliegues en GPU con cuantizacion BF16 (mayor consumo) o GGUF/MLX (menor), manteniendo comportamiento de Qwen4 base.
- Generacion de codigo asistida: su soporte de decodificacion especulativa por MTP reduce latencia en generacion autoregresiva sobre codigo, escenario donde las cabezas MTP suelen ser mas efectivas.
- Contexto largo (documentos extensos): combinado con Loop-HKV v0.1.1 en Apple Silicon MLX, permite manejar hasta 128K tokens con paginacion de KV cache a NVMe, util en analisis de documentos y agentes multi-turno.
- Experimentacion academica en arquitecturas Looped-LLM: el repo aporta scripts, sidecars y datos multilla sobre tres arquitecturas MoE, مناسب para reproducir y extender el estudio.
- Benchmarking de tecnicas de enrutado dinamico: investigadores pueden comparar el enrutador RL-1 bandit con esquemas fijos (T1/T2) y validar el speedup en sus propias tareas.
- Prototipado en equipos con hardware modesto (Apple Silicon): la version MLX y el enrutador zero-GPU (Python stdlib) permiten experimentar sin GPU dedicada.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card (no validados por terceros) son los siguientes:

| Modelo | CPU / LoRA | Loop | Stock | T1 Train | Full-Tied | Untied (MiMiMo) | RL-1 Bandit |
|---|---|---|---|---|---|---|---|
| OLMoE-1B-7B | MHA, 0 shared | L6..9 (16→20L) | 50.75% | 49.08±2.57% | 50.75±3.03% | 51.08±0.63% | 55.29% @ 43.0% |
| Qwen1.5-MoE-A2.7B | GQA, 1 shared | L8..13 (24→30L) | 57.75% | 61.00±2.05% | 58.83±0.80% | 58.25±1.75% | 64.00% @ 18.6% |
| Qwen4-35B-A3B (GGUF) | Hybrid GDN+QSA+4-HC | L16..23 (40→48L) | 82.15% | 83.00% (FP8) | 82.52% | 86.17% (MC-1070) | 85.51% @ 19.9% (60.59 tok/s) |
| Qwen4-35B-A3B (MLX) | Hybrid GDN+QSA+4-HC | L16..23 (40→48L) | 81.31% | - | - | 82.62% (MC-1070) | 82.15% @ 3.1% (1.539x speedup) |

Tambien se reporta acuerdo de cabezas MTP v2 (`85.94% → 87.86%`) y tasas de aceptacion GSM8K (`94.25% Std / 92.95% Unc`) ejecutadas con `llama-b12973`; diagnosticos RLVR con `mmlu_nll -14.0%` y `3 rescues vs 1 reg.`. No se han publicado resultados de benchmarks independientes ni en formato estandar (MMLU, HumanEval, etc.) fuera de estos porcentajes de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el repo pesa 118.6 GB en BF16, lo que sugiere que el modelo en BF16 no cabe en consumer GPU de 24 GB. Se desaconseja inferir VRAM a partir del alcance de parametros.
- GPU recomendadas: no disponible. El modelo base Qwen4-35B-A3B suele desplegarse en A100/H100 por su tamano, pero el autor no lo especifica.
- Cabe en consumer GPU: solo en cuantizaciones reducidas (no se aporta informacion detallada).
- Opciones de despliegue: `llama.cpp` (version `llama-b12973`), formato GGUF, MLX (Apple Silicon), y `safetensors` con `custom_code` (requiere `trust_remote_code=True`). No se menciona compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: 60.59 tok/s en el enrutado RL-1 para Qwen4-35B-A3B GGUF (datos del autor); 1.539x speedup en MLX; resumen de KV a 128K con `0.074s` de carga + `0.488s` de respuesta frente a `78.7s` en frio, siempre segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (datos del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-loop-MiMiMo-BF16 | 35B / 3B activos | hasta 128K (via Loop-HKV) | 85.51% RL-1 Bandit (Qwen4 GGUF) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B / 3B activos | no disponible | 82.15% Stock segun el autor | Apache 2.0 (base) | Hugging Face |
| Qwen1.5-MoE-A2.7B | ~14B / 2.7B activos | no disponible | 57.75% Stock segun el autor | Apache 2.0 | Hugging Face |
| OLMoE-1B-7B | ~7B / 1B activos | no disponible | 50.75% Stock segun el autor | Apache 2.0 | Hugging Face |

Comparativa basada exclusivamente en los datos publicados por el autor; no se dispone de evaluaciones independientes del modelo.

## Limitaciones y advertencias

- Modelo experimental: 0 likes y 417 descargas; escasa validacion comunitaria e independiente.
- Requiere `custom_code` y `trust_remote_code`, lo que implica ejecutar codigo remoto no auditado en la carga del modelo.
- Los benchmarks y speedups reportados no han sido reproducidos por terceros; deben tratarse como datos del autor.
- No hay informacion sobre datos de entrenamiento, composicion del dataset ni idiomas soportados.
- Riesgo de alucinacion y sesgos no evaluados publicamente.
- Posibles incompatibilidades de despliegue: no consta soporte verificado en vLLM/TGI/Ollama; el `llama.cpp` usado es una version concreta (`llama-b12973`).
- Licencia Apache 2.0: permite uso comercial, pero el codigo custom y sidecars pueden tener condiciones propias no detalladas.
- El repositorio en BF16 (118.6 GB) exige hardware de gama alta y almacenamiento significativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Coleccion de las 5 releases: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-loop-mimimo-6b2e8c01ddc4d4b8846c6757
- Preprint (Zenodo v8): https://zenodo.org/records/25677659
- DOI: https://doi.org/10.5281/zenodo.25677659 (Concept DOI: 10.5281/zenodo.25646608)
- Repositorio Loop-HKV: https://github.com/Jakevin/loop-hkv
