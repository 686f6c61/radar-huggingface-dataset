# LeonidasTGBU/Temple-Tiny-Dory2-4B-Neutrino

## Resumen

Temple-Tiny-Dory2-4B-Neutrino es una variante cuantizada del modelo Dory2-4B, desarrollada por el usuario LeonidasTGBU dentro del proyecto Temple Models y con soporte para Runa OS. Se trata de un modelo de tipo transformer con 1.665.613.888 parámetros en pesos completos, publicado en safetensors y bajo licencia Apache 2.0. La variante Neutrino aplica una compresión propia denominada SuperTern-v3.5 con configuración `vq4d_256`, reduciendo el peso del modelo de 8,232 GB a 2,523 GB (3,26 veces menor) en 443 capas lineales, con una similitud coseno media de 0,94686 respecto al original.

El modelo resuelve el problema de desplegar modelos de razonamiento y código en entornos con recursos limitados mediante una cuantización agresiva que conserva buena parte de las capacidades del original. El paquete suma varias piezas propias: un borrador especulativo DFlash-2, un mecanismo Cuckoo Engram-v2, cuantización KV-QAT en INT4 y un bucle WS-Loop con k=3 que reduce la pérdida de 0,95749 a 0,92220. Su relevancia actual está en el equilibrio entre tamaño (2,5 GB en disco) y rendimiento en tareas de razonamiento, matemáticas y llamada a herramientas, aunque con degradaciones marcadas en algunos benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; el modelo original es de tipo transformer (etiqueta `dory2-4b`) y la variante Neutrino aplica cuantización SuperTern-v3.5 (`vq4d_256`) sobre 443 capas lineales |
| Parametros totales | 1.665.613.888 (según metadatos del Hub); la etiqueta del nombre indica Dory2-4B |
| Parametros activos | No disponible (no se declara MoE) |
| Longitud de contexto | No disponible (existe una suite de evaluación a 16K pero sin longitud oficial declarada) |
| Tipos de cuantizacion | NVFP4 (variante NVFP4A16), Neutrino SuperTern-v3.5 `vq4d_256`, KV-QAT INT4 y BF16 en la versión de referencia |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,5 GB) |

## Arquitectura y entrenamiento

La información pública no detalla la arquitectura interna del modelo base Dory2-4B ni su composición exacta de capas más allá de los metadatos. La variante Neutrino emplea un proceso propio del autor, SuperTern-v3.5, que cuantiza 443 matrices lineales y reduce el tamaño de 8,232 GB a 2,523 GB (factor 3,26x) con una similitud coseno media de 0,94686 frente al modelo original. La variante NVFP4A16 cuantiza 342 capas lineales a 4,171 GB (1,97x de reducción) manteniendo una similitud coseno media de 0,99560 y sin deriva (`n_drift=0`).

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni la presencia de RLHF o DPO. Sí se documentan componentes auxiliares: un borrador especulativo DFlash-2 con reducción de MSE de 13,30340 a 2,55654 (coseno 0,8828), un módulo Cuckoo Engram-v2 con ganancia de NLL de +2,2147 y ganancia causal frente a datos barajados de +0,1028, un sidecar KV-QAT INT4 en `sidecars/kv_qat_fhead_sidecar.safetensors` y un bucle WS-Loop con k=3 que redujo el NLL de 0,95749 a 0,92220 (`max_abs_gamma=0,109756`). El autor incluye una puerta de verificación `verify_ship_gate.py --on` que reporta PASS con 0 fallos.

## Capacidades

- Generación de texto general, con resultados de coherencia de 52/64 sondeos en Coherency-v2 sin fugas (0 leaks) en las variantes BF16 y NVFP4, y 13/64 en Neutrino.
- Razonamiento de conocimiento en opción múltiple (ARC-Challenge y GPQA-Diamond) con degradación notable en Neutrino.
- Razonamiento matemático (GSM8K flexible-extract y MATH-500) en BF16 y NVFP4.
- Generación de código en Python evaluada con HumanEval+ y MBPP+ (pass@1).
- Seguimiento de instrucciones medido con IFEval en modo prompt_strict.
- Llamada a herramientas y function calling: BFCL Tool AST Exact alcanza 95,00% en BF16 y 72,50% en NVFP4, con una caída severa a 2,50% en Neutrino.
- Componentes de inferencia: decodificación especulativa con DFlash-2, bucle de baja pérdida WS-Loop k=3, atención con KV-QAT INT4 y memoria Cuckoo Engram-v2.
- Capacidades multilingües: no disponibles según los metadatos del repositorio.
- No se documenta soporte de visión, audio ni modo thinking.

## Casos de uso

- Demos y prototipos locales de razonamiento: la variante Neutrino ocupa 2,5 GB y puede cargarse en GPUs de gama media-baja o incluso CPU con cuantización adicional, suficiente para pruebas de concepto con ARC-Challenge (26,62%) y GPQA-Diamond (18,18%).
- Investigación sobre cuantización extrema: el modelo es un caso de estudio reproducible de SuperTern-v3.5, con métricas de similitud coseno (0,94686) y deriva (0) que permiten comparar contra NVFP4A16 (coseno 0,99560).
- Integración de llamada a herramientas en agentes experimentales: la variante BF16 logra 95,00% en BFCL Tool AST Exact, adecuada para pruebas de pipelines de function calling con esquemas estructurados.
- Experimentos de decodificación especulativa: el borrador DFlash-2 (MSE 13,30340 → 2,55654, coseno 0,8828) sirve para estudiar aceleración de inferencia en modelos pequeños.
- Evaluación de matemáticas en entornos educativos o de investigación: la variante BF16 obtiene 61,71% en GSM8K y 28,40% en MATH-500, útil para líneas base en problemas aritméticos de nivel escolar y preuniversitario.
- Generación de código asistida en entornos de bajo presupuesto: BF16 alcanza 35,37% en HumanEval+ y 37,57% en MBPP+, aplicable a sugerencias cortas de código en herramientas ligeras.
- Estudio de seguimiento de instrucciones en formato estricto: IFEval prompt_strict en torno al 25% en BF16 y NVFP4, útil para analizar la degradación del control instruccional con cuantización.
- Benchmark de contextos largos: la suite 16K Long-Horizon v2 reporta 0/6 (0,00%) en BF16 y NVFP4, lo que permite documentar los límites del modelo en tareas multi-paso de ventana extendida.

## Benchmarks y rendimiento

| Benchmark (full split) | v2 BF16 (`-Complete`) | v2 NVFP4 (`-NVFP4`) | v2 Neutrino (`-Neutrino`) |
|---|---:|---:|---:|
| ARC-Challenge (`1172`, acc_norm) | 45,73% | 44,97% | 26,62% |
| GPQA-Diamond (`198`, zeroshot) | 28,28% | 25,25% | 18,18% |
| GSM8K (`1319`, flexible-extract) | 61,71% | 54,21% | — |
| MATH-500 (`500`, HuggingFaceH4/MATH-500) | 28,40% | 26,40% | — |
| IFEval (`541`, prompt_strict) | 24,95% | 25,14% | — |
| HumanEval+ (`164`, pass@1) | 35,37% | 23,78% | — |
| MBPP+ (`378`, pass@1) | 37,57% | 31,48% | — |
| BFCL (`40`, Tool AST Exact) | 95,00% | 72,50% | 2,50% |
| Coherency-v2 (`64` sondeos, 0 leaks) | 52/64 | 52/64 | 13/64 |
| 16K Long-Horizon Suite v2 | 0/6 (0,00%) | 0/6 (0,00%) | — |

Métricas internas de los componentes añadidos: Cuckoo Engram-v2 con `nll_gain=+2,2147` y `causal_gain_vs_shuffled=+0,1028` (passed=True); DFlash-2 con MSE de 13,30340 a 2,55654 y coseno 0,8828; KV-QAT INT4 con passed=True; WS-Loop k=3 con NLL de 0,95749 a 0,92220 y `max_abs_gamma=0,109756`; Super NVFP4A16 con reducción de 8,232 GB a 4,171 GB (1,97x, 342 lineales, coseno 0,99560, `n_drift=0`); Neutrino SuperTern-v3.5 con reducción de 8,232 GB a 2,523 GB (3,26x, 443 lineales, coseno 0,94686).

No se han publicado comparaciones con modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante Neutrino pesa 2,523 GB en disco; con overhead de activaciones y contextos cortos (menos de 4K tokens) la inferencia en FP16/BF16 de los tensores no cuantizados puede requerir entre 3 y 4 GB de VRAM. La variante NVFP4 ocupa 4,171 GB y probablemente demande 5-6 GB en carga. La versión BF16 completa, 8,232 GB en disco, necesita al menos 10-12 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores para las variantes NVFP4 y BF16. La variante Neutrino cabe en GPUs de 4-6 GB como GTX 1650, RTX 3050 6 GB o Tesla T4.
- Cabe en GPU consumer: sí, en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y GPUs de 8 GB o más para NVFP4 y BF16. Neutrino cabe incluso en 4 GB.
- Opciones de despliegue: el formato safetensors requiere cargadores compatibles; si el stack soporta NVFP4 o SuperTern-v3.5, usar el runner del autor (`verify_ship_gate.py` y `sidecars/kv_qat_fhead_sidecar.safetensors`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. DFlash-2 aporta un borrador especulativo que reduce el error de predicción (MSE 13,30340 → 2,55654), pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (BF16/HF) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Tiny-Dory2-4B-Neutrino | 1.665.613.888 (pesos Hub); etiqueta Dory2-4B | No disponible | ARC 26,62%; GPQA 18,18%; BFCL 2,50% | Apache 2.0 | Hugging Face |
| Temple-Tiny-Dory2-4B v2 BF16 (`-Complete`) | Mismo base, 8,232 GB en disco | No disponible | ARC 45,73%; GSM8K 61,71%; HumanEval+ 35,37%; BFCL 95,00% | Apache 2.0 (inferida del autor) | Hugging Face (según model card) |
| Temple-Tiny-Dory2-4B v2 NVFP4 (`-NVFP4`) | Mismo base, 4,171 GB en disco | No disponible | ARC 44,97%; GSM8K 54,21%; HumanEval+ 23,78%; BFCL 72,50% | Apache 2.0 (inferida del autor) | Hugging Face (según model card) |
| Modelos de terceros (p. ej. Llama, Qwen, Mistral en rango 1B-4B) | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

La información disponible no incluye comparaciones con modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- La variante Neutrino degrada severamente varias capacidades: ARC-Challenge cae de 45,73% a 26,62%, GPQA-Diamond de 28,28% a 18,18%, Coherency-v2 de 52/64 a 13/64 y BFCL Tool AST Exact de 95,00% a 2,50%. No es apta para producción con function calling.
- No se publican resultados para GSM8K, MATH-500, IFEval, HumanEval+ ni MBPP+ en Neutrino.
- La suite 16K Long-Horizon reporta 0/6 (0,00%) en BF16 y NVFP4: la ventana extendida no está demostrada y las tareas multi-paso de contexto largo fallan sistemáticamente.
- IFEval está en torno al 25%, lo que indica seguimiento de instrucciones débil en todos los formatos.
- No se han documentado idiomas soportados ni datos de sesgo; el modelo podría ser principalmente en inglés.
- Riesgo de alucinación no cuantificado; GPQA-Diamond por debajo del 30% incluso en BF16 sugiere fiabilidad limitada en razonamiento especializado.
- La licencia es Apache 2.0 (permite uso comercial), pero no se detallan los términos de los componentes propios SuperTern-v3.5, DFlash-2, Cuckoo Engram-v2, KV-QAT y WS-Loop.
- No se documenta compatibilidad con runners estándar (vLLM, llama.cpp, Ollama, TGI); los safetensors parecen requerir el stack específico del autor.
- El repositorio tiene 31 descargas y 1 like: es un modelo experimental de bajo uso verificado por terceros.
- Sin longitud de contexto oficial declarada, el despliegue en producción debe fijar un límite conservador.

## Enlaces

- Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Tiny-Dory2-4B-Neutrino
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
