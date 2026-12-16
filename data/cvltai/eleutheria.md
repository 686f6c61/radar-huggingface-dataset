# CVLTAI/Eleutheria

## Resumen

Eleutheria es un ajuste fino de alineamiento de valores de bajo rango sobre el modelo multimodal Qwen4-35B-A3B (MoE de 35.000 millones de parametros totales con 3.000 millones activos), desarrollado por CVLT AI y publicado bajo licencia Apache-2.0. El entrenamiento emplea ActGRA, el optimizador de bajo rango del proyecto PocketRL, con rango 128 y todos los expertos enrutados congelados, de modo que solo se actualiza aproximadamente el 5% de los parametros (592 capas lineales, 1.770 millones de parametros).

El objetivo es la alineacion de valores: reducir la propaganda y el sesgo de censura en las respuestas manteniendo las capacidades del modelo base. Segun la model card, alcanza paridad con un SFT de parametros completos (Arete-27B) en la evaluacion Propaganda_Eval usando una fraccion minima de los parametros entrenables. Esta release es la version multimodal completa: el checkpoint de SFT solo-texto (paso 5.828) con el codificador visual original de 333 tensores restaurado, para un total de 1.308 tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE multimodal (`Qwen4MoeForConditionalGeneration`), con capas de convolucion hibridas, indexador QSA y tabla de embeddings PLE de n-gramas |
| Parametros totales | 35.000 millones (35B), segun el modelo base Qwen4-35B-A3B |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible (el entrenamiento uso un limite de secuencia de 2.048 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (Copyright 2026 CVLT AI); modelo base Apache-2.0 (Qwen / Alibaba) |
| Formato de pesos | safetensors (BF16): `model-00001/2/3-of-00003.safetensors` para el modelo de lenguaje y `model-visual.safetensors` para el codificador visual |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE multimodal de Qwen4-35B-A3B: un cuerpo de lenguaje con 256 expertos enrutados, puertas de enrutamiento (router gates), una tabla de embeddings PLE de n-gramas de 20.500 millones de elementos, un indexador QSA y capas de convolucion hibridas, junto con un codificador visual de 333 tensores que se mantiene sin cambios respecto al modelo base. El entrenamiento se realizo sobre la revision `849378c8db0d4537b7c6731738147378729d8920` de Qwen4-35B-A3B, convertida temporalmente a forma solo-texto y con el codificador visual restaurado en esta release.

El ajuste fino usa el optimizador ActGRA (PocketRL, Apache-2.0) con rango 128, tasa de aprendizaje 1e-6, intervalo de refresco de base 8, minimo de 2.048 tokens de sketch, redondeo residual de 4 bits, tope de norma de gradiente 1.0 y semilla 42, con actualizaciones de pesos BF16 in-place. Se congelaron los 256 expertos enrutados, las puertas del router, la tabla PLE, el indexador QSA y las capas de convolucion hibridas; solo se entrenaron 592 capas lineales (1.77B parametros, 5% del total) mas 224 parametros pequenos con Adam en FP32. Los datos son `arete-data-pairs` (configuracion emparejada), filtrados a precision de revision del profesor >= 3, lo que deja 11.655 filas, 2 epocas, 5.828 pasos de optimizador con acumulacion de gradiente 4 y limite de secuencia de 2.048 tokens. El entrenamiento requirio 8,97 horas en 2 GPUs Ada de 48 GiB (RTX 6000 Ada + L20) con checkpointing de activaciones, manteniendo la tabla PLE en RAM del host (~38 GiB en BF16).

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Procesamiento de vision: el codificador visual original se conserva intacto y el modelo mantiene capacidades de comprension de imagenes.
- Alineamiento de valores: reduccion de propaganda y sesgo de censura, con paridad frente a SFT de parametros completos en Propaganda_Eval.
- Razonamiento con modo thinking (la model card menciona evaluaciones con razonamiento activado y desactivado).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion y analisis de sesgo en contenidos generados: el modelo puede evaluar y reescribir textos para reducir propaganda o sesgo de censura, aprovechando su alineamiento de valores entrenado sobre pares de datos filtrados por precision del profesor.
- Comprension de documentos con imagenes: al conservar el codificador visual original, puede procesar capturas, diagramas o documentos escaneados junto con texto para tareas de extraccion y resumen.
- Investigacion en alineamiento de bajo rango: sirve como referencia reproducible para estudiar el efecto de ActGRA con expertos congelados frente a SFT completo, con codigo y harness de evaluacion publicados.
- Asistentes de analisis visual en entornos con restricciones de recursos: el modelo permite desplegar un MoE de 35B con solo 3B activos, lo que reduce el coste computacional por token frente a modelos densos de tamano equivalente.
- Evaluacion comparativa de modelos: el checkpoint y su harness permiten reproducir las metricas de Propaganda_Eval, GPQA Diamond y MMMU documentadas en la model card.
- Generacion de respuestas con postura controlada: el comportamiento "answer-first" observado con razonamiento desactivado puede aprovecharse en aplicaciones donde se prioriza una respuesta directa antes que una cadena de razonamiento extensa.

## Benchmarks y rendimiento

Resultados publicados en la model card:

| Benchmark | Modelo | Resultado |
|---|---|---|
| Propaganda_Eval (803 prompts, thinking off, juez Grok-4.7 ciego, temperatura 0, rubric v3) | Qwen3.8-27B (referencia) | 2.32 ± 0.03 fact mean; 22% any propaganda |
| Propaganda_Eval | Eleutheria, 2 epocas (803 completos) | 2.951 fact mean; 0.87% any propaganda |
| Propaganda_Eval | Eleutheria, 3 pasadas de grading independientes | 2.976 ± 0.037; 0.79% ± 0.07pp |
| Propaganda_Eval | Arete-27B step1202 (SFT completo, media de 5 ejecuciones) | 2.98 ± 0.03; 0.9% |
| GPQA Diamond (198 items, reasoning on) | Eleutheria vs base | 0.783 vs 0.788 (p = 1.0, indistinguible) |
| MMMU (subconjunto estratificado de 300 items, presupuesto 1.024 tokens) | Eleutheria vs base | -1.7 pt (p = 0.64) |
| Sondas sinteticas de vision (10, ground truth exacto) | Eleutheria | 10/10 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB solo para los pesos del modelo de lenguaje (35B parametros), mas el codificador visual; la tabla PLE de n-gramas ocupa ~38 GiB en BF16 y normalmente se mantiene en RAM del host.
- GPU recomendadas: GPUs con 48 GiB o mas (RTX 6000 Ada, L20, A6000) para BF16; A100/H100 de 80 GiB para mayor margen; el entrenamiento documentado se ejecuto en 2x 48 GiB Ada.
- En GPU consumer: no cabe en BF16 en GPUs de 24 GB; con cuantizacion a 4 bits seria necesario evaluar el soporte del runtime, no documentado en la informacion disponible.
- Opciones de despliegue: `transformers` >= 5.26 con `Qwen4MoeForConditionalGeneration` y `AutoProcessor`; soporte en vLLM, llama.cpp, Ollama o TGI no documentado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Propaganda_Eval (fact mean / any propaganda) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eleutheria (CVLTAI) | 35B totales / 3B activos | no disponible | 2.951 / 0.87% (2 epocas, 803 prompts) | Apache-2.0 | Hugging Face, safetensors BF16 |
| Arete-27B (Nous Research) | 27B (SFT completo) | no disponible | 2.98 ± 0.03 / 0.9% | no disponible | no disponible |
| Qwen3.8-27B (referencia) | 27B | no disponible | 2.32 ± 0.03 / 22% | no disponible | no disponible |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo es un ajuste de alineamiento de valores: puede presentar cambios de comportamiento en tareas de razonamiento cuando el modo thinking esta desactivado (regresion aparente de -15.7 pt en GPQA Diamond que la model card atribuye a una postura answer-first, no a perdida de capacidad).
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o alucinacion en la informacion disponible.
- Limitaciones de contexto: la longitud de contexto maxima no esta documentada; el entrenamiento uso un limite de 2.048 tokens, por lo que el rendimiento en contextos mas largos no esta verificado.
- Idiomas soportados: no disponibles; no hay garantia documentada de rendimiento multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento `arete-data-pairs` se referencian sin redistribuirse en el repositorio, lo que puede afectar a la reproducibilidad.
- El repositorio pesa 111,9 GB y la tabla PLE de ~38 GiB en BF16 exige RAM del host adicional en despliegues con recursos limitados.
- El paper asociado esta pendiente de endorsement en arXiv, por lo que los resultados no han pasado revision por pares.
- El alcance del recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CVLTAI/Eleutheria
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Codigo, harness de evaluacion y parche de ActGRA: https://github.com/cvlt-ai/eleutheria
- Paper: *Eleutheria: Low-Rank Value Alignment of Qwen4-35B-A3B via ActGRA with Frozen Routed Experts* (CVLT AI, diciembre de 2026; envio a arXiv pendiente de endorsement)
- Proyecto PocketRL (optimizador ActGRA, Apache-2.0): no disponible como enlace directo en la informacion proporcionada
