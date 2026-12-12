# Diabolescu/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Se distribuye a través del repositorio de Hugging Face del usuario Diabolescu bajo licencia Apache 2.0. Forma parte de la serie abierta Qwen4, que hereda la arquitectura y las técnicas de entrenamiento del modelo insignia Qwen4-Max, orientado a aplicaciones agénticas de largo horizonte. El modelo combina atención lineal y atención dispersa (sparse attention) para ofrecer una ventana de contexto nativa de 1.048.576 tokens con una huella de caché reducida.

La arquitectura es un transformer híbrido con mezcla de expertos (MoE): 35.000 millones de parámetros en el modelo de lenguaje con 3.000 millones activados por token, más 20.000 millones en embeddings n-gram y 2.000 millones en un módulo de predicción multi-token (MTP). El total real de parámetros en los pesos safetensors asciende a 56.823.261.843. El modelo está diseñado para inferencia eficiente en despliegues autoalojados y para tareas que exigen razonamiento sostenido, uso de herramientas y generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos.

Su relevancia actual radica en que traslada a la comunidad abierta las mejoras de eficiencia de tokens y de capacidades agénticas de la generación Qwen4, con soporte para motores de servicio de producción como vLLM, SGLang y TokenSpeed, y compatibilidad con Transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), MoE y embeddings n-gram |
| Parámetros totales | 56.823.261.843 (35B LM + 20B embeddings n-gram + 2B MTP) |
| Parámetros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido de 40 capas organizadas en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La dimensión oculta es de 2048 y el embedding de tokens de 248.320 (con padding). La atención lineal Gated DeltaNet emplea 32 cabezas para V y 16 para QK, con dimensión de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones y una estructura de indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida (dimensión 128), con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos, de los que se activan 8 enrutados más 1 compartido, con dimensión intermedia de experto de 512. Incorpora además un residual con compuerta de 4 ramas y rango de cuello de botella 256.

Los embeddings n-gram (10 millones de bigramas y trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo ni de memoria del acelerador. El módulo MTP de una capa, entrenado con múltiples pasos, acelera la generación; una actualización de diciembre de 2026 mejoró su velocidad sin modificar los pesos principales. El modelo pasó por fases de preentrenamiento y postentrenamiento, aunque la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de largo horizonte, con modo de pensamiento (etiquetas think) y niveles de esfuerzo diferenciados.
- Comprensión de imágenes mediante codificador de visión (pipeline image-text-to-text).
- Generación de código, con énfasis en desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Uso de herramientas y function calling, con herramientas integradas en el servicio oficial Qwen Cloud.
- Capacidades agénticas multi-paso para tareas sostenidas de productividad.
- Eficiencia de tokens mejorada: menos rondas de interacción y pensamiento más conciso por ronda.
- Ventana de contexto de 1.048.576 tokens para documentos y conversaciones extensas.
- Capacidades multilingües: no disponible en detalle.

## Casos de uso

- Asistentes agénticos de productividad: el modelo puede ejecutar flujos de trabajo de conocimiento de varias horas con su contexto de 1M tokens y su capacidad multi-paso, reduciendo el número de interacciones necesarias.
- Desarrollo frontend asistido: genera y refina interfaces web integrando herramientas de build y previsualización, aprovechando su soporte de function calling para invocar linters y compiladores.
- Modelado 3D y videojuegos: asiste en la escritura de scripts y la manipulación de software profesional, con razonamiento sobre imágenes de referencia gracias al codificador de visión.
- Análisis de repositorios completos: la ventana de 1M tokens permite cargar código y documentación extensos para revisión, refactorización o auditoría en una sola pasada.
- Atención al cliente automatizada: gestiona conversaciones multi-turno largas con historial extenso sin truncamiento, y puede invocar APIs de pedidos o CRM mediante tool calling.
- Procesamiento de documentos con imágenes: extrae y razona sobre información de capturas, diagramas y documentos escaneados combinando visión y texto.
- Automatización de tareas de oficina: cubre benchmarks como AA-Briefcase y AutomationBench, orientados a flujos administrativos y profesionales.
- Despliegue autoalojado en producción: compatible con vLLM, SGLang y TokenSpeed para servir cargas de alta concurrencia.

## Benchmarks y rendimiento

La model card incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy), pero los valores numéricos no están disponibles en formato textual en la información proporcionada.

No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 113,7 GB en safetensors, por lo que la inferencia en precisión completa requiere varios aceleradores de gran memoria. Al activar solo 3B parámetros por token, el cómputo es moderado, pero el peso total debe residir en memoria.
- GPU recomendadas: no especificadas en la información disponible; por tamaño de pesos, se requieren GPUs de centro de datos tipo A100/H100 en configuraciones multi-GPU para pesos completos.
- ¿Cabe en GPU de consumo? No disponible; con cuantización agresiva podría evaluarse, pero no hay datos oficiales.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed y la API gestionada Qwen Cloud (modelo `qwen4-35b-a3b`).
- Latencia y throughput: no disponibles; la model card indica que varían significativamente entre frameworks y recomienda usar las versiones más recientes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B | 35B LM (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Hugging Face, Qwen Cloud |
| Qwen4-Max | no disponible | no disponible | no disponible | Qwen (insignia de la serie) |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | Qwen |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a los modelos generativos; no se aportan evaluaciones específicas de fidelidad.
- Idiomas soportados: no especificados, lo que impide garantizar cobertura multilingüe más allá del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los términos del servicio Qwen Cloud si se usa la API gestionada.
- El repositorio pertenece a un usuario de la comunidad (Diabolescu) y no al espacio oficial de Qwen; verificar la integridad de los pesos antes de usarlos en producción.
- La arquitectura híbrida con atención lineal y dispersa puede no estar soportada por todas las versiones de los frameworks de inferencia; se recomienda usar versiones recientes.
- El contexto de 1M tokens implica costes de memoria y latencia que conviene medir en el hardware objetivo.
- No hay información sobre el proceso de alineación ni sobre evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/Diabolescu/Qwen4-35B-A3B
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo): https://www.qwencloud.com/models/qwen4-35b-a3b
- Qwen Cloud: https://www.qwencloud.com
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
