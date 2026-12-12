# KLK2399/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se distribuye bajo licencia Apache 2.0 y pertenece a la familia Qwen4 de modelos abiertos, construida sobre la misma arquitectura y técnicas de entrenamiento que el modelo insignia Qwen4-Max. El modelo está diseñado para inferencia eficiente en despliegues locales y autoalojados, combinando una arquitectura híbrida de atención lineal y atención dispersa que reduce drásticamente la huella de caché y acelera la inferencia en secuencias largas.

La arquitectura es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, a los que se suman 20B parámetros de embeddings n-gram y 2B de un módulo de predicción multi-token (MTP). Incorpora un ventana de contexto nativa de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo. El modelo está orientado a tareas agénticas de horizonte largo, generación de código, desarrollo frontend, modelado 3D y flujos de trabajo profesionales que requieren entregas sostenidas en el tiempo.

La relevancia actual del modelo radica en su eficiencia: con solo 3B parámetros activos por token, ofrece capacidades de razonamiento y agencia comparables a modelos mucho más grandes, manteniendo un coste de inferencia bajo. La integración de embeddings n-gram mejora la calidad sin coste adicional de cómputo ni memoria de acelerador, y el módulo MTP acelera la generación. El repositorio tiene un tamaño de 113,7 GB en formato safetensors y es compatible con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos (MoE), híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con codificador de visión |
| Parametros totales | 35B (más 20B de embeddings n-gram y 2B de MTP; 56.823.261.843 parámetros reales en safetensors) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 expertos totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de atención que alterna capas de Gated DeltaNet (atención lineal) con capas de Qwen Sparse Attention (atención dispersa). El layout de capas es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), con 40 capas en total y una dimensión oculta de 2048. La Gated DeltaNet utiliza 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention emplea 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64 y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La mezcla de expertos cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. El modelo incorpora un residual con compuerta de 4 ramas y rango de cuello de botella de 256. Los embeddings n-gram (10.000.000 de bigramas y trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni memoria. El módulo MTP de 1 capa, entrenado con múltiples pasos, acelera la generación. El modelo ha pasado por preentrenamiento y postentrenamiento, aunque no se especifican el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento en contexto ultralargo (hasta 1.048.576 tokens).
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de horizonte largo: entrega sostenida de tareas a lo largo de múltiples rondas de interacción.
- Razonamiento multi-paso con niveles de esfuerzo de pensamiento diferenciados y más concisos.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más breve por ronda.
- Compatibilidad con tool calling y function calling a través de la API oficial de Qwen Cloud (herramientas integradas).
- Capacidades multilingües: no se especifican los idiomas concretos en la información disponible.
- Modo de pensamiento (etiquetas think) con niveles de esfuerzo separados.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el hilo de conversaciones extensas sin perder información relevante.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir código, con especial énfasis en desarrollo frontend y creativo.
- Agentes autónomos de horizonte largo: adecuado para tareas que requieren entregas sostenidas en el tiempo, como investigación documental, automatización de flujos de trabajo profesionales o gestión de proyectos con múltiples pasos.
- Análisis de documentos extensos con imágenes: al combinar visión y contexto ultralargo, puede procesar informes, contratos o manuales técnicos con gráficos y tablas en una sola pasada.
- Desarrollo de videojuegos y modelado 3D: el modelo está optimizado para el uso de herramientas profesionales en flujos de trabajo creativos, pudiendo asistir en la generación de código de motores, scripts de modelado y assets.
- Despliegue local y autoalojado: con solo 3B parámetros activos y arquitectura eficiente en caché, es viable en infraestructura propia para equipos que necesitan privacidad y control de costes.
- Asistente de conocimiento profesional: orientado a flujos de trabajo de industrias y profesiones diversas, puede integrarse en herramientas de productividad para responder consultas técnicas con contexto largo.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Qwen4-35B-A3B Benchmark Results) que referencia las siguientes pruebas: Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy. Sin embargo, los valores numéricos no están disponibles en el texto proporcionado.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 35B parámetros totales y 3B activos, el peso completo en safetensors ocupa 113,7 GB, por lo que en precisión completa requiere múltiples GPUs de alta gama. Las cuantizaciones reducen sustancialmente este requisito, pero no se especifican los tipos disponibles.
- GPU recomendadas: no se especifican en la información proporcionada. Por el tamaño del repositorio (113,7 GB), se requiere al menos una GPU con 80 GB de VRAM (A100/H100) para pesos en precisión reducida, o múltiples GPUs para precisión completa.
- ¿Cabe en GPU consumer? No disponible. Con 35B parámetros totales, es probable que requiera cuantización agresiva para caber en GPUs consumer de 24 GB, pero no se confirma en la información.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed. La model card recomienda SGLang, vLLM y TokenSpeed para cargas de producción y alto throughput.
- Latencia y throughput estimados: no disponibles. La arquitectura está optimizada para eficiencia en secuencias largas con menor huella de caché y el módulo MTP acelera la generación, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Qwen Cloud (insignia) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre modelos comparables de la misma categoría en la información proporcionada. La model card menciona Qwen4-Max como modelo insignia de la serie y Qwen3.8-Flash-Next como predecesor de la arquitectura Qwen4, pero no se detallan sus especificaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: no se cuantifica en la model card; como todo modelo de lenguaje, existe riesgo de generar información incorrecta, especialmente en tareas de razonamiento largo.
- Limitaciones de contexto o idioma: aunque el contexto es de 1.048.576 tokens, no se especifican los idiomas soportados ni posibles degradaciones en contextos extremos.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, modificación y distribución con atribución. No se indican restricciones adicionales.
- El modelo se distribuye como pesos postentrenados; el rendimiento puede variar según el framework de inferencia y la versión utilizada. Se recomienda usar las versiones más recientes de SGLang, vLLM o TokenSpeed.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un artefacto reciente o poco validado por la comunidad.
- La model card menciona una actualización del módulo MTP (2026/12/07) que mejora la velocidad de generación sin cambiar los pesos principales; los usuarios deben verificar que su framework soporte la versión actualizada.
- No se proporcionan datos sobre el número de tokens de entrenamiento ni la composición del dataset, lo que limita la evaluación de sesgos y cobertura lingüística.

## Enlaces

- Hugging Face: https://huggingface.co/KLK2399/Qwen4-35B-A3B
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la información proporcionada)
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
