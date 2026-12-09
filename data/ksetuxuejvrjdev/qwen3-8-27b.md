# Ksetuxuejvrjdev/Qwen3.8-27B

## Resumen

Qwen3.8-27B es un modelo de lenguaje causal con codificador de visión, publicado en Hugging Face bajo el identificador Ksetuxuejvrjdev/Qwen3.8-27B y licencia Apache 2.0. Según la model card, forma parte de la familia Qwen3.8 y se presenta como la generación más capaz de la saga de modelos abiertos Qwen, construida sobre la base arquitectónica de Qwen3.5. El modelo combina comprensión nativa de imagen y vídeo con control flexible del modo de razonamiento, orientado a tareas de codificación, trabajo profesional, investigación y flujos agénticos de largo horizonte.

El modelo tiene 27.781.427.952 parámetros totales según los pesos en safetensors, con una dimensión oculta de 5120, 64 capas y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.000.000. La arquitectura es híbrida: combina capas de atención lineal Gated DeltaNet con capas de atención con compuertas (Gated Attention), e incorpora Multi-Token Prediction (MTP) entrenado con múltiples pasos. El repositorio ocupa 55,6 GB en formato transformers/safetensors.

La relevancia del modelo radica en su carácter compacto y desplegable (27B densos) junto con capacidades multimodales y agénticas, además de controles explícitos de razonamiento como `reasoning_effort` y `preserve_thinking`. No obstante, conviene señalar que el repositorio no muestra descargas ni interacciones, y que la información disponible procede exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido con codificador de visión; capas Gated DeltaNet (atención lineal) y Gated Attention |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje causal con codificador de visión, con un layout oculto de 16 bloques compuestos por 3 capas de Gated DeltaNet seguidas de 1 capa de Gated Attention, cada una con su FFN. Las capas Gated DeltaNet emplean 48 cabezas de atención lineal para V y 16 para QK, con dimensión de cabeza 128. Las capas Gated Attention usan 24 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y dimensión de Rotary Position Embedding de 64. El FFN tiene dimensión intermedia de 17.408, y el embedding de tokens y la salida LM tienen 248.320 entradas (con padding).

El modelo se ha sometido a preentrenamiento y postentrenamiento, e incorpora Multi-Token Prediction entrenado con múltiples pasos, lo que puede favorecer la eficiencia en decodificación. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. Tampoco se especifican innovaciones adicionales más allá del control flexible del pensamiento (`reasoning_effort`, `preserve_thinking`) y la comprensión nativa de vídeo e imagen.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto y desactivable por petición.
- Codificación y tareas de terminal agénticas, según los benchmarks reportados por el autor.
- Comprensión nativa de imagen y vídeo, incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Control de profundidad de razonamiento mediante `reasoning_effort` y retención de contexto de razonamiento histórico con `preserve_thinking`.
- Planificación autónoma y manejo de retroalimentación del entorno para tareas de múltiples pasos.
- Compatibilidad con harnesses y herramientas de desarrollo populares, según la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Codificación agéntica en terminal: el modelo puede ejecutar tareas de terminal de múltiples pasos y manejar la retroalimentación del entorno, adecuado para pipelines de CI/CD y automatización de desarrollo.
- Análisis de documentos técnicos con imagen: gracias a su codificador de visión nativo, puede interpretar diagramas STEM, planos y documentos escaneados junto con texto.
- Comprensión de vídeo de larga duración: su soporte para vídeos de hasta una hora permite resumir, extraer acciones o responder preguntas sobre grabaciones extensas.
- Asistentes de investigación: con contexto nativo de 262.144 tokens y extensible a 1.000.000, puede procesar corpus largos y mantener el hilo de razonamiento entre turnos.
- Automatización de tareas profesionales multi-paso: su planificación autónoma y su manejo de retroalimentación lo hacen adecuado para flujos de trabajo que requieren completar tareas de extremo a extremo.
- Despliegue en infraestructura propia: al ser un modelo denso de 27B en safetensors, es compatible con vLLM, SGLang, TokenSpeed y Transformers, lo que facilita su integración en stacks existentes.
- Control de razonamiento por petición: la posibilidad de desactivar el modo de pensamiento o ajustar `reasoning_effort` permite equilibrar latencia y profundidad según el caso.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados de benchmarks de texto que compara Qwen3.8-27B con Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max. Sin embargo, en la información proporcionada solo se muestra el encabezado de la sección "Coding" y la fila correspondiente a "Agentic terminal coding" (Terminal Bench 2.1, Terminus), sin que se hayan incluido los valores numéricos. Por tanto, no es posible presentar una tabla de resultados completa.

No se han publicado resultados de benchmarks completos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, TokenSpeed, según la model card.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

La model card menciona los siguientes modelos comparables en su tabla de benchmarks: Qwen3.6-27B, Qwen3.7-Plus, Muse Glimmer-30B y Opus4.6 Max. No obstante, no se proporcionan los valores numéricos de la comparación, por lo que no es posible establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B | 27,78B | 262.144 (ext. 1M) | Apache 2.0 | Hugging Face |
| Qwen3.6-27B | No disponible | No disponible | No disponible | No disponible |
| Qwen3.7-Plus | No disponible | No disponible | No disponible | No disponible |
| Muse Glimmer-30B | No disponible | No disponible | No disponible | No disponible |
| Opus4.6 Max | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no registra descargas ni interacciones, lo que impide validar su adopción o calidad por parte de la comunidad.
- La información disponible procede únicamente de la model card del autor; no se han podido verificar los resultados de benchmarks ni las capacidades declaradas de forma independiente.
- No se especifican los idiomas soportados, lo que limita la evaluación de su rendimiento multilingüe.
- No se detallan los datos de entrenamiento, la composición del dataset ni los métodos de alineación (RLHF/DPO), lo que dificulta evaluar sesgos y riesgos de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos completos y las posibles restricciones adicionales del autor.
- El tamaño del repositorio (55,6 GB) y los 27,78B de parámetros implican requisitos de hardware no especificados, lo que puede dificultar el despliegue en entornos con recursos limitados.
- La fecha de creación del repositorio (2026-12-09) y la denominación "Qwen3.8" no coinciden con las series públicas conocidas de Qwen, por lo que conviene verificar la procedencia y autenticidad del modelo antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Ksetuxuejvrjdev/Qwen3.8-27B
- Qwen Cloud (servicio oficial mencionado en la model card): https://www.qwencloud.com
- Overview de Qwen3.8-27B en Qwen Cloud: https://www.qwencloud.com/models/qwen3.8-27b
