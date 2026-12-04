# Gwenocidal/Gwendolysk-Qwen4-35B-A3B

## Resumen

Gwendolysk-Qwen4-35B-A3B es un modelo multimodal de tipo image-text-to-text publicado por el usuario Gwenocidal en Hugging Face, construido sobre la arquitectura Qwen4 de Alibaba. Se trata de un modelo causal con codificador de visión, disenado para generación de texto, razonamiento y procesamiento de imágenes, con una ventana de contexto nativa de 1.048.576 tokens. Su relevancia radica en que combina una arquitectura híbrida de atención lineal y atención dispersa (sparse attention) con un esquema Mixture-of-Experts (MoE) de 256 expertos, lo que permite activar solo 3B de parámetros de los 35B del modelo base en cada paso de inferencia.

El repositorio contiene 56.823.261.843 parámetros reales en safetensors (los 35B del modelo de lenguaje más 20B de embeddings n-gram y 2B de MTP), con un tamano total de 113,7 GB. La licencia es Apache 2.0, lo que facilita su uso comercial, y es compatible con Transformers, vLLM, SGLang y TokenSpeed. La model card está heredada de la familia Qwen4 y no documenta adaptaciones específicas realizadas por el autor del repositorio.

Al tratarse de un modelo recién publicado (creado el 4 de diciembre de 2026) con cero descargas y cero likes, no hay evidencia de validación por parte de la comunidad ni datos de benchmarks propios del autor del repositorio. La información técnica disponible proviene íntegramente de la model card de la familia Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrido de Gated DeltaNet (atención lineal) y Qwen Sparse Attention; MoE con 256 expertos |
| Parametros totales | 56.823.261.843 (35B LM + 20B n-gram embedding + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un layout de 40 capas organizado como 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguido de 1 × (Qwen Sparse Attention → MoE). La atención lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimensión de cabeza 128; la atención dispersa usa 16 cabezas para Q y 2 para KV con dimensión 256 y presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos de dimensión intermedia 512, de los que se activan 8 enrutados más 1 compartido. Incluye además un mecanismo de Gated Residual con 4 ramas y rango de cuello de botella 256, y una capa MTP (Multi-Token Prediction) entrenada con múltiples pasos.

La dimensión oculta es 2048 y el vocabulario de tokens es 248.320 (con padding). El modelo incorpora embeddings n-gram de bigramas y trigramas en la capa 2, con 10 millones de entradas, lo que mejora la calidad sin coste adicional de cómputo según la model card. El entrenamiento combina pre-entrenamiento y post-entrenamiento, e incluye un codificador de visión. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Procesamiento de imágenes (pipeline image-text-to-text) mediante codificador de visión integrado.
- Capacidades de agente de largo horizonte (long-horizon agentic), orientadas a tareas que requieren entrega sostenida en el tiempo.
- Generación de código, incluyendo desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens mejorada: menos rondas de interacción y razonamiento más conciso en todos los niveles de esfuerzo.
- Compatibilidad con tool calling y function calling a través de los frameworks de despliegue soportados (vLLM, SGLang, TokenSpeed).
- Modo de razonamiento con niveles de esfuerzo diferenciados (mencionado en la model card como "thinking effort levels").
- Capacidades multilingües: no especificadas en la información disponible.

## Casos de uso

- Asistencia en flujos de trabajo profesionales de largo plazo: el modelo puede mantener el hilo de tareas que se extienden durante múltiples sesiones gracias a su contexto de 1M tokens y a su entrenamiento orientado a agentes de largo horizonte.
- Análisis de documentos extensos con imágenes: al combinar visión y contexto masivo, puede procesar informes, planos o capturas junto con texto largo en una sola pasada.
- Desarrollo frontend asistido: genera y revisa código de interfaces con soporte de tool calling para integrarse en pipelines de CI/CD y herramientas de diseño.
- Modelado 3D y desarrollo de videojuegos: la model card destaca mejoras específicas en estos dominios con software profesional, útil para prototipado rápido y generación de assets.
- Automatización de tareas administrativas con imágenes: extracción y razonamiento sobre formularios, facturas o capturas de pantalla en flujos de back office.
- Agentes autónomos de investigación: con 1M de contexto y MTP para decodificación especulativa, puede indexar y razonar sobre corpus grandes en una sola ventana.
- Despliegue self-hosted en producción: compatible con vLLM, SGLang y TokenSpeed, adecuado para equipos que necesitan inferencia local con licencia Apache 2.0.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados (Qwen4-35B-A3B Benchmark Results) que referencia Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA, APEX-Agents v1.1, Work360 y ChartoGraphy, pero los valores numéricos no están disponibles en formato texto en la información proporcionada. No se han publicado resultados de benchmarks en formato tabular en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 113,7 GB en safetensors, por lo que en precisión completa requiere al menos 120 GB de VRAM. Con cuantización a 8 bits podría situarse en torno a 60-70 GB, y a 4 bits en torno a 30-35 GB, aunque no se confirman cuantizaciones oficiales.
- GPU recomendadas: para precisión completa, múltiples A100 80GB o H100 80GB. Para cuantización 4 bits, una RTX 4090 (24 GB) probablemente no sea suficiente para los 56B parámetros totales, pero sí una RTX 6000 Ada (48 GB) o A6000.
- Cabe en consumer GPU: solo con cuantizaciones agresivas y posiblemente con offloading; no confirmado.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed (recomendados para producción). No se mencionan llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. La arquitectura híbrida y el MoE de 3B activos sugieren inferencia más rápida que un denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gwendolysk-Qwen4-35B-A3B | 56,8B (35B LM) | 3B | 1.048.576 | Apache 2.0 | Hugging Face |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | API / blog Qwen |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | Referenciado en model card |

No se dispone de datos de benchmarks comparativos en formato numérico. La comparativa con alternativas de la misma categoría (MoE multimodal de ~35B con contexto de 1M) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin validación comunitaria: cero descargas y cero likes en el momento de la ficha, sin evidencia de pruebas independientes.
- La model card está heredada de la familia Qwen4 y no documenta adaptaciones específicas del autor del repositorio; el nombre "Gwendolysk" sugiere un fine-tuning o repackaging no descrito.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Idiomas soportados no especificados; no se puede garantizar calidad en castellano ni en otros idiomas distintos del inglés.
- Aunque la licencia es Apache 2.0, conviene verificar que los pesos base de Qwen4 no impongan restricciones adicionales.
- El tamano del repositorio (113,7 GB) y los 56,8B parámetros totales dificultan el despliegue en hardware de consumo.
- No se confirman cuantizaciones oficiales ni soporte en llama.cpp u Ollama.
- El contexto de 1M tokens puede degradar la calidad en los extremos de la ventana; no hay datos publicados al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/Gwenocidal/Gwendolysk-Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (modelo qwen4-35b-a3b): https://www.qwencloud.com/models/qwen4-35b-a3b
- SGLang Cookbook Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- vLLM: https://vllm.ai/
- SGLang: https://www.sglang.io/
- Artificial Analysis: https://artificialanalysis.ai/
- Mercor APEX-Agents Leaderboard: https://www.mercor.com/apex/apex-agents-leaderboard/
