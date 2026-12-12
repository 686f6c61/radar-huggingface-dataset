# beileng/rewrite4-flash-early-nvfp4

## Resumen

`rewrite4-flash-early-nvfp4` es un checkpoint intermedio de la cuarta generación de la familia `rewrite`, un modelo especializado en la reescritura de texto narrativo chino para eliminar el "sabor a IA" (八股, clichés generados por modelos). Lo desarrolla el usuario independiente `beileng` y se construye sobre el modelo base `Qwen/Qwen4-35B-A3B`, del que hereda su arquitectura MoE con 35.000 millones de parámetros totales y solo 3.000 millones activos por token.

El modelo no está pensado para crear o continuar novelas, sino para recibir un fragmento de ficción generado por otro LLM (con anotaciones de probabilidad de cliché) y devolver una reescritura que conserve la trama y los personajes, pero con sintaxis limpia, párrafos bien formateados y una voz más humana. Está orientado al chino y a dominios como la novela web, la novela ligera japonesa contemporánea y el roleplay de taberna.

Este repositorio concreto es una vista previa SFT (pre-RL, paso 2742 de la versión `v18`), publicada en cuantización NVFP4 mixta para despliegue de alto rendimiento con vLLM o SGLang. No es la versión final: el autor anuncia una futura iteración con GRM pairwise y RL BRPO en línea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gated DeltaNet + QSA sparse attention + MoE de 256 expertos con top-8 + PLE/Engram lookup table + HyperConnections + MTP) |
| Parametros totales | 35B (heredados de Qwen4-35B-A3B) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible en la informacion proporcionada (el autor menciona contexto de prueba de 14336 tokens en sus evaluaciones) |
| Tipos de cuantizacion | NVFP4 (W4A4 en expertos enrutados, group_size=16), FP8 en PLE, BF16 en el resto; existe tambien un GGUF Q4_K_M publicado aparte |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt mixed-precision NVFP4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen4-35B-A3B`: un transformer MoE con atención híbrida que combina Gated DeltaNet con QSA (atención dispersa), una capa MoE de 256 expertos enrutados con activación top-8 de grano fino, una tabla de búsqueda PLE (Engram) de 20.500 millones de parámetros, conexiones HyperConnections y una cabeza MTP (multi-token prediction) integrada para decodificación especulativa nativa. Sobre esta base, `beileng` ha realizado un ajuste fino supervisado (SFT) con su dataset `v18`, que incorpora 2.064 muestras de novela ligera japonesa contemporánea corregidas manualmente, además de material clásico previo.

El entrenamiento emplea un scheduler WSD (warmup-stable-decay) con recocido, y aplica un learning rate diferencial de 2x a los expertos enrutados sin weight decay en pasos vacíos, con el objetivo declarado de corregir el infraajuste típico de los MoE dispersos. El checkpoint publicado corresponde al paso 2742 de la fase SFT pura, antes de cualquier RL. La cuantización NVFP4 se calibró con 96 muestras de cuatro dominios mediante forward passes reales sobre el modelo `v18`.

## Capacidades

- Reescritura de ficción en chino con preservación de trama, personajes y hechos.
- Eliminación de clichés y "sabor a IA" en textos generados por otros LLM.
- Diagnóstico interno en modo thinking: identifica personajes, género gramatical, punto de vista y setting antes de reescribir (etiquetas think).
- Anclaje de persona y hablante en diálogos multi-personaje, reduciendo confusiones de género y cambios de perspectiva.
- Formateo de párrafos con separación estricta mediante doble salto de línea (`\n\n`).
- Preservación de idioma de entrada y de etiquetas especiales del frontend (por ejemplo `<MagicStatus>`).
- Capacidad declarada de contenido NSFW en contextos de ficción y roleplay.
- No es un modelo de creación ni de continuación: su tarea es transformar texto existente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; aunque el tag `image-text-to-text` aparece en los metadatos, la model card no documenta entrada multimodal.

## Casos de uso

- Limpieza de manuscritos generados por LLM: un pipeline de edición recibe el borrador de otro modelo con anotaciones de probabilidad de cliché y `rewrite4-flash` devuelve una versión publicable con sintaxis corregida y párrafos normalizados.
- Preedición en plataformas de novela web: editoriales o autores independientes pasan capítulos por el modelo para eliminar fórmulas repetitivas antes de la revisión humana, reduciendo el trabajo de corrección manual.
- Roleplay de taberna (酒馆 RP): el modelo reescribe respuestas de personajes manteniendo la voz y el registro, con anclaje explícito de hablante para evitar confusiones en escenas con varios personajes.
- Localización de estilo para novela ligera japonesa: adaptación de diálogos y narración al registro del chino contemporáneo, aprovechando las 2.064 muestras específicas del dataset `v18`.
- Generación de variantes para A/B testing editorial: con temperatura alta (0,98-1,05) produce reescrituras con baja coincidencia de 4-gramas (0,24-0,30) frente al original, útil para probar distintos tonos sobre el mismo texto.
- Moderación de estilo en comunidades de escritura: detección y reescritura automática de textos marcados como generados por IA, conservando el contenido pero humanizando la forma.
- Despliegue de alto throughput en vLLM o SGLang: gracias a los 3B activos y a la cuantización NVFP4, permite servir la reescritura a múltiples usuarios concurrentes en una sola GPU, con el autor reportando más de 1.200 tok/s en generación de cadenas de pensamiento largas.

## Benchmarks y rendimiento

El autor publica una tabla de evaluación propia sobre 13 textos de distintos géneros, con contexto de 14.336 tokens y muestreo con `min_p=0.08`, `top_p=1.0`, `top_k=-1`. La información disponible solo incluye la primera fila (texto original de entrada); el resto de la tabla está truncada en la model card recibida.

| Modelo / condición | JEV medio (menor es mejor) | Frases residuales ≥0,20 | Frases residuales ≥0,35 | Coincidencia 4-gramas | Ratio de longitud |
|---|---|---|---|---|---|
| Texto AIGC original de entrada | 0,1692 | 173 | 92 | 1,000 | 1,000 |
| rewrite4-flash v18 (resultados completos) | no disponible (tabla truncada) | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 20,9 GB en disco (pesos NVFP4; el autor indica 46,9 GB / 43,66 GiB para el conjunto completo de pesos en su model card, discrepancia no resuelta en la información).
- La cuantización NVFP4 requiere GPUs con soporte de FP4 nativo: Blackwell (B200, RTX 5090) o, en su defecto, kernels compatibles en vLLM/SGLang sobre Hopper con degradación.
- Para el GGUF Q4_K_M alternativo (~31 GB) el autor indica que se puede ejecutar en GPUs de 24 GB mediante `-ot` (offload de tensores) en llama.cpp.
- Opciones de despliegue: vLLM y SGLang para NVFP4; llama.cpp para el GGUF Q4_K_M.
- Throughput declarado por el autor: más de 1.200 tok/s en generación de cadenas de pensamiento largas con múltiples peticiones concurrentes en una sola GPU.
- VRAM estimada para inferencia en BF16 (modelo base sin cuantizar): no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| rewrite4-flash-early-nvfp4 | 35B (MoE) | 3B | no disponible | Apache 2.0 | Reescritura de ficción en chino |
| rewrite4-medium (versión previa del mismo autor) | 27B (denso) | 27B | no disponible | Apache 2.0 | Reescritura de ficción en chino, dataset v15 |
| Qwen4-35B-A3B (modelo base) | 35B (MoE) | 3B | no disponible | no disponible | Modelo generalista multimodal |
| Alternativas especializadas en reescritura de ficción china | no disponible | no disponible | no disponible | no disponible | no disponible |

El autor declara que `rewrite4-flash` es entre 2,5 y 4 veces más rápido que `rewrite4-medium` (27B denso), gracias a la arquitectura MoE con 3B activos y a la decodificación especulativa MTP nativa.

## Limitaciones y advertencias

- Es un checkpoint intermedio de SFT, no la versión final: el autor advierte explícitamente que puede contener comportamientos no pulidos que el RL posterior corregirá.
- Solo soporta chino; no se ha validado su comportamiento en otros idiomas.
- No es un modelo generativo generalista: usarlo para crear o continuar texto en lugar de reescribir probablemente produzca resultados pobres.
- El autor no ha vuelto a ejecutar la batería completa de evaluaciones sobre el paquete cuantizado NVFP4; los resultados de referencia provienen del modelo en FP8.
- Riesgo de alucinación en la fase de diagnóstico interno (puede identificar mal personajes o género gramatical en textos ambiguos), lo que afectaría a la reescritura.
- La model card incluye capacidades NSFW declaradas; su uso en producción requiere moderación adicional según el contexto de despliegue.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `Qwen4-35B-A3B` puede tener condiciones propias que conviene verificar.
- El tag `image-text-to-text` aparece en los metadatos pero la model card no documenta entrada multimodal; no debe asumirse soporte de imagen.
- El autor declara que el modelo es solo para investigación y pide no usarlo para generación ilegal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-early-nvfp4
- Colección de checkpoints tempranos de rewrite4-flash: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Colección principal rewrite4: https://huggingface.co/collections/beileng/rewrite4-6b12da71701a893f6d11a983
- Versión GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-early-q4km
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
