# gostar77/qwen4-35b-a3b-iq6r-radiance

## Resumen

Qwen4-35B-A3B IQ6R es una cuantización de alta fidelidad del modelo multimodal Qwen4-35B-A3B de Qwen, empaquetada en el formato propietario `.rad` del motor de inferencia radiance, orientado a GPUs AMD RDNA4 con ROCm. La cuantización la firma gostar77 y reduce los expertos enrutados del modelo a unos 6 bits mediante GPTQ combinado con códigos trellis (TCQ-16), manteniendo el tronco de atención en int8 rotado y la tabla PLE de n-gramas en BF16 completo. El objetivo es ofrecer una pérdida de calidad mínima frente al modelo original en BF16 (KL media de 0,1566 sobre 651.762 posiciones evaluadas) dentro de un ecosistema, el de AMD, tradicionalmente menos atendido por las herramientas de cuantización.

El modelo parte de Qwen4-35B-A3B, una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con una ventana de contexto entrenada hasta 1M de tokens. Al ser `image-text-to-text`, conserva la torre de visión en BF16, por lo que mantiene capacidades de comprensión de imágenes. La relevancia actual reside en que demuestra que es posible ejecutar un MoE multimodal de este tamaño en hardware de consumo AMD con pérdidas de perplexidad prácticamente nulas (1,000× frente a BF16).

El repositorio incluye cuatro variantes: dos con el bloque MTP nativo de Qwen (calibración corta y mixta corta+larga), una con el drafter DFlash2 de RadixArk y una versión de bajo consumo de RAM que almacena la tabla PLE en E4M3. El tamaño total del repo es de 269,3 GB, aunque cada archivo individual ronda los 48-68 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con GatedDeltaNet, hyper-connections y torre de visión; bloque MTP nativo o drafter DFlash2 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B) por token |
| Longitud de contexto | 262.144+ tokens (entrenado hasta 1M) |
| Tipos de cuantizacion | IQ6R: expertos enrutados a ~6 bits (TCQ-16 + GPTQ), tronco int8 rotado, PLE en BF16 o E4M3 (variante `-ple8`); sin FP8 salvo en `-ple8` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (formato nativo del motor radiance); no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer disperso tipo MoE con 35B parámetros totales y ~3B activos, que incorpora capas GatedDeltaNet (atención lineal con estado recurrente), hyper-connections y una torre de visión para entrada image-text-to-text. La ventana de contexto está entrenada hasta 1M de tokens, y el modelo incluye un bloque MTP (Multi-Token Prediction) nativo para decodificación especulativa.

Esta cuantización no reentrena el modelo: aplica un pipeline de compresión sobre los pesos originales. Los expertos enrutados se cuantizan a 6 bits mediante GPTQ contra Hessians por experto, con códigos trellis TCQ-16 (codebook `mad`, FWHT-128, escalas de fila en f32, tcq_gain 1,24), dejando 38 expertos atípicos en BF16. El tronco (atención, GatedDeltaNet, experto compartido y lm_head) se guarda como int8 rotado con FWHT-128 y GPTQ donde existe Hessian. La calibración se realizó sobre generaciones del propio modelo: 2,44M tokens de corpus corto (máx. 20,8K tokens) para las variantes `-mtp` y `-df2`, y 4,45M tokens mixtos corto+largos (tres trazas agénticas de 563K, 660K y 787K tokens) para `-long-mtp`. La innovación principal es la preservación de la tabla PLE de n-gramas en BF16 completo (38,15 GiB) alojada en RAM del host, lo que permite mantener precisión en esa componente crítica mientras se comprime agresivamente el resto.

## Capacidades

- Generación de texto y razonamiento multi-step, heredados del modelo base Qwen4-35B-A3B.
- Comprensión de imágenes (pipeline image-text-to-text) gracias a la torre de visión conservada en BF16.
- Generación de código y matemáticas, capacidades propias del modelo base.
- Decodificación especulativa mediante bloque MTP nativo (variantes `-mtp` y `-long-mtp`) o drafter DFlash2 con `block_size=8` (7 tokens por pasada).
- Soporte de contexto largo: ventana entrenada hasta 1M de tokens, con calibración específica para trazas agénticas largas en la variante `-long-mtp`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Inferencia local en GPUs AMD RDNA4: el formato `.rad` y el motor radiance están diseñados específicamente para ROCm y arquitecturas RDNA4, lo que permite ejecutar un MoE de 35B en hardware de consumo AMD donde otras herramientas no ofrecen soporte nativo.
- Procesamiento de documentos largos con imágenes: la ventana de 1M tokens y la torre de visión permiten analizar informes, contratos o expedientes con decenas de páginas y figuras intercaladas en una sola pasada.
- Trazas agénticas de contexto largo: la variante `-long-mtp` se calibró sobre trazas de 563K-787K tokens, lo que la hace adecuada para agentes que mantienen historiales extensos de herramientas y observaciones.
- Generación de código asistida en estaciones de trabajo con GPU AMD: el modelo base cubre código y el formato comprimido reduce los requisitos de VRAM frente a BF16, permitiendo su uso en equipos con 64 GB de RAM y GPUs RDNA4.
- Servicio de inferencia multiusuario con decodificación especulativa: el bloque MTP acelera la generación a 1 y 8 streams según las mediciones del autor, lo que resulta útil para despliegues con concurrencia moderada.
- Investigación en cuantización: el repositorio documenta métricas KL detalladas frente a BF16 y otras cuantizaciones (IQ5R, IQ8R, GGUF de Unsloth), lo que lo convierte en una referencia para estudiar el impacto de esquemas trellis y GPTQ en MoE multimodales.
- Despliegue en máquinas de 64 GB de RAM: la variante `-ple8` (48,45 GiB, tabla PLE en E4M3) reduce el requisito de RAM del host de 40 a ~20 GiB, permitiendo ejecutar el modelo en equipos de gama alta sin GPU de datacenter.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL frente al modelo en BF16 sobre 223 documentos retenidos y 651.762 posiciones evaluadas:

| Modelo | Tamano | KL media | KL mediana | p99 | p99.9 | Top-1 agree | PPL vs BF16 |
|---|---|---|---|---|---|---|---|
| IQ6R (este repo) | 67,2 GiB | 0,1566 | 0,00403 | 3,23 | 11,86 | 91,15 % | 1,000× |
| IQ6R-long (este repo) | 67,5 GiB | 0,1577 | 0,00408 | 3,27 | 11,52 | 91,10 % | 0,995× |
| IQ6R E4M3 PLE (`-ple8`) | 48,4 GiB | 0,1593 | 0,00412 | 3,33 | 11,79 | 91,03 % | 1,001× |
| IQ5R | 63,3 GiB | 0,1648 | 0,00470 | 3,38 | 11,83 | 90,75 % | 1,002× |
| IQ8R-v4 (StillDeadcode) | 54,5 GiB | 0,1570 | 0,00391 | 3,28 | 11,84 | 91,19 % | 0,988× |
| UD-Q8_K_XL GGUF (Unsloth) | 58,0 GiB | 0,1518 | no disponible | no disponible | no disponible | mejor top-1 | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: las variantes `-mtp`, `-long-mtp` y `-df2` colocan 29,0 GiB en las GPUs y el resto (tabla PLE BF16 de 38,15 GiB) en RAM del host. La variante `-ple8` coloca la tabla en E4M3 (19,07 GiB) y requiere unos 20 GiB de RAM del host.
- RAM del host: ~40 GiB para las variantes con PLE en BF16; ~20 GiB para `-ple8`.
- GPU recomendadas: GPUs AMD RDNA4 con ROCm (el motor radiance está construido y medido con radiance 2.6.0 sobre esta arquitectura). No hay soporte indicado para CUDA ni para GPUs NVIDIA.
- GPU de consumo: el diseño apunta a equipos con GPUs RDNA4 de gama alta y 64 GB de RAM de sistema; la variante `-ple8` es la indicada para máquinas de 64 GB.
- Opciones de despliegue: exclusivamente el motor radiance (formato `.rad`); no compatible con vLLM, llama.cpp, Ollama ni TGI en el estado actual.
- Latencia y throughput: el autor indica que la variante `-mtp` es más rápida que DFlash2 en todas las mediciones, a 1 y 8 streams y de 8K a 256K de contexto. IQ8R-v4 decodifica un 13-15 % más lento que IQ6R según las mediciones del autor. No se proporcionan valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL media) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IQ6R (este repo) | 35B totales / 3B activos | 1M (entrenado) | 0,1566 | 67,2-67,5 GiB | Apache 2.0 | radiance (AMD RDNA4) |
| IQ5R (gostar77) | 35B / 3B | 1M | 0,1648 | 63,3 GiB | Apache 2.0 | radiance (AMD RDNA4) |
| IQ8R-v4 (StillDeadcode) | 35B / 3B | 1M | 0,1570 | 54,5 GiB | Apache 2.0 | radiance (AMD RDNA4) |
| UD-Q8_K_XL GGUF (Unsloth) | 35B / 3B | 1M | 0,1518 (mejor KL) | 58,0 GiB (75,3 GiB en `.rad`) | Apache 2.0 | GGUF, convertible a `.rad` |

## Limitaciones y advertencias

- Formato propietario: los pesos solo son utilizables con el motor radiance; no hay conversión a safetensors ni GGUF documentada, lo que limita la portabilidad.
- Dependencia de hardware AMD: el motor está orientado a RDNA4 y ROCm; no se indica soporte para NVIDIA, Apple Silicon ni CPU.
- Requisito de RAM del host elevado: las variantes con PLE en BF16 necesitan ~40 GiB de RAM de sistema además de la VRAM, lo que excluye equipos de 32 GB.
- Riesgo de alucinación: inherente al modelo base; la cuantización no lo corrige y puede amplificarlo ligeramente en posiciones inestables (p99 de KL de 3,23-3,33).
- Idiomas soportados: no documentados en la información disponible; no se puede garantizar cobertura multilingüe más allá del comportamiento del modelo base.
- Sesgos: no se documentan análisis de sesgo específicos para esta cuantización.
- Contexto largo: a 1M de tokens, las diferencias entre variantes quedan dentro del ruido de medición del propio BF16, por lo que no se puede garantizar una ventaja de calidad de una variante sobre otra en ese régimen.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del drafter DFlash2 de RadixArk, que pueden tener términos adicionales.
- Madurez: el repositorio tiene 10 descargas y 7 likes, y fue creado en diciembre de 2026; es un artefacto reciente con poca validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-radiance
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Cuantización IQ5R del mismo autor: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-radiance
- Cuantización IQ8R-v4 de StillDeadcode: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- GGUF UD-Q8_K_XL de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
