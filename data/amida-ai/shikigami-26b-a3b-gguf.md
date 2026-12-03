# Amida-AI/Shikigami-26B-A3B-GGUF

## Resumen

Shikigami-26B-A3B-GGUF es una cuantización mixta en formato GGUF del modelo Inkling 2 Mini de Thinking Machines, un transformer de tipo mezcla de expertos (MoE) con 26B parámetros totales y 3B activos por token. Lo publica Amida-AI, un tercero no afiliado a Thinking Machines, y su aportación principal es comprimir el modelo original (16 GB en BF16) hasta 5,31 GB (TQ1T) o 8,13 GB (TQ2T) manteniendo un comportamiento razonable, mediante un esquema propietario llamado Trellis que combina cuantización de 1 y 2 bits en los expertos con atención en Q8_0 y co-destilación de 331 tensores sensibles (routers, normas y controladores de bucle) en BF16/F32.

La arquitectura subyacente es singular: 24 capas físicas con un núcleo de 12 capas que se recorre tres veces, lo que equivale a 48 capas efectivas. Esa estructura de bucle explica por qué la cuantización agresiva degrada menos de lo esperado en tareas de respuesta corta en inglés, aunque el rendimiento en japonés cae de forma notable. El paquete incluye además un proyector visual (mmproj) para entrada de imágenes y un modelo borrador DFlash2 para decodificación especulativa, que eleva el throughput de 58,6 a 162,9 tok/s en una DGX Spark con GB10.

Su relevancia práctica es doble: demuestra que un MoE de 26B puede ejecutarse en hardware de consumo o en un único acelerador compacto, y expone las limitaciones reales de llevar la cuantización por debajo de 2 bits. No es un modelo plug-and-play: requiere bifurcaciones específicas de llama.cpp o de TensorFold, y las versiones oficiales de llama.cpp, Ollama y LM Studio no pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo de 12 capas en bucle de 3 pasadas (24 capas físicas, 48 efectivas) |
| Parametros totales | 26B (según model card); 494.983.424 en safetensors del repo |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1T (expertos 15% a 2 bits / 85% a 1 bit, atención Q8_0), TQ2T (expertos 100% a 2 bits, atención y lm_head Q8_0), mmproj F16, borrador DFlash2 Q8_0 |
| Idiomas soportados | no disponible (los benchmarks cubren inglés y japonés) |
| Licencia | Apache 2.0, sujeta a la Acceptable Use Policy de Thinking Machines |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base, Inkling 2 Mini, es un transformer de mezcla de expertos con 26B parámetros totales y 3B activos. Su rasgo estructural más comentado es el bucle: 24 capas físicas en las que un núcleo central de 12 capas se ejecuta tres veces, dando 48 capas efectivas con un coste de memoria mucho menor que un modelo denso equivalente. Esta recursión compartida de pesos es lo que hace viable comprimir el modelo hasta 5 GB sin destruirlo por completo, porque los tensores del núcleo se reutilizan y concentran la información crítica.

Sobre el entrenamiento original no se aportan datos en la información disponible (número de tokens, composición del corpus, uso de RLHF o DPO). Lo que sí documenta el autor de la cuantización es el proceso de compresión: los expertos se asignan a 1 o 2 bits según una heurística de ΔMSE, la atención se mantiene en Q8_0, y 331 tensores críticos (routers, normas y controladores de bucle) se reentrenan por co-destilación contra el profesor BF16 y se guardan en BF16/F32. El resultado es un KL de validación de 0,1426 para TQ1T y 0,0697 para TQ2T respecto al BF16. Se incluye además un borrador DFlash2 para decodificación especulativa y un proyector visual F16 de 610 MB para entrada de imágenes.

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento activable (etiquetas think) y modo sin razonamiento (no-think), este último el evaluado en los benchmarks.
- Razonamiento y respuesta a preguntas: los resultados de KQA muestran un rendimiento aceptable en inglés (72,0% en respuesta corta) y claramente inferior en japonés.
- Entrada de imágenes mediante el proyector visual `mmproj-F16.gguf` y la bifurcación `Amida-AI/llama.cpp` con `--mmproj`.
- Decodificación especulativa con el borrador DFlash2, que multiplica por 2,8 el throughput en GB10 (58,6 a 162,9 tok/s).
- Soporte multilingüe limitado: la model card solo documenta evaluación en inglés y japonés, con degradación acusada en este último tras la cuantización.
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la información disponible.

## Casos de uso

- Despliegue en hardware de consumo: con 5,31 GB (TQ1T), el modelo cabe en GPUs con 8 GB de VRAM y permite ejecutar un MoE de 26B en equipos domésticos, algo inviable con el BF16 de 16 GB.
- Asistente conversacional local en inglés: el 72,0% en respuesta corta inglesa y el PPL de 6,996 en WikiText-2 lo hacen utilizable para chat y resumen en ese idioma, siempre que se acepte la pérdida de calidad frente al original.
- Procesamiento de documentos con imágenes: el proyector visual permite pasar capturas, diagramas o páginas escaneadas junto al texto, útil para extracción de información en pipelines locales.
- Prototipado e investigación sobre cuantización extrema: los ficheros TQ1T y TQ2T, con sus KL y PPL publicados, sirven como referencia reproducible para estudiar el impacto de bajar de 2 bits en modelos MoE con bucles.
- Inferencia de baja latencia en un único acelerador: en una DGX Spark GB10, TensorFold con DFlash2 alcanza 162,9 tok/s, suficiente para generación interactiva en streaming.
- Evaluación comparativa de motores: el paquete permite medir TensorFold frente a la bifurcación de llama.cpp (50,8 tok/s en solitario, 1.978 tok/s en prefill con pp512) sobre el mismo modelo y hardware.
- Experimentación con decodificación especulativa: el borrador DFlash2 en Q8_0 y su integración vía `--drafter` ofrecen un caso práctico para estudiar el equilibrio entre velocidad y aceptación de tokens.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en NVIDIA DGX Spark / GB10.

| Metrica | TQ1T (5,31 GB) | Referencia BF16 (16 GB) |
|---|---|---|
| Val KL (vs. profesor BF16) | 0,1426 | 0,0000 |
| WikiText-2 PPL (`-c 2048 --chunks 8`) | 6,9960 ± 0,186 | no disponible |
| KQA 600 total (no-think) | 45,8% (275/600) | 55,0% (330/600) |
| KQA inglés respuesta corta (en_sa) | 72,0% (144/200) | 73,5% (147/200) |
| KQA japonés opción múltiple (ja_mc) | 47,0% (94/200) | 66,0% (132/200) |
| KQA japonés respuesta corta (ja_sa) | 18,5% (37/200) | 25,5% (51/200) |

| Motor | Configuracion | Velocidad de generacion |
|---|---|---|
| TensorFold (`inkling2-tq-small`) | Solo, KV en FP8 | 58,6 tok/s |
| TensorFold (`inkling2-tq-small`) | + DFlash2, KV en FP8 | 162,9 tok/s |
| llama.cpp (`ink2v`) | Solo, pp512 1.978 tok/s | 50,8 tok/s |

Para TQ2T solo se publica el KL de validación (0,0697); el PPL en WikiText-2 está pendiente de medición en GB10. No hay resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,31 GB para TQ1T y 8,13 GB para TQ2T, más el espacio de KV cache (FP8 en TensorFold) y, opcionalmente, 610 MB del proyector visual y 514 MB del borrador DFlash2.
- GPU recomendadas: NVIDIA DGX Spark / GB10 es el hardware de referencia de los benchmarks; las bifurcaciones documentadas son CUDA, por lo que se espera soporte en A100, H100 y GPUs consumer NVIDIA recientes.
- GPU de consumo: TQ1T cabe en tarjetas de 8 GB (RTX 3060 Ti, 4060, 3070) y TQ2T en tarjetas de 12 GB o más (RTX 3060 12 GB, 4070, 4080); el modelo base BF16 de 16 GB queda fuera de la mayoría de equipos consumer.
- Motores de despliegue: exclusivamente `Amida-AI/TensorFold` (rama `inkling2-tq-small`, con soporte DFlash2) o `Amida-AI/llama.cpp` (rama `ink2v`). Las versiones oficiales de llama.cpp, Ollama, LM Studio y TGI no cargan estos GGUF.
- Rendimiento: 58,6 tok/s en solitario y 162,9 tok/s con DFlash2 en TensorFold sobre GB10; 50,8 tok/s y 1.978 tok/s de prefill con la bifurcación de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Shikigami-26B-A3B (TQ1T) | 26B totales / 3B activos | no disponible | Apache 2.0 + AUP | GGUF, solo con bifurcaciones de Amida-AI |
| Inkling 2 Mini (BF16) | 26B totales / 3B activos | no disponible | Apache 2.0 + AUP | Safetensors, upstream |
| Inkling-2-Mini-DFlash2 | Borrador especulativo | no disponible | Apache 2.0 | Safetensors y GGUF Q8_0, compatible con TensorFold y llama.cpp bifurcado |

No se dispone de datos de benchmarks de modelos de terceros en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con alternativas de otros autores.

## Limitaciones y advertencias

- Degradación severa en japonés: la respuesta corta cae del 25,5% al 18,5% y la opción múltiple del 66,0% al 47,0% respecto al BF16; el modelo no es fiable en tareas japonesas exigentes.
- Pérdida global de calidad: el total de KQA baja 9,2 puntos (55,0% a 45,8%) y el KL de 0,1426 en TQ1T indica una divergencia apreciable respecto al profesor, mayor que la de TQ2T (0,0697).
- Compatibilidad restringida: no funciona con llama.cpp, Ollama ni LM Studio oficiales; exige compilar bifurcaciones mantenidas por un tercero, con el riesgo de mantenimiento y seguridad que ello implica.
- Licencia matizada: los pesos son Apache 2.0, pero el uso queda sujeto a la Acceptable Use Policy de Thinking Machines, que puede imponer restricciones adicionales al uso comercial.
- Distribución no oficial: el autor no está afiliado a Thinking Machines; no hay garantía de soporte, actualizaciones ni corrección de errores.
- Idiomas no declarados: la model card no especifica la lista de idiomas soportados, solo evalúa inglés y japonés.
- Sin datos sobre tool calling, agentes o longitud de contexto, lo que impide validar su idoneidad para pipelines de herramientas o contextos largos.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización extrema de los expertos a 1 bit en TQ1T.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amida-AI/Shikigami-26B-A3B-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador especulativo DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor TensorFold (rama `inkling2-tq-small`): https://github.com/Amida-AI/TensorFold/tree/inkling2-tq-small
- Bifurcación de llama.cpp (rama `ink2v`): https://github.com/Amida-AI/llama.cpp/tree/ink2v
- Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
