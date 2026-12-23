# GodRevL/Danmi-Terminal

## Resumen

Danmi-Terminal (publicado bajo el identificador GodRevL/Danmi-Terminal) es un repositorio de Hugging Face que empaqueta pesos y ficheros de configuración de un modelo de la familia Qwen4, concretamente el Qwen4-35B-A3B, en formato Transformers. El autor del repositorio es GodRevL, mientras que la model card describe el modelo como un desarrollo de Qwen (Alibaba) y remite a la API oficial de Qwen Cloud para inferencia gestionada. Se trata de un modelo causal multimodal con codificador de visión, orientado a tareas de image-text-to-text y a flujos agénticos de largo horizonte.

La arquitectura es un transformer híbrido que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa MoE de 256 expertos, de los que se activan 8 enrutados más 1 compartido. El modelo declara 35.000 millones de parámetros totales con 3.000 millones activos, más 20.000 millones de parámetros en un embedding de n-gramas y 2.000 millones adicionales de MTP (multi-token prediction). La ventana de contexto nativa es de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo con coste de caché reducido.

Su relevancia actual radica en que combina una huella de inferencia propia de un modelo de 3B activos con una ventana de un millón de tokens y capacidades multimodales, lo que lo hace atractivo para despliegue autoalojado en escenarios de agentes, automatización de conocimiento y desarrollo de software asistido. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 113,7 GB, coherente con pesos en safetensors de precisión alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido causal con codificador de visión: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con embedding de n-gramas y capa MTP |
| Parametros totales | 35B en el modelo de lenguaje (más 20B de embedding de n-gramas y 2B de MTP); 56.823.261.843 parámetros según metadatos del Hub |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible (la model card no detalla cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido de 40 capas con un patrón de repetición de 10 bloques, cada uno compuesto por tres pares (Gated DeltaNet → MoE) seguidos de un par (Qwen Sparse Attention → MoE). La Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas de consulta y 2 de clave-valor, dimensión de cabeza 256, RoPE de dimensión 64 y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida de dimensión 128; el presupuesto de atención dispersa es de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el vocabulario es de 248.320 tokens (con padding) y el embedding de n-gramas contiene 10 millones de bigramas y trigramas insertados en la capa 2. El bloque MoE tiene 256 expertos con dimensión intermedia 512, y se añade un Gated Residual de 4 ramas con rango de cuello de botella 256. La capa MTP es única y se entrena con múltiples pasos.

El entrenamiento consta de fases de preentrenamiento y postentrenamiento, según la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. La model card sí menciona mejoras en eficiencia de tokens, pensamiento más conciso y separación más clara de niveles de esfuerzo, lo que sugiere un postentrenamiento orientado a razonamiento y agentes, pero sin detallar el método.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con ventana nativa de 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con codificador de visión incluido.
- Capacidades agénticas multi-paso: la model card destaca el rendimiento en Terminal Bench 4.1, APEX-Agents v1.1 y AutomationBench-AA.
- Programación y desarrollo de software, incluidos frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Modo de pensamiento con niveles de esfuerzo diferenciados y pensamiento más conciso que versiones anteriores.
- Predicción multi-token (MTP) para decodificación especulativa y mayor eficiencia de inferencia.
- Compatibilidad con motores de servicio como Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling a través de la API oficial de Qwen Cloud (la model card indica que la API incluye herramientas integradas).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1.048.576 tokens, lo que permite mantener el historial completo de un cliente y documentación asociada sin truncar.
- Agentes de automatización de conocimiento: con rendimiento destacado en AutomationBench-AA y Work360, es adecuado para flujos que encadenan consultas a herramientas, lectura de documentos y generación de entregables.
- Desarrollo de software asistido en producción: su rendimiento en Terminal Bench 4.1 y FrontierCode-AA 2.0 lo hace apto para agentes que ejecutan comandos, editan repositorios y validan cambios en pipelines de CI/CD.
- Análisis de documentos largos con imágenes: al combinar codificador de visión y contexto de un millón de tokens, puede procesar informes extensos, capturas de pantalla y diagramas en una sola pasada.
- Generación de código para frontend y 3D: la model card menciona mejoras específicas en frontend, modelado 3D y videojuegos, por lo que encaja en asistentes de creación visual con herramientas profesionales.
- Despliegue autoalojado con coste controlado: al activar solo 3B parámetros por token, es viable en infraestructura propia con motores como vLLM o SGLang, con menor huella de caché gracias a la atención lineal.
- Evaluación de agentes de largo horizonte: útil como modelo de referencia en entornos de investigación que requieren tareas sostenidas de varios pasos y contexto extenso.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) y notas al pie que citan fuentes externas: Artificial Analysis para Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1 y AutomationBench-AA; Mercor para APEX-Agents v1.1; Work360 como benchmark propio; y ChartoGraphy con min_pixels de 4096×32×32. Sin embargo, los valores numéricos no están disponibles en el texto proporcionado, por lo que no se pueden reproducir cifras concretas.

| Benchmark | Resultado | Fuente |
|---|---|---|
| Terminal Bench 4.1 | No disponible en texto | Artificial Analysis |
| FrontierCode-AA 2.0 | No disponible en texto | Artificial Analysis |
| AA-Briefcase v1.1 | No disponible en texto | Artificial Analysis |
| AutomationBench-AA | No disponible en texto | Artificial Analysis |
| APEX-Agents v1.1 | No disponible en texto | Mercor |
| Work360 | No disponible en texto | Benchmark propio |
| ChartoGraphy | No disponible en texto | Benchmark propio |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 35B parámetros totales en el modelo de lenguaje más 20B de embedding de n-gramas y 2B de MTP, los pesos en safetensors ocupan 113,7 GB en el repositorio; en FP16 serían aproximadamente 70 GB solo para el modelo de lenguaje, y en cuantización de 8 bits alrededor de 35 GB, aunque estas cifras son estimaciones y no aparecen en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, un despliegue en precisión completa requeriría GPUs de 80 GB (A100, H100) o configuraciones multi-GPU; no se confirma en la model card.
- Cabe en GPU de consumo: no disponible. Con 3B parámetros activos el cómputo por token es moderado, pero el tamaño total de pesos y el embedding de n-gramas hacen improbable un despliegue completo en GPUs de consumo de 24 GB sin cuantización agresiva.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. Se enlazan recetas oficiales para SGLang y vLLM.
- Latencia y throughput estimados: no disponible. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para construir una comparativa con cifras verificables frente a modelos de la misma categoría. La model card menciona Qwen4-Max como modelo insignia de la serie y Qwen3.8-Flash-Next como predecesor, pero no ofrece tablas comparativas con parámetros, contexto, rendimiento o licencia de esos modelos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Danmi-Terminal (Qwen4-35B-A3B) | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | No disponible | No disponible | No disponible | No disponible |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta en la model card; como modelo generativo de gran escala, debe asumirse riesgo de alucinación y validarse en producción.
- Limitaciones de contexto o idioma: la ventana es de 1.048.576 tokens, pero no se especifican idiomas soportados ni degradación por longitud.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales en la información disponible.
- El repositorio tiene 0 descargas y 0 likes, y el autor del repositorio (GodRevL) no coincide con el desarrollador citado en la model card (Qwen); conviene verificar la procedencia y la integridad de los pesos antes de usarlos en producción.
- El tamaño del repositorio (113,7 GB) y el desajuste entre los parámetros declarados en la model card (35B + 20B + 2B) y los metadatos del Hub (56,8B) deben revisarse antes de desplegar.
- La model card recomienda usar la API oficial de Qwen Cloud para producción; el despliegue autoalojado requiere versiones recientes de los motores de inferencia para obtener el rendimiento declarado.
- No se detallan métodos de postentrenamiento (RLHF, DPO) ni composición del dataset, lo que limita la evaluación de riesgos de sesgo y seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GodRevL/Danmi-Terminal
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- SGLang: https://www.sglang.io/
- vLLM: https://vllm.ai/
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
