# gostar77/qwen4-35b-a3b-iq6r-radiance

## Resumen

Qwen4-35B-A3B IQ6R es una cuantización de precisión mixta del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario gostar77 y empaquetada específicamente para el motor de inferencia radiance sobre GPUs AMD RDNA4 con ROCm. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión que mantiene los expertos enrutados a aproximadamente 6 bits mediante GPTQ combinado con códigos trellis (TCQ-16) y conserva la tabla PLE en BF16 completa, junto con el trunk en int8 rotado y el resto de componentes críticos en BF16.

La relevancia de esta ficha reside en que documenta un caso poco habitual: una cuantización agresiva pero medida con rigor mediante divergencia KL frente al modelo BF16 sobre 651.762 posiciones de 223 documentos retenidos. El autor publica dos variantes del mismo modelo cuantizado que difieren únicamente en el drafter de decodificación especulativa: una con el bloque MTP nativo de Qwen y otra con el drafter DFlash2 de RadixArk. Ambos ficheros comparten pesos byte a byte del modelo principal.

El modelo base es un MoE de 35B parámetros totales y 3B activos, con arquitectura híbrida que incluye atención, GatedDeltaNet y hyper-connections, contexto entrenado de hasta 1M de tokens y ventana operativa declarada de 262.144 o más. La licencia Apache 2.0 del modelo base se mantiene en esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención + GatedDeltaNet + hyper-connections), con vision tower y bloque MTP o drafter DFlash2 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | 262.144+ tokens (entrenado hasta 1M) |
| Tipos de cuantizacion | IQ6R: expertos enrutados 6-bit trellis (TCQ-16, codebook `mad`, FWHT-128, escalas f32 por fila, GPTQ por Hessian, tcq_gain 1.24), 38 expertos outlier en BF16; trunk int8 rotado (FWHT-128, escala bf16 por fila y por 128 de K); router, hyper-connections, normas, gates y conv GDN, embedding, tabla PLE y vision tower en BF16; sin FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor del motor radiance); repo de 144,7 GB con dos ficheros de 67,53 GiB (mtp) y 67,19 GiB (df2) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B parámetros totales y 3B activos por token, combinando capas de atención con GatedDeltaNet (atención lineal con estado recurrente) y mecanismos de hyper-connection (`hc_down`, `hc_up`, `hc_inject`, `hc_norm`) en los residuales. Incluye un vision tower para entrada image-text-to-text y una tabla PLE (n-gram) que en esta conversión se mantiene íntegra en BF16. El entrenamiento original del modelo base no se detalla en la información disponible; esta ficha documenta exclusivamente el proceso de cuantización.

La conversión IQ6R aplica GPTQ contra Hessians por experto sobre los expertos enrutados, con códigos trellis TCQ-16 y rotación FWHT-128, dejando 38 expertos outlier en BF16 para preservar precisión. El trunk (atención, GatedDeltaNet, shared expert y lm_head) se cuantiza a int8 rotado con GPTQ donde existe Hessian y RTN con búsqueda de escala en el resto, con activaciones int8. El autor incluye dos drafters: el bloque MTP nativo de Qwen (con pesos actualizados el 2026-12-07, commit `e45bb952`) y el DFlash2 de RadixArk con `block_size=8` y 7 tokens por pasada. El MTP usa una copia de 2 bits de la cabeza que preselecciona 8 candidatos y los re-puntúa contra la cabeza int8.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 262.144+ tokens.
- Procesamiento image-text-to-text gracias al vision tower conservado en BF16.
- Decodificación especulativa mediante MTP nativo o drafter DFlash2, con ganancia medida en latencia y throughput.
- Razonamiento de múltiples pasos y agentes: el contexto largo y la decodificación especulativa favorecen cargas agénticas.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware AMD RDNA4: el formato `.rad` está construido y medido para el motor radiance sobre ROCm, por lo que es la opción natural para equipos con GPUs AMD de esa generación que quieran ejecutar un MoE de 35B sin depender de CUDA.
- Inferencia de contexto largo en servidor: con 262.144+ tokens y decodificación especulativa MTP, encaja en tareas de resumen de documentación extensa, análisis de repositorios completos o conversaciones con historial muy largo.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text y el vision tower en BF16 permiten extracción de información de PDFs escaneados, capturas o diagramas combinados con texto.
- Servicio multi-stream: el autor reporta mediciones a 1 y 8 streams; el modelo es adecuado para servir varias peticiones concurrentes en una sola GPU con el drafter MTP.
- Evaluación de cuantizaciones: la ficha y la model card publican KL frente a BF16 con controles, lo que lo convierte en referencia para comparar técnicas de cuantización en MoE.
- Prototipado de agentes con contexto masivo: la ventana de 256K permite mantener el estado de un agente con muchas herramientas y pasos sin truncar.
- Investigación en decodificación especulativa: al ofrecer dos drafters sobre los mismos pesos, sirve para comparar MTP frente a DFlash2 en condiciones controladas.

## Benchmarks y rendimiento

Calidad medida como divergencia KL frente al modelo BF16 sobre 223 documentos retenidos y 651.762 posiciones, en radiance 2.6.0, top-128 + cola.

| Run | Mean KL | Median KL | p99 | p99.9 | Top-1 agree | Stable-pos mean KL | PPL vs BF16 |
|---|---|---|---|---|---|---|---|
| IQ6R (este repo, 67,2 GiB) | 0,1566 | 0,00403 | 3,23 | 11,86 | 91,15 % | 0,01386 | 1,000× |
| IQ5R (63,3 GiB) | 0,1648 | 0,00470 | 3,38 | 11,83 | 90,75 % | 0,01495 | 1,002× |
| StillDeadcode IQ8R (54,2 GiB) | 0,1689 | 0,00448 | 3,52 | 12,21 | 90,77 % | 0,01443 | 0,986× |
| keptn KTQ-v1 m523 (43,8 GiB) | 0,1726 | 0,00504 | 3,55 | 12,07 | 90,52 % | 0,01446 | 0,997× |
| rkcth IQ4.3R-RCO (41,6 GiB) | 0,1848 | 0,00687 | 3,60 | 12,02 | 89,77 % | 0,01886 | 1,010× |
| Control: BF16 + KV int8 | 0,1366 | 0,00309 | 2,89 | 11,01 | 91,95 % | 0,00146 | — |
| Control: BF16, prefill batch 4096 | 0,0023 | 0,00000 | 0,05 | 0,38 | 99,63 % | 0,00031 | — |
| Control: BF16 rerun | 0,0000 | 0 | 0 | 0 | 100 % | 0 | — |

El autor advierte que el modelo base es inusualmente sensible a cualquier cambio: solo pasar el KV cache a int8 ya produce un mean KL de 0,137. La columna de posiciones estables (61 % de posiciones donde el control int8-KV mueve menos de 0,01) es la métrica más limpia para comparar cuantizaciones. No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM en GPU: 29,0 GiB por fichero (los 38,15 GiB de la tabla PLE se leen desde RAM del host). El tamaño total en disco es de 67,53 GiB (mtp) y 67,19 GiB (df2).
- RAM del host: al menos 38,15 GiB adicionales para la tabla PLE en BF16.
- GPU recomendadas: AMD RDNA4 con ROCm (el motor radiance está construido para esta familia). No hay soporte declarado para CUDA ni para GPUs NVIDIA en esta conversión.
- GPU de consumo: no disponible; la viabilidad depende de que la GPU RDNA4 disponga de al menos 29 GiB de VRAM y del soporte de radiance.
- Opciones de despliegue: motor radiance 2.6.0 (obligatorio por el formato `.rad`). No compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- Latencia y throughput: el autor indica que el drafter MTP es más rápido que DFlash2 en todas las mediciones, a 1 y 8 streams y de 8K a 256K de contexto, pero no publica cifras absolutas de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Mean KL (mismo corpus) | Licencia | Formato |
|---|---|---|---|---|---|
| IQ6R (este repo) | 67,2 GiB | 262.144+ | 0,1566 | Apache 2.0 | `.rad` (radiance) |
| IQ5R (gostar77) | 63,3 GiB | 262.144+ | 0,1648 | Apache 2.0 | `.rad` (radiance) |
| IQ8R (StillDeadcode) | 54,2 GiB | 262.144+ | 0,1689 | Apache 2.0 | `.rad` (radiance) |
| KTQ-v1 m523 (keptn) | 43,8 GiB | 262.144+ | 0,1726 | Apache 2.0 | `.rad` + plugins radiance-ktq |
| IQ4.3R-RCO (rkcth) | 41,6 GiB | 262.144+ | 0,1848 | Apache 2.0 | `.rad` (radiance) |

Todas las alternativas son cuantizaciones del mismo modelo base Qwen4-35B-A3B, por lo que la comparación se centra en tamaño, calidad medida y requisitos de motor. IQ6R es la más cercana a BF16 en media, mediana, p99, top-1 y posiciones estables, a costa de ser la más grande. IQ5R es 3,9 GiB más pequeña y algo más rápida a 8 streams. IQ8R ocupa menos VRAM en GPU (35,1 GiB frente a 29,0 GiB de IQ6R) pero usa tabla PLE E4M3 en lugar de BF16.

## Limitaciones y advertencias

- Solo funciona con el motor radiance sobre AMD RDNA4 y ROCm; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- Requiere 29 GiB de VRAM más 38,15 GiB de RAM del host para la tabla PLE; el consumo combinado es elevado.
- El modelo base es muy sensible a perturbaciones: el mean KL frente a BF16 incluye cascada de errores tempranos, por lo que no debe interpretarse como error puro de cuantización. Usar la columna de posiciones estables para comparar.
- Los números de KL de otras cuantizaciones (keptn, rkcth) provienen de corpus distintos y no son directamente comparables con los de esta ficha.
- El PPL de IQ8R frente a BF16 sale por debajo de 1 porque el corpus de respuestas fue generado por IQ8R; comparar por KL, no por PPL.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las limitaciones del modelo base.
- Idiomas soportados: no disponible.
- Sesgos conocidos: no disponible.
- Uso comercial: la licencia Apache 2.0 del modelo base se mantiene, pero conviene verificar las condiciones del motor radiance y de los drafters (MTP de Qwen y DFlash2 de RadixArk) para despliegues en producción.
- El repo tiene 0 descargas y 2 likes en el momento de la consulta; es una publicación reciente (creada el 2026-12-06) sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantización IQ5R del mismo autor: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-df2-radiance
- Cuantización IQ8R (StillDeadcode): https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Cuantización KTQ-v1 m523 (keptn): https://huggingface.co/keptn/qwen4-35b-a3b-ktq
- Cuantización IQ4.3R-RCO (rkcth): https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4.3R-RCO
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Plugins radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
