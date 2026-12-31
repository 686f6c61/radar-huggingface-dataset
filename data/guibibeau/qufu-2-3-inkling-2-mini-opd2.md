# guibibeau/QuFu-2.3-Inkling-2-Mini-OPD2

## Resumen

QuFu-2.3-Inkling-2-Mini-OPD2 es un adaptador LoRA (formato PEFT) publicado por Guillaume Bibeau-Laviolette (`@guibibeau`) sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de tipo mixto de expertos (MoE) con 26.4B parametros totales y 3.4B activos. El adaptador se entrena mediante destilacion por politica en linea (OPD, on-policy distillation) usando como profesor `thinkingmachines/Inkling-2-Small` (594B totales / 17B activos, TeacherGRPO v3) y un corpus de 4,046 episodios verificados por ejecucion (23.78M tokens) en seis dominios, con enfasis en razonamiento y finanzas cuantitativas (Rust, CLMM, MTX 17.0.0).

El repositorio no contiene un modelo completo, sino un adaptador de rango 64 (`r=64, alpha=32`, bfloat16) pensado para servir junto al base en Blackwell con cuantizacion NVFP4/MXFP8 y soporte de CUDA graphs. La relevancia practica del trabajo esta en dos aportaciones: (1) un adaptador de 26.4B que, segun el autor, alcanza un 93.25% de Pass@4 y un 98.02% de Compile@1 en un benchmark interno de 252 tareas, frente al 51.98% y 45.63% del modelo base; y (2) una tecnica de fusion ("scale-separated residual NVFP4+MXFP8 MoE LoRA") que resuelve un problema reportado de anulacion de pesos bajo fusion ingenua en NVFP4 (coseno 0.0002 -> 0.9926).

Es un artefacto de investigacion experimental con 79 descargas y 2 likes en el momento de redactar esta ficha, con una tarjeta de modelo muy detallada y un informe PDF de nueve paginas, pero sin validacion independiente publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) de rango 64 sobre modelo base MoE de tipo transformer (`thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | 26.4B (modelo base); el adaptador LoRA no reporta su recuento propio en la informacion disponible |
| Parametros activos | 3.4B (modelo base, MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No disponible como lista formal; la tarjeta menciona despliegue con NVFP4 y MXFP8 en Blackwell, y fusion en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT + safetensors (repositorio de 4.4 GB, incluye componentes bfloat16 y scripts) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base MoE de 26.4B parametros totales y 3.4B activos. El entrenamiento es una destilacion on-policy (OPD) en dos rondas ("OPD²") desde el profesor `Inkling-2-Small` (594B totales / 17B activos, TeacherGRPO v3), sobre el corpus `guiibibeau/inkling-2-frontier-k20-distill-v2`: 4,046 episodios con `K=20` y dos turnos CEGIS, verificados mediante ejecucion, que suman 23.78M tokens en seis dominios. La tarjeta indica un gasto de 903.29 USD en 1,538,532,145 tokens dentro de un programa de investigacion abierta de Tinker.

El repositorio empaqueta tres artefactos distintos: el PEFT raiz `qufu23_r64_s3` (r=64, alpha=32, bfloat16), dos componentes hermanos en `tri_soup_components/` (`qufu23_r64_w060_s1` y `qufu22_r64_tv3_s1`) que combinados con pesos 0.34/0.33/0.33 forman `QuFu-2.3-TriSoup` con rango efectivo R=192, y un conjunto de scripts en `scripts/` para la tecnica de LoRA MoE con residual separado por escala en NVFP4+MXFP8. Segun el autor, esa tecnica corrige la perdida de alineacion de pesos que aparece al fusionar de forma ingenua un LoRA en NVFP4 (coseno 0.0002 a 0.9926, razon de norma 0.9954) y habilita decodificacion especulativa ("DSpark") y CUDA graphs. No se documentan en la informacion disponible datos de RLHF o DPO adicionales al proceso de destilacion del profesor.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con un modo de esfuerzo ("effort") configurable (la tarjeta cita valores 0.6 y 0.9 en benchmark).
- Razonamiento matematico: la tarjeta reporta resultados en AIME 2025 (n=30), no es una capacidad verificada de forma independiente.
- Generacion y compilacion de codigo, con foco declarado en Rust (CLMM) y en codigo de GPU (KernelBench-Verified L3, SM120, Triton/CUDA).
- Razonamiento en dominios de finanzas cuantitativas (benchmark MTX 17.0.0, tarea `market-making-cbrs`).
- Episodios CEGIS de varios turnos (dos turnos documentados) y verificacion por ejecucion dentro del bucle de destilacion.
- Compresion de cadena de pensamiento: la tarjeta reporta reducciones del 45.7% al 64.4% en tokens de CoT frente al base en varias tareas.
- Etiquetas think: la informacion disponible no detalla su manejo explicito.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de vision o audio: no disponibles (modelo de texto, `pipeline_tag: text-generation`).
- Idiomas: no disponible.

## Casos de uso

- Razonamiento financiero cuantitativo en backtesting y simulacion de mercado: el adaptador esta entrenado especificamente con datos de MTX 17.0.0 y Rust; segun la tarjeta, la variante TriSoup mejora la tarea `market-making-cbrs` en 29.3 puntos (hasta 70.76) sin vulnerar reglas de mercado.
- Generacion de codigo Rust de baja latencia: el foco en "Rust CLMM" sugiere utilidad en contratos y simuladores de liquidez concentrada; el autor reporta un 97.2% en la tarea CLMM interna.
- Generacion de kernels Triton/CUDA con verificacion de compilacion: en KernelBench-Verified L3 la tarjeta reporta 98% de compilacion (49/50). Debe usarse con cautela porque la correccion numerica estricta baja al 34%.
- Razonamiento matematico de competicion en modo de esfuerzo alto: con effort 0.9 se reporta 25/30 en AIME 2025 frente a 21/30 del base, util en pipelines de evaluacion donde importa la coexistencia de acierto y coste en tokens.
- Agente de resolucion de incidentes ciberseguridad en dos turnos: la tarjeta reporta 78.3% de p@2 en el conjunto Held-Out Cyber (n=60), frente a 61.7% del base.
- Asistencia a tareas de ingenieria de software en dos turnos: el conjunto Held-Out SWE (n=84) pasa de 56.0% a 65.5% de p@2 frente al base, lo que lo hace candidato para iteraciones de correcion de parches con contexto de ejecucion.
- Servicio de inferencia en una sola GPU Blackwell de 96 GB (RTX PRO 6000) con cuantizacion NVFP4/MXFP8 y soporte de CUDA graphs: el autor reporta latencias p50 entre 218.2 y 248.9 ms en configuracion local, lo que encaja en escenarios de baja concurrencia y baja latencia.

## Benchmarks y rendimiento

Resultados reportados por el autor en su benchmark interno de 252 tareas sin solapamiento con el entrenamiento:

| Modelo | Parametros | Pass@1 | Pass@4 | CEGIS-3 | Compile@1 | Tokens medios |
|---|---|---|---|---|---|---|
| Base Inkling-2-Mini | 26.4B | 40.87% | 51.98% | 41.67% | 45.63% | 9,071 |
| OPD² v1 (r=32) | 26.4B | 56.75% | 83.33% | 62.30% | 75.00% | 6,312 |
| QuFu-2 (r=32) | 26.4B | 63.10% | 88.89% | 69.84% | 88.89% | 5,382 |
| qufu22_r64_tv3_s1 | 26.4B | 75.79% | 92.86% | 82.54% | 95.24% | 4,733 |
| qufu23_r64_w060_s1 | 26.4B | 75.40% | 93.25% | 82.14% | 93.65% | 4,585 |
| **qufu23_r64_s3 (raiz)** | 26.4B | 73.81% | 93.25% | 81.35% | 98.02% | 4,313 |
| QuFu-2.3-TriSoup | 26.4B | 72.22% | 94.44% | 85.32% | 93.25% | 4,619 |
| TeacherGRPO v3 (referencia) | 594B | 81.75% | 96.43% | 86.51% | 99.21% | 4,310 |

Resultados en benchmarks generales no vistos y con solapamiento nulo declarado:

| Benchmark | Base 26.4B | QuFu-2 | QuFu-2.3-TriSoup |
|---|---|---|---|
| AIME 2025 (n=30, effort 0.9) | 70.0% | 73.3% | 83.3% |
| Held-Out Cyber (n=60, p@1 / p@2) | 50.0% / 61.7% | 58.3% / 70.0% | 56.7% / 78.3% |
| Held-Out SWE (n=84, p@1 / p@2) | 45.2% / 56.0% | 45.2% / 57.1% | 50.0% / 65.5% |
| LiveCodeBench v6 (n=175) | 53.7% | 58.3% | 52.6% |
| KernelBench-Verified L3 (n=50) | 76% comp / 58% corr | 88% / 50% | 98% comp / 34% corr / geomean 0.780x |
| Zero-Shot MTX 17.0.0 (5 tareas) | 33.17 | 30.71 | 32.14 |

Advertencia: todos los resultados proceden de la tarjeta del autor y de su propio informe; no hay verificacion externa ni evaluaciones en MMLU o HumanEval en la informacion disponible.

## Requisitos de hardware

- Inferencia en bfloat16 con el base de 26.4B: el repositorio pesa 4.4 GB (solo adaptador y scripts); cargar el base completo exige memoria sustancialmente mayor. No se indica la VRAM exacta en la documentacion.
- Despliegue cuantizado: la tarjeta valida NVFP4 + MXFP8 sobre una RTX PRO 6000 Blackwell de 96 GB, con compatibilidad de CUDA graphs y decodificacion especulativa.
- Latencias reportadas en esa configuracion: p50 entre 218.2 y 248.9 ms.
- No hay datos de despliegue en GPUs consumer (RTX 4090, 3090) ni de VRAM minima; no disponible.
- Opciones de despliegue: no se listan vLLM, llama.cpp, Ollama ni TGI. El repositorio aporta scripts propios de fusion e inferencia para Blackwell y formato PEFT/safetensors.
- Como alternativas genericas, un adaptador PEFT requiere cargar el modelo base con una pila compatible (transformers + peft) o fusionarlo previamente; la informacion disponible no documenta soporte de GGUF.

## Comparativa con modelos similares

| Modelo | Parametros (total / activo) | Pass@4 interno | Compile@1 interno | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Base Inkling-2-Mini | 26.4B / 3.4B | 51.98% | 45.63% | no disponible | no disponible | HF |
| QuFu-2.3-Inkling-2-Mini-OPD2 (raiz + TriSoup) | 26.4B / 3.4B (adaptador r=64) | 93.25%–94.44% | 93.25%–98.02% | no disponible | Apache 2.0 | HF |
| Inkling-2-Small (profesor) | 594B / 17B | 96.43% | 99.21% | no disponible | no disponible | HF |
| Alternativas de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la familia Inkling, ya que la informacion disponible no describe modelos de terceros comparables en tamano o tarea.

## Limitaciones y advertencias

- Es un adaptador experimental de un autor individual con 79 descargas y 2 likes; no hay eval externa ni diversidad de replicaciones.
- Los benchmarks son propietarios del autor (N=252, seis dominios, 4,046 episodios de destilacion); pueden presentar sesgo de seleccion y no equivalen a evaluaciones publicas como MMLU, HumanEval o GSM8K, que no se reportan.
- El autor declara explicitamente un compromiso de compresion de CoT: la correccion numerica estricta en KernelBench-Verified L3 baja al 34.0% (frente a 58.0% del base), con una geomean de 0.780x, y LiveCodeBench v6 queda en 52.6% (por debajo del base en 1.1 pp y del QuFu-2 en 5.7 pp), con la categoria Hard al 23.8%.
- El rendimiento en la version TriSoup es inferior al del adaptador raiz en Pass@1 (72.22% frente a 73.81%) y en Compile@1 (93.25% frente a 98.02%); debe elegirse segun la metrica objetivo.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Cobertura linguistica: no disponible; el entrenamiento parece centrado en dominios tecnicos en ingles.
- La licencia del adaptador es Apache 2.0, pero la licencia del modelo base debe verificarse antes de uso comercial; no se detalla en la informacion disponible.
- La fusion en NVFP4 sin la tecnica de "scale-separated residual" corrompe los pesos (coseno 0.0002 segun el autor); cualquier fusion manual fuera del proceso documentado debe considerarse invalida.
- No hay informacion sobre longitud de contexto efectiva, manejo de tool calling, seguridad ni comportamiento fuera de los dominios entrenados.
- Los datos de latencia y despliegue provienen de una unica GPU (RTX PRO 6000 96 GB) y no se extrapolan a otros aceleradores.

## Enlaces

- Hugging Face: https://huggingface.co/guibibeau/QuFu-2.3-Inkling-2-Mini-OPD2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo profesor: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Dataset de destilacion v2: https://huggingface.co/datasets/guibibeau/inkling-2-frontier-k20-distill-v2
- Dataset de destilacion v1: https://huggingface.co/datasets/guibibeau/inkling-2-frontier-k20-distill
- Informe de investigacion (PDF en el repo): `tinker_research_validation_report.pdf`
- Repositorios y demos adicionales: no disponibles en la informacion proporcionada
