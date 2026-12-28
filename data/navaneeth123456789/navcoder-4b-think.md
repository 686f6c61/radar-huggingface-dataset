# Navaneeth123456789/NavCoder-4B-Think

## Resumen
NavCoder-4B-Think es un ajuste fino de Qwen/Qwen3-4B-Thinking-2507 publicado por Navaneeth123456789, orientado a generacion y razonamiento de codigo en Python, C++20 y CUDA C++. Se ha entrenado mediante RLVR con DAPO en tres etapas sobre FP16, con verificacion de ejecucion real de tests, compilacion con ASan/UBSan y grading con `nvcc` (`sm_75`) en GPU NVIDIA Tesla T4.

El objetivo principal es reducir las trazas de razonamiento (etiquetas think) del modelo base, que en presupuestos de consumo de 2.560 tokens agotaba el limite sin cerrar el bloque de razonamiento. Segun la model card, la compresion ronda el 45% y HumanEval+ a 2.560 tokens sube de 0,378 a 0,829, ademas de anadir entrenamiento verificado de C++20 y kernels CUDA con compilacion `nvcc`.

Con 4.022.468.096 parametros y pesos FP16 en formato safetensors (repo de 8,1 GB), es relevante para desarrolladores que necesitan un modelo de codigo de 4B ejecutable en GPUs de consumo o en T4 con latencia controlada, bajo licencia Apache 2.0. La longitud de contexto no esta indicada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Thinking-2507; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3-4B-Thinking-2507` y conserva su backbone transformer de 4B parametros. El ajuste se realiza en FP16 con tres etapas secuenciales entrenadas en dos NVIDIA Tesla T4:

1. **Etapa 1 (DAPO RLVR de Python):** recompensas verificadas por ejecucion de tests unitarios con shaping suave de longitud (`r=32` con rsLoRA, posteriormente fusionado en FP16).
2. **Etapa 2 (DAPO RLVR de C++20 + replay de Python):** problemas de Codeforces cuyo codigo se compila y ejecuta con `g++ -std=c++20 -O2 -fsanitize=address,undefined`, mezclados con replay de Python (`KodCode-Light-RL-10K`).
3. **Etapa 3A (SFT de warm-start CUDA):** kernels CUDA concisos con `ModelNew` + `load_inline` extraidos de `SakanaAI/AI-CUDA-Engineer-Archive`, excluyendo por ID y hash normalizado las 20 tareas de KernelBench Level-1 usadas como evaluacion.
4. **Etapa 3B (DAPO RLVR con `nvcc`):** grading en subproceso aislado con `nvcc` (`sm_75`), paridad con `torch.allclose` sobre 3 ensayos aleatorizados y recompensas de speedup acotadas sobre tareas KernelBench L1+L2 compatibles con T4.

No se dispone de datos sobre volumen total de tokens de entrenamiento, composicion completa del dataset ni uso de RLHF/DPO adicional.

## Capacidades
- Generacion de codigo en Python, C++20 y CUDA C++.
- Razonamiento comprimido dentro de etiquetas think, orientado a reducir consumo de tokens en comparacion con el modelo base.
- Verificacion de buenas practicas de C++20: compilacion limpia y ausencia de errores/diagnosticos de AddressSanitizer y UndefinedBehaviorSanitizer.
- Generacion de kernels CUDA con `load_inline` y API estilo `ModelNew`, compilables con `nvcc` `sm_75`.
- Conversacion multi-turno (pipeline `text-generation`, constructor chat con `apply_chat_template`).
- Reparacion iterativa de codigo a partir de errores de compilador (`repair@3` y 2-turn compiler repair documentados).
- Compatible con text-generation-inference y endpoints.
- Tool calling, agentes y capacidades multimodales: no disponible en la informacion proporcionada.

## Casos de uso
- **Asistente de programacion en Python para entornos con presupuesto de tokens limitado:** con `max_new_tokens=2560` alcanza 0,829 en HumanEval+, por lo que resulta adecuado para autocompletado y resolucion de problemas unitarios en IDE o CI sin agotar el presupuesto de razonamiento.
- **Generacion de codigo C++20 para sistemas con requisitos de seguridad de memoria:** el entrenamiento con ASan/UBSan y la tasa de compilacion limpia en tareas de Codeforces permiten usarlo para borradores de codigo y pruebas unitarias en proyectos con foco en sanidad de memoria.
- **Escritura y ajuste de kernels CUDA sencillos:** soporta la generacion de kernels con `load_inline` y compila con `nvcc` en `sm_75`; util como acelerador de prototipado en T4.
- **Reparacion automatica de errores de compilacion:** los resultados de `repair@3` (11/20 frente a 9/20 sin reparacion en KernelBench L1) y de 2-turn compiler repair en LiveCodeBench lo hacen util en bucles de feedback del compilador integrados en agentes.
- **Resolucion de problemas competitivos de programacion en C++20:** con estrategia `ExecSearch@8` + reparacion alcanzo 61,1% de acierto en tareas competitivas disjuntas, aplicable a plataformas de evaluacion o entrenamiento.
- **Generacion de pruebas unitarias y validacion de fragmentos de codigo:** las etapas de RLVR se apoyan en tests de ejecucion, lo que resulta apropiado para generar tests verificables en Python.
- **Pipelines de CI/CD con evaluacion de codigo generado:** su soporte en transformers y TGI permite desplegarlo como endpoint y ejecutar los programas generados en entornos con `g++`/`nvcc` y sanitizers.

## Benchmarks y rendimiento
Resultados publicados en la model card con `max_new_tokens=2560`, `temperature=0.6`, `top_p=0.95`, `top_k=20`:

| Modelo / etapa | HumanEval | HumanEval+ | Codeforces C++20 unseen | KernelBench L1 correct | KernelBench L1 nvcc compile |
|---|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (base) | 0,390 | 0,378 | no disponible | no disponible | no disponible |
| NavCoder-4B-Think (Stage 3B) | 0,878 | 0,829 | no disponible en la tabla final | 1/20 | 9/20 (11/20 con repair@3) |

LiveCodeBench v6 held-out (`n=60`, `max_new_tokens=3584`):

| Configuracion | Overall | Easy | Medium | Hard |
|---|---|---|---|---|
| Single-shot pass@1 | 43,3% (26/60) | 90,0% | 35,0% | 5,0% |
| ExecSearch@8 | 58,3% (35/60) | no disponible | no disponible | no disponible |
| ExecSearch@8 + 2-turn compiler repair | 60,0% (36/60) | 100,0% | 70,0% | 10,0% |

C++20 competitivo disjunto (`n=54`, `g++ -std=c++20 -O2 -fsanitize=address,undefined`): tasa de compilacion del 100,0% y 61,1% de acierto con ExecSearch + repair (44,4% single-shot). En Codeforces C++20 unseen (`n=50`) la etapa 2 logro 0,100 pass@1 con 0 errores ASan/UBSan en soluciones compiladas, con 43/50 truncadas a 2.560 tokens.

## Requisitos de hardware
- **VRAM de inferencia:** pesos FP16 de 4.022.468.096 parametros, repo de 8,1 GB; el autor entreno en dos NVIDIA Tesla T4 (14,56 GiB).
- **GPU recomendadas:** NVIDIA Tesla T4, RTX 4090, A100 y H100; en T4, las tareas KernelBench L1 #21 Sigmoid (12 GiB), #26 GELU (12 GiB), #36 RMSNorm (14 GiB) y #91 Cumsum (8 GiB) provocaron OOM fisico de T4 durante la evaluacion.
- **Cabe en GPU de consumo:** si, en tarjetas con al menos 10-12 GB de VRAM en FP16 (no disponible informe especifico por cuantizacion al no publicarse variantes).
- **Opciones de despliegue:** transformers (con `device_map="auto"`), text-generation-inference y endpoints compatibles; llama.cpp, Ollama o vLLM no estan confirmados en la informacion.
- **Latencia y throughput:** no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ @2560 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NavCoder-4B-Think | ~4B | no disponible | 0,829 | Apache 2.0 | Hugging Face (transformers) |
| Qwen3-4B-Thinking-2507 | ~4B | no disponible | 0,378 | Apache 2.0 (modelo base) | Hugging Face (transformers) |

No se proporcionan datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias
- En KernelBench L1 la precision funcional single-shot es muy baja (1/20); la compilacion `nvcc` fue 9/20 (11/20 con repair@3), por lo que no conviene confiar en el como generador autocontenido de kernels CUDA complejos.
- Las convoluciones CUDA 2D/3D complejas permanecen sin resolver satisfactoriamente y se senalan como trabajo futuro.
- En Codeforces C++20, 43/50 tareas quedaron truncadas a 2.560 tokens, lo que indica riesgo de agotar presupuesto en problemas largos.
- Los benchmarks se han medido en el propio model card sin validacion externa; descargas y likes son bajos (122 descargas, 2 likes), lo que limita la evidencia independiente.
- No se documentan sesgos, idiomas ni comportamiento fuera de codigo; no se especifica contexto maximo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es Qwen3-4B-Thinking-2507 y conviene verificar terminos del autor original.
- No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ), por lo que el despliegue es en FP16.

## Enlaces
- Hugging Face: https://huggingface.co/Navaneeth123456789/NavCoder-4B-Think
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Dataset de replay: https://huggingface.co/datasets/KodCode/KodCode-Light-RL-10K (segun referencia de la model card)
- Dataset CUDA SFT: https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive (segun referencia de la model card)
