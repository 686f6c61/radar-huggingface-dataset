# jacksrim/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión, publicado en el repositorio de Hugging Face `jacksrim/Qwen4-35B-A3B` bajo licencia Apache 2.0. Según la model card, forma parte de la serie abierta Qwen4 y emplea la arquitectura Qwen4, que combina atención lineal (Gated DeltaNet) con atención dispersa (Qwen Sparse Attention) en un esquema híbrido, junto con una capa de mezcla de expertos (MoE) y embeddings de n-gramas. El modelo declara 35.000 millones de parámetros con 3.000 millones activados, más 20.000 millones correspondientes a los embeddings de n-gramas y 2.000 millones del módulo de predicción multi-token (MTP).

La propuesta central del modelo es la eficiencia en secuencias largas: la ventana de contexto nativa alcanza 1.048.576 tokens, con una huella de caché reducida gracias a la atención lineal y a un presupuesto de atención dispersa de 512 bloques o 2048 tokens. Está orientado a cargas de trabajo agénticas de largo horizonte, generación de código para entregables visuales y creativos, y tareas profesionales que requieren múltiples rondas de interacción con menor coste por tarea.

El pipeline declarado es `image-text-to-text`, por lo que el modelo acepta entradas multimodales de imagen y texto. El repositorio ocupa 113,7 GB y el recuento real de parámetros en los ficheros safetensors es de 56.823.261.843, cifra que incluye los componentes adicionales (n-gramas y MTP) más allá de los 35.000 millones del modelo base. La información pública disponible no incluye detalles sobre el dataset de entrenamiento ni resultados numéricos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con MoE |
| Parametros totales | 35B (modelo base) + 20B de embeddings de n-gramas + 2B de MTP; 56.823.261.843 en safetensors |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con Transformers, vLLM, SGLang, TokenSpeed) |

## Arquitectura y entrenamiento

El modelo sigue un diseño causal con codificador de visión y una columna de 40 capas organizada en un patrón repetido: 10 bloques de la forma `3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)`. La dimensión oculta es 2048. Gated DeltaNet emplea 32 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, dimensión de RoPE 64 y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; el presupuesto de atención es de 512 bloques o 2048 tokens.

La capa MoE contiene 256 expertos con 8 expertos enrutados y 1 compartido activos por token, con dimensión intermedia de experto 512. El modelo incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256, embeddings de n-gramas de 10 millones de entradas (bigramas y trigramas en la capa 2) y una capa MTP entrenada con múltiples pasos. El vocabulario de entrada y salida es de 248.320 tokens (con padding). La model card indica que el módulo MTP se actualizó el 7 de diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo causal, con niveles de esfuerzo de razonamiento diferenciados según la model card.
- Procesamiento de imagen y texto (`image-text-to-text`), incluyendo tareas como ChartoGraphy mencionadas en los benchmarks.
- Capacidades de código, con énfasis declarado en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de largo horizonte: la model card cita evaluaciones como Terminal Bench 4.1, APEX-Agents v1.1 y AutomationBench-AA.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Contexto nativo de 1.048.576 tokens, adecuado para documentos y trayectorias agénticas extensas.
- Compatibilidad con motores de servicio como vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Idiomas soportados: no disponible.

## Casos de uso

- Agentes de largo horizonte: el modelo puede mantener trayectorias de múltiples pasos sobre un contexto de 1.048.576 tokens, lo que permite conservar el historial completo de herramientas y observaciones sin truncamientos agresivos.
- Automatización de flujos de trabajo profesionales: tareas de knowledge work con varias rondas de interacción, donde la reducción de rondas y la concisión del razonamiento declaradas disminuyen el coste total por tarea.
- Desarrollo frontend asistido: generación de código de interfaz y componentes visuales, aprovechando las capacidades multimodales para interpretar maquetas o capturas como entrada.
- Modelado 3D y desarrollo de videojuegos: uso con herramientas profesionales para generar y revisar entregables creativos, según el enfoque declarado en la model card.
- Análisis de documentos largos con imágenes: informes, gráficos y tablas procesados en una única ventana de contexto, útil para extracción y resumen de información financiera o técnica.
- Despliegue autoalojado en producción: al ser compatible con vLLM, SGLang y TokenSpeed y tener solo 3B de parámetros activos, es apto para servir en infraestructura propia con coste de cómputo por token contenido.
- Asistente de terminal y operaciones: evaluación en Terminal Bench 4.1 sugiere uso en tareas de línea de comandos y automatización de sistemas.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero no proporciona los valores numéricos en texto. No se han publicado resultados de benchmarks en la información disponible en formato tabular.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, los 56.823.261.843 parámetros en safetensors implican que en fp16 el conjunto completo supera los 113 GB; en cuantizaciones de 8 bits o 4 bits el requisito se reduce aproximadamente a la mitad o a un cuarto, respectivamente, aunque no se confirman formatos soportados.
- GPU recomendadas: no disponible. Para el conjunto completo en precisión nativa se requiere hardware de clase centro de datos (A100, H100, H200 o superiores) o múltiples GPU.
- GPU de consumo: no confirmado. Con 3B de parámetros activos el cómputo por token es bajo, pero la memoria necesaria para alojar todos los expertos y los embeddings de n-gramas hace improbable su ejecución en una única GPU de consumo sin cuantización agresiva.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, según la model card. No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram +2B MTP) | 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Referenciado en blog de Qwen |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa numérica con modelos competidores de tamaño o tarea similares.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje; no cuantificado en la información disponible.
- Idiomas soportados no especificados, lo que impide garantizar calidad multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes de terceros y del codificador de visión.
- El repositorio pertenece al usuario `jacksrim`, no a la organización oficial de Qwen; la procedencia y autenticidad de los pesos no están verificadas en la información disponible.
- El recuento real de parámetros (56.823.261.843) difiere de la cifra nominal de 35B, lo que puede afectar a las estimaciones de memoria y a la planificación de despliegue.
- El contexto de 1.048.576 tokens es nativo, pero el rendimiento efectivo en ventanas extremas no está cuantificado en la información disponible.
- No se confirma soporte explícito de tool calling ni de function calling en la documentación disponible.

## Enlaces

- Hugging Face: https://huggingface.co/jacksrim/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo `qwen4-35b-a3b`): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
