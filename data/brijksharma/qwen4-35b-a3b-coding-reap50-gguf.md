# brijksharma/Qwen4-35B-A3B-Coding-REAP50-GGUF

## Resumen

Qwen4-35B-A3B-Coding-REAP50-GGUF es una especialización podada del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario brijksharma. Se trata de un modelo de arquitectura Mixture of Experts (MoE) en la que se ha aplicado la técnica REAP (Cerebras), un método de poda de expertos basado en la saliencia `gate_weight × ||expert_output||_2`, perfilada sobre 24.576 trayectorias de código y desarrollo agéntico deduplicadas. El resultado reduce los expertos enrutados de 256 a 128 por capa (podado del 50 %), bajando el backbone GPU de 35,0B a 18,92B parámetros, manteniendo 8 expertos enrutados más 1 compartido activos por token (aproximadamente 3B activos).

El modelo está orientado a tareas de código y desarrollo de software asistido por agentes, y se distribuye en formato GGUF de llama.cpp, lo que permite ejecutarlo en GPUs de consumo de 16 GB y 24 GB. Incorpora además una tabla PLE/Engram de n-gramas de 20,48B parámetros que queda fuera del backbone GPU y puede descargarse a CPU mediante opciones de llama.cpp, reduciendo el consumo real de VRAM a un rango aproximado de 11,3–19,1 GiB según cuantización y longitud de contexto.

Su relevancia actual radica en que demuestra que la poda estructurada sin fine-tuning permite comprimir un MoE de 35B a menos de 19B efectivos manteniendo niveles competitivos de calidad en benchmarks de código, habilitando despliegues locales con contextos muy largos (hasta 1M tokens) en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer con tabla PLE/Engram de n-gramas; especialización en código |
| Parámetros totales | 39.401.452.672 (18,92B backbone GPU + 20,48B PLE/Engram) |
| Parámetros activos | ~3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) con KV `q4_0`; 128K con KV `q8_0` |
| Tipos de cuantización | GGUF: `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0` |
| Idiomas soportados | No disponible (especialización orientada a código en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con 256 expertos enrutados por capa. Se le ha aplicado una poda REAP (saliencia basada en `gate_weight × ||expert_output||_2`) perfilada sobre 24.576 trayectorias deduplicadas de código y agentes de ingeniería de software, con un punto de convergencia Top-50 % del 99,81 % y una correlación de Spearman de 0,99986, sin fine-tuning posterior. El resultado mantiene 128 expertos enrutados por capa (reducción del 50 %) y conserva los 8 expertos activos más el compartido, lo que mantiene los parámetros activos en aproximadamente 3B por token.

Durante el proceso se eliminaron limpiamente las componentes multimodales de visión (333 tensores) y las de predicción multi-token MTP (31 tensores), dejando el modelo como text-only. La cuantización se realizó directamente desde los pesos BF16 originales para evitar pérdida por doble cuantización. La tabla PLE/Engram de 20,48B parámetros permanece en el repositorio pero puede mantenerse fuera de la GPU mediante flags de llama.cpp (`-ot per_layer_token_embd=CPU`, `--load-mode mmap`, `--lazy-mode on`).

## Capacidades

- Generación de texto y código en tareas de programación: HumanEval, HumanEval+, MBPP y MBPP+ evaluados en modo greedy no pensante.
- Razonamiento multi-paso y modo thinking (evaluado en el benchmark agéntico con "Thinking ON").
- Ejecución autónoma de tareas de código multi-fichero con contexto de hasta 128K o 1M tokens.
- Generación de tests (self-pytest) y documentación (README) en tareas agénticas.
- Soporte de conversación multi-turno en contextos muy largos.
- Capacidad de integración con llama.cpp, con soporte para descarga de la tabla PLE a CPU.
- No dispone de visión ni de predicción multi-token (eliminadas en la poda).
- Idiomas soportados: no disponible (especialización enfocada a código y prompts en inglés).

## Casos de uso

- Autocompletado de código en IDE local sobre GPU de 16 GB: el modelo en `Q5_K_M` ocupa 13,09 GiB con 16K de contexto, cabe en una RTX 4060 Ti/4070/4080 y ofrece una alternativa local a asistentes en la nube para autocompletado y chat de código.
- Reparación y refactorización agéntica de repositorios: con 128K de contexto y modo thinking activo, el modelo completa tareas multi-fichero (benchmark BIM: 20/23 checks, 87 %) en 7,4 minutos con 14,71 GiB de VRAM, adecuado para pipelines de CI/CD o asistentes de desarrollo autónomos.
- Generación de tests unitarios: el benchmark agéntico muestra 72/72 self-pytest generados; útil para tuberías automáticas que añaden cobertura a módulos existentes.
- Contextos masivos de hasta 1M tokens en una única GPU de 24 GB: con `Q5_K_M` y KV `q4_0`, el modelo cabe con 21,99 GiB, permitiendo analizar bases de código completas de gran tamaño.
- Asistencia en documentación técnica y generación de README: el benchmark reporta generación correcta de README, aplicable a generación automática de documentación de proyectos.
- Servidores de desarrollo con presupuesto de GPU limitado (L4/A4000): el rango de VRAM 11,3–19,1 GiB y el throughput de 67 tok/s (Q5_K_M, 16K) lo hace viable en GPUs de datacenter modestas para equipos pequeños.
- Despliegue offline en entornos con requisitos de privacidad: al ser GGUF local y licencia Apache-2.0, permite ejecutar asistencia de código sin salida de datos.

## Benchmarks y rendimiento

**EvalPlus (HumanEval+/MBPP+, greedy sin thinking, temp=0,0, NVIDIA L4 24GB):**

| Modelo | Tier | Expertos | VRAM (16K) | tok/s | HumanEval | HumanEval+ | MBPP | MBPP+ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| REAP50 Q5_K_M | 16 GB | 128 (-50%) | 13,09 GiB | 67,0 | 87,8 % | 84,8 % | 83,9 % | 70,6 % |
| Qwen4 sin podar UD-IQ2_XS (2-bit) | 16 GB | 256 | 12,13 GiB | 52,9 | 92,7 % | 88,4 % | 85,2 % | 67,7 % |
| REAP50 Q8_0 | 24 GB | 128 (-50%) | 19,06 GiB | 44,1 | 91,5 % | 87,8 % | 84,7 % | 70,6 % |
| Qwen4 sin podar UD-Q3_K_XL (3-bit) | 24 GB | 256 | 18,10 GiB | 49,6 | 91,5 % | 89,0 % | 88,1 % | 73,3 % |

**Benchmark agéntico de código multi-fichero (128K, thinking ON):**

| Modelo | Tier | VRAM (128K) | Tiempo | Self-Pytest | README | Checks oficiales |
|---|---|---:|---:|---|---|---|
| REAP50 Q5_K_M | 16 GB | 14,71 GiB | 7,4 min | 72/72 | Sí | 20/23 (87,0 %) |
| Qwen4 sin podar UD-IQ2_XS | 16 GB | 13,75 GiB | 7,4 min | 64/64 | No | 21/23 (91,3 %) |
| REAP50 Q8_0 | 24 GB | 20,68 GiB | 10,6 min | 96/96 | Sí | 19/23 (82,6 %) |

**Escalado de VRAM en GPU de 24 GB (NVIDIA L4, PLE descargada a CPU):**

| Modelo | 128K (KV q8_0) | 256K | 512K | 1M (KV q4_0) |
|---|---:|---:|---:|---:|
| REAP50 Q5_K_M | 14,71 GiB | 16,58 GiB | 20,46 GiB | 21,99 GiB |
| Qwen4 sin podar UD-Q3_K_XL | 19,72 GiB | 21,59 GiB | OOM | OOM |
| REAP50 Q8_0 | 20,68 GiB | OOM | OOM | OOM |
| Qwen4 sin podar UD-Q4_K_M | OOM | OOM | OOM | OOM |

## Requisitos de hardware

- VRAM para inferencia (con PLE descargada a CPU): 11,3 GiB (Q4_K_M, 16K), 13,09 GiB (Q5_K_M, 16K), 14,71 GiB (Q5_K_M, 128K), ~14,8 GiB (Q6_K), 19,06 GiB (Q8_0, 16K), 20,68 GiB (Q8_0, 128K).
- GPU recomendadas: 16 GB (RTX 4060 Ti, RTX 4070 Ti, RTX 4080, A4000) para Q5_K_M hasta 128K; 24 GB (RTX 4090, RTX 3090, L4, A5000) para Q8_0 y para contexto de hasta 1M con Q5_K_M.
- Cabe en GPU de consumo de 16 GB (Q5_K_M) y en 24 GB (Q8_0 y 1M de contexto con Q5_K_M + KV `q4_0`).
- Opciones de despliegue: llama.cpp (obligatorio por el formato GGUF); el autor indica usar `-ot per_layer_token_embd=CPU --load-mode mmap --lazy-mode on` para cargar la tabla PLE en CPU. No se mencionan vLLM, Ollama ni TGI.
- Throughput observado en NVIDIA L4 24GB: 67,0 tok/s con Q5_K_M (16K) y 44,1 tok/s con Q8_0 (16K).

## Comparativa con modelos similares

| Modelo | Expertos | Backbone GPU | Params almacenados | Contexto | Licencia | VRAM mínima (5-bit) | HumanEval+ |
|---|---:|---:|---:|---:|---|---:|---:|
| Qwen4-REAP50 | 128 (-50 %) | 18,92B | 39,40B | 1M | Apache-2.0 | 16 GB | 84,8 % |
| Qwen4-REAP40 | 154 (-40 %) | 22,14B | 42,62B | no disponible | Apache-2.0 | 16–24 GB | no disponible |
| Qwen4-REAP25 | 192 (-25 %) | 26,98B | 47,46B | no disponible | Apache-2.0 | 24–32 GB | no disponible |
| Qwen4 sin podar (base) | 256 (0 %) | 35,0B | 59,88B (implícito) | 1M | Apache-2.0 | 32–48 GB | 89,0 % (3-bit) |

## Limitaciones y advertencias

- Riesgo de alucinación y errores de código especialmente en cuantizaciones bajas (Q4_K_M) y en tareas no representadas en el perfil REAP.
- El tamaño de disco real (~25,7–41,9 GB) es mucho mayor que la VRAM indicada porque incluye la tabla PLE de 20,48B; el widget de Hugging Face informa de 39,40B parámetros y no refleja la memoria real en GPU.
- Requiere flags específicos de llama.cpp (`-ot per_layer_token_embd=CPU --load-mode mmap --lazy-mode on`) para evitar OOM en GPUs de 16/24 GB; otros runtimes no están probados.
- Es exclusivamente text-only: se eliminaron visión y MTP, por lo que no se puede usar como modelo multimodal.
- Especialización en código; su comportamiento en tareas generales de lenguaje o dominios no técnicos no ha sido evaluado en la información disponible.
- Idiomas distintos del inglés: no disponible; puede degradar en prompts en castellano u otros idiomas.
- Al ser un modelo podado sin fine-tuning, su calidad no replica un modelo originalmente entrenado a 128 expertos; la degradación exacta depende de la tarea.
- Licencia Apache-2.0, sin restricciones comerciales conocidas, pero el repositorio indica "region:us" y "endpoints_compatible" sin documentar más obligaciones.
- Modelo recién creado (26-12-2026) con 28 descargas y sin likes; poco validado por la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP50-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante REAP40 (referenciada): https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP40-GGUF
- Variante REAP25 (referenciada): https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF
