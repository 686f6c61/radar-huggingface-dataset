# kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF

## Resumen
Flint-40B-A2.5B-ROCmFP4-GGUF es una cuantización en formato ROCmFP4 de los modelos MoE Flint y Flint 1.1, publicada por el usuario kingjones777 sobre el modelo base RecursiveSI/flint (39,8 mil millones de parámetros totales y aproximadamente 2,5 mil millones activos). El objetivo es ofrecer una build de 4 bits optimizada específicamente para GPUs AMD, en concreto el chip Ryzen AI Max+ 395 «Strix Halo» (gfx1151), pensada para tareas de codificación, agentes y tool calling en memoria unificada.

El repositorio incluye dos ficheros ROCmFP4 de 23,42 GB (Flint y Flint 1.1) y un GGUF en BF16 sin pérdida de 79,62 GB, además de servir de punto de referencia para el runtime Super ROC. En el entorno medido (Ryzen AI Max+ 395, ROCm 7.2.4, caché fría y temperatura 0), el modelo alcanza 2.567 tok/s de procesamiento de prompt y 70,6 tok/s de generación sin drafter, cifras relevantes porque permiten ejecutar un MoE de casi 40B en un único sistema AMD con 128 GiB de memoria unificada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE transformer (arquitectura `flint`) |
| Parámetros totales | 39.785.299.488 (~39,8B) |
| Parámetros activos | ~2,5B |
| Longitud de contexto | 65.536 tokens (indicado en el comando de servicio con `--context 65536`; el recipe por defecto usa 40.960) |
| Tipos de cuantización | ROCmFP4 (4,5 bits/peso en expertos, media de 4,71 bits/peso), Q8_0 (8,5 bits) en atención, cabeza de salida, embedding de entrada, expertos compartidos y capas feed-forward; BF16 (16,01 bits/peso) en el fichero lossless; routers en FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento
Se trata de un modelo de mezcla de expertos (MoE) con 39,8B de parámetros totales y unos 2,5B activos por token, lo que reduce el coste computacional de generación frente a un denso de tamaño equivalente. En los ficheros cuantizados, los expertos se almacenan en ROCmFP4 (4,5 bits por peso con dos escalas por cada 32 pesos), mientras que las componentes sensibles (atención, embedding de entrada, cabeza de salida, expertos compartidos y capas feed-forward) se mantienen en Q8_0 y los routers en FP32 para preservar la calidad de la selección de expertos.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La única innovación técnica documentada en esta publicación es la cuantización ROCmFP4 específica para AMD, junto con el soporte de decodificación especulativa mediante el drafter DFlash2 (`Flint-DFlash2-Q8_0.gguf`, 433.467.072 bytes) en el runtime Super ROC 0.22.5 y posteriores.

## Capacidades
- Generación de texto conversacional y de código, orientada a tareas de programación y agentes.
- Tool calling y function calling (etiquetado explícito en la model card).
- Flujos de agente y razonamiento multi-paso, según las etiquetas `agent` y `coding`.
- Soporte de contexto largo: hasta 65.536 tokens en el comando de servicio, con rendimiento medido hasta 32.626 tokens de prompt.
- Decodificación especulativa opcional con el drafter DFlash2, con verificación de cada token contra la salida del modelo (las respuestas greedy son idénticas a las del servicio sin drafter).
- Capacidades multilingües: no disponible.

## Casos de uso
- Servicio de asistente de código en local sobre hardware AMD: el modelo puede atender peticiones de generación y refactorización con tool calling en una máquina Strix Halo con 128 GiB de memoria unificada, sin necesitar GPUs NVIDIA.
- Agentes de programación multi-paso: con ~2,5B de parámetros activos y contexto de 65.536 tokens, es viable mantener conversaciones largas con historial de herramientas y ficheros dentro de la ventana.
- Integración en pipelines de revisión de código: la cuantización a 23,42 GB permite ejecutar el modelo de forma permanente en un nodo de desarrollo, respondiendo consultas sobre diffs y documentación.
- Evaluación e investigación de cuantizaciones ROCmFP4: el repositorio ofrece simultáneamente una build de 4 bits y una BF16 lossless para comparar degradación de calidad en igualdad de condiciones.
- Servicio conversacional con caching de prefijos: Super ROC admite reutilización de prefijos, adecuado para sesiones donde el mismo prompt de sistema se repite; hay que tener en cuenta que una continuación desde prefijo cacheado no es bit-idéntica a un serving en frío.
- Despliegue experimental en otras GPUs AMD (RDNA 3, RDNA 3.5 y RDNA 4) mediante la build AMD Preview 1, útil para pruebas de compatibilidad en equipos de desarrollo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Únicamente se documentan mediciones de velocidad de inferencia:

| Métrica (Ryzen AI Max+ 395, ROCm 7.2.4, release 0.22.5) | Prompt 832-857 tok | Prompt 1.859-1.884 tok | Prompt 8.213-8.238 tok | Prompt 32.601-32.626 tok |
|---|---:|---:|---:|---:|
| Flint 1.1, prompt sin drafter (tok/s) | 2.567 | 2.834 | 2.676 | 1.584 |
| Flint 1.1, prompt con DFlash2 (tok/s) | 2.401 | 2.655 | 2.531 | 1.537 |
| Flint 1.1, generación sin drafter (tok/s) | 70,6 | 70,0 | 64,5 | 51,4 |
| Flint 1.1, generación con DFlash2 (tok/s) | 83,1 | 81,8 | 64,1 | 60,1 |
| Flint, generación sin drafter (tok/s) | 69,9 | 69,3 | 63,9 | 51,1 |
| Flint, generación con DFlash2 (tok/s) | 79,9 | 75,0 | 67,3 | 57,2 |

El drafter mejora la generación entre un 0,9 % y un 36,2 % según el caso, pero empeora ligeramente el prompt processing; además, sin `--recipe tuned` resulta más lento que el servicio plano a partir de prefijos de 32K.

## Requisitos de hardware
- VRAM/memoria: los ficheros ROCmFP4 ocupan 23,42 GB y el BF16 79,62 GB; el repositorio completo suma 126,5 GB. Con 128 GiB de memoria unificada (Ryzen AI Max+ 395) caben los ficheros cuantizados holgadamente.
- GPU objetivo: Ryzen AI Max+ 395 «Strix Halo» (gfx1151), chip para el que se han medido las cifras de rendimiento.
- GPUs AMD adicionales: build AMD Preview 1 para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas. Si la GPU tiene menos memoria que el modelo, Super ROC puede mantener capas en memoria del sistema a menor velocidad.
- GPUs NVIDIA no soportadas por este runtime: las tensor types ROCmFP4 son específicas de AMD; para esas plataformas habría que recurrir al fichero BF16 si el runtime lo admite, dato no disponible.
- Opciones de despliegue: Super ROC 0.22.7 o superior (`superroc serve llm`), con paquetes precompilados en su página de releases. No se documenta soporte en llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 2.567 tok/s de prompt y 70,6 tok/s de generación sin drafter; con DFlash2 hasta 83,1 tok/s en prompts cortos (ver tabla de rendimiento).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Flint-40B-A2.5B-ROCmFP4 | 39,8B totales / ~2,5B activos | 65.536 (configurado) | 70,6 tok/s gen., 2.567 tok/s prompt en Strix Halo | Apache 2.0 | Hugging Face + Super ROC |
| Flint-1.1-40B-A2.5B-ROCmFP4 | 39,8B totales / ~2,5B activos | 65.536 (configurado) | 70,6 tok/s gen., hasta 83,1 tok/s con DFlash2 | Apache 2.0 | Hugging Face + Super ROC |
| Flint-40B-A2.5B-BF16 (mismo repo) | 39,8B totales / ~2,5B activos | no disponible | no disponible (79,62 GB) | Apache 2.0 | Hugging Face + Super ROC |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Requiere el runtime Super ROC 0.22.7 o superior; no es un GGUF estándar y los tipos de tensor ROCmFP4 no los reconoce Hugging Face, por lo que su etiqueta de precisión puede no coincidir con la real.
- El soporte en GPUs AMD distintas de gfx1151 es experimental y sin cifras de rendimiento publicadas; el rendimiento puede caer notablemente si parte del modelo reside en memoria del sistema.
- Un turno que continúa desde un prefijo cacheado no es bit-idéntico a un serving en frío del mismo turno, aunque las repeticiones del mismo prompt sí son idénticas y las respuestas greedy con drafter coinciden con el servicio plano.
- No hay datos publicados sobre sesgos, riesgo de alucinación ni evaluación de idiomas; los idiomas soportados figuran como no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base RecursiveSI/flint y de los drafter DFlash2.
- El contexto máximo realmente validado en las mediciones es de 32.626 tokens de prompt; el límite configurado de 65.536 no está documentado con pruebas de calidad.

## Enlaces
- Hugging Face: https://huggingface.co/kingjones777/Flint-40B-A2.5B-ROCmFP4-GGUF
- Flint 1.1 (página propia): https://huggingface.co/kingjones777/Flint-1.1-40B-A2.5B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Drafter DFlash2: https://huggingface.co/incoai/Flint-DFlash2-GGUF
- Runtime Super ROC: https://github.com/kingjones30/superroc
- Releases de Super ROC: https://github.com/kingjones30/superroc/releases
- Build AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
