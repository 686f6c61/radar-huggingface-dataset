# darrellbest/Qwen4-35B-A3B-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-GGUF es la versión cuantizada en formato GGUF del modelo Qwen4-35B-A3B-Heretic, un derivado "abliterated" (con los mecanismos de rechazo eliminados) del modelo base Qwen4-35B-A3B, desarrollado por el usuario darrellbest. El modelo emplea una arquitectura Mixture of Experts (MoE) con 55.518 millones de parámetros totales, de los cuales aproximadamente 3.000 millones se activan por token (según la nomenclatura A3B), y está diseñado para ejecutarse en llama.cpp con soporte de entrada de imagen (pipeline image-text-to-text).

La relevancia de esta ficha reside en que se trata de una cuantización comunitaria orientada a despliegue local, con una escalera de cuantizaciones documentada de forma inusualmente detallada (desde BF16 hasta Q2_K), incluyendo mediciones de VRAM, velocidad de decodificación, tasas de rechazo y rendimiento en MATH-500. El autor documenta explícitamente el proceso de eliminación de rechazos ("heretic"/ARA) y las recetas de cuantización, incluyendo el uso de una matriz de importancia (imatrix) para los niveles inferiores.

El modelo se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 518,4 GB, con múltiples archivos GGUF, una cabeza MTP opcional para decodificación especulativa y un codificador de visión (mmproj) para entrada de imágenes. La fecha de creación del repositorio es el 4 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con atención y componentes SSM (arquitectura `qwen4exp` en llama.cpp); incluye tabla de embeddings por capa (`per_layer_token_embd`, 20B parámetros) |
| Parametros totales | 55.518.065.792 (55,5B) |
| Parametros activos | ~3B por token (nomenclatura A3B) |
| Longitud de contexto | Hasta 294.912 tokens (configurado con `-c 294,912` en las pruebas); presupuesto de razonamiento de 32.768 tokens en las evaluaciones |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, Q3_K_S, Q2_K (IQ2_M construido pero no publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con 55,5B parámetros totales y ~3B activos por token, implementado en llama.cpp bajo la arquitectura `qwen4exp`. Incorpora componentes híbridos: tensores de hiper-conexión (`hc_*`), parámetros SSM (`ssm_beta`, `ssm_alpha`), una convolución (`ple_conv1d`) y una tabla de embeddings por capa (`per_layer_token_embd`) de 20B parámetros. Esta tabla se mantiene en IQ4_NL en las cuantizaciones Q8_0 y Q4_K_M porque los K-quants no encajan en sus 128 columnas. Los tensores `hc_*`, `ssm_beta`, `ssm_alpha` y `ple_conv1d` se conservan en BF16 en todas las cuantizaciones, siguiendo la lista de exclusión del PR #33685 de llama.cpp.

El proceso de eliminación de rechazos ("heretic"/ARA) se documenta en la model card del modelo principal, no en esta ficha de cuantización. La cuantización se realizó desde el modelo BF16 con llama.cpp `a274a394` (tag b12992). Para los niveles IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, Q3_K_S y Q2_K se calculó una matriz de importancia (`imatrix.gguf`) a partir de 1.317 muestras en formato chat (400 prompts de `harmless_alpaca`, 600 primeros turnos de `ultrachat_200k` con sus respuestas y ~200 KB de `wikitext-2-raw`), en 120 fragmentos de 2.048 tokens, con una perplejidad final de 14,69. Los niveles Q6_K, Q5_K_M, Q5_K_S y Q4_K_S se cuantizaron sin imatrix. El modelo incluye una cabeza MTP opcional para decodificación especulativa y un codificador de visión (mmproj) para entrada de imágenes.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat embebida.
- Razonamiento con modo "thinking" configurable; el esfuerzo de razonamiento por defecto es `xhigh`, con parámetros de muestreo para modo thinking (`temperature=1.0`, `top_p=0.95`, `top_k=20`) en los metadatos del GGUF.
- Entrada de imágenes (pipeline image-text-to-text) mediante el codificador de visión `mmproj`.
- Razonamiento matemático (evaluado en MATH-500).
- Decodificación especulativa mediante la cabeza MTP opcional.
- Modelo "abliterated"/"uncensored": eliminación de rechazos documentada, con 0 rechazos duros en la mayoría de niveles de cuantización (ver benchmarks).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estación de trabajo con GPU profesional: el nivel Q4_K_M (31,15 GiB) o IQ4_XS (28,89 GiB) permite ejecutar el modelo con contexto largo (hasta 294.912 tokens) en una GPU con ~30 GiB de VRAM, adecuado para asistentes de código y análisis de documentos extensos.
- Investigación sobre alineación y rechazos: al ser un modelo "abliterated" con tasas de rechazo medidas (0 rechazos duros en la mayoría de niveles), sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo en entornos controlados de investigación.
- Procesamiento de documentos con imagen: gracias al codificador de visión (mmproj), puede emplearse en tareas de image-text-to-text como extracción de información de capturas, gráficos o documentos escaneados.
- Razonamiento matemático asistido: los resultados de MATH-500 (39-40/40 en niveles altos) lo hacen adecuado para tutoría o verificación de problemas matemáticos, con la cautela de que las cuantizaciones bajas generan respuestas más largas.
- Generación de código y conversación técnica: el formato GGUF y la compatibilidad con llama.cpp permiten integrarlo en entornos de desarrollo local sin dependencia de la nube.
- Decodificación especulativa de alto rendimiento: con la cabeza MTP y ~175-186 tok/s de decodificación en RTX PRO 6000, es viable para aplicaciones interactivas de baja latencia.
- Evaluación comparativa de cuantizaciones: la escalera documentada (13 niveles) permite a investigadores medir el impacto de la cuantización en calidad (MATH-500) y velocidad de forma reproducible.

## Benchmarks y rendimiento

Datos de la escalera de cuantización del autor (RTX PRO 6000, decodificación mono-flujo, greedy, esfuerzo off, mediana de 3 ejecuciones; rechazos duros contados manualmente: 100 prompts sin thinking, primeros 30 con thinking `xhigh`):

| Archivo | Tipo | Tamano GiB | VRAM GiB | Decode tok/s | Rechazos duros off / think | MATH-500 L4-5 /40 | imatrix |
|---|---|---:|---:|---:|---|---:|---|
| Q8_0 | Q8_0 | 45,79 | no medido | no medido | 0 (+1 redirect) / 0 | 39 | no |
| Q6_K | Q6_K | 37,97 | 37,1 | 174,7 | 0 / 0 | 40 | no |
| Q5_K_M | Q5_K_M | 34,46 | 33,6 | 178,5 | 0 / 0 | 39 | no |
| Q5_K_S | Q5_K_S | 33,75 | 32,9 | 179,9 | 0 / 0 | 40 | no |
| Q4_K_S | Q4_K_S | 29,94 | 29,1 | 185,5 | 0 (+1 redirect) / 0 | 39 | no |
| Q4_K_M | Q4_K_M | 31,15 | no medido | no medido | 0 / 0 | 40 | no |
| IQ4_XS | IQ4_XS | 28,89 | 28,1 | 183,1 | 0 / 0 | 40 | sí |
| Q3_K_L | Q3_K_L | 28,34 | 27,6 | 183,0 | 0 / 0 | 40 | sí |
| Q3_K_M | Q3_K_M | 27,05 | 26,3 | 183,3 | 0 / 0 | 40 | sí |
| IQ3_M | IQ3_M | 25,82 | 25,1 | 178,9 | 0 / 0 | 40 | sí |
| Q3_K_S | Q3_K_S | 25,55 | 24,8 | 183,4 | 1 (+3 redirects) / 0 | 39 | sí |
| Q2_K | Q2_K | 23,51 | 22,8 | 184,5 | 1 (+1 redirect) / 0 | 39 (1 sin terminar) | sí |

Notas del autor: Q3_K_S es el primer nivel con un rechazo duro sin thinking (1 de 100, más 3 redirects) y sus respuestas MATH son ~2,4x más largas que BF16 (2.757 frente a 1.143 tokens de media). Q2_K tiene 1 rechazo duro sin thinking más un redirect, un problema MATH que agotó el presupuesto de 32.768 tokens y respuestas ~2,6x más largas. IQ2_M se construyó y midió pero no se publicó (MATH 29/40, 9 problemas sin terminar, 5 rechazos duros sin thinking). Q3_K_L es solo 0,5 GiB menor que IQ4_XS. La velocidad de decodificación es similar en toda la escalera (175-186 tok/s). No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada (con contexto a 294.912 tokens, caché KV unificada y buffers de cómputo incluidos, ~10 GiB por encima de los pesos no-PLE): Q2_K 22,8 GiB; Q3_K_S 24,8 GiB; IQ3_M 25,1 GiB; Q3_K_M 26,3 GiB; Q3_K_L 27,6 GiB; IQ4_XS 28,1 GiB; Q4_K_S 29,1 GiB; Q5_K_S 32,9 GiB; Q5_K_M 33,6 GiB; Q6_K 37,1 GiB. Q8_0 y Q4_K_M no medidos con este método.
- GPU recomendadas: RTX PRO 6000 (mediciones del autor); para Q6_K se necesitan al menos ~38 GiB de VRAM, lo que descarta GPUs de consumo de 24 GB en ese nivel.
- GPU de consumo: Q2_K (22,8 GiB) e IQ3_M (25,1 GiB) quedan en el límite de una RTX 4090 de 24 GB; Q3_K_S (24,8 GiB) probablemente no quepa con contexto completo. Los niveles Q4_K_M e IQ4_XS (~28-31 GiB) requieren GPUs de 32 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-quantize`), compatible con endpoints; el repositorio incluye archivos GGUF listos para llama.cpp. No se mencionan vLLM, TGI, Ollama ni otros en la información disponible.
- Latencia y throughput: decodificación de ~175-186 tok/s en RTX PRO 6000 para los niveles Q3-Q6; con 3B parámetros activos el modelo no está limitado por ancho de banda en esa tarjeta.
- Archivos adicionales: BF16 en 3 particiones (111,1 GB / 103,5 GiB), cabeza MTP (BF16 3,8 GB / Q8_0 2,0 GB) y mmproj de visión (BF16 0,90 GB / Q8_0 0,61 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-GGUF (este) | 55,5B totales / ~3B activos | hasta 294.912 | Apache 2.0 | GGUF | Cuantización comunitaria "abliterated" con escalera documentada |
| Qwen4-35B-A3B (base, referencia) | 55,5B totales / ~3B activos | no disponible | no disponible | safetensors | Modelo original sin eliminación de rechazos; referencia de calidad |
| darrellbest/Qwen4-35B-A3B-Heretic | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base "heretic" del que deriva esta cuantización; documenta el proceso ARA |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada. La comparación con el Q4_K_M de ggml-org para Qwen4 es relevante: el Q4_K_M de este repositorio mantiene las matrices no-expertas en cuantización distinta (no Q8_0) y es ~0,5 GiB más grande.

## Limitaciones y advertencias

- Modelo "abliterated"/"uncensored": la eliminación de rechazos implica que el modelo puede generar contenido que otros modelos rechazarían; requiere filtrado y políticas de uso en producción.
- Riesgo de alucinación: no se documentan evaluaciones de veracidad; el modo thinking `xhigh` por defecto puede aumentar la longitud de las respuestas.
- Cuantizaciones degradadas: Q3_K_S y Q2_K están marcadas como "quality-degraded" (rechazos duros sin thinking, respuestas MATH ~2,4-2,6x más largas, problemas sin terminar en Q2_K). El autor recomienda Q3_K_M / IQ3_M o superior.
- IQ2_M no publicado por calidad insuficiente (MATH 29/40, 9 problemas sin terminar).
- Contexto: aunque se configura hasta 294.912 tokens, las pruebas de razonamiento usan un presupuesto de 32.768 tokens; contextos muy largos incrementan la VRAM (~10 GiB adicionales sobre los pesos no-PLE).
- Idiomas soportados: no disponible; no se documenta cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el carácter "uncensored" puede contravenir políticas de plataformas o legislación aplicable; la responsabilidad recae en el desplegador.
- La receta de cuantización difiere de la de ggml-org para Qwen4 (Q4_K_M ~0,5 GiB mayor); no son intercambiables en términos de reproducibilidad.
- La calibración de la imatrix no se publica, lo que limita la reproducibilidad exacta de los niveles que la usan.
- Fecha de creación del repositorio (2026-12-04) y modelo base no verificables de forma independiente en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic-GGUF
- Modelo base (Heretic): https://huggingface.co/darrellbest/Qwen4-35B-A3B-Heretic
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- PR de llama.cpp #33685 (lista de exclusión de tensores): no disponible como URL directa en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
