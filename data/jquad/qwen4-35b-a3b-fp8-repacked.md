# jquad/Qwen4-35B-A3B-FP8-repacked

## Resumen

Qwen4-35B-A3B-FP8-repacked es una copia reempaquetada del modelo Qwen4-35B-A3B-FP8, desarrollado originalmente por el equipo Qwen (Alibaba). El autor del reempaquetado, jquad, únicamente ha dividido los pesos safetensors en fragmentos más pequeños (de hasta aproximadamente 1,9 GB cada uno) para facilitar su almacenamiento, transferencia y subida. Los pesos del modelo no se han modificado respecto a la versión original. Este repositorio resulta útil para entornos con límites de tamaño de archivo o para descargas parciales más manejables.

El modelo es un transformer causal multimodal (image-text-to-text) con arquitectura MoE y atención híbrida. Cuenta con 35B parámetros en el modelo de lenguaje, de los cuales solo 3B están activos por token, más 20B de embeddings n-gram y 2B de MTP (multi-token prediction). El total real de parámetros en safetensors es de 56.823.261.843. Su ventana de contexto nativa alcanza 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo.

La relevancia de este modelo radica en su combinación de eficiencia (solo 3B activos) con una ventana de contexto de un millón de tokens, capacidades agénticas de largo horizonte y soporte multimodal. Está pensado para aplicaciones de productividad, automatización de flujos de trabajo y despliegue local autoalojado. La licencia Apache 2.0 facilita su uso comercial. Esta versión FP8 está cuantizada para reducir requisitos de memoria y es compatible con Transformers, vLLM, SGLang y TokenSpeed.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con vision encoder, MoE, atención híbrida (Gated DeltaNet + Qwen Sparse Attention), n-gram embeddings y MTP |
| Parametros totales | 56.823.261.843 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | FP8 (pesos cuantizados); el repositorio es una copia reempaquetada en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fragmentos de hasta ~1,9 GB) |

## Arquitectura y entrenamiento

La arquitectura combina atención lineal y atención dispersa. El layout oculto es 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)), con 40 capas en total. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE 64 y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La dimensión oculta es 2048 y el embedding de tokens es de 248.320 (con padding).

El componente MoE cuenta con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Incorpora un gated residual con 4 ramas y rango de cuello de botella 256. Además, incluye 10.000.000 de n-gram embeddings (bigramas/trigramas en la capa 2) que mejoran la calidad sin coste adicional de cómputo o memoria. El MTP consta de 1 capa entrenada con múltiples pasos. El modelo ha pasado por preentrenamiento y postentrenamiento; la model card no detalla el número de tokens ni la composición del dataset, ni si se usó RLHF o DPO. La innovación principal es la combinación de atención lineal y dispersa para reducir drásticamente la huella de caché y acelerar la inferencia en secuencias largas.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modo de pensamiento (etiquetas think) y niveles de esfuerzo configurables.
- Capacidades multimodales de imagen a texto (image-text-to-text) mediante vision encoder.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento matemático y tareas de conocimiento profesional.
- Soporte de tool calling y function calling para integración con APIs y herramientas externas.
- Capacidades agénticas multi-paso y ejecución sostenida de tareas de largo plazo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso por ronda.
- Compatible con despliegue en vLLM, SGLang y TokenSpeed.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multiturno con contexto muy largo gracias a su ventana de 1.048.576 tokens, manteniendo el hilo de conversaciones extensas o historiales de cliente sin truncar información.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar, revisar y corregir código, así como para tareas de desarrollo frontend y videojuegos con herramientas profesionales.
- Análisis de documentos extensos: con un millón de tokens de contexto, puede procesar informes, contratos o bases de código completas en una sola pasada, extrayendo información y respondiendo preguntas sobre el contenido.
- Agentes autónomos de largo horizonte: su capacidad agéntica multi-paso y su eficiencia de tokens lo hacen adecuado para automatizar flujos de trabajo de conocimiento que requieren múltiples interacciones y decisiones sostenidas.
- Asistente de productividad profesional: orientado a flujos de trabajo de conocimiento en industria y profesiones, puede redactar, resumir y organizar tareas con menos rondas de interacción y menor coste por tarea.
- Procesamiento multimodal de imágenes y texto: al ser image-text-to-text, puede describir imágenes, responder preguntas sobre ellas o integrarlas en flujos de documentación técnica y creativa.
- Despliegue local autoalojado: su naturaleza MoE con solo 3B activos y su cuantización FP8 permiten inferencia eficiente en infraestructura propia, reduciendo costes frente a modelos densos de tamaño comparable.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en FP8. Se requiere al menos esa cantidad de memoria para cargar los pesos completos, más overhead para caché KV y activaciones. Con cuantizaciones adicionales (no incluidas en este repo) podría reducirse.
- GPU recomendadas: para FP8 se recomiendan GPU con soporte nativo de FP8, como H100, H200 o B200. Una A100 (80 GB) podría alojar los pesos, aunque sin aceleración FP8 nativa. GPU consumer como RTX 4090 (24 GB) no pueden cargar el modelo completo en FP8 sin cuantización adicional u offloading.
- Cabe en consumer GPU: no en FP8 completo; requeriría cuantizaciones más agresivas (por ejemplo, GGUF de 4 bits) no disponibles en este repositorio.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed según la model card. No se mencionan llama.cpp ni Ollama para esta versión FP8.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La arquitectura híbrida de atención lineal y dispersa reduce la huella de caché y acelera la inferencia en secuencias largas, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks numéricos ni de especificaciones de modelos comparables en la información proporcionada. Se indica "no disponible".

## Limitaciones y advertencias

- Este repositorio es una copia reempaquetada; los pesos pretenden ser idénticos al original, pero el autor no garantiza explícitamente la integridad bit a bit. Se recomienda verificar contra el repositorio original Qwen/Qwen4-35B-A3B-FP8.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; como todo modelo generativo, existe riesgo inherente.
- Limitaciones de contexto o idioma: la ventana es de 1.048.576 tokens, pero no se detallan limitaciones por idioma (idiomas soportados no disponibles).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y distribución, con obligación de incluir aviso de licencia y atribución.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes, lo que sugiere que es reciente y no validado por la comunidad. Para producción se recomienda usar el repositorio original o la API oficial de Qwen Cloud.
- La model card original está truncada en la información proporcionada; pueden faltar detalles sobre entrenamiento, datos y evaluación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jquad/Qwen4-35B-A3B-FP8-repacked
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Overview del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
