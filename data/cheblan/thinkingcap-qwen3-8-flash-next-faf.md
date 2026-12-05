# Cheblan/ThinkingCap-Qwen3.8-Flash-Next-faf

## Resumen

ThinkingCap Qwen3.8-Flash-Next-faf es una release cuantizada del modelo ThinkingCap Qwen3.8-Flash-Next, desarrollado originalmente por bottlecapai y empaquetado por el usuario Cheblan. Se trata de un modelo Mixture-of-Experts (MoE) de 125B de parámetros totales con aproximadamente 6B activos, construido sobre la familia Qwen3.8, que combina capacidades de razonamiento, generación de código y procesamiento de imagen y texto. El paquete incluye 48 capas híbridas (36 GDN y 12 QSA) y 512 expertos enrutados con top-10 más un experto compartido.

La particularidad de esta ficha es su formato de pesos propietario `.faf` (fastasfuck), diseñado específicamente para el motor de inferencia homónimo sobre hardware AMD Strix Halo con memoria unificada (gfx1151, Ryzen AI Max+ 395, 128 GB LPDDR5X-8533). Esta edición aplica cuantización GPTQ con ActOrder y calibración en FP64 sobre un corpus de 61.440 tokens, reduciendo la divergencia KL respecto a BF16 en un 30,7% frente a la versión RTN previa, manteniendo paridad exacta de tamaño (65,51 GiB) y sin penalización de velocidad.

El modelo es relevante para quienes despliegan modelos grandes en hardware de consumo AMD con memoria unificada, ya que demuestra que es posible ejecutar un MoE de 125B parámetros en un único equipo con 128 GB de memoria compartida entre CPU y GPU. No obstante, su utilidad está fuertemente ligada al motor fastasfuck y al hardware específico para el que fue optimizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (36 capas GDN + 12 capas QSA, 48 capas totales) |
| Parámetros totales | 125B |
| Parámetros activos | ~6B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GPTQ ActOrder (q4g128, q6g64, q8g64), RTN, BF16 para embeddings |
| Idiomas soportados | no disponible (el corpus de calibración incluye inglés y ruso) |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | `.faf` (fastasfuck), safetensors como tag secundario |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 48 capas híbridas: 36 capas GDN (probablemente Gated DeltaNet u operador lineal similar) y 12 capas QSA (atención con algún esquema de compresión o sparse attention). El componente MoE cuenta con 512 expertos enrutados, activando los top-10 por token, más un experto compartido. Incluye además una capa MTP (multi-token prediction) en `mtp.layers.0`, lo que habilita decodificación especulativa nativa.

Esta release concreta no entrena el modelo, sino que lo cuantiza. El proceso de cuantización aplica GPTQ con ActOrder y acumulación de Hessianos en FP64 sobre un corpus de calibración disjunto de 61.440 tokens (40 secuencias de 1.536 tokens) compuesto por issues de ingeniería de software, código multilingüe, documentación de sistemas y trazas matemáticas y de herramientas en ruso. Se aplica shrinkage empírico bayesiano normalizado sobre los 512 expertos para estabilizar los expertos con pocos impactos. Los métodos AWQ/Imatrix y Coordinate Descent fueron probados y descartados por degradar la KL en evaluación held-out. La calibración de `mtp.layers.0` se consideró innecesaria al operar ya dentro del 0,05%-0,4% del modelo sin cuantizar.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento eficiente (efficient-thinking) y etiquetas think según la model card.
- Generación y comprensión de código en múltiples lenguajes, con calibración específica sobre issues de software y parches tipo SWE-bench.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidades multimodales de entrada.
- Soporte de tool calling y function calling, evidenciado por las trazas de herramientas del corpus de calibración.
- Decodificación especulativa mediante MTP (multi-token prediction), orientada a reducir latencia en generación.
- Razonamiento matemático, con calibración específica sobre trazas matemáticas.
- Capacidades multilingües parciales (inglés y ruso documentados en calibración; el resto no disponible).

## Casos de uso

- Despliegue local en estaciones AMD Strix Halo: el modelo está optimizado para ejecutarse en un Ryzen AI Max+ 395 con 128 GB de memoria unificada usando el motor fastasfuck, lo que permite tener un MoE de 125B en un equipo de sobremesa sin GPU dedicada de datacenter.
- Asistente de código en IDE: con 6B parámetros activos y decodificación especulativa MTP, ofrece latencia baja para autocompletado y generación de parches, integrándose vía tool calling en pipelines de CI/CD.
- Análisis de documentos técnicos con imágenes: al ser image-text-to-text, puede procesar capturas de pantalla, diagramas o documentación escaneada junto con texto para extraer información estructurada.
- Agentes autónomos de resolución de issues: la calibración sobre SWE-bench y trazas de herramientas sugiere buen desempeño en tareas de edición de código guiadas por tests y llamadas a funciones.
- Razonamiento matemático asistido: útil para tutoría o verificación de cálculos, con modo de pensamiento que permite cadenas de razonamiento largas.
- Prototipado de investigación en cuantización: el repositorio incluye scripts de calibración, telemetría y benchmarks, lo que lo convierte en una referencia para estudiar GPTQ con ActOrder en MoE grandes.
- Servicio de inferencia con caché de prompts: el header `.faf` incluye fingerprint que aísla cachés `.pcache` y `mtp_calib_cache.json`, facilitando despliegues con prompts recurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento proporcionados son métricas internas de cuantización:

| Métrica | RTN (previo) | GPTQ ActOrder (esta release) | Variación |
|---|---|---|---|
| KL divergence held-out vs BF16 | 0,031249 | 0,021643 | -30,7% |
| Tamaño de pesos | 70.337.409.024 B | 70.337.409.024 B | 0% |
| MSE gdn_in (q4g128, 36 capas) | 1,0× | 0,505× | -49,5% |
| MSE exp_gu (q4g128, 512 expertos) | 1,0× | 0,513× | -48,7% |
| MSE exp_down (q4g128, 512 expertos) | 1,0× | 0,585× | -41,5% |

## Requisitos de hardware

- VRAM/memoria: aproximadamente 65,51 GiB para los pesos en formato `.faf`; se requiere memoria unificada de al menos 128 GB para dejar margen a caché KV, buffers y sistema operativo.
- Hardware objetivo: AMD Ryzen AI Max+ 395 con iGPU Strix Halo (gfx1151, RDNA 3.5) y 128 GB de LPDDR5X-8533. No está pensado para GPUs NVIDIA ni para GPUs de consumo con VRAM discreta insuficiente.
- Cabe en GPU de consumo: solo en el caso concreto de Strix Halo con 128 GB unificados; no cabe en RTX 4090 (24 GB), RTX 5090 (32 GB) ni similares.
- Opciones de despliegue: motor fastasfuck (servidor `fastasfuck_server`), con kernels `linear_q4.hip` y `linear_wmma.hip`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras absolutas; la model card afirma cero penalización de velocidad de decode/prefill respecto a la versión RTN y una mejora del 5,9% en prefill al evitar Q5 por la ruta F16 WMMA.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato/Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap Qwen3.8-Flash-Next-faf | 125B | ~6B | no disponible | qwen-community-license-1.0 | `.faf`, optimizado para fastasfuck y Strix Halo |
| ThinkingCap Qwen3.8-Flash-Next (base) | 125B | ~6B | no disponible | qwen-community-license-1.0 | BF16, disponible en Hugging Face |
| Qwen3-235B-A22B (referencia de familia) | 235B | 22B | 128K (típico en la familia) | qwen-community-license-1.0 | safetensors, GGUF, múltiples motores |

La comparación con otras alternativas de la misma categoría (MoE de gran tamaño con activación reducida) queda limitada porque no se dispone de datos de benchmarks de esta release ni del modelo base en la información proporcionada. El competidor más directo es la versión BF16 del mismo modelo base, que ofrece mayor fidelidad numérica pero requiere el doble de memoria y no está optimizada para Strix Halo.

## Limitaciones y advertencias

- El formato `.faf` es propietario del motor fastasfuck; no es portable a vLLM, llama.cpp, Ollama ni TGI, lo que limita su uso fuera del stack indicado.
- El modelo está optimizado exclusivamente para AMD gfx1151 (RDNA 3.5); no se garantiza funcionamiento en otras GPUs.
- La licencia qwen-community-license-1.0 impone restricciones al uso comercial que deben revisarse antes de desplegar en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad factual en la información disponible.
- Idiomas soportados no documentados oficialmente; la calibración incluye inglés y ruso, pero el comportamiento en castellano no está verificado.
- Longitud de contexto no disponible, lo que impide planificar despliegues con prompts largos.
- La cuantización q4g128 introduce un error RMS del 13,2%-15,9% en las capas objetivo; aunque la KL se reduce un 30,7% frente a RTN, sigue existiendo degradación respecto a BF16.
- El corpus de calibración es reducido (61.440 tokens) y podría no representar dominios distintos a código, documentación y matemáticas.
- No se han publicado benchmarks estándar que permitan comparar su calidad con modelos similares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cheblan/ThinkingCap-Qwen3.8-Flash-Next-faf
- Modelo base: https://huggingface.co/bottlecapai/ThinkingCap-Qwen3.8-Flash-Next
- Repositorio del motor fastasfuck: https://github.com/Cheblan/fastasfuck
- Colección de cuantizaciones fastasfuck: https://huggingface.co/collections/Cheblan/fastasfuck-quantizations
- Licencia: https://huggingface.co/Cheblan/ThinkingCap-Qwen3.8-Flash-Next-faf/blob/main/LICENSE
