# kingjones777/MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF

## Resumen

MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF es una cuantización en formato GGUF del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, publicada por el usuario kingjones777 y orientada específicamente a GPUs AMD con arquitectura RDNA 3.5, en particular el chip Strix Halo (gfx1151, Ryzen AI Max+ 395). No se trata de un modelo nuevo, sino de un empaquetado de pesos cuantizados en ROCmFP4 (formato FP4 para ROCm) que permite ejecutar el modelo base en hardware AMD con memoria unificada, usando el motor de inferencia Super Roc, un fork de llama.cpp.

El modelo base tiene 34.659.889.792 parámetros (etiquetado como 35B-A3B, lo que sugiere una arquitectura MoE con aproximadamente 3B parámetros activos) y soporta una ventana de contexto de 131.072 tokens según la configuración de ejemplo de la model card. La relevancia de esta publicación radica en que ofrece builds optimizados para un nicho de hardware concreto (AMD Strix Halo) con métricas de rendimiento medidas y publicadas, algo poco habitual en cuantizaciones comunitarias.

El repositorio incluye tres archivos: dos builds del modelo principal (LEAN y LEAN-Q6K-trunk, de 19,85 GB y 20,18 GB respectivamente) y un drafter DSpark en Q8_0 de 0,57 GB para decodificación especulativa. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), segun la nomenclatura 35B-A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 34.659.889.792 (segun metadatos del Hub) |
| Parametros activos | Aproximadamente 3B (inferido de la nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 131.072 tokens (segun el comando de ejemplo de la model card) |
| Tipos de cuantizacion | ROCmFP4 (formato FP4 para ROCm); variantes LEAN y LEAN-Q6K-trunk; drafter en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. La nomenclatura MiniCPM-V-4.7-35B-A3B indica un modelo multimodal de la familia MiniCPM-V de OpenBMB, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, lo que apunta a una arquitectura de mezcla de expertos (MoE). El tag `qwen35moe` presente en el repositorio sugiere que el modelo base podría estar construido sobre una arquitectura derivada de Qwen3.5 MoE, aunque esto no se confirma en la documentación proporcionada.

El trabajo de esta publicación se centra en la cuantización, no en el entrenamiento. Los builds se generaron con la herramienta `superroc-quant` y se evaluaron con `llama-perplexity` sobre el corpus `wiki.test.raw` (n_ctx 512, 320 chunks). El build C (LEAN-Q6K-trunk) aplica cuantización Q6_K a las matrices de atención y recurrentes del tronco, mientras que el build A (LEAN) usa una configuración más agresiva. La perplejidad de referencia del modelo stock en Q4_K_M es 6,9139; el build C obtiene 7,0038 (ratio q = 1,0130, intervalo de confianza al 95 % [1,0091, 1,0169]) y el build A obtiene 7,1329 (ratio q = 1,0317, IC 95 % [1,0274, 1,0360]).

## Capacidades

- Generación de texto conversacional y multimodal (el modelo base es MiniCPM-V, familia orientada a visión-lenguaje).
- Modo de razonamiento ("thinking") activable por petición mediante `chat_template_kwargs.enable_thinking`; desactivado por defecto en el comando de ejemplo.
- Soporte de tool calling / function calling: la model card reporta 7/8 en tool calls requeridos y 7/8 en automáticos.
- Cache de prompt: en el segundo turno se cachearon 6.962 de 6.986 tokens de prompt.
- Capacidades multilingües: no disponible.
- Capacidades de visión: inferidas del nombre MiniCPM-V, pero no detalladas en la información proporcionada.
- Decodificación especulativa mediante el drafter DSpark (solo operativo en Super Roc; el fork público de ROCmFPX no carga el drafter por una discrepancia en el número de tensores: 62 esperados frente a 58 construidos).

## Casos de uso

- Inferencia local en AMD Strix Halo: el caso principal. Con 128 GB de memoria unificada en un Ryzen AI Max+ 395, el modelo cabe completo y alcanza 67,93 tok/s de generación y 1.768,3 tok/s de preprocesamiento de prompt (p1k) en Super Roc 0.20.0.
- Asistente conversacional con contexto largo: la ventana de 131.072 tokens permite mantener conversaciones multi-turno extensas o procesar documentos largos, con cache de prompt que reutiliza hasta 6.962 de 6.986 tokens en el segundo turno.
- Generación de código en local: la model card reporta 68,2 tok/s de media en dos prompts de código, adecuado para autocompletado y generación de fragmentos en entornos de desarrollo sin conexión a la nube.
- Agentes con tool calling: la tasa de 7/8 en tool calls requeridos y automáticos permite integrar el modelo en flujos de agentes que invocan funciones externas, aunque con una tasa de fallo no despreciable (1 de cada 8).
- Evaluación de calidad frente a velocidad: los dos builds permiten elegir entre calidad (build C, perplejidad 1,0130 respecto al stock) y velocidad (build A, 1,15-1,20x más rápido que el stock en Super Roc), útil para experimentar con compromisos de cuantización.
- Despliegue con Lemonade: la model card documenta la integración con Lemonade (`lemonade pull MiniCPM-V-4.7-35B-A3B-ROCmFP4`), lo que facilita su uso en entornos de escritorio con interfaz de chat.
- Investigación sobre cuantización FP4 en ROCm: el repositorio publica metodología de evaluación (perplejidad emparejada, intervalos de confianza, benchmarks de velocidad) que puede servir de referencia para estudiar el impacto de ROCmFP4 en modelos MoE.

## Benchmarks y rendimiento

La model card proporciona métricas de velocidad y calidad, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación los datos disponibles.

Calidad (perplejidad emparejada sobre `wiki.test.raw`, n_ctx 512, 320 chunks):

| Build | Perplejidad | Ratio q vs stock | IC 95 % | Veredicto |
|---|---|---|---|---|
| Stock Q4_K_M | 6,9139 | 1,0000 | — | Referencia |
| C (LEAN-Q6K-trunk) | 7,0038 | 1,0130 | [1,0091, 1,0169] | Pasa el umbral 1,02 |
| A (LEAN) | 7,1329 | 1,0317 | [1,0274, 1,0360] | No pasa el umbral 1,02 |

Velocidad en el fork público de ROCmFPX (commit b41ce12):

| Build | Prefill p1k / p4k / p8k (tok/s) | Decode p1k / p4k / p8k (tok/s) | Código, media (tok/s) |
|---|---|---|---|
| Stock Q4_K_M | 1008,2 / 981,5 / 921,2 | 59,0 / 56,7 / 54,7 | 55,4 |
| C (SPEC2-C) | 1004,6 / 949,8 / 892,2 | 55,3 / 53,5 / 50,5 | 50,7 |
| A (v1-LEAN) | 1061,2 / 996,8 / 933,2 | 60,8 / 58,3 / 55,8 | 55,5 |

Velocidad en Super Roc 0.20.0 (Ryzen AI Max+ 395, 128 GB, una petición a la vez, medido el 2026-11-23):

| Métrica | Valor |
|---|---|
| Tiempo de carga | 13 s |
| Prompt tok/s (p1k) | 1768,3 |
| Prompt tok/s (p8k) | 1842,4 |
| Generación tok/s (p1k) | 67,93 |
| Generación tok/s (p8k) | 62,48 |
| Generación de código tok/s | 68,2 (media de 2 prompts) |
| Tool calls (requeridos / automáticos) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / total) | 6962 / 6986 |
| Contexto cargado | 131.072 tokens |
| Drafter | desactivado |

## Requisitos de hardware

- VRAM/memoria: el build LEAN ocupa 19,85 GB y el LEAN-Q6K-trunk 20,18 GB en disco; el drafter DSpark añade 0,57 GB. En Strix Halo la memoria es unificada (hasta 128 GB en el Ryzen AI Max+ 395), por lo que el modelo cabe holgadamente.
- GPU recomendadas: AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) es el objetivo principal y el único con velocidades publicadas. Hay un build de vista previa para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201), sin velocidades publicadas.
- GPUs consumer: no se documenta compatibilidad con GPUs NVIDIA ni con GPUs AMD de escritorio convencionales; el formato ROCmFP4 está orientado a ROCm. No disponible información sobre RTX 4090 u otras.
- Despliegue: Super Roc (motor propio basado en llama.cpp/ggml), fork público de ROCmFPX, y Lemonade mediante configuración de `llamacpp.rocm_bin`. No se menciona vLLM, Ollama ni TGI.
- Latencia y throughput: en Super Roc 0.20.0 con el build A, 66,53 / 63,36 / 60,73 / 56,61 tok/s de decodificación a 1,6K / 6,3K / 13,4K / 26,8K tokens de contexto. El build C es un 3,5-4,9 % más lento que A en Super Roc. En el fork público, el build A iguala al stock Q4_K_M (55,5 frente a 55,4 tok/s en código) y el build C cae a 50,7 tok/s.
- Si la GPU tiene menos memoria que el modelo, algunas capas pueden residir en memoria del sistema a menor velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF (este) | 34,66B totales (≈3B activos) | 131.072 tokens | Apache 2.0 | GGUF, ROCmFP4, orientado a AMD Strix Halo | Builds LEAN y LEAN-Q6K-trunk con métricas publicadas |
| openbmb/MiniCPM-V-4.7-35B-A3B (base) | 34,66B totales (≈3B activos) | No disponible en la información | Apache 2.0 | Pesos originales en el Hub de OpenBMB | Modelo de referencia; el stock Q4_K_M se usa como baseline en las mediciones |
| Stock Q4_K_M (referencia de comparación) | 34,66B totales | No disponible | Apache 2.0 | GGUF | Perplejidad 6,9139; 55,4 tok/s en código en el fork público |

No se dispone de datos de otros modelos comparables de la misma categoría (multimodales MoE de ~35B) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización ROCmFP4 introduce degradación de calidad medible: el build A tiene un ratio de perplejidad de 1,0317, por encima del umbral de 1,02 que el propio autor considera aceptable; el build C lo cumple (1,0130).
- El drafter DSpark no funciona en el fork público de ROCmFPX (error de carga: 62 tensores esperados frente a 58 construidos); solo opera en Super Roc. El drafter F16 de OpenBMB también es rechazado por el mismo motivo.
- Las velocidades publicadas corresponden exclusivamente a Strix Halo (gfx1151) con Super Roc 0.20.0 y una petición simultánea; no hay datos para otras GPUs AMD ni para concurrencia.
- La tasa de tool calling es 7/8 en llamadas requeridas y automáticas, lo que implica un 12,5 % de fallos en la medición; debe considerarse en flujos de agentes en producción.
- El formato ROCmFP4 está ligado a ROCm y a hardware AMD; no es portable a CUDA ni a GPUs NVIDIA.
- No se dispone de información sobre idiomas soportados, sesgos, riesgo de alucinación ni evaluación de seguridad del modelo base en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero las obligaciones de atribución y las condiciones del modelo base deben verificarse en la ficha de openbmb/MiniCPM-V-4.7-35B-A3B.
- El repositorio tiene 0 likes y 2.653 descargas en el momento de la consulta; es una publicación comunitaria, no oficial de OpenBMB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Release AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issue de reportes para otras GPUs AMD: https://github.com/kingjones30/superroc/issues/4
- Documentación de Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- Fork ROCmFPX: https://github.com/charlie12345/ROCmFPX
