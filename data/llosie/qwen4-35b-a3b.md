# Llosie/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado en el repositorio de Hugging Face del usuario Llosie bajo licencia Apache 2.0. Se trata de un modelo de arquitectura Mixture of Experts (MoE) de la familia Qwen4, con 35.000 millones de parámetros totales y 3.000 millones activos por token, a los que se suman 20.000 millones de parámetros de n-gram embedding y 2.000 millones adicionales correspondientes al módulo de Multi-Token Prediction (MTP). El pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto y genera texto.

El modelo destaca por su ventana de contexto nativa de 1.048.576 tokens, construida sobre una combinación de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), lo que reduce el coste de caché KV en secuencias largas. Su diseño está orientado a cargas de trabajo agénticas de largo horizonte, generación de código y tareas profesionales que requieren múltiples pasos de razonamiento, con un módulo MTP pensado para acelerar la decodificación especulativa.

La relevancia de esta ficha radica en documentar con rigor las especificaciones técnicas del modelo y sus requisitos de despliegue, dado que el repositorio ocupa 113,7 GB y sus 56.823.261.843 parámetros de pesos completos condicionan por completo la elección de hardware y de motor de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention, con Mixture of Experts, Gated Residual y n-gram embeddings |
| Parametros totales | 56.823.261.843 según metadatos del Hub; la model card desglosa 35B en el modelo de lenguaje + 20B de n-gram embedding + 2B de MTP |
| Parametros activos | 3B activados por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens de forma nativa |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea un layout oculto de 40 capas organizado en 10 bloques, cada uno compuesto por tres subcapas de Gated DeltaNet seguidas de una subcapa de Qwen Sparse Attention, todas ellas intercaladas con capas MoE. La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, con dimensión de cabeza 256, RoPE de dimensión 64, un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128) y un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048, el vocabulario y la salida LM están acolchados a 248.320 tokens, y el Gated Residual tiene 4 ramas con rango de cuello de botella 256.

El MoE consta de 256 expertos con dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido por token. El n-gram embedding añade 10.000.000 de entradas de bigramas y trigramas en la capa 2, lo que mejora la calidad sin coste adicional de cómputo ni memoria de acelerador. El módulo MTP tiene 1 capa entrenada con múltiples pasos y se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin modificar los pesos principales. La model card indica que el modelo pasó por preentrenamiento y postentrenamiento, pero no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con niveles de esfuerzo de pensamiento separados de forma explícita según la model card.
- Comprensión de imagen y texto (pipeline image-text-to-text), con un codificador de visión integrado.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Soporte de tool calling y function calling, con herramientas integradas disponibles en la API oficial Qwen Cloud.
- Capacidades agénticas multi-paso orientadas a flujos de trabajo de conocimiento y tareas profesionales sostenidas.
- Contexto nativo de 1.048.576 tokens con caché reducida gracias a la atención lineal y dispersa.
- Decodificación acelerada mediante Multi-Token Prediction (MTP).
- Capacidades multilingües: no disponibles en los metadatos del repositorio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con historiales extensos gracias a su ventana de 1.048.576 tokens y a la caché reducida de la atención híbrida, lo que abarata el coste por turno en sesiones largas.
- Agentes autónomos de largo horizonte: con soporte de tool calling y razonamiento multi-paso, es adecuado para tareas que requieren decenas de interacciones encadenadas, como investigación documental o automatización de flujos de trabajo profesionales.
- Generación de código en producción: puede integrarse en pipelines de CI/CD para revisión, generación y refactorización de código, con especial énfasis en frontend, 3D y videojuegos según la model card.
- Análisis de documentos extensos con imagen: al combinar codificador de visión y contexto de un millón de tokens, permite procesar informes, contratos o manuales con figuras y tablas en una sola pasada.
- Asistente de conocimiento profesional: orientado a flujos de trabajo industriales y de conocimiento, con benchmarks propios como Work360 y AutomationBench-AA.
- Despliegue autoalojado con motores de producción: compatible con Transformers, vLLM, SGLang y TokenSpeed, lo que permite servir el modelo en infraestructura propia con decodificación especulativa vía MTP.
- Evaluación de imágenes y gráficos: el benchmark ChartoGraphy se evalúa con min_pixels de 4096×32×32, lo que indica uso previsto en comprensión de gráficos y diagramas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 113,7 GB en safetensors, lo que da una cota inferior para cargar los pesos completos en precisión de almacenamiento; con cuantización a 8 bits o 4 bits el requisito se reduciría aproximadamente a la mitad o a un cuarto, pero no hay datos oficiales de cuantización publicados.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repositorio (113,7 GB) y los 56.823.261.843 parámetros totales, el despliegue en precisión completa requiere GPUs de centro de datos con 80 GB o más de VRAM por dispositivo, posiblemente en configuración multi-GPU.
- Cabe en GPU de consumo: no disponible. Con 113,7 GB de pesos en safetensors, no cabe en una GPU de consumo individual en precisión completa; se requeriría cuantización, cuyos formatos no están documentados.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang y TokenSpeed, según la model card. También existe servicio gestionado en Qwen Cloud bajo el nombre `qwen4-35b-a3b`.
- Latencia y throughput estimados: no disponibles. La model card menciona mejoras de velocidad gracias al módulo MTP actualizado y a la arquitectura de atención híbrida, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face y Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial de Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos numéricos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada, salvo la mención de Qwen4-Max como modelo ultra-disperso de la misma familia y de Qwen3.8-Flash-Next como predecesor de la arquitectura Qwen4.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta de forma específica; como modelo generativo de lenguaje, existe riesgo inherente en tareas factuales.
- Limitaciones de contexto o idioma: el contexto nativo es de 1.048.576 tokens, pero no se especifican los idiomas soportados ni posibles degradaciones en secuencias muy largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- El repositorio pertenece al usuario Llosie, no a la organización oficial de Qwen, y tiene 0 descargas y 0 likes, lo que impide verificar su procedencia o integridad frente a los pesos oficiales.
- Los pesos ocupan 113,7 GB, lo que exige infraestructura de almacenamiento y VRAM considerable; no hay formatos de cuantización documentados.
- El módulo MTP se actualizó el 7 de diciembre de 2026; la model card afirma que los pesos principales no cambian, pero conviene verificar la versión desplegada.
- La etiqueta de pipeline es image-text-to-text, pero no se detallan las capacidades de visión (resolución, tipos de imagen, idioma de OCR).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Llosie/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de Qwen4-35B-A3B en SGLang: https://docs.sglang.io/cookb (enlace truncado en la información proporcionada)
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
