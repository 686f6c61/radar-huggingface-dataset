# chleba/breadchonk-nano-95b

## Resumen

`breadchonk-nano-95b` es un ajuste fino (post-entrenamiento) del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario `chleba` bajo licencia Apache 2.0. Se trata de una mezcla de pesos sin pérdida (lossless merge) verificada bit a bit, entrenada con una receta de RLVR (Reinforcement Learning with Verifiable Rewards) on-policy denominada "Universal v5.4" combinada con un mecanismo de regularización latente JEPA ("Detached 8-DSA-Exit Latent JEPA"). El objetivo declarado es mejorar el razonamiento matemático y la resolución de problemas de satisfacción de restricciones (CSP) manteniendo una divergencia KL mínima respecto al modelo base.

El modelo hereda la arquitectura del base: un transformer MoE de 95B parámetros totales con 7B activos, atención dispersa (32 GDP + 8 Global DSA Sparse MQA), 512 expertos MoE en formato MXFP4 con "Shortcut Latent", un encoder de visión Pixtral ViT de 30 capas, un drafter MTP-3 nativo para decodificación especulativa y una ventana de contexto de 1M tokens. El ajuste se aplicó exclusivamente sobre 32 proyecciones de atención BF16 (capas 5, 12, 21, 30, 39, 48, 57 y 64), sin alterar los expertos enrutados MXFP4, el encoder de visión ni los pesos MTP-3.

La relevancia de esta ficha es limitada pero informativa: se trata de un experimento de investigación con 0 descargas y 0 likes en el momento de la consulta, sin resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) publicados, y con una evaluación propia sobre un canario interno de 80 ejemplos. Sirve como ejemplo de técnica de RLVR sobre modelos MoE de gran escala y de fusión selectiva de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa (32 GDP + 8 Global DSA Sparse MQA), 512 expertos MXFP4 Shortcut Latent, encoder de visión Pixtral ViT de 30 capas, drafter MTP-3 |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), BF16 (proyecciones de atención y otros pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 63.3 GB) |

## Arquitectura y entrenamiento

El modelo base `NemoChonk-Nano-95B-A7B-Preview` emplea una arquitectura MoE de tipo `mistral_large5` con 95B parámetros totales y 7B activos por token, 512 expertos enrutados cuantizados en MXFP4, atención dispersa con 32 cabezas GDP y 8 cabezas Global DSA Sparse MQA, un encoder de visión Pixtral ViT de 30 capas y un drafter MTP-3 para decodificación especulativa nativa. La ventana de contexto es de 1M tokens.

El post-entrenamiento de `breadchonk-nano-95b` se realizó con "Universal v5.4 Pure On-Policy RLVR" (Reinforcement Learning with Verifiable Rewards) y un mecanismo de regularización latente JEPA con 8 salidas DSA desconectadas ("Detached 8-DSA-Exit Latent JEPA"). La fusión de pesos se aplicó estrictamente sobre 32 proyecciones de atención BF16 nativas (`layers.{5,12,21,30,39,48,57,64}.attention.{wq,wk,wv,wo}`) en FP32 con redondeo IEEE-RNE BF16, verificada bit a bit (32/32, `max_abs_diff = 0.0`). No se modificaron los expertos MXFP4, el encoder de visión ni los pesos MTP-3, lo que permite compatibilidad directa con el motor de serving `glm53f-sm80` y con vLLM (`mistral_large5`). La divergencia KL media respecto al base congelado es de 0.00080, y el rango efectivo residual medio pasó de 314.87 a 330.76.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con modo de pensamiento (etiquetas think, formato Tekken v15 con `[THINK]...[/THINK]` y `reasoning_effort: "low" | "high" | "max"`).
- Razonamiento matemático de nivel competición (evaluado en DeepMath-103K y Numina Olympiad en la evaluación propia del autor).
- Resolución de problemas de satisfacción de restricciones (CSP) tipo zebra puzzle 5x4/5x5 con pistas mínimas.
- Inducción de reglas simbólicas (cifrados de dos etapas).
- Cumplimiento estricto de instrucciones multi-restricción (IFEval).
- Soporte de visión mediante el encoder Pixtral ViT (entrada `image_url`).
- Soporte de tool calling / function calling.
- Decodificación especulativa nativa MTP-3 (aproximadamente 301 tok/s en el motor `glm53f-sm80` con 4 GPUs en pipeline paralelo).
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de nivel olimpiada (Numina Olympiad, DeepMath-103K) con modo de pensamiento configurable (`reasoning_effort`), útil en pipelines de verificación simbólica donde se necesita una cadena de razonamiento explícita antes de la respuesta final.
- Resolución de puzzles CSP y planificación con restricciones: la mejora de +20 puntos en `zebra_hard_5x5` (de 80% a 100% en el canario interno) lo hace adecuado para tareas de scheduling, asignación de recursos y configuración con restricciones duras.
- Atención al cliente con contexto largo: la ventana de 1M tokens permite mantener conversaciones multi-turno con historial extenso y documentación de referencia adjunta, siempre que se valide el comportamiento en producción (ver limitaciones).
- Generación de código con tool calling: el soporte de function calling y el formato Tekken v15 permiten integrarlo en agentes que invocan herramientas externas y ejecutan pasos intermedios.
- Procesamiento de documentos con visión: el encoder Pixtral ViT de 30 capas permite extraer información de imágenes y documentos escaneados dentro del mismo pipeline de razonamiento.
- Inducción de reglas y análisis simbólico: tareas de descifrado de dos etapas y detección de patrones, aunque el rendimiento reportado en esta tarea es bajo (30% en el canario interno).
- Serving de alto rendimiento en infraestructura SM80: con `glm53f-sm80` y 4 GPUs en PP4 se obtienen aproximadamente 301 tok/s, adecuado para entornos con GPUs Ampere (A100) donde se prioriza throughput sobre latencia individual.

## Benchmarks y rendimiento

Evaluación propia del autor sobre un canario interno de 80 ejemplos ("Frontier Dev Canary"), decodificación greedy (`temp=0.0`), presupuestos de tokens emparejados `[1536, 3072]`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica (canario interno, n=80) | Base NemoChonk-Nano-95B | breadchonk-nano-95b v1.0 | Delta |
|---|---|---|---|
| Precisión global | 57.50% (46/80) | 61.25% (49/80) | +3.75% |
| zebra_hard_5x5 (n=10) | 80.0% (8/10) | 100.0% (10/10) | +20.0% |
| deepmath_frontier (n=25) | 68.0% (17/25) | 72.0% (18/25) | +4.0% |
| ifeval_rlvr (n=15) | 66.7% (10/15) | 66.7% (10/15) | 0.0% |
| numina_olympiad (n=20) | 40.0% (8/20) | 40.0% (8/20) | 0.0% |
| rule_induction_sym (n=10) | 30.0% (3/10) | 30.0% (3/10) | 0.0% |
| Tasa de truncamiento | 33.75% | 33.75% | 0.0% |
| Tasa de bucle de pensamiento | 20.00% | 16.25% | -3.75% |
| Tokens medios de finalización | 1,723.3 | 1,702.9 | -20.4 tok (-1.2%) |
| Rango efectivo residual medio | 314.87 | 330.76 | +15.89 |
| KL medio vs. base congelado | 0.0000 | 0.00080 | ancla sin pérdida |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo de pesos ocupa 63.3 GB en safetensors; con 95B parámetros totales y expertos MXFP4, el peso en memoria ronda ese orden de magnitud, más el overhead de KV cache para contexto de hasta 1M tokens.
- GPUs recomendadas: el autor documenta serving con `glm53f-sm80` en configuración 4x GPU en pipeline paralelo (PP4), orientado a SM80 (NVIDIA Ampere, por ejemplo A100).
- Cabe en GPU consumer: no disponible; por el tamaño del repo (63.3 GB) y la arquitectura MoE de 95B, no es viable en GPUs consumer de 24 GB sin cuantización adicional no documentada.
- Opciones de despliegue: `glm53f-sm80 serve` (motor nativo SM80, PP4, aproximadamente 301 tok/s) y vLLM con soporte `mistral_large5`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 301 tok/s con `glm53f-sm80` en PP4 y decodificación especulativa MTP-3 nativa. Latencia por petición no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `chleba/breadchonk-nano-95b` | 95B totales / 7B activos | 1M | 61.25% en canario interno (n=80); sin benchmarks estándar | Apache 2.0 | 0 descargas, 0 likes en el momento de la consulta |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B totales / 7B activos | 1M | 57.50% en el mismo canario interno | no disponible en la información proporcionada | Modelo base referenciado por el autor |
| `chleba/breadchonk-nano-95b-lora` (adaptador) | Adaptador LoRA de 16 MB | Hereda del base | No disponible | Apache 2.0 (según el modelo principal) | Bundle complementario del autor |

No se dispone de comparativas con modelos de la misma categoría (otros MoE de ~95B con 7B activos) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado explícitamente; los benchmarks publicados son de razonamiento con respuesta verificable, no de generación abierta.
- Limitaciones de contexto o idioma: la ventana de 1M tokens está documentada, pero no se especifican idiomas soportados; la tasa de truncamiento en el canario interno es del 33.75%, lo que indica que un tercio de las respuestas agotan el presupuesto de tokens.
- Tasa de bucle de pensamiento del 16.25% en el canario interno: riesgo relevante en producción con modo de pensamiento activado.
- Rendimiento bajo en inducción de reglas simbólicas (30%) y en Numina Olympiad (40%) según la evaluación del propio autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` tiene licencia "no disponible" en la información proporcionada; conviene verificar la licencia del base antes de uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo día (2026-12-20), por lo que no hay validación independiente de la comunidad.
- La evaluación se basa en un canario interno de 80 ejemplos del propio autor, sin benchmarks estándar reproducibles ni comparación con modelos de referencia.
- El serving documentado depende de un motor específico (`glm53f-sm80`) orientado a SM80; el soporte en vLLM se menciona pero no se detalla la configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chleba/breadchonk-nano-95b
- Adaptador LoRA complementario: https://huggingface.co/chleba/breadchonk-nano-95b-lora
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
