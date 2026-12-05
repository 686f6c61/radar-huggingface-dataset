# cbarkinozer/Qwen3-0.6B-Base-Looped-L12-15x2

## Resumen

Qwen3-0.6B-Base-Looped-L12-15x2 es una variante del modelo Qwen3-0.6B-Base de Alibaba Qwen, publicada por el usuario cbarkinozer en Hugging Face. Se trata de un experimento de replicación de la receta de "looping sin entrenamiento" (training-free looped transformers) descrita en el artículo arXiv:2605.23872 de Chen et al. (2026). El autor duplica las capas del decodificador 12 a 15 para que se ejecuten dos veces en secuencia, aplicando un amortiguamiento (damping) de α = 0.5 sobre las proyecciones de salida de cada copia, sin reentrenar ni añadir parámetros nuevos: las cuatro capas extra son copias literales de las originales.

El modelo resuelve un problema de investigación: comprobar si la recurrencia en profundidad (depth-recurrence) mejora el razonamiento de un modelo pequeño sin coste de entrenamiento. El resultado principal es una mejora de +8,71 puntos porcentuales en ARC-Easy acc_norm (de 57,95 a 66,67), aunque con un empeoramiento de −1,69 pp en HellaSwag y un aumento del 2,9% en perplejidad sobre WikiText-2. El autor es explícito en que buena parte de la ganancia proviene del amortiguamiento de las actualizaciones de la ventana, no solo de la profundidad extra.

Arquitectura transformer decoder-only de Qwen3, con 32 capas efectivas tras el looping (frente a las 28 originales) y 659 millones de parámetros. Es un modelo base sin ajuste conversacional (no chat), pensado para evaluación e investigación más que para producción directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con layer-looping de las capas 12-15 (K=2) |
| Parametros totales | 658.973.696 (659M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors, dtype auto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.3 GB de repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base (revision `da87bfb608c14b7cf20ba1ce41287e8de496c0cd`) y aplica una modificación puramente estructural: el orden de capas pasa de `0..27` a `0..15, 12..15, 16..27` en orden de bloque, de modo que las capas 12 a 15 se ejecutan dos veces. Las proyecciones `o_proj` y `down_proj` de cada copia de la ventana se escalan por α = 0.5. Como Qwen3 es pre-norm con salidas de rama sin sesgo, escalar esas proyecciones equivale exactamente a `h ← h + α·f(h)` por rama, lo que amortigua la actualización residual de cada pasada. α = 0.5 es representable de forma exacta en bf16.

No hay entrenamiento, datos nuevos ni ajuste fino: es un checkpoint con loaders estándar y KV cache convencional. El autor documenta la procedencia en `looping.json` (hashes SHA-256 de origen, mapa de capas, tensores escalados y hashes de salida) y verificó que el checkpoint cargado coincide byte a byte con el evaluado, con una diferencia máxima de logits de 0.0 frente a una referencia independiente en CPU fp32. La evaluación se realizó con `transformers` 5.25.0.

## Capacidades

- Generación de texto autoregresiva (modelo base, sin ajuste conversacional ni de instrucciones).
- Razonamiento de sentido común y respuesta a preguntas de opción múltiple (evaluado en ARC-Easy y ARC-Challenge).
- Comprensión lectora y continuidad de texto (evaluado en HellaSwag).
- Capacidad multilingüe: no documentada en la información disponible; hereda lo que tenga Qwen3-0.6B-Base, sin verificación específica.
- Soporte de tool calling / function calling: no disponible (es un modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa.
- Capacidades especiales: no se documentan modos de pensamiento (thinking mode), visión ni audio. El modelo no incluye etiquetas think.
- Reducción de repetición en generación greedy: rep-4 baja de 0,453 a 0,327 y la fracción de bucles de 0,31 a 0,25 respecto al base.

## Casos de uso

- Investigación sobre recurrencia en profundidad: sirve como checkpoint de referencia reproducible para estudiar el efecto del layer-looping con amortiguamiento, ya que incluye hashes de procedencia y comparaciones controladas frente al modelo base.
- Evaluación comparativa de recetas de looping: permite contrastar la receta publicada (layer order, window damping) frente a la variante de este autor (block order, branch damping) sobre los mismos ítems y con intervalos de confianza emparejados.
- Experimentos de calibración de scoring en opción múltiple: el modelo reduce la brecha entre acc y acc_norm en ARC-Easy de 7,4 pp a 3,0 pp, lo que lo hace útil para estudiar normalización por longitud en evaluación de modelos pequeños.
- Prototipado de bajo coste en hardware de consumo: con 659M de parámetros y 1,3 GB de pesos, cabe en GPUs de consumo y permite iterar rápidamente en experimentos de arquitectura sin infraestructura dedicada.
- Generación de texto base para tareas de continuación y perplejidad: útil como línea base en estudios de modelado de lenguaje (WikiText-2), aunque con una penalización del 2,9% en perplejidad frente al original.
- Docencia y divulgación sobre arquitecturas transformer: el cambio de orden de capas y el amortiguamiento son fáciles de inspeccionar y explicar, con código de carga estándar en `transformers`.

## Benchmarks y rendimiento

Evaluación emparejada frente al modelo base intacto, mismos ítems, fp32, lm-eval 0.4.11, 0-shot, RTX 4090, semilla 1234. Intervalos de confianza bootstrap emparejados al 95%; significación con McNemar exacto y corrección de Holm.

| Tarea | Original | Este modelo | Δ pp [IC 95%] |
|---|---:|---:|---:|
| ARC-Easy acc_norm | 57,95 | 66,67 | +8,71 [+7,24, +10,19] (p < 1e-30) |
| ARC-Challenge acc_norm | 38,14 | 39,42 | +1,28 [−0,60, +3,16] (no significativo) |
| HellaSwag acc_norm | 53,75 | 52,06 | −1,69 [−2,06, −1,32] |
| Macro 0-shot | 49,95 | 52,72 | +2,77 [+1,96, +3,58] |
| Perplejidad WikiText-2 (palabra) ↓ | 18,64 | 19,18 | +2,9% |

Comparación con otras variantes del mismo estudio (ventana 12-15):

| Variante | Δ ARC-Easy pp | Δ HellaSwag pp | Δ Perplejidad |
|---|---:|---:|---:|
| Receta publicada (layer order, window damping) | +3,07 | −0,18 | +0,8% |
| Este modelo (block order, branch damping) | +8,71 | −1,69 | +2,9% |
| Solo shrinkage: una pasada, ramas ×0,75, sin profundidad extra | +4,08 | −1,19 | +1,7% |
| Loop ingenuo (sin damping) | +2,23 | −0,80 | +8,3% |

La ejecución de la receta publicada por parte del autor alcanza ARC-Easy 61,03, frente al 61,15-61,2 publicado, y el modelo base reproduce exactamente la línea base fp32 publicada (acc 65,32 / acc_norm 57,95).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp16/bf16 (pesos) más overhead de activaciones y KV cache; en fp32, unos 2,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 4090, A100 o H100 no son necesarias para este tamaño, pero se usaron en la evaluación (RTX 4090 para los benchmarks).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo (RTX 3060 en adelante) e incluso en CPU para inferencia lenta.
- Opciones de despliegue: `transformers` (verificado con 5.25.0), text-generation-inference (etiqueta `text-generation-inference` presente), endpoints compatibles; llama.cpp, Ollama o vLLM no están verificados en la información disponible.
- Latencia y throughput: en fp32 con HF y batch 1, la decodificación corre a 0,92× la velocidad del modelo original (el coste del looping es un 8% adicional en decode).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ARC-Easy acc_norm | HellaSwag acc_norm | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen3-0.6B-Base (original) | 596M | No disponible | 57,95 | 53,75 | Apache 2.0 | Hugging Face |
| Este modelo (Looped L12-15x2) | 659M | No disponible | 66,67 | 52,06 | Apache 2.0 | Hugging Face |
| Variante receta publicada (mismo estudio) | ~659M | No disponible | 61,03 (replicado) | ~53,57 | Apache 2.0 | No disponible como checkpoint público verificado |

No se dispone de datos de benchmarks de otros modelos de tamaño similar (por ejemplo, variantes de 0,5B de otras familias) en la información proporcionada, por lo que la comparación se limita a las variantes del mismo estudio.

## Limitaciones y advertencias

- La ganancia se concentra en ARC-Easy; en ARC-Challenge la mejora (+1,28 pp) no es estadísticamente significativa.
- HellaSwag empeora (−1,69 pp) y la perplejidad sobre WikiText-2 aumenta un 2,9%, lo que indica un posible deterioro en modelado de lenguaje general.
- El propio autor señala que buena parte de la mejora proviene del amortiguamiento/shrinkage de la ventana y no de la profundidad extra: la variante "solo shrinkage" sin looping ya obtiene +4,08 pp.
- Parte de la ganancia en ARC-Easy se atribuye a una mejor calibración de la normalización por longitud (la brecha acc/acc_norm se reduce de 7,4 a 3,0 pp), no necesariamente a mejor razonamiento.
- Es un modelo base sin ajuste conversacional ni de instrucciones; no es adecuado para uso directo en chat o agentes sin ajuste posterior.
- Riesgo de alucinación inherente a un modelo de 659M parámetros; no se documentan evaluaciones de veracidad.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Qwen3-0.6B-Base.
- Idiomas soportados no verificados; el rendimiento multilingüe no está evaluado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación con métricas mixtas; no se recomienda para producción sin validación específica.
- Longitud de contexto no documentada en la información proporcionada; conviene consultar la del modelo base.
- El modelo es de diciembre de 2026 y tiene 0 descargas y 0 likes: no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbarkinozer/Qwen3-0.6B-Base-Looped-L12-15x2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Artículo de referencia: Chen et al., *Training-Free Looped Transformers*, arXiv:2605.23872 (2026), https://arxiv.org/abs/2605.23872
- Dataset ARC (AI2 Reasoning Challenge, Clark et al. 2018, CC BY-SA 4.0): https://allenai.org/data/arc
