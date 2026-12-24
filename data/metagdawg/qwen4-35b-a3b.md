# metagdawg/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen (Alibaba) y distribuido en el Hub a través del repositorio `metagdawg/Qwen4-35B-A3B`. Es un modelo causal de lenguaje que incorpora un codificador de visión, con 35.000 millones de parámetros totales y solo 3.000 millones activados por token, más 20.000 millones adicionales de embedding n-gram y 2.000 millones correspondientes al módulo de predicción multi-token (MTP). El repositorio ocupa 113,7 GB y se publica bajo licencia Apache 2.0.

Su relevancia reside en la combinación de una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con una ventana de contexto nativa de 1.048.576 tokens, lo que reduce drásticamente la huella de caché y el coste por token en secuencias largas. La model card lo orienta a flujos agénticos de larga duración, generación de código para entregables visuales y productividad profesional. El repositorio aparece con 0 descargas y 0 likes en el momento de la consulta, y su metadato de pesos en el Hub (56.823.261.843 parámetros) difiere del recuento declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con embedding n-gram y codificador de visión |
| Parametros totales | 35B (más 20B de embedding n-gram y 2B de MTP); recuento de pesos en metadatos del Hub: 56.823.261.843 |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo tiene 40 capas con una disposición de 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimensión oculta es 2048. En Gated DeltaNet hay 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. En Qwen Sparse Attention hay 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128); el presupuesto de la atención dispersa se fija en 512 bloques o 2048 tokens.

El bloque MoE emplea 256 expertos con 8 enrutados y 1 compartido activados por token, con dimensión intermedia por experto de 512. Se añade un residuo con compuerta de 4 ramas y rango de cuello de botella 256, además de un embedding n-gram de 10.000.000 bigramas/trigramas en la capa 2, que mejora la calidad sin coste computacional ni de memoria adicional. El vocabulario de embedding y de salida está acolchado a 248.320 tokens. El módulo MTP tiene 1 capa y se entrenó con múltiples pasos; una actualización de 2026-12-07 mejoró su velocidad de generación sin cambiar los pesos principales.

El modelo ha pasado por fases de preentrenamiento y postentrenamiento (la model card no detalla la composición del dataset, el número de tokens de entrenamiento ni técnicas concretas de RLHF o DPO). La model card destaca como mejoras de calidad la eficiencia en tokens y la reducción de rondas de interacción en tareas agénticas.

## Capacidades

- Generación de texto y razonamiento de largo alcance con contexto de hasta 1.048.576 tokens.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) con codificador de visión integrado.
- Generación de código, incluida la de entregables visuales: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de horizonte largo: la model card menciona benchmarks de agentes (Terminal Bench 4.1, APEX-Agents v1.1, AutomationBench-AA, Work360) que requieren ejecución sostenida de tareas.
- Eficiencia de tokens mejorada: menos rondas de interacción y profundidad de razonamiento más concisa en todos los niveles de esfuerzo declarados.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Compatibilidad de despliegue con Transformers, vLLM, SGLang y TokenSpeed.
- El soporte de tool calling, function calling y multimilingüismo no se detalla en la información disponible; la model card menciona herramientas integradas solo para la API gestionada de Qwen Cloud, por lo que cualquier capacidad de llamada a herramientas en los pesos abiertos queda como no disponible.

## Casos de uso

- Atención al cliente automatizada: con 1.048.576 tokens de contexto, el modelo puede mantener conversaciones multi-turno acumulando historial e histórico de tickets sin truncar, y la atención lineal reduce el coste de caché a largo plazo.
- Agentes de edición de código en producción: el formato safetensors es compatible con vLLM y SGLang, de modo que puede servirse detrás de un motor de alto rendimiento y encadenarse en pipelines de CI/CD para tareas de varios pasos.
- Desarrollo frontend y maquetación asistida: la visión integrada permite mostrar capturas de interfaz y pedir correcciones sobre el código resultante, y el módulo MTP acelera la generación de ficheros extensos.
- Análisis de documentos largos con tablas e imágenes: el pipeline `image-text-to-text` admite entradas que mezclan texto e imagen, útil para revisión de informes, facturas o contratos companions con capturas de pantalla.
- Agentes de automatización de flujos profesionales: la model card lo orienta a flujos industriales y de trabajo del conocimiento (benchmark Work360) con tareas que requieren varias herramientas y decisiones encadenadas.
- Modelado 3D y prototipado de videojuegos: con solo 3B parámetros activos, cabe en infraestructura modesta mientras la ventana larga permite mantener en contexto el estado de un proyecto o los ficheros de configuración de un motor.
- Investigación sobre arquitecturas híbridas de atención: sirve como referencia empírica de la combinación DeltaNet con atención dispersa y embedding n-gram para medir eficiencia de caché y calidad en secuencias muy largas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero no proporciona cifras textuales en la información disponible. Los resultados de Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA proceden de Artificial Analysis; APEX-Agents v1.1 del leaderboard de Mercor; Work360 es un benchmark propio; y los de ChartoGraphy se obtuvieron con `min_pixels` de 4096×32×32.

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 35B parámetros totales y safetensors en precisión nativa, el peso completo requiere del orden de 70-90 GB de memoria; el tamaño del repositorio (113,7 GB) sugiere además ficheros de precisión superior o checkpoints auxiliares. No se han publicado cifras oficiales de cuantización ni de requisitos de memoria.
- Los 3B parámetros activos por token implican un coste de cómputo y ancho de banda de pesos por token propio de un modelo de 3B, pero el peso residente completo debe caber en memoria o residir en múltiples GPUs.
- GPU recomendadas: para el peso en precisión nativa se necesita una clase H100 (80 GB) o A100 (80 GB), probablemente en configuración de una o varias tarjetas según la cuantización empleada. No hay datos publicados de rendimiento por GPU.
- Consumer GPU: no disponible con los datos proporcionados; la viabilidad dependería de cuantizaciones (GGUF o int4) que la model card no documenta.
- Opciones de despliegue: la model card recomienda SGLang, vLLM y TokenSpeed para producción y alto rendimiento, y cita también Transformers. No menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card afirma que varían significativamente entre frameworks y que la actualización de MTP de 2026-12-07 mejora la velocidad de generación.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B / 3B (+20B n-gram, +2B MTP) | 1.048.576 | Apache 2.0 | Hospitalidad en el Hub (`metagdawg/Qwen4-35B-A3B`); API gestionada en Qwen Cloud como `qwen4-35b-a3b` |
| Qwen4-Max | no disponible | no disponible | no disponible | API / blog de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

La model card cita como modelos de la misma familia a Qwen4-Max (el modelo insignia de la serie, orientado a aplicaciones agénticas de horizonte largo con coste optimizado) y a Qwen3.8-Flash-Next como referencia previa a la adopción comunitaria de la arquitectura Qwen4. No se proporcionan parámetros, contexto, licencia ni resultados comparativos de ninguno de los dos, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- La model card no documenta idiomas soportados, sesgos conocidos ni métodos de alineación (RLHF/DPO), por lo que no hay garantías declaradas sobre comportamiento multilingüe ni sobre mitigación de sesgos.
- Riesgo de alucinación: no se ha publicado ninguna evaluación de veracidad; en tareas agénticas de horizonte largo los errores pueden propagarse entre rondas de interacción.
- El recuento de parámetros de los metadatos del Hub (56.823.261.843) no coincide con el declarado en la model card (35B de LM más 20B n-gram y 2B MTP); conviene verificar la configuración real antes de dimensionar hardware.
- Compatibilidad declarada solo con Transformers y los motores SGLang, vLLM y TokenSpeed; no hay soporte documentado para llama.cpp, Ollama o GGUF, lo que limita el despliegue en hardware consumer.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a la API gestionada de Qwen Cloud para features de producción como herramientas integradas oficiales, que aparentemente no están disponibles en los pesos abiertos.
- El repositorio aparece sin descargas ni likes y con fecha de creación igual a la de actualización (2026-12-24T00:45:44Z); no hay validación comunitaria publicada en la información disponible.
- No se han publicado resultados numéricos de benchmarks en texto, lo que impide verificar las afirmaciones de capacidad agéntica y de calidad de código antes de adoptar el modelo en producción.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/metagdawg/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio de API): https://www.qwencloud.com
- Ficha en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Imagen de resultados de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents v1.1 (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook
