# linda1476/JjamTong-10B-v2-1226

## Resumen

JjamTong-10B-v2-1226 (también conocido como «JjamTong v2» o «Tri-Strata-10.1B-A4.4B v3») es un modelo de lenguaje de tipo MoE disperso (mixture-of-experts) creado por el usuario linda1476 mediante injerto cruzado de pesos de tres modelos de familias distintas («cross-family grafting»): columna vertebral de 42 capas de google/gemma-4-E4B-it sin recortar, 672 expertos SWE procedentes de Qwen/Qwen4-35B-A3B y 336 expertos de razonamiento e ingeniería de thinkingmachines/Inkling-2-Mini-Base. El resultado se cuantiza en 4 bits con Walsh-Hadamard H_128 (MXINT4) y se poda de vocabulario de 262.144 a 65.536 tokens.

La propuesta central es ejecutar un modelo híbrido de 10,1 B de parámetros con 4,4 B activos en una GPU de consumo de 8 GB (el autor lo valida en una AMD Radeon RX 7600 con 5,07 GB de VRAM reservada en pico), recurriendo para ello a expert-sampling parcial (32/256 expertos por capa de Qwen4 y 16/128 por capa de Inkling-2). La versión v2-1226 añade la arquitectura «Tri-Strata v3»: gating de contexto dinámico por token, LoRA de lectura Top-8 de capas (L34..L41, r=16) y kernels PTX escritos a mano para NVIDIA Ampere sm_80.

Es relevante ahora porque documenta de forma explícita el compromiso entre compresión extrema —cuantización, prunning de vocabulario y de expertos— y calidad final, con post-entrenamiento RLVR/GRPO/SDPO sobre NVIDIA A100-SXM4-80GB. El autor declara una media macro de 61,98 % en cuatro benchmarks oficiales y 86,00 % en GSM8K frente a la columna vertebral desnuda del mismo modelo cuantizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso híbrido chimera: columna de 42 capas de Gemma 4 E4B IT + expertos de Qwen4-35B-A3B (SWE) e Inkling-2-Mini-Base (razonamiento), con gating de contexto dinámico por token y LoRA de lectura Top-8 (L34..L41, r=16) |
| Parametros totales | 10.1 B («Tri-Strata-10.1B-A4.4B») |
| Parametros activos | 4.4 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXINT4 (4 bits) con transformada Walsh-Hadamard H_128; pesos base cuantizados en 4 bits |
| Idiomas soportados | Inglés (en) y coreano (ko) según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch (.pt) en repositorio de 8.7 GB; autores de LoRA/adaptadores auditados por sha256 |
| Tamaño de vocabulario | 65.536 tokens (podado desde 262.144) |
| Expertos | 672 de Qwen4 + 336 de Inkling-2 (muestreo parcial: 32/256 y 16/128 por capa) |
| Pipeline | text-generation |
| Fecha de publicacion | 2026-12-26 |

## Arquitectura y entrenamiento

El modelo combina tres familias mediante injerto de pesos: la columna troncal proviene de google/gemma-4-E4B-it (42 capas, atención con KV compartida en las capas altas), sobre la que se insertan 672 expertos tomados de Qwen/Qwen4-35B-A3B y 336 expertos de thinkingmachines/Inkling-2-Mini-Base. La capa v3 introduce un gate dinámico por token con inicialización a cero —g_tok(h) = γ + s_g · tanh(W_gate h / sqrt(d_host))— que sustituye al escalar estático de v1 y garantiza ausencia de choque en el paso 0; además, adapta la cabeza de lectura con LoRA Top-8 en las capas L34..L41 (r=16, α=16, sin KV cache adicional) bajo tasas de aprendizaje desacopladas (30× gate LR, 5× LoRA LR). La cuantización MXINT4 con H_128 alcanza una contribución activa de los donantes al FFN del 9,02 % (SWE) y 9,41 % (matemáticas) en ckpt_v2_2200, y del 9,83 % / 10,05 % en ckpt_v2_1226.

El post-entrenamiento emplea RLVR, GRPO y SDPO, junto con un «DiLoCo weight merge» de tres fases (0,45 v1-1225 + 0,35 PhaseA_best + 0,20 PhaseB_s12) seleccionado exclusivamente sobre validación SWE/SFT interna. El dataset citado es aimar00/OpenFrontier-10K; la rama 1226 añade 96 repositorios de 3 ficheros en 24 dominios, 192 filas de auto-reparación con trazas reales, 100 tareas algorítmicas adversarias (1.891 tests unitarios) y 120 filas de matemáticas competitivas verificadas con SymPy. Los kernels PTX sm_80 escritos a mano reportan aceleraciones de 11,24× en prefill MoE de Qwen4, 7,05× en decode MoE, 5,53× en prefill clamped-SwiGLU de Inkling-2, 6,86× en RMSNorm fusionado (721 GB/s) y 3,86× en gate residual dinámico fusionado.

## Capacidades

- Generación de texto autoregresiva con pipeline text-generation y servidor compatible con la API OpenAI (/v1/chat/completions con SSE y stream:true).
- Razonamiento y matemáticas: entrenamiento RLVR con problemas verificados por SymPy; GSM8K reportado al 86,00 % con parada limpia del 100 %.
- Programación e ingeniería (SWE): 672 expertos procedentes de Qwen4 especializados en tareas de software, con auto-reparación multi-fichero (Turn-2 enmascarado) y resolución de problemas algorítmicos.
- Modo de razonamiento mediante etiquetas think según la organización de expertos de razonamiento de Inkling-2 (no se detalla interfaz exacta).
- Capacidades bilingües en inglés y coreano (model card); el autor no documenta otros idiomas.
- Inferencia acelerada por PTX sm_80 para GPU NVIDIA Ampere y kernels ROCm/CUDA según las etiquetas.
- Adaptadores LoRA (r=16) y checkpoints auditados con doble rama (general y auto-reparación SWE).

## Casos de uso

- Asistencia de programación de bajo presupuesto: desplegado en una GPU de 8 GB, resuelve tareas de código con expertos SWE especializados y una ventana MoE de 4,4 B activos, adecuado para entornos de desarrollo locales sin acceso a la nube.
- Auto-reparación de repositorios multi-fichero: la rama ckpt_v2_1226 se post-entrenó sobre 96 repositorios de tres ficheros con trazas reales de error, lo que permite diagnosticar y parchear fallos a partir de un traceback.
- Evaluación académica de arquitecturas híbridas: sirve como caso práctico para estudiar técnicas de grafting, cuantización MXINT4 con H_128 y muestreo de expertos, con checkpoints y sha256 verificables.
- Despliegue de chatbot compatible con OpenAI: el servidor SSE incluido permite conectar el modelo a clientes OpenAI sin dependencias externas, útil en entornos aislados.
- Resolución de problemas algorítmicos y matemáticas competitivas: los datos RLVR con verificación SymPy y los 1.891 tests unitarios de tareas adversarias sustentan aplicaciones de tutoría técnica y evaluación automática.
- Prototipado de agentes multi-paso en inglés y coreano: la combinación de expertos de razonamiento y SWE es adecuada para experimentos de agentes en dominios de ingeniería sobre hardware modesto.
- Benchmarking de kernels CUDA de bajo nivel: los kernels PTX sm_80 públicos permiten medir y reproducir aceleraciones en A100-SXM4-80GB en cargas MoE.

## Benchmarks y rendimiento

Tabla A del autor: comparación contra la columna vertebral de Gemma 4 E4B IT con la misma cuantización y poda (MXINT4, vocabulario 65K, γ = 0, sin expertos donantes).

| Metric | Bare Host (γ=0) | v1-1225 | v2-2200 (default) | v2-1226 (SWE branch) |
|---|---|---|---|---|
| Media macro 4 benchmarks | ~56,79 % (cálculo: 61,98 − 5,19) | ~60,75 % | 61,98 % | no disponible |
| GSM8K | no disponible | no disponible | no disponible | 86,00 % (100 % parada limpia) |

Notas verificadas de la model card: la media macro oficial sube +5,19 puntos sobre Bare Host y +1,23 sobre v1-1225. El resto de resultados por benchmark individual (MMLU, HumanEval, etc.) no están presentes en la información disponible. La rama v2-1226 se entrenó además sobre 1.891 tests unitarios y 338 tareas en el pool de RLVR.

## Requisitos de hardware

- VRAM de inferencia: 5,07 GB en pico reservado en una AMD Radeon RX 7600 de 8 GB (dato experimental del autor con cuantización MXINT4).
- GPUs de consumo: cabe en GPUs de 8 GB o más (RX 7600 validada); la cuantización de 4 bits con vocabulario 65K reduce el footprint frente al modelo original de 35 B.
- GPUs de datacenter: post-entrenamiento ejecutado en NVIDIA A100-SXM4-80GB; los kernels PTX sm_80 están verificados con CUDA 13.0 en esa misma GPU.
- Opciones de despliegue: servidor OpenAI-compatible SSE incluido (astra_factory/eval_and_serve/serve_jjamtong_openai.py) con soporte --use-ptx-sm80; etiquetas ROCm y CUDA; no se menciona soporte de vLLM, llama.cpp u Ollama.
- Rendimiento de kernels en A100-SXM4-80GB: Qwen4 prefill MoE 15,37 ms → 1,37 ms (11,24×); decode MoE 7,05×; RMSNorm fusionado 721 GB/s; GeGLU fusionado 1.280 GB/s; paridad de KV cache 4/4 con mean_logp_diff 1e-5.
- Latencia y throughput end-to-end en RX 7600: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card incluye un gráfico comparativo JjamTong vs SOLAR-10.7B DUS. No hay tabla de datos numéricos extraíble de la información textual.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| JjamTong-10B-v2-1226 | 10,1 B totales / 4,4 B activos | no disponible | Apache 2.0 | Hugging Face (linda1476) |
| SOLAR-10.7B DUS | 10,7 B (comparativa citada) | no disponible | no disponible en la info | citado en gráfico, datos no disponibles |
| Gemma 4 E4B IT (host) | 4 B (columna vertebral) | no disponible | no disponible en la info | google/gemma-4-E4B-it |
| Qwen4-35B-A3B (donante SWE) | 35 B totales / ~3 B activos | no disponible | no disponible en la info | Qwen/Qwen4-35B-A3B |
| Inkling-2-Mini-Base (donante razonamiento) | no disponible | no disponible | no disponible en la info | thinkingmachines/Inkling-2-Mini-Base |

## Limitaciones y advertencias

- Compresión agresiva del modelo original: vocabulario reducido 4× (262.144 → 65.536) y muestreo parcial de expertos (32/256 y 16/128 por capa), lo que provoca pérdidas explícitas de precisión residual, conocimiento de cola y alineación frente a los modelos upstream de precisión completa.
- No supera ni iguala a los modelos originales de los que proviene: el propio autor lo declara; los benchmarks solo se comparan frente a la columna cuantizada y podada (γ=0) del mismo modelo.
- Sesgos: modelo derivado de tres familias (Gemma, Qwen, Inkling) con sesgos heredados no evaluados en la información disponible; entrenamiento adicional con datos sintéticos y RLVR.
- Riesgo de alucinación: no evaluado en la model card; el post-entrenamiento con recompensas verificables (RLVR) no elimina alucinaciones en contextos abiertos.
- Idioma: solo inglés y coreano declarados; rendimiento en otros idiomas (incluido español) no documentado.
- Licencia Apache 2.0 permite uso comercial, pero los modelos donantes tienen sus propias licencias y los pesos heredados pueden quedar sujetos a ellas; el autor no aclara compatibilidad de licencias de cada modelo base.
- Fecha y autoría: repositorio publicado en 2026 por un usuario individual, sin afiliación académica conocida; los autores de benchmarks no son independientes.
- Hardware: los kernels sm_80 son específicos de NVIDIA Ampere; no se documenta compatibilidad PTX en arquitecturas posteriores (Hopper/Blackwell) ni rendimiento en ROCm.
- Contexto: longitud máxima no documentada; el gating por token y KV-shared podrían no escalar a contextos largos (no verificado).
- Advertencia de calidad de datos: el truncamiento de la model card no permite ver todo el contenido del README; algunos claims (mejoras porcentuales) son autoinformados y no replicados por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/linda1476/JjamTong-10B-v2-1226
- Dataset citado: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Base model 1: https://huggingface.co/google/gemma-4-E4B-it
- Base model 2: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base model 3: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Gráfico comparativo: https://huggingface.co/linda1476/JjamTong-10B-v2-1226/blob/main/assets/jjamtong_vs_solar_dus.svg
- README en inglés y coreano: https://huggingface.co/linda1476/JjamTong-10B-v2-1226/blob/main/README.md y README_ko.md
- Código de kernels y servidor (rutas dentro del repo): astra_factory/ptx_v2/tri_strata_ptx_sm80_v2.cu, astra_factory/eval_and_serve/serve_jjamtong_openai.py, colab_grid/tri_strata_ptx_sm80.cu
- Adaptadores: adapters/ckpt_jjamtong_v2_2200.pt y adapters/ckpt_jjamtong_v2_1226.pt (sha256 en la model card)
- Paper, blog o demo independiente: no disponible
