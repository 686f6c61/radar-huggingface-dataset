# jdziat/Inkling-2-Mini-QTIP-FLUTE-BITCOS-GGUF

## Resumen

Inkling-2-Mini-QTIP-FLUTE-BITCOS-GGUF es un conjunto de builds GGUF cuantizados y destilados con salida anticipada (early-exit) del modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario jdziat. El modelo base es un MoE de 26.070 millones de parámetros con 24 capas recurrentes en bucle (las capas L06–L17 se repiten 3 veces, lo que da 48 capas efectivas) y 128 expertos. El repositorio agrupa variantes de cuantización de 4 bits, sub-4 bits y mixtas (IQ3_S, IQ3_XXS, Q4_K_M, Q4_K_XL, Q6_K, Q8_0, PQ4_1, AllPQ4_1, QTIP2, FLUTE4, BITCOS), junto con borradores especulativos DFlash-4 y DSpark.

El problema que resuelve es doble: por un lado, comprimir un MoE de 26.000 millones de parámetros hasta pesos de entre 9,85 y 12,63 GiB para que se ejecute en hardware de consumo o en aceleradores de memoria unificada (AMD Strix Halo con gfx1151) y en GPUs NVIDIA Blackwell; por otro, acelerar la decodificación mediante decodificación especulativa y destilación early-exit con adaptadores LoRA de rango 64 por pasada. Toda la suite es solo texto y solo inglés, con licencia Apache 2.0.

Su relevancia ahora radica en que combina un MoE de bucle recurrente con técnicas de cuantización sensibles al hardware (GSQ-RCO, KILN, AllPQ4_1 con control de calidad) y recuperación post-cuantización in situ que reduce la KL frente a BF16 entre un 50,7 % y un 73,3 % sin tocar los pesos de expertos. El modelo acumula 38.083 descargas desde su creación el 16 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE de bucle recurrente (transformer con 24 capas y 128 expertos; L06–L17 repetidas 3 veces = 48 capas efectivas) |
| Parámetros totales | 26,07 B (según la model card del repositorio; no disponible el desglose de parámetros por experto) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible de forma explícita; la suite de evaluación usa ventanas de 16K y 32K |
| Tipos de cuantizacion | IQ3_S, IQ3_XXS, Q4_K_M, Q4_K_XL, Q6_K, Q8_0, PQ4_1, AllPQ4_1, QTIP2, FLUTE4, BITCOS, KILN Mixed, GSQ-RCO |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no incluido en el repositorio) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 128 expertos y un mecanismo de bucle recurrente: 24 capas físicas donde las capas L06 a L17 se ejecutan tres veces, alcanzando 48 capas efectivas. La model card indica que se trata de un MoE de 26,07 B de parámetros. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

Sobre esa base, jdziat aplica una cadena de post-entrenamiento propia: RLVR (refuerzo con recompensa verificable) en dos oleadas para algoritmos difíciles, destilación early-exit de 800 pasos con 3.191 trayectorias limpias de 640 tokens generadas on-policy y adaptadores LoRA de rango 64 por pasada (CLDC). La destilación eleva la coincidencia top-1 entre la pasada 1 (24 capas) y el modelo completo del 56,06 % en cero-shot al 78,13 % en r64-v2, y del 63,13 % al 84,79 % en la pasada 2 (36 capas), con KL de 0,1104 en la pasada 3. Además, la recuperación post-cuantización in situ corrige la deriva introducida por la cuantización (KL reducida hasta 0,0153) sin modificar los pesos de expertos. La suite incluye borradores especulativos DFlash-4 (v7.2-Clean, con vocabulario podado a 32K o 16K y sin fuga de dflow) y DSpark (v6.3/v6.1), entrenados sobre 3.236 rollouts limpios de pasada 1.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento interno entre etiquetas think.
- Razonamiento matemático avanzado: 97,80 % en MATH-500 completo en las variantes v6 (489/500) y 97,20 % en la v6.1 IQ3_S.
- Generación de código y resolución de problemas algorítmicos: HumanEval 95,1–96,3 %, LiveCodeBench test6 hasta 70,29 % con presupuesto alto y ventana de 32K.
- Reconstrucción de código (refactor): verificado con 4/4 de calidad en tareas de código y prosa con decodificación especulativa.
- Speculative decoding nativo con borradores DFlash-4 y DSpark, y destilación por salida anticipada (terminación en 1, 2 o 3 pasadas según el modo de ejecución).
- Flujo de respuesta conKV exacto: `--inkling-exit-after-think 1` ejecuta el razonamiento completo en tres pasadas dentro de las etiquetas think y emite la respuesta en una pasada sin reconstruir el KV.
- Tool calling y soporte de agentes: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; la suite es only-text.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con generación rápida (hasta 213,6 t/s de decodificación con DSpark Q8 en las variantes IQ3_S), adecuado para servidores con latencia baja en inglés.
- Asistente de matemáticas y ciencias en local: con 97,80 % en MATH-500, la variante IQ3_XXS (9,85 GiB) es apta para instalaciones de escritorio con GPU de 12 GB que necesitan resolución paso a paso con etiquetas think.
- Generación y revisión de código en pipelines CI/CD: la variante IQ3_S alcanza 70,29 % en LiveCodeBench test6 y 96,3 % en HumanEval, por lo que sirve para asistencia de parches y revisión dentro de herramientas de desarrollo en inglés.
- Investigación de técnicas de cuantización: el repositorio es una referencia experimental de comparación entre PQ4_1, KILN, GSQ-RCO y Q6_K sobre el mismo MoE, útil para equipos que estudian pérdidas de calidad.
- Despliegue en AMD Strix Halo (gfx1151): la combinación AllPQ4_1-QCtrl + early-exit r64-v2 ofrece 1.522,2 t/s de prefill y 142,2–169,4 t/s de decodificación en memoria unificada, sin ROCm, para prototipos locales de agentes.
- Servidor de inferencia en AMD MI325X (gfx942) sin ROCm: con KILN AMDOSS se llega a 472,5–502,0 t/s de prefill y 48,8–50,1 t/s de decodificación, útil para entornos que no quieren depender del stack ROCm/HIP.
- Evaluación de decodificación especulativa: los borradores DFlash-4 v7.2-Clean, con aceptación del 56,1 % en DSpark Q8, permiten medir ganancias de throughput sobre un mismo modelo y hardware.

## Benchmarks y rendimiento

| Benchmark | v6.1 IQ3_S | v6 IQ3_XXS | v6 KILN Mixed | v6.1 KILN Mixed |
|---|---|---|---|---|
| MATH-500 (500) | 97,20 % (486/500) | 97,80 % (489/500) | 97,80 % (489/500) | no disponible |
| LiveCodeBench test6 (high/32K) | 70,29 % (123/175) | 64,57 % (113/175) | 62,86 % | no disponible |
| HumanEval / HumanEval+ | 96,3 % / 91,5 % | 95,1 % / 89,0 % | 96,3 % / 90,9 % | 97,0 % / 90,9 % |
| MBPP+ | no disponible | no disponible | 95,0 % | 79,4 % |
| LiveCodeBench test5 (BF16 nativo, hard) | 40 % (v6.1 frente a 20 % en v5) | no disponible | no disponible | no disponible |

Notas de rendimiento clave: la v6.1 IQ3_S supera a ISTA IQ3_S en LiveCodeBench test6 en 6,86 puntos (12 tareas), con un 100 % en dificultad fácil, 86,5 % en media y 43,8 % en difícil, y reduce los tokens de razonamiento un 13,5 % (3.471 → 3.001) y los bucles degenerados de 9 a 3. En hardware, la AllPQ4_1-QCtrl logra 1.071,7 t/s (pp64) y 1.331,1 t/s (pp1024) en Strix Halo; la versión early-exit r64-v2 alcanza 1.522,2 t/s (pp512) y 1.498,5 t/s (pp1024). La KILN-Mixed-RLVR-EarlyExit-r64-v2 en RTX PRO 6000 Blackwell registra 3.864,0 t/s (pp512), 3.758,4 t/s (pp1024), 133,8 t/s lossless, 160,6 t/s math, hasta 369,2 t/s en una pasada sin borrador y 208,6 t/s en dos pasadas. En AMD MI325X: 472,5–502,0 t/s de prefill y 48,8–50,1 t/s de decodificación.

## Requisitos de hardware

- Tamaños verificados de los GGUF: desde 9,85 GiB (IQ3_XXS) pasando por 10,59 GiB (KILN Mixed), 10,85 GiB (IQ3_S), 10,87–10,89 GiB (v6.1 KILN y Blackwel EarlyExit), hasta 12,61–12,63 GiB (AllPQ4_1-QCtrl). El repositorio completo ocupa 243,0 GB.
- Con 9,85–10,89 GiB de pesos, el modelo cabe en GPUs de consumo de 12 GB y en configuraciones de 16 GB con margen para KV; las variantes de 12,6 GiB necesitan 16 GB de VRAM o memoria unificada.
- Hardware validado en la model card: AMD Strix Halo (gfx1151, memoria unificada, backend AMDOSS sin ROCm), AMD MI325X (gfx942, KILN AMDOSS con 438 kernels nativos CDNA y KFD directo), y NVIDIA RTX PRO 6000 Blackwell (sm_120, CUDA).
- Despliegue: el runner necesario es la versión más reciente de Newt (no se detallan otras opciones como vLLM, llama.cpp u Ollama en la información disponible; los GGUF son compatibles con el formato estándar GGUF en las variantes que lo indican).
- Rendimiento medido según la variante: 1,07–3,86 k t/s de prefill y 50–370 t/s de decodificación según hardware y modo de pasadas; el modo de una pasada sin borrador ofrece la mayor velocidad máxima (369,2 t/s en Blackwell) a costa de razonamiento reducido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento LCB test6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini v6.1 IQ3_S (este repo) | 26,07 B (MoE) | 16K/32K evaluado | 70,29 % (high/32K) | Apache 2.0 | GGUF en HF |
| ISTA IQ3_S (referencia de la model card) | no disponible | no disponible | 63,43 % | no disponible | no disponible |
| Inkling-2-Mini base (thinkingmachines) | 26,07 B (MoE) | no disponible | no disponible | Apache 2.0 | HF |

La model card compara internamente las distintas cuantizaciones del mismo repositorio: la IQ3_XXS (64,57 % LCB) supera a ISTA IQ3_S pese a ocupar menos de 10 GiB, y la v6.1 IQ3_S gana en todas las métricas de código a costa de 12,6 frente a 10,85 GiB. No se dispone de comparativas con modelos de otros autores.

## Limitaciones y advertencias

- Solo inglés: la model card declara exclusivamente `en`; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Modelo solo texto: no tiene visión, audio ni modalidades adicionales.
- El recuento de parámetros del hub no está verificado; la cifra de 26,07 B procede de la model card y no debe usarse para estimar VRAM.
- Riesgo de alucinación propio de modelos de 26 B en un solo idioma; los benchmarks reportados son de dominios específicos (matemáticas, código) y no cubren calidad conversacional general en producción.
- La decodificación especulativa con borradores DFlash-4 y DSpark requiere ajustar `MoE-Spec B=12..16` y `IU8_MOE_MIN=17` en Strix Halo; configuraciones fuera de esos rangos no están validadas.
- El modo de salida anticipada reduce la coincidencia top-1 con el modelo de tres pasadas (78,13 % en pasada 1 y 84,79 % en pasada 2), por lo que hay pérdida de calidad cuantificable frente al BF16 nativo.
- La suite exige la versión más reciente de Newt; no hay garantía de funcionamiento con otros runners.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento del modelo base no se detallan en la información disponible, por lo que la verificación de procedencia de datos recae en el usuario.
- Las cifras de rendimiento reportadas corresponden a hardware muy específico (Strix Halo, MI325X, RTX PRO 6000 Blackwell) y no son extrapolables directamente a GPUs de consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jdziat/Inkling-2-Mini-QTIP-FLUTE-BITCOS-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runner Newt (referenciado en la model card, enlace truncado en el texto disponible): https://github.com/... (URL incompleta en la información proporcionada)
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
