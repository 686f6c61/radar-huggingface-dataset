# jx25520/clover-35b-a3b-preview-NVFP4-basalt

## Resumen

Clover-35B-A3B-Preview NVFP4 (Basalt AR pack) es una cuantización en formato NVFP4 del modelo base Clover/Clover-35B-A3B-Preview, un modelo de arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token. La ficha corresponde a la variante publicada por el usuario jx25520, empaquetada específicamente para el runtime basalt v0.10.0 y distribuida en formato safetensors con un tamaño de repositorio de 21,2 GB (19,77 GiB según la model card).

El interés de esta versión radica en que combina una cuantización agresiva a 4 bits (NVFP4) con decodificación autoregresiva pura, sin decodificación especulativa, manteniendo un rendimiento declarado de aproximadamente 64 tokens por segundo de forma estable independientemente de la longitud de salida. La model card reporta resultados destacados en GPQA (80,0%) y BFCL de tool calling (77,5%), aunque con un rendimiento muy bajo en coding duro (3/40 en bcb40). El modelo está orientado a despliegues con el runtime basalt, no con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) autoregresiva, transformer |
| Parametros totales | 35B (según nombre del modelo base) |
| Parametros activos | 3B (según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato específico NVIDIA) |
| Idiomas soportados | no disponible |
| Licencia | other (no especificada en detalle) |
| Formato de pesos | safetensors (empaquetado para runtime basalt v0.10.0) |

## Arquitectura y entrenamiento

El modelo base Clover-35B-A3B-Preview emplea una arquitectura Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite un coste computacional por token equivalente a un modelo denso de ~3B. Esta variante concreta es una cuantización NVFP4 (formato de 4 bits promovido por NVIDIA para GPU Blackwell y H100) que reduce el peso del modelo a 19,77 GiB, permitiendo su despliegue en GPUs con menos de 24 GB de VRAM.

La model card indica que el runtime utiliza decodificación autoregresiva pura, sin especulación, y que el rendimiento en velocidad es plano (~64 tok/s) independientemente de la longitud de salida, con una batería de pruebas que cubre salidas de 512, 2.048 y 8.000 tokens (65, 65 y 64 tok/s respectivamente). No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se detalla si el modelo base incorpora innovaciones como attention lineal o decodificación especulativa (de hecho, esta versión explícitamente no usa especulación).

## Capacidades

- Generación de texto autoregresiva en inglés (idiomas no confirmados).
- Tool calling / function calling: la model card reporta un 77,5% en BFCL 40.
- Razonamiento científico y QA de dominio: 80,0% en GPQA 50.
- Razonamiento multi-paso y agentes: implícito por el soporte de tool calling, aunque no hay datos específicos de benchmarks de agentes.
- Capacidad de coding limitada: 3/40 en bcb40 (hard coding), lo que sugiere un rendimiento pobre en tareas de programación complejas.
- No se mencionan capacidades de visión, audio ni modo "thinking" explícito.
- No se especifican capacidades multilingües.

## Casos de uso

- Asistentes de atención al cliente con tool calling: el modelo obtiene un 77,5% en BFCL 40, lo que lo hace adecuado para flujos donde el modelo debe invocar APIs externas (consultas de pedidos, gestión de tickets) en conversaciones multi-turno. La ventana de contexto no está documentada, por lo que habría que validar el límite real en producción.
- Razonamiento científico y soporte a investigación: el 80,0% en GPQA 50 lo sitúa por encima de la referencia BF16 alojada (66%) según la model card, lo que lo hace útil para responder preguntas técnicas de química, física o biología en herramientas internas de documentación científica.
- Despliegue en GPUs de consumo o de gama media: al ocupar 19,77 GiB en NVFP4, cabe en GPUs con 24 GB (RTX 4090, RTX 3090) y en GPUs de centro de datos con NVFP4 nativo (H100, Blackwell), permitiendo servir un MoE de 35B en hardware asequible.
- Servicio de inferencia con latencia predecible: el throughput plano de ~64 tok/s independientemente de la longitud de salida (512 a 8.000 tokens) facilita el dimensionamiento de SLA en servicios de generación de texto largo, como resúmenes o generación de informes.
- Prototipado de agentes con tool calling en entornos controlados: el runtime basalt v0.10.0 ofrece un servidor HTTP (`basalt serve --model-dir . --port 8080`) que permite integrar el modelo en pipelines de agentes mediante API REST, aunque requiere validar el rendimiento en coding antes de usarlo en tareas de generación de código.
- Evaluación comparativa de cuantizaciones: el repositorio asociado (jx25520/clover-35b-quant-battery) publica resultados de cuatro variantes, lo que permite usar esta versión como referencia para estudiar el impacto de NVFP4 frente a GGUF y BF16 en tareas de razonamiento y tool calling.
- No se recomienda para generación de código en producción: el 3/40 en bcb40 indica una degradación severa en coding duro, por lo que tareas como autocompletado, refactorización o generación de tests deberían delegarse a otro modelo.

## Benchmarks y rendimiento

| Suite | Resultado | Decode medio | Notas |
|---|---|---|---|
| BFCL 40 (tool calling) | 77,5% | 64,7 tok/s | — |
| GPQA 50 (science QA) | 80,0% | 63,6 tok/s | Supera la referencia BF16 alojada (66%) según la model card |
| bcb40 (hard coding) | 3/40 | 63,3 tok/s | Rendimiento muy bajo |
| Barrido de longitud de salida (512 / 2.048 / 8.000 tokens) | — | 65 / 65 / 64 tok/s | Throughput plano |

Los resultados provienen de la model card del autor de la cuantización y del dataset jx25520/clover-35b-quant-battery. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20 GB en NVFP4 (19,77 GiB de pesos), más overhead de KV cache y runtime; se recomienda al menos 24 GB para margen operativo.
- GPUs recomendadas: NVIDIA H100 (soporte NVFP4 nativo), GPUs Blackwell (B100/B200), y GPUs con 24 GB o más para ejecución en modo cuantizado (RTX 4090, RTX 3090, A5000, L40S).
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB), siempre que el runtime basalt v0.10.0 soporte el formato NVFP4 en esas arquitecturas; no se garantiza compatibilidad con GPUs sin soporte FP4 nativo.
- Opciones de despliegue: exclusivamente basalt v0.10.0 (`basalt serve --model-dir . --port 8080`). La model card indica explícitamente que no es compatible con llama.cpp estándar. No se mencionan vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput estimados: ~64 tok/s de decodificación de forma estable, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clover-35B-A3B-Preview NVFP4 (esta ficha) | 35B MoE (3B activos) | no disponible | GPQA 80,0%, BFCL 77,5%, bcb40 3/40 | other | Hugging Face, runtime basalt |
| Clover-35B-A3B-Preview BF16 (referencia alojada) | 35B MoE (3B activos) | no disponible | GPQA 66% según la model card | no disponible | Referencia alojada mencionada en la model card |
| Otras cuantizaciones GGUF de Clover-35B-A3B-Preview | 35B MoE (3B activos) | no disponible | Inferiores a NVFP4 en GPQA según la model card | no disponible | Repositorio quant-battery |

No se dispone de datos suficientes para comparar con modelos externos de la misma categoría (por ejemplo, otros MoE de ~35B como Qwen3-30B-A3B o Mixtral 8x7B) en los benchmarks reportados, ya que la model card solo compara contra variantes del mismo modelo base.

## Limitaciones y advertencias

- Rendimiento muy bajo en coding duro (3/40 en bcb40): no es adecuado para tareas de programación complejas.
- Licencia "other" sin detalle: es necesario revisar los términos exactos antes de cualquier uso comercial o redistribución.
- Dependencia exclusiva del runtime basalt v0.10.0: no funciona con llama.cpp estándar, lo que limita la portabilidad y las opciones de despliegue.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones o documentos largos sin validación empírica.
- Idiomas soportados no documentados: no se recomienda su uso en producción multilingüe sin pruebas previas.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de fidelidad; como cualquier LLM, puede generar contenido plausible pero incorrecto, especialmente en dominios fuera de los benchmarks reportados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Cuantización NVFP4: aunque la model card reporta mejor calidad que GGUF y BF16 en GPQA, la cuantización a 4 bits puede degradar tareas sensibles a precisión numérica (matemáticas, código) más allá de lo medido en las tres suites reportadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/jx25520/clover-35b-a3b-preview-NVFP4-basalt
- Modelo base: Clover/Clover-35B-A3B-Preview (referenciado en la model card, sin URL directa en la información disponible)
- Dataset con resultados de la batería de cuantizaciones: https://huggingface.co/datasets/jx25520/clover-35b-quant-battery
