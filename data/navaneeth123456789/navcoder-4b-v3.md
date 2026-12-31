# Navaneeth123456789/NavCoder-4B-v3

## Resumen

NavCoder-4B-v3 (la model card lo denomina NavCoder-4B-Think) es un modelo de 4.022 millones de parametros derivado de `Qwen/Qwen3-4B-Thinking-2507` mediante un refinamiento multietapa con aprendizaje por refuerzo verificado por ejecucion (RLVR) con el algoritmo DAPO. Lo desarrolla el usuario Navaneeth123456789 y esta orientado a generacion de codigo con razonamiento acotado en Python, C++20 (con verificacion ASan/UBSan) y CUDA C++ compilado con `nvcc` para `sm_75`.

El problema que aborda es el agotamiento del presupuesto de tokens en trazas de razonamiento excesivamente largas del modelo base: segun la model card, `Qwen3-4B-Thinking-2507` obtiene 0,378 en HumanEval+ con 2.560 tokens, mientras que NavCoder-4B-v3 lo eleva a 0,829 (+45,1 puntos) comprimiendo las trazas alrededor de un 45 %. Es relevante porque permite razonamiento de codigo de calidad competitiva en un modelo denso de 4B ejecutable en GPUs de consumo.

La ficha corresponde a un fine-tune comunitario con 232 descargas y 2 likes en el momento de la consulta, licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3 (modelo base `Qwen/Qwen3-4B-Thinking-2507`) |
| Parametros totales | 4.022.468.096 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (las evaluaciones se hicieron con limites de presupuesto de generacion de 2.560 a 4.096 tokens nuevos) |
| Tipos de cuantizacion | No disponible (el modelo se entrenó y publicó en FP16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible en los metadatos del Hub; la model card se centra en prompts de codigo en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repositorio 8,1 GB |

## Arquitectura y entrenamiento

Arquitectura transformer densa de 4B parametros heredada de Qwen3-4B-Thinking-2507, con un modo de razonamiento que emite etiquetas think antes de la respuesta final. El autor no documenta cambios estructurales en la red: el trabajo es de post-entrenamiento en FP16 sobre dos NVIDIA Tesla T4 mediante tres etapas secuenciales.

- **Etapa 1 (DAPO RLVR, Python):** verificacion por tests unitarios ejecutados, con moldeado suave de longitud y adaptador rsLoRA de rango `r=32` que posteriormente se fusiona en FP16.
- **Etapa 2 (DAPO RLVR, C++20 y replay de Python):** compilacion y ejecucion verificadas de C++20 de Codeforces con `g++ -std=c++20 -O2 -fsanitize=address,undefined`, mezcladas con replay de Python dificil (`KodCode-Light-RL-10K`).
- **Etapa 3A (SFT, calentamiento CUDA):** ajuste supervisado sobre kernels CUDA concisos (`ModelNew` + `load_inline`) derivados de `SakanaAI/AI-CUDA-Engineer-Archive`, excluyendo las 20 tareas de evaluacion de KernelBench Level-1 por ID y hash de codigo.
- **Etapa 3B (DAPO RLVR, CUDA):** evaluacion de compilacion `nvcc` (`sm_75`) en subprocesos aislados, paridad funcional con `torch.allclose` en tres ensayos aleatorizados y recompensas acotadas de speedup sobre tareas KernelBench L1+L2 compatibles con T4.

## Capacidades

- Generacion de codigo en Python con verificacion por ejecucion de tests unitarios.
- Generacion de C++20 con verificacion bajo AddressSanitizer y UndefinedBehaviorSanitizer.
- Generacion de kernels CUDA C++ compilables con `nvcc` para `sm_75` (Turing) y envoltorios con `load_inline`.
- Razonamiento en modo thinking con presupuesto de tokens acotado, orientado a reducir trazas largas.
- Reparacion iterativa de codigo a partir de errores de compilador (`repair@3` en KernelBench L1).
- Busqueda en tiempo de inferencia sobre ejecuciones (`ExecSearch@4` y `ExecSearch@8`) con reparacion posterior.
- Generacion de texto conversacional (tag `conversational`) y compatibilidad con `text-generation-inference` y endpoints.
- Capacidad multilingue de texto: no documentada en la informacion disponible, mas alla de prompts de codigo en ingles.

## Casos de uso

- **Generacion de funciones Python en entornos con poca VRAM:** con 4B parametros densos y trazas comprimidas, permite obtener pass@1 de 0,878 en HumanEval con 2.560 tokens de presupuesto, adecuado para servidores de inferencia modestos.
- **Sintesis de codigo C++20 seguro:** la verificacion ASan/UBSan durante el entrenamiento lo hace util para generar codigo de sistemas con compilacion y pruebas bajo `g++ -std=c++20 -fsanitize=address,undefined` en tareas competitivas y pequenas utilidades.
- **Prototipado de kernels CUDA para GPUs Turing:** con 9/20 de compilacion `nvcc` single-shot y 11/20 con reparacion de tres turnos en KernelBench L1, sirve como asistente de primer borrador de kernels sobre T4.
- **Agente de reparacion de codigo en CI:** el modelo puede integrarse en un bucle en el que se le devuelve el error de compilacion o la traza de fallo de tests y regenera la solucion; mejora medible de 9/20 a 11/20 en KernelBench L1 con tres intentos.
- **Busqueda en tiempo de inferencia sobre ejecuciones:** combinado con `ExecSearch@8` y reparacion, alcanza 60,0 % en un slice estratificado de LiveCodeBench v6 con presupuesto de 3.584 tokens, util para pipelines en los que se puede ejecutar candidatos contra tests.
- **Asistencia de codigo en editor con presupuesto de latencia:** los 4B permiten inferencia local y los limites de 2.560 a 4.096 tokens nuevos acotan el tiempo por respuesta, lo que reduce el riesgo de bucles de razonamiento.
- **Generacion de soluciones para problemas de programacion competitiva:** entrenado sobre C++20 de Codeforces, con 83,3 % (5/6) de acierto sobre las soluciones compiladas en las 50 tareas no vistas de Stage 2 y el resto truncadas por presupuesto.

## Benchmarks y rendimiento

Resultados publicados por el autor con `max_new_tokens=2560`, `temp=0.6`, `top_p=0.95`, `top_k=20`:

| Etapa | HumanEval pass@1 | HumanEval+ pass@1 | Codeforces C++20 no vistas pass@1 (n=50) | Errores C++20 compilacion / ASan | KernelBench L1 cerrado (n=20) | KernelBench L1 compilacion nvcc | KernelBench L1 correcto |
|---|---|---|---|---|---|---|---|
| Base Qwen3-4B-Thinking-2507 | 0,390 | 0,378 | — | — | — | — | — |
| Etapa 1 (Python DAPO) | 0,854 | 0,823 | 0,080 | 0,100 / 0 | — | — | — |
| Etapa 2 (C++20 + Py DAPO) | 0,854 | 0,817 | 0,100 | 0,120 / 0 | 4/20 | 2/20 | 0/20 |
| Etapa 3A (CUDA SFT) | 0,890 | 0,817 | — | — | 20/20 | — | — |
| Etapa 3B, pass@1 | 0,878 | 0,829 | — | — | 20/20 | 9/20 (45 %) | 1/20 |
| Etapa 3B, repair@3 | 0,878 | 0,829 | — | — | 20/20 | 11/20 (55 %) | 1/20 |

LiveCodeBench v6, slice estratificado propio de 20 Easy / 20 Medium / 20 Hard con topes de 3,5K-4K tokens:

| Modelo y modo | Tamano (total / activo) | Paradigma | LiveCodeBench v6 |
|---|---|---|---|
| Qwen2.5-Coder-14B-Instruct | 14B denso | Single-shot sin thinking | 24,6 % |
| Qwen2.5-Coder-32B-Instruct | 32B denso | Single-shot sin thinking | 27,4 % |
| DeepSeek-V3 | 671B / 37B MoE | Single-shot sin thinking | 27,2 % |
| GPT-4o (ago 2024) | Propietario | Single-shot sin thinking | 29,5 % |
| Qwen3-Coder-30B-A3B-Instruct | 30,5B / 3,3B MoE | Single-shot sin thinking | 36,0 % |
| Qwen3-235B-A22B-Instruct-2507 | 235B / 22B MoE | Single-shot sin thinking | 51,8 % |
| Qwen3-Coder-480B-A35B-Instruct | 480B / 35B MoE | Single-shot sin thinking | 53,9 % |
| Qwen3-4B-Thinking-2507 | 4B denso | Single-shot con thinking, tope 32K | 55,2 % |
| Claude Opus 4 (thinking) | Propietario | Single-shot con thinking | 56,6 % |
| o3-mini (high) | Propietario | Single-shot con thinking | 67,4 % |
| DeepSeek-R1 (may 2025) | 671B / 37B MoE | Single-shot con thinking | 73,1 % |
| Qwen3-235B-A22B-Thinking-2507 | 235B / 22B MoE | Single-shot con thinking | 74,1 % |
| NavCoder-4B-Think pass@1 @4096 | 4B denso | Presupuesto acotado | 43,3 % (95 % E / 30 % M / 5 % H) |
| NavCoder-4B-Think ExecSearch@4 + repair | 4B denso | Busqueda en tiempo de test @4096 | 56,7 % (95 % E / 60 % M / 15 % H) |
| NavCoder-4B-Think ExecSearch@8 + repair | 4B denso | Busqueda en tiempo de test @3584 | 60,0 % (100 % E / 70 % M / 10 % H) |

C++20 ASan/UBSan (`g++ -std=c++20 -O1 -fsanitize=address,undefined`): 40,0 % single-shot pass@1 y 43,3 % con `ExecSearch@4` + repair sobre `test6.jsonl` (n=30, @4096); 100,0 % de compilacion y 61,1 % de acierto en tareas competitivas disjuntas (n=54).

## Requisitos de hardware

- **VRAM para inferencia:** no disponible de forma explicita en la informacion proporcionada. Con 4.022 millones de parametros, la carga en FP16 ronda los 8 GB de pesos; el repositorio ocupa 8,1 GB en safetensors.
- **GPU recomendadas por el autor:** NVIDIA Tesla T4 (14,56 GiB de VRAM util), usadas para el entrenamiento y la evaluacion. Para CUDA, el objetivo de compilacion es `sm_75`.
- **Compatibilidad con GPU de consumo:** cabe en GPUs de consumo con 8 GB o mas en FP16 por tamano de pesos; no hay datos oficiales de cuantizacion a 4 o 8 bits para confirmar requisitos menores.
- **Opciones de despliegue:** la model card incluye un quickstart de `transformers` con `AutoModelForCausalLM` y `AutoTokenizer`; los tags del Hub declaran compatibilidad con `text-generation-inference` y endpoints. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- **Latencia y throughput:** no disponibles.
- **Limite hardware documentado:** en KernelBench L1, 4 de 20 tareas (#21 Sigmoid 12 GiB, #26 GELU 12 GiB, #36 RMSNorm 14 GiB, #91 Cumsum 8 GiB) compilan pero agotan los 14,56 GiB de una T4 por asignacion de tensores de referencia y candidatos.

## Comparativa con modelos similares

| Modelo | Parametros | Thinking | LiveCodeBench v6 | Licencia | Notas |
|---|---|---|---|---|---|
| NavCoder-4B-Think | 4B denso | Si, presupuesto 2,5K-4K | 43,3 % pass@1; 60,0 % con ExecSearch@8 + repair | Apache 2.0 | Fine-tune RLVR verificado por ejecucion en Python, C++20 y CUDA |
| Qwen3-4B-Thinking-2507 | 4B denso | Si, tope 32K | 55,2 % | Apache 2.0 | Modelo base; HumanEval+ 0,378 a 2.560 tokens frente a 0,829 de NavCoder |
| Qwen3-Coder-30B-A3B-Instruct | 30,5B / 3,3B MoE | No (single-shot) | 36,0 % | Apache 2.0 | Requiere mas recursos, sin verificacion C++20/CUDA documentada |
| Qwen2.5-Coder-14B-Instruct | 14B denso | No | 24,6 % | Apache 2.0 | Generacion de codigo sin razonamiento explicito |

La comparativa entre LiveCodeBench de NavCoder y la del base Qwen3-4B-Thinking-2507 no es directamente homogenea: la del base corresponde al split completo con tope de 32K, mientras que la de NavCoder se calcula sobre un slice estratificado de 60 tareas con topes de 3,5K-4K tokens, segun indica el propio autor.

## Limitaciones y advertencias

- **Trazas truncadas en C++20:** de 50 problemas no vistos de Codeforces, 43 quedaron sin cerrar la etiqueta think a 2.560 tokens; solo 6 compilaron y 5 de esas 6 pasaron todos los tests ocultos.
- **Correccion CUDA baja en un solo intento:** 1/20 tareas KernelBench L1 funcionalmente correctas; las convoluciones CUDA 2D/3D complejas siguen siendo un punto debil del modelo.
- **Presupuesto de contexto efectivo reducido:** las evaluaciones se realizan con 2.560 a 4.096 tokens nuevos; no hay datos de rendimiento con ventanas largas, por lo que el comportamiento en contexto extenso es incierto.
- **Base de conocimiento poco ajustada a idiomas:** los idiomas soportados no se declaran en los metadatos; el entrenamiento se hizo con pruebas y prompts de codigo, mayoritariamente en ingles.
- **Riesgo de alucinacion:** inherente a los modelos de codigo de razonamiento; la verificacion por ejecucion reduce parte del problema pero no garantiza correccion fuera de los dominios cubiertos (Python, C++20, CUDA).
- **Modelo comunitario de bajo uso:** 232 descargas y 2 likes; no hay evaluacion independiente ni auditoria de la mezcla de datos de entrenamiento.
- **Restricciones de licencia:** Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets empleados (`SakanaAI/AI-CUDA-Engineer-Archive`, `KodCode-Light-RL-10K`, problemas de Codeforces) antes de desplegarlo en produccion.
- **Sesgos:** no se han documentado sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navaneeth123456789/NavCoder-4B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Dataset CUDA usado en SFT: https://huggingface.co/datasets/SakanaAI/AI-CUDA-Engineer-Archive
- Paper de DAPO: no disponible en la informacion proporcionada
- Repositorio de codigo, blog o demo: no disponible en la informacion proporcionada
