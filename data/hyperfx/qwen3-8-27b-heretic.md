# HyperFX/Qwen3.8-27B-Heretic

## Resumen

HyperFX/Qwen3.8-27B-Heretic es una derivación "abliterada" (decensored) del modelo Qwen3.8-27B de Alibaba, publicada por el usuario HyperFX en Hugging Face. Se ha generado aplicando la técnica Arbitrary-Rank Ablation (ARA) mediante la herramienta Heretic v1.2.0 (fork personalizado), con el objetivo de eliminar o reducir significativamente los comportamientos de rechazo (refusal) del modelo base. El resultado es un modelo de 27B parámetros con capacidades multimodales (image-text-to-text) y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.000.000.

El modelo base Qwen3.8-27B es un modelo denso de lenguaje con encoder de visión, construido sobre la arquitectura de Qwen3.5, con 64 capas, dimensión oculta de 5120 y una disposición híbrida que combina Gated DeltaNet (atención lineal) con Gated Attention. Está orientado a tareas de codificación, trabajo profesional, investigación y agentes autónomos de largo horizonte. La versión Heretic conserva estas capacidades pero elimina las barreras de seguridad integradas, lo que la hace relevante para investigadores que necesitan estudiar el comportamiento de modelos sin filtros, aunque con implicaciones legales y éticas importantes.

El repositorio incluye cuantizaciones GGUF producidas por HyperFX a partir de heretic-org/Qwen3.8-27B-heretic-ara, y se distribuye bajo licencia Apache 2.0. El tamaño del repositorio es de 55,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; híbrida Gated DeltaNet + Gated Attention; 64 capas; hidden 5120; FFN intermedio 17.408 |
| Parametros totales | 27B (según model card del base); recuento sin verificar en el repo |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | GGUF (cuantizaciones producidas por HyperFX); safetensors en el repo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers), GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida: 16 bloques de layout `3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)`. Gated DeltaNet usa 48 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; Gated Attention usa 24 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64. El vocabulario es de 248.320 tokens (con padding). Incluye Multi-Token Prediction (MTP) entrenado con múltiples pasos. El modelo base fue preentrenado y postentrenado por Qwen, aunque no se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO.

La variante Heretic se obtiene mediante Arbitrary-Rank Ablation (ARA) aplicada con Heretic v1.2.0+custom sobre las capas 26 a 56. Los parámetros de ablación son: `preserve_good_behavior_weight = 0.9432`, `steer_bad_behavior_weight = 0.0009`, `overcorrect_relative_weight = 0.5038` y `neighbor_count = 10`. El resultado reportado es una divergencia KL de 0,0535 respecto al original y una tasa de rechazos de 0/100 frente a 99/100 del modelo base. La técnica busca preservar el comportamiento útil mientras se suprime la dirección de rechazo en el espacio de activaciones.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto, desactivable por petición y con profundidad ajustable mediante `reasoning_effort`.
- Retención de contexto de razonamiento histórico mediante `preserve_thinking`.
- Comprensión nativa de imágenes y vídeos (pipeline image-text-to-text), incluyendo diagramas STEM, documentos y vídeos de hasta una hora.
- Codificación y trabajo profesional: mejoras reportadas en coding, professional work e investigación.
- Ejecución agéntica autónoma: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de largo horizonte.
- Soporte de tool calling / function calling y compatibilidad con harnesses populares (según la model card del base).
- Capacidades multilingües: no disponibles explícitamente en la información.
- Capacidad de decodificación especulativa vía MTP (Multi-Token Prediction).
- Comportamiento sin filtros de seguridad (refusals 0/100) por la ablación aplicada.

## Casos de uso

- Investigación sobre seguridad y alineación: el modelo permite estudiar qué ocurre cuando se eliminan los mecanismos de rechazo, comparando respuestas del modelo base frente a la variante abliterada con la misma arquitectura y pesos casi idénticos (KL 0,0535).
- Análisis de documentos técnicos con visión: al ser un modelo nativo image-text-to-text con 262.144 tokens de contexto, puede procesar informes extensos con diagramas, tablas y figuras en una sola pasada.
- Comprensión de vídeo de larga duración: la model card del base indica soporte para vídeos de hasta una hora, útil para resumen y extracción de información de grabaciones.
- Agentes autónomos de desarrollo: el modelo base reporta mejoras en agent execution y planificación; la variante Heretic puede integrarse en pipelines de agentes donde no se requieran guardrails de contenido.
- Generación de código en entornos de investigación: con tool calling y contexto largo, puede usarse en tareas de refactorización y análisis de repositorios completos.
- Evaluación comparativa de cuantizaciones GGUF: el repo incluye cuantizaciones producidas por HyperFX, útiles para medir degradación de calidad frente al modelo en safetensors.
- Estudio de sesgos y contenido sensible: al no filtrar respuestas, sirve para auditar qué tipo de contenido genera el modelo base si se le quitan las salvaguardas.

## Benchmarks y rendimiento

La model card del modelo base Qwen3.8-27B incluye tablas de benchmarks de texto, pero en la información proporcionada el contenido de esas tablas está truncado (solo aparece el inicio del HTML/CSS) y no se han podido extraer valores numéricos concretos. Los únicos datos de rendimiento disponibles son los de la ablación:

| Metrica | Este modelo | Modelo original (Qwen3.8-27B) |
|---|---|---|
| Divergencia KL | 0,0535 | 0 (por definición) |
| Rechazos | 0/100 | 99/100 |

No se han publicado resultados de benchmarks de texto (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 55,6 GB, lo que sugiere pesos en safetensors de aproximadamente ese orden. Con cuantizaciones GGUF de 4-8 bits el requisito bajaría sustancialmente, pero no se especifican los tamaños de cada cuantización.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repositorio (55,6 GB), un despliegue en precisión completa requeriría GPUs con al menos 60-80 GB de VRAM (A100 80GB, H100, etc.), pero esto es una inferencia del tamaño del repo, no un dato del autor.
- Cabe en consumer GPU: no confirmado; dependería de la cuantización GGUF elegida, no detallada.
- Opciones de despliegue: la model card del base indica compatibilidad con Hugging Face Transformers, vLLM, SGLang y TokenSpeed. El repo incluye GGUF, por lo que también sería desplegable con llama.cpp/Ollama, aunque no se confirma explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| HyperFX/Qwen3.8-27B-Heretic | 27B (denso) | 262.144 (hasta 1M) | Sí | Apache 2.0 | Abliterado, refusals 0/100 |
| Qwen/Qwen3.8-27B | 27B (denso) | 262.144 (hasta 1M) | Sí | Apache 2.0 | Modelo base, refusals 99/100 |
| heretic-org/Qwen3.8-27B-heretic-ara | 27B (denso) | 262.144 (hasta 1M) | Sí | Apache 2.0 | Origen de las cuantizaciones GGUF de este repo |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido abliterado: sus salvaguardas de seguridad están alteradas y puede generar contenido sin filtrar, sensible, ofensivo o inexacto.
- Riesgo elevado de alucinación y de respuestas dañinas al no existir mecanismos de rechazo.
- La licencia Apache 2.0 se mantiene, pero el autor advierte de que el uso es responsabilidad exclusiva del usuario y debe cumplir la legislación aplicable y los términos del modelo base.
- No se especifican los idiomas soportados en la información disponible.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La model card del base menciona un servicio gestionado (Qwen Cloud) con contexto de 1M por defecto y herramientas integradas, pero está "coming soon"; no es una capacidad disponible en este repo.
- Los benchmarks de texto del modelo base no están disponibles en la información proporcionada, por lo que no se puede verificar el impacto de la ablación en tareas de razonamiento o código más allá de la divergencia KL reportada.
- El modelo está pensado para investigación y uso personal según el aviso del autor; para producción se recomienda evaluar cuidadosamente el riesgo legal y reputacional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HyperFX/Qwen3.8-27B-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Fork personalizado de Heretic: https://github.com/timrohrbaugh/heretic
- Pull request de Arbitrary-Rank Ablation (ARA): https://github.com/p-e-w/heretic/pull/211
- Origen de las cuantizaciones GGUF: heretic-org/Qwen3.8-27B-heretic-ara (referenciado en la model card; sin URL directa en la información proporcionada)
- Qwen Cloud (servicio gestionado del base): https://www.qwencloud.com
- Overview de Qwen3.8-27B: https://www.qwencloud.com/models/qwen3.8-27b
