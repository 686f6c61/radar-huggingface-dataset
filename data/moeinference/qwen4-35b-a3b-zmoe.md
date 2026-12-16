# moeinference/Qwen4-35B-A3B-zmoe

## Resumen

Qwen4-35B-A3B-zmoe es un checkpoint cuantizado del modelo Qwen4-35B-A3B, publicado por el usuario moeinference dentro del ecosistema ZeroMoE (v1.0.0). Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales, con 3.000 millones activos, disenado para generacion de texto y conversacion. El checkpoint aplica una cuantizacion progresiva propietaria (formato `.zmoe v2`, layout `2+1+1`) que reduce el peso en disco a 54,3 GB y permite ejecutar el modelo en GPUs de consumo como una RTX 3090 de 24 GB, e incluso con un presupuesto de VRAM de 12 GB mediante offload a RAM.

La relevancia de esta ficha radica en que el checkpoint integra, ademas de los pesos cuantizados, un drafter de decodificacion especulativa (`incoai/Qwen4-35B-A3B-DFlash2`, ~270 MiB) y pesos `NativeMTP`, de modo que la decodificacion especulativa funciona sin configuracion adicional. El modelo base emplea una arquitectura hibrida con capas recurrentes GatedDeltaNet y atencion dispersa QwenSparseAttention, lo que lo situa en la tendencia de modelos MoE eficientes para despliegue local.

El checkpoint se publica bajo licencia Apache-2.0, en formato `.zmoe v2` (no safetensors ni GGUF estandar), y esta pensado para ejecutarse con el runtime `zeromoe`, que expone endpoints compatibles con OpenAI y Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 40 capas con ciclo `3 x GatedDeltaNet + 1 x QwenSparseAttention`, `4`-stream HyperConnection, MoE con 256 expertos enrutados (top-8) + SharedExpert + PLE |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (proyecciones de atencion y bulk), INT8 grupo-32 (router gates, HyperConnection, GatedDeltaNet), FP16 (outliers y capas sensibles), layout `2+1+1` con ficheros hi/mid/lo (2,50 bpw / 1,00 bpw / 1,00 bpw) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.zmoe v2` (binarios `experts_hi.bin`, `experts_mid.bin`, `experts_lo1.bin`, `outliers.safetensors`, `dense.safetensors`, `dflash.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas que alterna bloques recurrentes GatedDeltaNet (3 de cada 4 capas) con bloques de atencion dispersa QwenSparseAttention. Cada bloque MoE dispone de 256 expertos enrutados con top-8 activacion, un SharedExpert y PLE (probablemente positional/parallel layer experts, segun la nomenclatura de la model card). Ademas, incorpora un mecanismo HyperConnection de 4 flujos que mezcla representaciones entre capas.

El checkpoint `zmoe` aplica una cuantizacion progresiva en la que cada experto enrutado se divide en tres ficheros alineados a 4 KB: `experts_hi.bin` a 2,50 bits por peso, `experts_mid.bin` a 1,00 bpw y `experts_lo1.bin` a 1,00 bpw. Las columnas outlier del top-8 se extraen a FP16 en `outliers.safetensors` con prioridad RCO sobre `down_proj`. Las capas sensibles a ruido de 4 bits (router gates, mixers de HyperConnection y proyecciones recurrentes de GatedDeltaNet) se mantienen en FP16 o INT8 grupo-32, mientras que las proyecciones de atencion masivas se empaquetan en INT4. El checkpoint incluye tambien pesos `NativeMTP` y un drafter DFlash 2 (convolucion depthwise causal de 2 taps + selector de candidatos rank-256 en INT8) para decodificacion especulativa en arbol.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card cita como referencias mecanismos de runtime de Eliseev & Mazur (arXiv:2312.17238), Any-Precision LLM (ICML 2024), GSQ-RCO (ISTA-DASLab), MonoMoE (arXiv:2609.04244), mHC (arXiv:2512.24880), TreeWY (arXiv:2608.20961), DFlash 2 y KFlash.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`).
- Razonamiento y generacion de codigo (la model card menciona pruebas de "5-prompt coding").
- Decodificacion especulativa integrada mediante DFlash 2 y NativeMTP, activa por defecto.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el runtime `zeromoe` expone endpoints compatibles con OpenAI `/v1` y Anthropic `/v1/messages`, lo que sugiere soporte para integracion con agentes como Claude Code u OpenCode.
- Capacidades multilingues: no disponible (campo de idiomas vacio en la model card).
- Modo thinking: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de programacion local: el modelo puede ejecutarse en una RTX 3090 de 24 GB con el perfil M3 y servir como backend de herramientas tipo Claude Code u OpenCode mediante el endpoint Anthropic `/v1/messages` que expone `zeromoe --serve`. Es adecuado porque el checkpoint incluye decodificacion especulativa y alcanza 93-114 tok/s en prompts de codigo.
- Atencion al cliente automatizada en entornos con recursos limitados: el perfil de 12 GB de VRAM con offload a RAM permite desplegar el modelo en estaciones de trabajo modestas, manteniendo conversaciones multi-turno con el modelo base de 35B.
- Generacion de codigo en pipelines de CI/CD: el servidor compatible con OpenAI permite integrar el modelo en herramientas de revision de codigo o generacion de tests, con throughput de 62-81 tok/s en `zmoe bench` a contexto 512.
- Prototipado de agentes multi-paso: la combinacion de MoE con 3B activos y decodificacion especulativa reduce la latencia por token, lo que facilita iteraciones rapidas en bucles de razonamiento con llamadas a herramientas.
- Investigacion sobre cuantizacion extrema: el layout `2+1+1` con ficheros hi/mid/lo y outliers FP16 sirve como caso de estudio reproducible para tecnicas de cuantizacion progresiva y KLD-protected dense trunk.
- Despliegue en portatiles o equipos con GPU consumer: el perfil M (17,6 GB de pico) o el modo 12 GB RAM-offload permiten ejecutar un modelo de 35B en hardware que no soportaria el modelo en FP16.
- Evaluacion comparativa de runtimes: el checkpoint permite comparar `zeromoe` frente a `llama-bench` con GGUF UD-Q4_K_M (129,63 tok/s con `-ngl 99` y 86,85 tok/s con `-ncmoe 16`).

## Benchmarks y rendimiento

La model card proporciona datos de rendimiento medidos en una RTX 3090 de 24 GB:

| Modo | VRAM pico (MiB) | Coding 5-prompt (weighted / peak) | `zmoe bench` ctx=512 | Calidad de referencia |
|---|---:|---:|---:|---:|
| ZeroMoE Profile M3 (25% 4b + 75% 3b Hi+Mid + FP16 outliers) | 20469,58 | 93,44 / 114,52 tok/s | 62,067 tok/s | PPL 6,9796 (KLD 0,166124) |
| ZeroMoE Profile M (25% 4b + 75% 2,5b Hi + FP16 outliers) | 17603,58 | 94,37 / 111,09 tok/s | 81,13 tok/s | HBM low-VRAM tier |
| ZeroMoE 12 GB RAM-Offload (`--vram-budget-gb 12`) | 12919,09 | 56,14 / 74,32 tok/s | 32,74 tok/s | PCIe Gen4 UVA + lookahead |
| `llama-bench` CUDA (UD-Q4_K_M, `-ngl 99` / `-ncmoe 16`) | ~22-24 GB / ~13 GB | — | 129,63 / 86,85 tok/s | Baseline GGUF 4-bit |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,9 GB (perfil 12 GB RAM-offload) y 20,5 GB (perfil M3) en una RTX 3090 de 24 GB, segun la model card.
- GPU recomendadas: RTX 3090 de 24 GB es la referencia medida; no se especifican otras GPU en la informacion disponible.
- Cabe en GPU consumer: si, en una RTX 3090 de 24 GB con los perfiles M3 y M; tambien con presupuesto de 12 GB mediante offload a RAM.
- Opciones de despliegue: runtime `zeromoe` v1.0.0 (`pip install zeromoe`, `zmoe run qwen4-35b`), con modo servidor `--serve --port 8000` que expone endpoints OpenAI `/v1` y Anthropic `/v1/messages`. Tambien es posible usar `llama-bench` con GGUF UD-Q4_K_M como baseline, aunque el checkpoint no esta en formato GGUF.
- Latencia y throughput estimados: 62-81 tok/s en `zmoe bench` ctx=512 segun perfil; 93-114 tok/s en prompts de codigo con perfil M3; 32,74 tok/s en modo 12 GB RAM-offload; 129,63 tok/s con llama-bench `-ngl 99` y 86,85 tok/s con `-ncmoe 16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-zmoe | 35B totales / 3B activos | no disponible | 62-114 tok/s segun perfil en RTX 3090 | Apache-2.0 | Hugging Face (88 descargas) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible en la informacion | Apache-2.0 | Hugging Face |
| incoai/Qwen4-35B-A3B-DFlash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (drafter) |
| lmstudio-community/Qwen4-35B-A3B-MLX-4bit | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face (origen de la cuantizacion) |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa de rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion progresiva introduce perdida de calidad: el perfil M3 reporta PPL 6,9796 y KLD 0,166124, valores que deben considerarse al evaluar tareas sensibles a precision.
- El formato `.zmoe v2` no es estandar (no es safetensors ni GGUF), por lo que requiere el runtime `zeromoe` para su uso directo; el soporte en otras herramientas (vLLM, TGI, Ollama) no esta confirmado.
- El modelo base es un MoE con 256 expertos enrutados; el comportamiento bajo cuantizacion extrema puede degradar el enrutamiento y la coherencia en tareas de razonamiento largo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento, lo que impide evaluar riesgos de sesgo o cobertura multilingue.
- La licencia Apache-2.0 permite uso comercial, pero el checkpoint depende de pesos base de Qwen y de un drafter de incoai cuyas licencias deben verificarse por separado.
- El checkpoint se publico en diciembre de 2026 y cuenta con 88 descargas y 0 likes, por lo que no existe validacion comunitaria significativa.
- El offload a RAM en el perfil de 12 GB reduce el throughput a 32,74 tok/s en `zmoe bench` y depende de PCIe Gen4 UVA, lo que puede degradar la experiencia en contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/moeinference/Qwen4-35B-A3B-zmoe
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter incoai/Qwen4-35B-A3B-DFlash2: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Cuantizacion de origen lmstudio-community/Qwen4-35B-A3B-MLX-4bit: https://huggingface.co/lmstudio-community/Qwen4-35B-A3B-MLX-4bit
- Repositorio ZeroMoE: https://github.com/moeinference/zeromoe
- Paper Eliseev & Mazur: https://arxiv.org/abs/2312.17238
- Paper MonoMoE: https://arxiv.org/abs/2609.04244
- Paper mHC: https://arxiv.org/abs/2512.24880
- Paper TreeWY: https://arxiv.org/abs/2608.20961
