# Ministerpow/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión publicado por el equipo Qwen (Alibaba) y distribuido en el repositorio de Hugging Face del usuario Ministerpow bajo licencia Apache 2.0. Se trata de un modelo de mezcla de expertos (MoE) disperso que combina 35.000 millones de parámetros en el modelo base con 3.000 millones activados por token, a los que se suman 20.000 millones de parámetros de embedding n-gram y 2.000 millones adicionales del módulo de predicción multi-token (MTP). El repositorio declara 56.823.261.843 parámetros totales en los pesos safetensors y un tamaño de 113,7 GB.

La arquitectura Qwen4 se apoya en una hibridación de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), lo que reduce drásticamente la huella de caché KV y permite una ventana de contexto nativa de 1.048.576 tokens. El modelo está orientado a tareas agénticas de largo horizonte, generación de código para entregables visuales (frontend, modelado 3D, desarrollo de videojuegos) y flujos de trabajo profesionales que requieren múltiples pasos de razonamiento.

Resulta relevante porque representa la apertura de la familia Qwen4 tras el lanzamiento del modelo insignia Qwen4-Max, ofreciendo capacidades de frontera en un paquete que puede servirse con vLLM, SGLang o TokenSpeed. El pipeline declarado es image-text-to-text, por lo que admite entradas multimodales además de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con Gated DeltaNet (atención lineal) y Qwen Sparse Attention, más codificador de visión y MoE |
| Parametros totales | 35B en el modelo base + 20B de embedding n-gram + 2B de MTP (56.823.261.843 en safetensors) |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256 totales) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es 2048, con un embedding de tokens de 248.320 entradas (con padding) y un embedding n-gram de 10.000.000 de bigramas y trigramas aplicado en la capa 2. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE de 64 y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con dimensión intermedia de 512, de los cuales se activan 8 enrutados más 1 compartido. El modelo incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, y un módulo MTP de 1 capa entrenado con múltiples pasos que acelera la generación. La actualización de diciembre de 2026 mejoró dicho módulo sin alterar los pesos principales. El modelo ha pasado por preentrenamiento y postentrenamiento; la model card no detalla el número de tokens, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso con ventana de contexto de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, con especial énfasis en frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: ejecución sostenida de tareas, uso de herramientas y razonamiento encadenado.
- Modos de esfuerzo de razonamiento ("effort levels") con separación clara entre niveles y thinking más conciso.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Compatibilidad con tool calling y function calling a través de los frameworks de servicio (vLLM, SGLang, TokenSpeed) y de la API oficial Qwen Cloud.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Desarrollo de frontend asistido: el modelo puede generar componentes, maquetación y lógica de interfaz en un solo flujo gracias a su contexto de un millón de tokens, que permite mantener todo el repositorio del proyecto en la ventana.
- Automatización de flujos agénticos de conocimiento: tareas que requieren decenas de pasos (investigación, extracción, redacción y verificación) se benefician del modo de largo horizonte y del reducido coste por tarea derivado de la eficiencia de tokens.
- Análisis de documentos extensos con imágenes: informes, planos o capturas se procesan conjuntamente con el texto asociado gracias al codificador de visión y al contexto largo.
- Generación de código en producción: su compatibilidad con vLLM y SGLang permite integrarlo en pipelines de CI/CD para revisión automática, generación de tests y refactorización.
- Modelado 3D y prototipado de videojuegos: la model card destaca competencia en el uso de software profesional para entregables creativos, lo que lo hace adecuado para generar scripts y assets en herramientas de autor.
- Asistente de atención al cliente multi-turno: la ventana de 1M tokens permite conservar historiales completos y documentación de producto sin truncar.
- Servicio gestionado sin infraestructura: mediante Qwen Cloud (modelo `qwen4-35b-a3b`) para equipos que no quieren mantener GPUs.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato texto en la información proporcionada, por lo que no se reproducen aquí.

No se han publicado resultados de benchmarks en formato numérico en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 113,7 GB en safetensors, por lo que en precisión completa se requiere un nodo multi-GPU.
- Al ser un MoE con 3B parámetros activos, el coste computacional por token es bajo, pero la memoria necesaria para alojar los 35B del modelo base más los 20B de embedding n-gram es elevada.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabe esperar que requiera A100/H100 de 80 GB en configuraciones multi-GPU o GPUs con suficiente memoria agregada.
- Viabilidad en GPU de consumo: no confirmada; probablemente requiere cuantización agresiva y no está garantizado que quepa en una RTX 4090 de 24 GB.
- Opciones de despliegue: transformers, vLLM, SGLang, TokenSpeed y la API de Qwen Cloud.
- Latencia y throughput: no disponibles; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Blog oficial Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos en formato numérico en la información proporcionada, por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias

- El repositorio pertenece a un usuario (Ministerpow) y no a la organización oficial de Qwen, por lo que conviene verificar la procedencia e integridad de los pesos antes de usarlos en producción.
- No se especifican los idiomas soportados, lo que impide garantizar calidad multilingüe más allá de lo que indique la documentación oficial.
- No se detalla la composición del dataset de entrenamiento ni si se aplicaron técnicas de alineación (RLHF/DPO), lo que dificulta evaluar sesgos.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas agénticas de largo horizonte los errores pueden acumularse a lo largo de muchos pasos.
- El contexto de 1M tokens, aunque nativo, puede degradar la calidad en los extremos de la ventana; se recomienda validar en el caso de uso concreto.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse la licencia de los pesos originales de Qwen si el repositorio es una redistribución.
- El tamaño del repositorio (113,7 GB) y la inclusión de 20B de embedding n-gram implican requisitos de almacenamiento y memoria considerables.
- No hay datos publicados de cuantizaciones (GGUF, AWQ, GPTQ) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Ministerpow/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook SGLang Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents (Mercor): https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
