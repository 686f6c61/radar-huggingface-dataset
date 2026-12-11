# Atlas3D/Qwen3.8-27B-Coder390-recal-NVFP4-NInfer

## Resumen

Este repositorio contiene una cuantización NVFP4 del modelo Qwen3.8-27B-Coder390, un ajuste fino orientado a generación de código y razonamiento construido sobre la familia Qwen3.8 de 27.000 millones de parámetros. La pieza la publica el usuario Atlas3D, no el autor original del modelo base (nerkyor), y su aportación es una conversión a formato NInfer v3 con calibración propia de las escalas de activación, empaquetada en un único artefacto de 21,9 GB pensado para GPUs Blackwell (RTX PRO 6000 y similares).

El interés técnico está en el pipeline de cuantización: pesos NVFP4 (4 bits) para las capas MLP, pesos FP8 para atención y capas GDN, y decodificación especulativa mediante cabezas MTP y DFlash2, todo integrado en el motor Cinference/NInfer. El autor documenta con inusual detalle un marco de validación falsable con métricas de dNLL, KL y acuerdo top-1 sobre un corpus de 1.044.557 tokens, e indica explícitamente qué afirmaciones no puede sostener.

La relevancia es doble: por un lado, muestra cómo evaluar una cuantización agresiva con métricas pre-registradas; por otro, el propio autor admite que la compuerta de validación no se cumple en tres de los cuatro streams de referencia en inglés, que no se ejecutaron benchmarks de tarea (LiveCodeBench, SWE-bench) y que el soporte de hardware queda limitado a Blackwell y a una build no publicada de RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.8, con capas de atención y GDN, cabezas MTP para decodificación especulativa |
| Parametros totales | 27.000 millones (heredados del modelo base Qwen3.8-27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; las pruebas documentadas se limitan a 12K tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) en capas MLP, FP8 en atención y GDN, escalas de activación FP32; KV cache K8V4 en Blackwell |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 (artefacto único `.ninfer`, 21.947.656.452 bytes, SHA-256 `b1141685...dad3d`) |
| Pipeline declarado | image-text-to-text |
| Libreria | ninfer (motor Cinference) |
| Tamano del repo | 21,9 GB |
| Fecha de creacion | 2026-11-12 |
| Ultima actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27.000 millones de parámetros de la familia Qwen3.8, afinado por nerkyor con un pipeline que el nombre del repositorio detalla: SFT, RLOO (optimización por preferencias con refuerzo) y cabezas MTP (multi-token prediction) para decodificación especulativa. El ajuste se orienta a código (Coder390) y a un modo de razonamiento eficiente (EfficientThink). La model card del cuantizador no aporta el número de tokens de entrenamiento ni la composición del dataset del fine-tune original.

La aportación de Atlas3D es la conversión a NInfer v3: 1.270 objetos, de los cuales 208 son pesos FP8 de atención/GDN con sus escalas, 128 son objetos NVFP4 de MLP y 138 son escalas de activación FP32. La calibración se reconstruyó porque el script y el manifiesto del autor original no están publicados; se usó `HuggingFaceFW/fineweb-2` (`cmn_Hani`) como shard chino, con residuos de spam SEO que el propio autor señala. El artefacto incluye decodificación especulativa DFlash2 y cabezas MTP, aunque su calidad no se ha medido.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con modo de pensamiento eficiente (etiquetas think) heredado del fine-tune.
- Generación de código: el fine-tune Coder390 está orientado a tareas de programación, aunque no se han ejecutado benchmarks de código sobre esta build.
- Salida estructurada en JSON: en el conjunto de 16 prompts de agente, la build produjo 16/16 salidas conformes a esquema y listas de ficheros exactas con un límite de 1.024 tokens.
- Tool calling y flujo de agente: los prompts de validación son de tipo agent JSON, lo que sugiere soporte de function calling, aunque no se documenta el formato exacto.
- Decodificación especulativa mediante cabezas MTP y DFlash2 (calidad no evaluada).
- Entrada de imagen declarada en el pipeline (`image-text-to-text`), pero la visión solo se probó en un smoke test sobre RTX 3090 y su calidad no está medida.
- Capacidades multilingües limitadas a inglés y chino según la model card.

## Casos de uso

- Asistente de código en IDE: el modelo puede completar y explicar fragmentos en inglés o chino, y su tamaño de 27B en NVFP4 (21,9 GB) permite mantenerlo residente en una GPU Blackwell de 24 GB o más, con latencia baja gracias a la decodificación especulativa.
- Generación de JSON para pipelines de agentes: los 16/16 resultados conformes a esquema en el conjunto de validación lo hacen apto para extracción de datos estructurados y llamadas a herramientas, siempre que se validen las salidas en producción.
- Automatización de tareas de refactorización: con contexto de hasta 12K tokens verificado, puede procesar módulos completos y proponer cambios, aunque no hay benchmarks de SWE-bench que respalden la calidad.
- Servicio de chat multi-turno en inglés y chino: el modelo cubre ambos idiomas y admite modo de razonamiento, útil para atención al cliente técnica en entornos bilingües.
- Prototipado de investigación en cuantización: el repositorio incluye scripts de validación, métricas de dNLL y KL, y referencias reproducibles, lo que lo convierte en un caso de estudio para evaluar NVFP4 frente a BF16.
- Despliegue en estaciones de trabajo con RTX PRO 6000 Blackwell: el artefacto está empaquetado para el motor Cinference y cabe en 24 GB, lo que facilita inferencia local sin clúster.
- Evaluación de decodificación especulativa: las cabezas MTP y DFlash2 permiten medir aceleraciones en entornos controlados, aunque el autor no publica throughput.

## Benchmarks y rendimiento

| Metrica | Valor | Umbral pre-registrado | Estado |
|---|---|---|---|
| dNLL global (ninfer-ppl-1m-v1, 496 ventanas, 1.044.557 tokens) | +0,0184 | <= +0,0210 | Cumple |
| KL medio | 0,0275 | <= 0,0484 | Cumple |
| KL p99 | 0,317 | <= 0,630 | Cumple |
| Acuerdo top-1 | 92,65% | >= 91,16% | Cumple |
| dNLL wikitext-00 | +0,0199 | <= +0,0185 | No cumple |
| dNLL wikitext-02 | +0,0209 | <= +0,0117 | No cumple |
| dNLL wikitext-03 | +0,0221 | <= +0,0169 | No cumple |
| JSON de agente (16 prompts, cap 1.024) | 16/16 válidos | 16/16 | Cumple |

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, LiveCodeBench, SWE-bench) en la información disponible. El autor lo declara explícitamente.

## Requisitos de hardware

- VRAM estimada: 21,9 GB de pesos en NVFP4/FP8, más KV cache K8V4 y overhead del motor; encaja en GPUs de 24 GB o más.
- GPU validadas: RTX PRO 6000 Blackwell (referencia principal). RTX 3090 probada solo con una build no publicada del motor y KV cache BF16, con logs no incluidos en el repositorio.
- RTX 4090: marcada como `PENDING`, sin pruebas ni afirmaciones de encaje en memoria.
- Otras GPUs y releases upstream de NInfer: no probadas.
- Opciones de despliegue: motor Cinference/NInfer v3 (commit `383e5db`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; no se publican mediciones de tokens por segundo ni de speedup de la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas3D/Qwen3.8-27B-Coder390-recal-NVFP4-NInfer | 27B | no disponible (probado hasta 12K) | NVFP4 + FP8 | Apache 2.0 | Hugging Face, 57 descargas |
| nvidia/Qwen3.8-27B-NVFP4 (ancla citada) | 27B | no disponible | NVFP4 | no disponible | Hugging Face |
| nerkyor/Qwen3.8-27B-Coder390-...-SFT-RLOO-MTP-DFlash2 (base BF16) | 27B | no disponible | BF16 | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B (modelo original) | 27B | no disponible | BF16/FP8 | no disponible | Hugging Face |

La comparación se limita a la familia Qwen3.8-27B; no se dispone de datos de rendimiento de tarea para ninguna de las variantes en la información proporcionada.

## Limitaciones y advertencias

- La compuerta de validación pre-registrada está incumplida: tres de los cuatro streams de wikitext superan el límite de dNLL, y el autor no ha determinado la causa.
- No se ejecutaron benchmarks de código ni de razonamiento (LiveCodeBench, SWE-bench); no hay evidencia de calidad en tareas reales.
- Visión, calidad de las cabezas MTP, muestreo no greedy, peticiones concurrentes, prefix caching y contextos superiores a 12K tokens no están evaluados.
- RTX 4090 sin probar; RTX 3090 solo con una build no publicada y logs no incluidos, por lo que sus cifras no son reproducibles.
- El tokenizador no es equivalente al de Qwen/Qwen3.8-27B: difiere en 18.048 de 62.224 cadenas probadas y en 1 de 16 streams de corpus, especialmente en escrituras con marcas combinantes y emoji.
- El shard de calibración chino contiene residuos de spam SEO y de apuestas.
- Los scripts de conversión y validación tienen rutas parcialmente saneadas y no se ejecutan sin editar.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre calidad ni sobre el cumplimiento de la compuerta.
- Riesgo de alucinación y sesgos no medidos; el modelo base no publica evaluación de sesgos en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-Coder390-recal-NVFP4-NInfer
- Modelo base: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Ancla NVFP4 citada: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de calibración chino: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Motor Cinference (commit citado `383e5dbbaf927b562b11d7d48dbe4d10c1bf39bd`): no disponible como enlace en la información proporcionada
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
