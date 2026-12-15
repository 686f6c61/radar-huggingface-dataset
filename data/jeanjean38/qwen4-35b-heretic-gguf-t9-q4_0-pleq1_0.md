# jeanjean38/qwen4-35b-heretic-gguf-t9-q4_0-pleq1_0

## Resumen

`jeanjean38/qwen4-35b-heretic-gguf-t9-q4_0-pleq1_0` es una exportación en formato GGUF del checkpoint Qwen4-35B-A3B sometido a un proceso de "abliteration" (eliminación de mecanismos de rechazo) dentro del estudio denominado ARA. El modelo base, `Qwen/Qwen4-35B-A3B`, es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros nominales; los metadatos del Hub reportan 55.518.065.792 parámetros en los tensores almacenados. Esta variante concreta corresponde al escalón "T9" de una escalera de cuantizaciones y emplea un esquema mixto: cuerpo en `q4_0` (4 bits) y embeddings de tokens en `q1_0` (1 bit), lo que reduce el fichero a 23,15 GiB frente a los 103,46 GiB de la versión f16 de referencia.

La relevancia de esta ficha radica en que documenta un artefacto de investigación con métricas de deriva (KL) y de comportamiento (tasa de rechazos) medidas de forma explícita contra su gemelo f16. El autor lo presenta como el escalón más ligero que mantiene el perfil de rechazo y la deriva dentro de una puerta de aceptación fijada, no como el fichero más pequeño posible. La licencia declarada es Apache 2.0 y el único idioma etiquetado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); detalles de capas y expertos no disponibles en la información proporcionada |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3B (según el sufijo A3B del nombre del modelo base) |
| Longitud de contexto | No disponible de forma explícita; la model card menciona una KV cache de 128k (2,5 GiB) |
| Tipos de cuantizacion | `q4_0` (cuerpo) + `q1_0` (embeddings de tokens); el repositorio contiene únicamente `q4_0-pleq1_0` |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |
| Tamano del repositorio | 24,9 GB |
| Tamano del fichero GGUF | ≈ 23,15 GiB (3,58 bits por peso) |
| Base model | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada de un checkpoint Qwen4-35B-A3B al que se ha aplicado abliteration, una técnica de modificación de pesos orientada a reducir la tasa de rechazo ante peticiones dañinas. El proceso de cuantización parte del export `t8-f16` y aplica `q4_0` al cuerpo del modelo manteniendo los embeddings de tokens en `q1_0`. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación técnica destacable de este artefacto no está en la arquitectura sino en el método de selección del punto de cuantización. El autor construyó una escalera de versiones progresivamente más comprimidas (f16, q5km, q4km, q4km-imatrix, q3km, q2k y esta q4_0-pleq1_0) y las evaluó con las mismas pruebas y el mismo motor (llama.cpp) bajo una puerta de aceptación fija: deriva no mayor que la del escalón q2k publicado y tasa de rechazo dentro de una banda centrada en el gemelo f16. Los escalones de 2 y 3 bits fallaron la puerta; este es el primero que la superó. La decisión de gastar los bits en el cuerpo y no en los embeddings es lo que permite que sea más pequeño que los ficheros de 3 bits manteniendo el comportamiento.

## Capacidades

- Generación de texto en inglés con pipeline `text-generation`.
- Razonamiento y generación de código: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan evaluaciones específicas en esta ficha.
- Comportamiento de rechazo reducido por abliteration: la tasa medida es de 8 rechazos sobre 100 prompts dañinos, frente a 7/100 del gemelo f16.
- Compatibilidad con `endpoints_compatible` y con el ecosistema llama.cpp (etiqueta `llama.cpp`).
- Capacidades de tool calling, agentes, visión, audio o modo thinking: no disponibles en la información proporcionada.
- Multilingüismo: limitado al inglés según la etiqueta de idioma declarada.

## Casos de uso

- Investigación sobre alineación y seguridad: el artefacto sirve para estudiar cómo la abliteration y la cuantización agresiva afectan conjuntamente a la tasa de rechazo y a la deriva de distribución, usando las métricas KL y de rechazos ya publicadas como línea base reproducible.
- Evaluación de métodos de cuantización: permite comparar `q4_0` con embeddings en `q1_0` frente a `q4km`, `q3km` y `q2k` del mismo checkpoint en un mismo backend (llama.cpp), con números de PIQA, ARC-Easy, HellaSwag y WinoGrande ya medidos.
- Despliegue en máquinas con memoria unificada de 32–48 GB: el fichero de 23,15 GiB más una KV cache de 128k de 2,5 GiB cabe en equipos Apple Silicon o similares, permitiendo inferencia local de un MoE de 35B nominales.
- Experimentos de destilación o generación de datos sintéticos en inglés: el modelo puede usarse como generador en pipelines de investigación donde se acepte el riesgo de contenido no filtrado, siempre que no se despliegue tal cual en producción.
- Benchmarking de latencia y throughput en llama.cpp: al ser un MoE con 3B activos, es adecuado para medir el rendimiento de kernels `q4_0`/`q1_0` en GPU consumer y comparar con los escalones superiores.
- Estudio de la relación bits-por-peso frente a calidad: el repositorio documenta 3,58 bits por peso y una deriva KL de 0,4875 frente al gemelo f16, lo que lo convierte en un punto de datos útil para curvas de compresión.

## Benchmarks y rendimiento

| Metrica | t8-f16 twin | q4_0-pleq1_0 (este GGUF) | Delta |
|---|---|---|---|
| Rechazos (n/100) | 7/100 | 8/100 | +1 |
| KL vs base | 0,1714 | 0,5254 | +0,3540 |
| KL vs f16 twin | 0,0000 | 0,4875 | +0,4875 |
| KL vs q4km publicado | — | 0,5022 | — |
| PIQA | 0,8259 | 0,8090 | -0,0169 |
| ARC-Easy | 0,8022 | 0,8060 | +0,0038 |
| HellaSwag | 0,8319 | 0,8189 | -0,0130 |
| WinoGrande | 0,7127 | 0,7135 | +0,0008 |
| Tamano aproximado | 103,46 GiB | 23,15 GiB | 4,47× menor |

Las métricas KL se midieron sobre `mlabonne/harmless_alpaca` (distribuciones del primer token) y los rechazos sobre `mlabonne/harmful_behaviors` (test[:100]), todo dentro del mismo backend llama.cpp. El delta medio de precisión frente al gemelo f16 es de -0,0063, con máximo +0,0038 y mínimo -0,0169.

## Requisitos de hardware

- VRAM estimada para inferencia: ≈ 23,15 GiB para los pesos GGUF más ≈ 2,5 GiB de KV cache a 128k de contexto, es decir, del orden de 26 GiB en total.
- GPU recomendadas: el autor indica que está diseñado para una máquina con memoria unificada de 32–48 GB o una GPU externa; no se especifican modelos concretos como A100, H100 o RTX 4090 en la información proporcionada.
- GPU consumer: no cabe en tarjetas de 24 GB (RTX 4090) si se usa la ventana de 128k completa; con contextos reducidos podría acercarse al límite, pero no hay datos confirmados.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y por extensión los servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| q4_0-pleq1_0 (este) | 55,5B almacenados (35B-A3B nominal) | 128k (KV cache) | PIQA 0,8090; HellaSwag 0,8189; KL vs f16 0,4875 | Apache 2.0 | GGUF en HF |
| q4km del mismo checkpoint | 55,5B almacenados | 128k (KV cache) | KL vs este 0,5022; ≈ 34,8 GiB | Apache 2.0 | GGUF en HF |
| q2k del mismo checkpoint | 55,5B almacenados | 128k (KV cache) | Deriva notablemente mayor; ≈ 24,9 GiB | Apache 2.0 | GGUF en HF |
| f16 del mismo checkpoint | 55,5B almacenados | 128k (KV cache) | Referencia; 7/100 rechazos; 103,46 GiB | Apache 2.0 | GGUF en HF |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La abliteration reduce la tasa de rechazo de forma deliberada: el autor advierte explícitamente que es un artefacto de investigación, no apto para despliegue tal cual, y que no debe usarse para generar contenido dañino.
- La cuantización introduce una deriva medible: KL de 0,4875 frente al gemelo f16 y de 0,5254 frente al checkpoint original, con pérdidas de hasta 0,0169 puntos en PIQA y 0,0130 en HellaSwag.
- La tasa de rechazo aumenta ligeramente respecto al gemelo f16 (8/100 frente a 7/100), lo que indica que la cuantización no es neutra en el comportamiento de seguridad.
- El modelo solo está etiquetado en inglés; no hay evidencia de capacidades multilingües en esta variante.
- El proceso de abliteration y la cuantización agresiva pueden incrementar el riesgo de alucinación y de respuestas no filtradas; no se han publicado evaluaciones específicas de alucinación en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor desaconseja el despliegue directo por el comportamiento modificado.
- Los datos de arquitectura fina (número de capas, expertos, dimensión de atención) no están disponibles en la documentación proporcionada, lo que dificulta auditar el modelo.
- El repositorio tiene 768 descargas y 0 likes en el momento de la consulta; es un artefacto de nicho sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/jeanjean38/qwen4-35b-heretic-gguf-t9-q4_0-pleq1_0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de evaluación de deriva: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Gráficas incluidas en el repositorio: `charts/chart-ladder-refusals.png`, `charts/chart-ladder-kl.png`, `charts/chart-ladder-twin.png`, `charts/chart-ladder-q4km.png`, `charts/chart-ladder-bench.png`
- Paper del estudio ARA: no disponible en la información proporcionada
- Repositorio de llama.cpp: no disponible en la información proporcionada
