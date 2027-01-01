# MattBright/Muse-Glimmer-1.5-30B-Turbo-InstantHarness-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Turbo-InstantHarness-GGUF es una redistribución optimizada y cuantizada del modelo Muse-Glimmer-1.5-30B de Meta, publicada por el usuario MattBright. Incluye el modelo base en formato GGUF (cuantización Q4_K) junto con un drafter DFlash-2 para decodificación especulativa, parches de runtime CUDA para llama.cpp, scripts de empaquetado de pesos y 14 perfiles de configuración ("harness profiles") orientados a agentes de programación.

El objetivo principal es reducir el coste de prefill en flujos de agentes de código, donde los prefijos de sistema y definiciones de herramientas se repiten en cada petición. Para ello se añade fijación de prefijos en VRAM al arranque (`--skill-pack`) y una caché de tokenización HTTP consciente del prefijo. El modelo tiene 27.854.794.240 parámetros y soporta hasta 1.048.576 posiciones de contexto según la model card.

Los cambios se miden sobre una GPU NVIDIA RTX 6000 Ada (48 GB), con mejoras registradas de hasta +9,15 % en prefill y hasta +6,18 % en decode con el kernel FFN disperso opcional. Todos los datos de rendimiento son mediciones históricas del autor, no validadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención GQA 16:1 (`head_dim=128`) y decodificación especulativa DFlash-2 (no se detalla más en la información disponible) |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 posiciones (según la model card) |
| Tipos de cuantizacion | Q4_K (modelo principal); drafter cuantizado de BF16 a Q4_K en 10 proyecciones de convolución; KV cache configurable: `q8_0` global + `f16` SWA por defecto |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

La información disponible describe el modelo base como Muse-Glimmer-1.5-30B de Meta con 27,85B parámetros de texto y atención GQA con ratio 16:1 y `head_dim=128`. Se incluye un drafter DFlash-2 para decodificación especulativa (`--spec-type draft-dflash2`), cuyas 10 proyecciones de convolución en BF16 han sido cuantizadas a Q4_K, reduciendo el archivo en 151,83 MiB.

Los parches aplicados sobre llama.cpp (commit `8fc66207115f6d567061819b19b01c632b1d4de9`) incluyen: fusión de las matrices Q, K, V y gate en una sola matriz por capa (de 731 a 575 tensores y de 208 a 52 proyecciones de grafo, con payload idéntico byte a byte); kernel FlashAttention con plantillas `ncols2=16` para la GQA 16:1; kernel de softcap de logits fusionado; kernel FFN bloque-disperso opcional (`--sparse`, Q4_K con omisión de superbloques cero); tipos de KV cache separados para SWA y global; y una caché de grafo CUDA indexada por forma de nodo. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Soporte de tool calling y function calling (etiqueta `tool-calling`).
- Orientado a agentes de programación (`coding-agents`), con 14 perfiles de harness: `opencode`, `claude-code`, `codex`, `cline`, `cursor`, `aider`, `continue`, `windsurf`, `kilo-code`, `generic-mcp`, `radsim-blood`, `oh-my-pi`, `openclaw` y `hermes`.
- Razonamiento multi-paso en flujos de agente con prefijos de sistema y herramientas repetidos.
- Ventana de contexto de hasta 1.048.576 posiciones.
- Decodificación especulativa con drafter DFlash-2 para acelerar la generación.
- No se mencionan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Agentes de programación integrados en IDE: usar los perfiles preconstruidos (por ejemplo `claude-code`, `cursor` o `cline`) con `llama-server` para que el modelo actúe como backend local de un asistente de código con tool calling y contexto de 1M posiciones.
- Servidor de atención a clientes con prompts largos: la fijación de prefijo en VRAM (`--skill-pack`) permite que las instrucciones de sistema se reutilicen con prefill de 0 ms desde la primera petición en ese prefijo.
- Pipelines de CI/CD con verificación de herramientas: el script `scripts/verify_skills_and_tools.py` ejecuta 12 casos de extremo a extremo para validar que las llamadas a herramientas y habilidades funcionan tras cambios de configuración.
- Despliegue en GPUs de consumo: la cuantización Q4_K (repo de 17,4 GB) permite ejecutar el modelo en tarjetas con 24 GB o más mediante llama.cpp, sin depender de infraestructura en la nube.
- Proxy de API compatible con endpoints: la etiqueta `endpoints_compatible` indica que el modelo puede servirse tras una API HTTP de `llama-server` para sustituir llamadas a modelos remotos en herramientas que esperan endpoints OpenAI-compatible.
- Experimentación con decodificación especulativa: el drafter DFlash-2 incluido permite medir ganancias de velocidad en distintos tipos de contenido (código, prosa, JSON, herramientas), como se documenta en los resultados históricos del autor.
- Optimización de inferencia sobre llama.cpp: los parches CUDA (kernel FFN disperso, fusión de softcap, plantillas FlashAttention) sirven como base para experimentos de bajo nivel en entornos con `sm_89` o superiores.

## Benchmarks y rendimiento

Resultados históricos registrados por el autor en NVIDIA RTX 6000 Ada (48 GB, `sm_89`, CUDA 12.8). El autor advierte de que los resultados corresponden a un parche anterior (`ed281f98...`) y no validan el parche consolidado actual (`cf27bad4...`).

| Test | Stock (`8fc6620` + GGUFs oficiales) | V2 Stack (Fused QKVG + Lean Drafter) | Diferencia |
|---|---|---|---|
| Tamaño GGUF (target + drafter) | 14,61 + 1,75 = 16,36 GiB | 14,61 + 1,61 = 16,22 GiB | -151,83 MiB |
| Cold `pp512` | 2.740,74 ± 37,98 tok/s (`-ub 512`) | 2.822,38 ± 25,24 tok/s (`-ub 2048`) | +2,98 % ajustado (igual `-ub 512`: -3,81 %) |
| Cold `pp2048` | 2.723,76 ± 10,80 tok/s (`-ub 512`) | 2.972,86 ± 32,35 tok/s (`-ub 2048`) | +9,15 % ajustado (igual `-ub 512`: -1,73 %) |
| Dense `tg128` | 53,40 ± 0,01 tok/s | 53,23 ± 0,01 tok/s | -0,32 % |
| Sparse FFN `tg128` (70 % keep) | 53,40 ± 0,01 tok/s | 55,45 ± 0,02 tok/s | +3,84 % |
| Sparse FFN `tg128` (60 % keep) | 53,40 ± 0,01 tok/s | 56,70 ± 0,03 tok/s | +6,18 % |
| DFlash-2 code (`max_tokens=256`) | 103,48 tok/s (56,3 % acc) | 109,64 tok/s (61,0 % acc) | +5,95 % |
| DFlash-2 prose | 102,45 tok/s | 103,17 tok/s | - |
| DFlash-2 json | 123,28 tok/s | 120,16 tok/s | - |
| DFlash-2 tools | 122,71 tok/s | 121,55 tok/s | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card menciona además una medición de perplejidad en WikiText-2 (16 chunks, denso), pero el valor numérico no aparece en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 17,4 GB, por lo que se necesita margen suficiente para el modelo Q4_K (14,61 GiB), el drafter (1,61 GiB) y la KV cache. Las pruebas del autor se realizaron en una RTX 6000 Ada de 48 GB.
- GPU recomendadas: NVIDIA RTX 6000 Ada (48 GB, `sm_89`, CUDA 12.8) es la plataforma documentada. El modelo puede ejecutarse con llama.cpp en GPUs CUDA compatibles con los parches aplicados; no se ofrecen datos de otras tarjetas.
- GPU de consumo: no se dispone de mediciones específicas en RTX 4090 u otras tarjetas de consumo. El tamaño de archivo (17,4 GB) sugiere que podría caber en GPUs de 24 GB, pero la KV cache y el drafter reducen el margen disponible y no hay validación documentada.
- Opciones de despliegue: llama.cpp (commit `8fc66207115f6d567061819b19b01c632b1d4de9`) mediante `llama-server` y `llama-bench`; el repositorio incluye `install_gpu.sh` y `launch_muse_gpu.sh` con opciones `--profile`, `--sparse` y `--hybrid-kv`. vLLM, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: en RTX 6000 Ada, prefill de 2.822 tok/s (`pp512`) y 2.973 tok/s (`pp2048`); decode denso de 53,23 tok/s (`tg128`); decode con DFlash-2 de 109,64 tok/s en código.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Turbo-InstantHarness-GGUF (este) | 27,85B | 1.048.576 | Apache-2.0 | GGUF en HF, llama.cpp |
| Muse-Glimmer-1.5-30B-GGUF (base oficial) | 27,85B | 1.048.576 | Apache-2.0 | GGUF en HF |
| Otros modelos de ~30B para agentes de código | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada es el modelo base oficial de Meta (`meta-models/Muse-Glimmer-1.5-30B-GGUF`), del que este repositorio es una cuantización con parches. No se dispone de datos sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son mediciones históricas del autor sobre un parche anterior; no validan el parche consolidado actual. Los checksums solo acreditan consistencia de archivos, no corrección de respuestas ni identidad del binario probado.
- La calidad del modo disperso (`--sparse`) no ha sido evaluada; el autor no reclama pérdida de calidad cero.
- La muestra de perplejidad densa es limitada y la perplejidad numérica no aparece en la información disponible.
- No se especifican idiomas soportados; el comportamiento multilingüe no está documentado.
- No se conocen sesgos del modelo base ni datos sobre su entrenamiento (tokens, composición, RLHF/DPO).
- Riesgo de alucinación no cuantificado.
- La licencia Apache-2.0 permite uso comercial, pero los parches CUDA incluidos no han sido auditados fuera del contexto del autor.
- La ventana de 1.048.576 posiciones requiere configuraciones de KV cache (`q8_0` global + `f16` SWA) cuyo consumo real de VRAM y calidad a longitud completa no están medidos en la información disponible.
- Los parches dependen de un commit concreto de llama.cpp; actualizaciones del upstream pueden romper la compatibilidad.
- No se documenta comportamiento en GPUs distintas de la RTX 6000 Ada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MattBright/Muse-Glimmer-1.5-30B-Turbo-InstantHarness-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Informe de benchmarks interactivo (dentro del repo): `results/visual_benchmark_report.html`
- Registro de evidencia de validación (dentro del repo): `VALIDATION_STATUS.md`
- Grabaciones de resultados (dentro del repo): `results/v2_verified/TERMINAL_RECORDING_V2_VERIFIED.txt` y `results/final_verified/TERMINAL_RECORDING_STOCK_VS_FRONTIER.txt`
