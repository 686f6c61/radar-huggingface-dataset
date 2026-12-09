# j4n4/Flux-35B-A3B-CyberAgent

## Resumen

Flux-35B-A3B-CyberAgent es un ajuste fino (fine-tune) de tipo LoRA en BF16 sobre el modelo abierto Qwen4-35B-A3B, en su variante sin censura (ablated) publicada por OpenUncensored. Lo desarrolla el usuario j4n4 y esta especializado en ciberseguridad ofensiva y defensiva (red-team, blue-team, pentesting y auditoria de seguridad), ademas de tool calling y razonamiento agentico. Emplea una arquitectura MoE hibrida con 40 capas que combinan Gated DeltaNet y Qwen Sparse Attention, 256 expertos enrutados con top-8 y soporte nativo de vision-lenguaje.

El modelo declara 56,82 mil millones de parametros totales (35B del MoE, 20,5B de los llamados Engram y 0,86B de Multi-Token Prediction) con solo 3B activos por token, lo que permite un throughput alto con un coste de computo por token reducido. Mantiene intactos los 1.466 tensores originales, incluidos los 31 tensores MTP para decodificacion especulativa y los 333 del tower de vision, y ofrece 1M de tokens de contexto nativo.

Su relevancia actual reside en dos frentes: por un lado, es un agente de ciberseguridad con modo dual (razonamiento desactivado o "alto") y encadenamiento de llamadas a herramientas en XML nativo de Qwen4; por otro, su receta de entrenamiento esta documentada con detalle (31.827 muestras, 46,87M de tokens, LoRA de rango 32 sobre 250 modulos lineales). La licencia Apache 2.0 y la disponibilidad de variantes MLX cuantizadas lo hacen desplegable tanto en servidores como en Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas Gated DeltaNet + Qwen Sparse Attention, 256 expertos enrutados (top-8), tower de vision, Engram (ple_embedding) y MTP |
| Parametros totales | 56.823.261.843 (56,82B): 35B MoE + 20,5B Engram + 0,86B MTP |
| Parametros activos | 3B (aproximado, segun model card) |
| Longitud de contexto | 1M tokens nativo |
| Tipos de cuantizacion | MLX oQ8e (8,50 bpw), oQ6e (6,67 bpw), oQ5e (5,71 bpw), oQ4e (4,80 bpw); BF16 completo; adaptador LoRA PEFT BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 33 shards, 113,7 GB); adaptador PEFT; MLX BF16 y MLX cuantizado |

## Arquitectura y entrenamiento

El modelo parte de `OpenUncensored/Qwen4-35B-A3B-Uncensored`, una ablacion direccional de rango 2 sobre `Qwen/Qwen4-35B-A3B` (`Qwen4MoeForConditionalGeneration`). La columna vertebral combina 40 capas hibridas de Gated DeltaNet (atencion lineal con estado recurrente) y Qwen Sparse Attention, con 256 expertos enrutados y top-8 por token. Conserva el tower de vision (333 tensores), los 128 shards de Engram (20,5B) y los 31 tensores MTP (858,6M) byte a byte respecto al modelo base, lo que habilita decodificacion especulativa en vLLM, SGLang y MLX.

El ajuste se realizo con LoRA puro en BF16 (r=32, alpha=64, dropout 0, 38,34M de parametros entrenables) sobre 250 modulos lineales: las proyecciones `linear_attn.{in_proj_qkv,in_proj_z,out_proj}`, `self_attn.{q,k,v,o}_proj` y `mlp.shared_expert.{gate,up,down}_proj` de las 40 capas. Quedaron congelados el tower de vision, los Engram, los 256 expertos enrutados y los parametros de recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`). El dataset son 31.827 muestras (46,87M de tokens, `max_seq_len=8192`) de cinco fuentes, con un 74,5% en modo `off` y un 25,5% en modo `high` (etiquetas think): cyberstrike-sft-120k, agentic-tool-call-dataset-12k, hermes-function-calling-v1, Vyber07/cyber-security y agent_trajectories (esta ultima con ejecuciones filtradas por recompensa de SWE-bench, Terminal-Bench y MCP-Bench). Se entreno 1 epoca (1.990 pasos), batch efectivo 16, LR coseno de 4e-5 con 5% de warmup y `adamw_8bit`, en una NVIDIA H200 NVL de 141 GB. El merge se hizo shard a shard en FP32 y luego a BF16.

## Capacidades

- Generacion de texto y razonamiento en modo dual: `reasoning_effort` en `off` (respuesta directa) o `high` (etiquetas think).
- Ciberseguridad ofensiva y defensiva: cadenas de ataque red-team, triaje de CVE, auditoria de codigo, reglas de deteccion y tareas blue-team.
- Tool calling y function calling con XML nativo de Qwen4 y encadenamiento multi-turno de llamadas.
- Razonamiento agentico multi-paso, entrenado con trayectorias de SWE-bench, Terminal-Bench y MCP-Bench.
- Vision-lenguaje nativa (pipeline image-text-to-text) gracias al tower de vision intacto.
- Decodificacion especulativa mediante los tensores MTP conservados.
- Capacidades multilingues limitadas al ingles.
- Modelo sin censura (ablated), orientado a escenarios de seguridad sin rechazos predefinidos.

## Casos de uso

- Pentesting asistido: el modelo puede razonar sobre una cadena de ataque completa (reconocimiento, explotacion, post-explotacion) y emitir llamadas a herramientas en XML para ejecutar comandos en un entorno controlado, gracias a su entrenamiento estratificado en 21 buckets de ataque.
- Triaje de vulnerabilidades: dado un listado de CVE y trazas de codigo, clasifica severidad, propone mitigaciones y genera reglas de deteccion, apoyandose en el dataset Vyber07/cyber-security.
- Auditoria de codigo y configuraciones: con 1M de tokens de contexto puede analizar repositorios o ficheros de infraestructura completos y senalar malas practicas de seguridad sin trocear el input.
- Agente autonomo de operaciones (SOC): integrado via tool calling en un orquestador, encadena consultas a SIEM, enriquecimiento de IoCs y acciones de contencion en varios pasos con razonamiento en modo `high`.
- Analisis de capturas y diagramas: al conservar el tower de vision, puede interpretar capturas de pantalla, diagramas de red o paneles de monitorizacion para apoyar el diagnostico.
- Evaluacion de seguridad de pipelines CI/CD: se puede invocar desde un runner para revisar diffs, ejecutar herramientas de escaneo y resumir hallazgos, con respuestas rapidas en modo `off` o razonadas en modo `high`.
- Formacion y red-team interno: sirve como generador de escenarios de ataque y ejercicios de mesa en entornos aislados, sin los rechazos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta datos de rendimiento de inferencia en Apple Silicon con las variantes MLX (M1 Max): oQ8e a 43,4 tok/s con 35,91 GiB de pico, oQ6e a 43,2 tok/s con 28,45 GiB, oQ5e a 45,1 tok/s con 24,58 GiB y oQ4e a 46,6 tok/s con 20,86 GiB.

## Requisitos de hardware

- VRAM para BF16 completo: el repo pesa 113,7 GB, por lo que se necesita al menos una GPU de 141 GB (H200 NVL, como en el entrenamiento) o varias GPU con paralelismo tensorial.
- MLX cuantizado: oQ8e ocupa 62,08 GB (unos 36,4 GiB con offload a SSD), oQ6e 48,75 GB (~28,7 GiB), oQ5e 41,89 GB (~24,7 GiB) y oQ4e 35,24 GB (~20,9 GiB). Las variantes oQ5e y oQ4e caben en un unico Mac con 32 GB o 24 GB de memoria unificada respectivamente, segun los picos medidos.
- GPU recomendadas: H200 o H100 para BF16; A100 de 80 GB resulta insuficiente en una sola tarjeta para el peso completo en BF16.
- GPU de consumo: una RTX 4090 de 24 GB no admite el modelo completo; seria necesario cuantizar a 4 bits, opcion no publicada en la informacion disponible para el formato GGUF.
- Despliegue: vLLM y SGLang (soporte de MTP para decodificacion especulativa), Transformers, MLX en Apple Silicon; llama.cpp, Ollama y TGI no aparecen mencionados en la informacion disponible.
- Throughput medido: 43-47 tok/s en M1 Max con las variantes MLX; no hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flux-35B-A3B-CyberAgent | 56,82B totales / 3B activos | 1M | Ciberseguridad, tool calling, vision | Apache 2.0 | HF (BF16, LoRA, MLX) |
| Qwen4-35B-A3B (base) | 35B MoE / 3B activos | 1M | Proposito general | no disponible | HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B MoE / 3B activos | 1M | Proposito general sin censura | no disponible | HF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo frente a estos modelos; la comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Modelo explicitamente sin censura (ablated y uncensored): puede generar contenido ofensivo o peligroso sin filtros, lo que exige controles externos en produccion.
- Riesgo de alucinacion en tareas de seguridad: las recomendaciones de explotacion o mitigacion deben validarse manualmente antes de aplicarse.
- El ajuste LoRA congela los 256 expertos enrutados y el tower de vision; la especializacion en ciberseguridad se concentra en las proyecciones de atencion y del experto compartido, lo que puede limitar la profundidad del conocimiento inyectado.
- Aunque la licencia es Apache 2.0, el uso ofensivo de las capacidades red-team puede contravenir normativas locales; el autor no ofrece garantias ni clausulas de responsabilidad mas alla de la licencia.
- El contexto de 1M tokens no esta validado con pruebas de aguja en pajar en la informacion disponible; el entrenamiento se realizo con `max_seq_len=8192`.
- El despliegue en GPU de consumo requiere cuantizacion a 4 bits que no esta publicada en formato GGUF; las unicas opciones cuantizadas documentadas son MLX para Apple Silicon.
- El modelo tiene solo 104 descargas y 3 likes, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent
- Adaptador LoRA: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-lora
- Variante MLX BF16: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-bf16
- Variante MLX oQ8e: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ8e
- Variante MLX oQ6e: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ6e
- Variante MLX oQ5e: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ5e
- Variante MLX oQ4e: https://huggingface.co/j4n4/Flux-35B-A3B-CyberAgent-MLX-oQ4e
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset cyberstrike-sft-120k: https://huggingface.co/datasets/oyildirim/cyberstrike-sft-120k
- Dataset agentic-tool-call-dataset-12k: https://huggingface.co/datasets/pyromind/agentic-tool-call-dataset-12k
- Dataset hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
