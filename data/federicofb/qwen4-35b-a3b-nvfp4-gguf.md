# FedericoFB/Qwen4-35B-A3B-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo de arquitectura híbrida que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) y una capa de mezcla de expertos (MoE) con 256 expertos, de los cuales se activan 8 enrutados más 1 compartido. El modelo declara 35.000 millones de parámetros con 3.000 millones activos, más 20.000 millones en embeddings n-gram y 2.000 millones en módulos MTP (multi-token prediction). El checkpoint real en safetensors asciende a 56.376.753.228 parámetros totales.

La relevancia del modelo radica en su ventana de contexto nativa de 1.048.576 tokens, conseguida gracias a la combinación de atención lineal y dispersa, que reduce drásticamente la huella de caché KV y acelera la inferencia en secuencias largas. Está orientado a aplicaciones agénticas de horizonte largo, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y tareas de conocimiento profesional sostenido.

Esta ficha concreta corresponde a una conversión a GGUF del checkpoint NVFP4 (FP4) publicada por el usuario FedericoFB, pensada para su uso con llama.cpp y LM Studio. El repositorio tiene un tamaño de 64,8 GB y, en el momento de la consulta, no registra descargas ni valoraciones. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con encoder de visión y MTP |
| Parametros totales | 56.376.753.228 (según safetensors); el autor declara 35B de LM + 20B de embeddings n-gram + 2B de MTP |
| Parametros activos | 3B en el LM (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 / FP4 (checkpoint base); la conversión GGUF conserva los pesos cuantizados a 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversión desde safetensors NVFP4 mediante convert-hf-to-gguf.py de llama.cpp) |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado en 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimensión oculta es 2048. Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimensión intermedia 512, activando 8 enrutados más 1 compartido. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, embeddings n-gram de 10 millones de entradas (bigramas/trigramas en la capa 2) y una capa MTP entrenada con múltiples pasos.

El vocabulario de entrada y salida es de 248.320 tokens (con padding). El modelo ha pasado por preentrenamiento y postentrenamiento, e incorpora un codificador de visión que lo convierte en un modelo image-text-to-text. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas concretas de RLHF o DPO. La innovación principal es la combinación de atención lineal y dispersa para hacer viable un contexto de un millón de tokens con una caché KV reducida, junto con los embeddings n-gram que mejoran la calidad sin coste adicional de cómputo o memoria.

## Capacidades

- Generación de texto y razonamiento de horizonte largo, con un modo de pensamiento (thinking) cuya verbosidad varía según el nivel de esfuerzo configurado.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) mediante el codificador de visión integrado.
- Generación de código, con énfasis declarado en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Razonamiento matemático y tareas de conocimiento profesional sostenido.
- Capacidades agénticas de múltiples pasos y ejecución de tareas prolongadas (long-horizon agentic).
- Soporte de decodificación especulativa mediante la capa MTP (multi-token prediction).
- Compatibilidad con tool calling y function calling a través de los frameworks de servicio recomendados (SGLang, vLLM, TokenSpeed) y de la API oficial de Qwen Cloud.
- Capacidades multilingües: no disponible en detalle.

## Casos de uso

- Asistentes de conocimiento profesional de largo recorrido: el modelo puede mantener el hilo de tareas que se extienden durante horas o días gracias a su contexto de 1.048.576 tokens, lo que permite cargar documentación extensa, historial de conversación y estado de la tarea sin truncamientos.
- Desarrollo de frontend y entregables visuales: con su codificador de visión y su entrenamiento orientado a herramientas profesionales, puede interpretar capturas de interfaz y generar o modificar código de componentes en pipelines de desarrollo.
- Agentes autónomos multi-paso: la arquitectura MTP y el soporte de tool calling en SGLang y vLLM permiten construir bucles de razonamiento y ejecución de herramientas con menor número de rondas de interacción.
- Análisis de documentos extensos con imágenes: informes, contratos o manuales técnicos de cientos de páginas con figuras intercaladas pueden procesarse en una sola pasada gracias al contexto nativo de un millón de tokens y al encoder de visión.
- Modelado 3D y desarrollo de videojuegos asistido: el modelo puede generar y revisar scripts de herramientas de modelado y motores de juego, apoyándose en su conocimiento de software profesional.
- Despliegue local en estaciones de trabajo: la conversión GGUF para llama.cpp y LM Studio permite ejecutar el modelo cuantizado a 4 bits en hardware de gama alta sin depender de servicios en la nube.
- Automatización de atención al cliente con contexto largo: la ventana de un millón de tokens permite incluir el histórico completo de interacciones y la base de conocimiento en el mismo contexto.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (`score.png`) pero no presenta los valores numéricos en texto. Las métricas citadas son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (procedentes de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno) y ChartoGraphy. No se han publicado los valores numéricos de estos benchmarks en la información disponible, por lo que no se presenta tabla comparativa.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 64,8 GB en disco; al tratarse de pesos a 4 bits, se necesita aproximadamente esa cantidad de memoria (unos 65 GB) para cargar el modelo completo, más overhead de caché KV y buffers.
- GPU recomendadas: para carga completa en una sola GPU se requiere una H100 de 80 GB o una A100 de 80 GB. La RTX 4090 (24 GB) no puede alojar el modelo completo.
- En GPUs de consumo: es posible ejecutar el modelo repartiendo capas entre GPU y CPU (offloading) con llama.cpp, a costa de una latencia considerablemente mayor; no se dispone de cifras de rendimiento para este escenario.
- Opciones de despliegue: llama.cpp y LM Studio para la versión GGUF; SGLang, vLLM y TokenSpeed para el checkpoint original NVFP4 en producción de alto throughput.
- Latencia y throughput: no disponibles. La model card indica que la eficiencia varía significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta ficha, GGUF NVFP4) | 56,4B totales (35B LM + 20B n-gram + 2B MTP) | 3B | 1.048.576 | Apache 2.0 | GGUF |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos alternativos mencionados en la model card (Qwen4-Max y Qwen3.8-Flash-Next), por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos, composición del dataset ni resultados de evaluaciones de seguridad; se desconoce el comportamiento del modelo en dominios sensibles.
- Riesgo de alucinación inherente a los modelos de lenguaje generativos; no se han publicado tasas de alucinación específicas.
- El repositorio GGUF tiene 0 descargas y 0 valoraciones, y fue creado y actualizado con 14 minutos de diferencia; no hay evidencia de validación comunitaria de la conversión.
- La conversión a GGUF se realizó con `convert-hf-to-gguf.py` de llama.cpp sobre un checkpoint ya cuantizado a NVFP4; una cuantización sobre otra cuantización puede degradar la calidad respecto al modelo original en precisión completa.
- El tamaño del repositorio (64,8 GB) implica requisitos de almacenamiento y memoria considerables para el despliegue local.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Qwen por si impusieran restricciones adicionales.
- Los idiomas soportados no están documentados; el rendimiento fuera del inglés y el chino podría ser inferior.
- El contexto de un millón de tokens, aunque nativo, puede degradar la calidad en el extremo superior de la ventana; no se han publicado evaluaciones de aguja en pajar para esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FedericoFB/Qwen4-35B-A3B-NVFP4-GGUF
- Modelo base NVFP4: https://huggingface.co/FedericoFB/Qwen4-35B-A3B-NVFP4
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-3
- Artificial Analysis (fuente de benchmarks): https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
