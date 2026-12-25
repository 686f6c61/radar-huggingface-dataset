# Navaneeth123456789/NavCoder-4B-v3

## Resumen

NavCoder-4B-v3 es un ajuste fino (fine-tuning) de Qwen/Qwen3-4B-Thinking-2507 desarrollado por el usuario Navaneeth123456789, orientado a generacion y razonamiento de codigo en Python, C++20 y CUDA C++. El modelo aborda un problema concreto del modelo base: el gasto excesivo de tokens dentro de las etiquetas think, que agota los presupuestos de inferencia en GPU de consumo (0,378 en HumanEval+ con 2.560 tokens en el base).

El autor aplica un refinamiento multi-etapa con RLVR (aprendizaje por refuerzo con recompensas verificables) mediante el algoritmo DAPO, entrenando en dos NVIDIA Tesla T4 en precision FP16. El resultado es una compresion del ~45 % de las trazas de razonamiento, una mejora de HumanEval+ @2560 de 0,378 a 0,829 y un aumento en la tasa de compilacion con nvcc de 2/20 a 9/20 (11/20 con reparacion en 3 turnos) en tareas KernelBench Nivel 1.

El modelo tiene 4.022.468.096 parametros (~4 B), se distribuye en formato safetensors, es compatible con transformers y TGI, y se publica bajo licencia Apache 2.0. Su interes actual radica en que demuestra que un modelo de 4 B puede competir en generacion de codigo verificado con presupuestos de 2.560 tokens, algo relevante para despliegues en una sola GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3-4B-Thinking-2507 (detalles internos de capas no disponibles) |
| Parametros totales | 4.022.468.096 (~4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no se documentan cuantizaciones oficiales; los pesos se publican en FP16 (safetensors) y son compatibles con cuantizacion posterior via llama.cpp/GGUF o AWQ/GPTQ no verificadas |
| Idiomas soportados | no disponibles (la model card no declara idiomas; el entrenamiento se centra en codigo y prompts en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tamano del repo 16,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Thinking-2507, un transformer denso de ~4 B con modo de razonamiento (etiquetas think). El ajuste se realiza en tres etapas secuenciales en FP16 sobre dos Tesla T4:

1. **Etapa 1 — compresion de razonamiento en Python (DAPO RLVR):** recompensas basadas en tests unitarios de ejecucion real con moldeado suave de longitud, usando rsLoRA con r=32 y posterior fusion en FP16. El objetivo es reducir la verbosidad de las trazas sin perder correctitud.
2. **Etapa 2 — C++20 y replay de Python (DAPO RLVR):** verificacion de compilacion y ejecucion con `g++ -std=c++20 -O2 -fsanitize=address,undefined` sobre problemas de Codeforces, mezclado con replay de Python sobre KodCode-Light-RL-10K para evitar olvido catastrofico.
3. **Etapa 3A — SFT de arranque en CUDA sin fuga de datos:** kernels CUDA concisos con `ModelNew` y `load_inline` derivados de SakanaAI/AI-CUDA-Engineer-Archive, excluyendo estrictamente las 20 tareas held-out de KernelBench L1 por ID y hash normalizado de codigo.
4. **Etapa 3B — RLVR de compilacion y speedup en CUDA:** evaluacion aislada con `nvcc` (`sm_75`) en subproceso, paridad `torch.allclose` con 3 ensayos aleatorizados y recompensas acotadas de speedup sobre tareas KernelBench L1+L2 seguras para T4.

Innovaciones destacables: el ciclo de refuerzo verificado por ejecucion (tests, compilador, ASan/UBSan, nvcc) y el control de longitud del razonamiento, que reduce el consumo de tokens sin sacrificar precision.

## Capacidades

- Generacion de codigo en Python, C++20 y CUDA C++ (objetivo `nvcc sm_75`).
- Razonamiento multi-paso explícito mediante etiquetas think, con trazas comprimidas (~45 % mas cortas que el base).
- Verificacion implicita de compilacion y saneamiento: los datos de entrenamiento provienen de compilacion real y ejecucion con ASan/UBSan.
- Reparacion iterativa de codigo CUDA: en 3 turnos de reparacion con compilador, la tasa de compilacion pasa de 9/20 a 11/20.
- Soporte de conversacion multi-turno (pipeline `text-generation`, formato de chat de Qwen3 via `apply_chat_template`).
- Generacion de tests unitarios y soluciones a problemas de programacion competitiva (Codeforces).
- Compatible con text-generation-inference y endpoints compatibles; integrable en transformers con `AutoModelForCausalLM`.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Generacion de codigo Python con tests unitarios: el modelo produce soluciones que se validan automaticamente; en HumanEval+ alcanza 0,829 con 2.560 tokens, util en pipelines de generacion y verificacion continua.
- Sistemas en C++20 con requisitos de seguridad de memoria: al entrenarse con ASan/UBSan, es adecuado para generar codigo que se compila con `-fsanitize=address,undefined` en checks de CI.
- Escritura de kernels CUDA basicos para GPUs Turing (sm_75): util para prototipado rapido de operaciones (activaciones, normalizaciones, reducciones) con compilacion verificada en 9/20 tareas KernelBench L1.
- Asistente de programacion competitiva: genera soluciones C++20 para problemas estilo Codeforces; el 83,3 % de las soluciones compiladas en la evaluacion pasaron todos los tests ocultos.
- Despliegue en GPU de consumo: con 4 B de parametros en FP16 (~8 GB de pesos) cabe en tarjetas como RTX 4090 o Tesla T4 (16 GB), lo que permite servir asistencia de codigo en local.
- Iteracion con reparacion de errores del compilador: el modelo puede encadenarse en un bucle generate-compile-repair aprovechando la mejora de 9/20 a 11/20 con 3 turnos documentada por el autor.
- Investigacion en RLVR/DAPO: replicar o extender el pipeline de recompensas verificables por ejecucion para otros lenguajes o dominios.

## Benchmarks y rendimiento

Resultados publicados por el autor (`max_new_tokens=2560`, `temp=0.6`, `top_p=0.95`, `top_k=20`):

| Etapa | HumanEval pass@1 | HumanEval+ pass@1 | Codeforces C++20 pass@1 (n=50) | KernelBench L1 compila con nvcc | KernelBench L1 correcto |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Base Qwen3-4B-Thinking-2507 | 0,390 | 0,378 | no disponible | no disponible | no disponible |
| Etapa 1 (Python DAPO) | 0,854 | 0,823 | 0,080 | no disponible | no disponible |
| Etapa 2 (C++20 + Python DAPO) | 0,854 | 0,817 | 0,100 | 2/20 | 0/20 |
| Etapa 3A (CUDA SFT) | 0,890 | 0,817 | no disponible | no disponible | no disponible |
| Stage 3B (NavCoder-4B-v3, pass@1) | **0,878** | **0,829** | no disponible | **9/20 (45 %)** | **1/20** |
| Stage 3B (NavCoder-4B-v3, repair@3) | **0,878** | **0,829** | no disponible | **11/20 (55 %)** | **1/20** |

Nota adicional del autor: en C++20, el 83,3 % (5/6) de las soluciones compiladas de la Etapa 2 superaron todos los tests ocultos con 0 violaciones ASan/UBSan; los fallos restantes fueron truncamientos por presupuesto (43/50 sin cerrar la etiqueta think a 2.560 tokens).

## Requisitos de hardware

- **VRAM estimada (inferencia FP16):** ~8 GB solo para pesos, mas cache KV y buffers; en la practica requiere ~10-12 GB con presupuestos de 2.560 tokens.
- **GPU recomendadas:** NVIDIA Tesla T4 (16 GB), RTX 4090 (24 GB), A100 (40/80 GB), H100. El autor entreno y evaluo en dos Tesla T4.
- **Cabe en GPU de consumo:** si, en RTX 4090/3090 con FP16; con cuantizacion a 8 bits o 4 bits (no documentada oficialmente) cabria en tarjetas de 8-12 GB.
- **Opciones de despliegue:** transformers, text-generation-inference y endpoints compatibles; llama.cpp/Ollama/vLLM no estan documentados en la model card (compatibilidad probable en vLLM al derivar de Qwen3, pero no verificada).
- **Latencia y throughput:** no disponibles. El entrenamiento y las evaluaciones se hicieron con 2.560 tokens maximos por muestra, lo que sugiere generaciones de duracion acotada.
- **Restriccion de VRAM en CUDA:** 4 tareas KernelBench L1 (Sigmoid 12 GiB, GELU 12 GiB, RMSNorm 14 GiB, Cumsum 8 GiB) compilan pero provocan OOM en T4 de 14,56 GiB al evaluar las referencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ pass@1 | Licencia | Disponibilidad |
| :--- | :---: | :---: | :---: | :---: | :--- |
| NavCoder-4B-v3 | 4,0 B | no disponible | 0,829 (@2560) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Thinking-2507 (base) | 4,0 B | no disponible en la informacion | 0,378 (@2560) | Apache 2.0 | Hugging Face (oficial) |
| Modelos de 7 B orientados a codigo (p. ej. Qwen-Coder 7B) | 7 B | no disponible en la informacion | no disponible | no disponible | no disponible |

La comparativa disponible se limita al modelo base; no se han documentado en la informacion proporcionada otros modelos de 4 B con los que comparar directamente en C++20 o CUDA.

## Limitaciones y advertencias

- **Alucinacion y correctness de CUDA:** solo 1/20 tareas KernelBench L1 son correctas tras compilar; la correccion funcional en convoluciones 2D/3D CUDA es un area abierta segun el autor.
- **Truncamiento por presupuesto:** el 86 % (43/50) de las soluciones C++20 en Codeforces no cerraban la etiqueta think a 2.560 tokens, lo que induce fallos por longitud y no por incorrectitud.
- **Sesgos:** no se documentan evaluaciones de sesgo, toxicidad o seguridad; el entrenamiento se centra en codigo y problemas de programacion.
- **Idiomas:** sin declaracion de idiomas soportados; los prompts y datasets son predominantemente en ingles, por lo que el rendimiento en castellano no esta validado.
- **Contexto:** la longitud de contexto no esta documentada en la model card, por lo que no se debe asumir la del modelo base.
- **Licencia:** Apache 2.0 permite uso comercial, pero la procedencia de los datasets (Codeforces, KodCode, SakanaAI/AI-CUDA-Engineer-Archive) no se detalla en cuanto a restricciones heredadas; conviene revisar antes de produccion.
- **Reproducibilidad:** no se publican hiperparametros, semillas ni scripts de entrenamiento; las cifras son solo las reportadas por el autor.
- **Tamano del repo (16,1 GB)** para un modelo de 4 B en FP16 (~8 GB de pesos) indica artefactos adicionales o checkpoints; la procedencia de ese exceso no se especifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navaneeth123456789/NavCoder-4B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Dataset de replay usado en el entrenamiento: KodCode-Light-RL-10K (referencia en la model card)
- Dataset de kernels CUDA: SakanaAI/AI-CUDA-Engineer-Archive (referencia en la model card)
- Paper y repositorio oficiales: no disponibles en la informacion proporcionada
