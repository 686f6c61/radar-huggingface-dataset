# MychroAI/Qwen3.8-27B-heretic-ara

## Resumen

Qwen3.8-27B-heretic-ara es una variante "decensored" (abliterada) del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario MychroAI en Hugging Face. El modelo base es un modelo denso de 27.000 millones de parámetros con codificador de visión nativo, diseñado para tareas de razonamiento, código, trabajo profesional y agentes de largo horizonte. La modificación consiste en una ablación de direcciones de activación para eliminar el comportamiento de rechazo, aplicada con la herramienta Heretic (fork personalizado) v1.2.0 y el método Arbitrary-Rank Ablation (ARA).

El interés de esta ficha radica en que combina dos cosas: por un lado, las capacidades del Qwen3.8-27B original (contexto nativo de 262.144 tokens extensible a 1.000.000, visión-lenguaje, control flexible de modo de razonamiento); por otro, una intervención quirúrgica sobre los pesos que reduce los rechazos de 99/100 a 0/100 en la evaluación del autor, con una divergencia KL de 0,0535 respecto al modelo original. Es, por tanto, un modelo orientado a usos donde el filtrado de seguridad del modelo base resulta un obstáculo, y no a despliegues que requieran salvaguardas por defecto.

La relevancia es doble: sirve como caso de estudio reproducible de abliteración con parámetros documentados (índices de capas, pesos de preservación y corrección) y como alternativa práctica para investigación sobre alineación y seguridad en modelos abiertos. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no especifica idiomas soportados ni detalles de entrenamiento del modelo base más allá de lo heredado de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de visión; layout híbrido 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.000.000 |
| Tipos de cuantizacion | No disponible en la información proporcionada (pesos en safetensors; compatible con transformers, vLLM, SGLang, TokenSpeed) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 55,6 GB) |

Otros datos técnicos del modelo base: dimensión oculta 5120, 64 capas, embedding de tokens 248.320 (padded), FFN con dimensión intermedia 17.408, Gated DeltaNet con 48 cabezas lineales para V y 16 para QK (dimensión de cabeza 128), Gated Attention con 24 cabezas Q y 4 KV (dimensión de cabeza 256, RoPE de 64 dimensiones), y Multi-Token Prediction (MTP) entrenado con múltiples pasos.

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso con un diseño híbrido de atención: intercala bloques de Gated DeltaNet (atención lineal con estado recurrente) y bloques de Gated Attention (atención clásica con RoPE), en una proporción de 3 a 1. Esta combinación busca eficiencia en contextos largos sin renunciar a la calidad de la atención completa. Incluye además un codificador de visión para entrada image-text-to-text y un cabezal de Multi-Token Prediction entrenado con varios pasos, lo que habilita decodificación especulativa y mejora el throughput. El contexto nativo es de 262.144 tokens, extensible a 1.000.000.

Sobre el entrenamiento del modelo base, la información disponible indica que pasó por pre-entrenamiento y post-entrenamiento, pero no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La modificación heretic-ara no reentrena el modelo: aplica una ablación de direcciones en el espacio de activaciones entre las capas 26 y 56 (de 64), con `preserve_good_behavior_weight` = 0,9432, `steer_bad_behavior_weight` = 0,0009, `overcorrect_relative_weight` = 0,5038 y `neighbor_count` = 10. El resultado declarado es una divergencia KL de 0,0535 frente al original y 0 rechazos en 100 prompts de prueba, frente a 99/100 del modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento activado por defecto y desactivable por petición.
- Control flexible del razonamiento mediante `reasoning_effort` y retención del contexto de razonamiento histórico con `preserve_thinking`.
- Comprensión nativa de imágenes y vídeos (image-text-to-text), incluyendo diagramas STEM, documentos y vídeos de hasta una hora según la model card.
- Generación de código y tareas de trabajo profesional e investigación, según las mejoras declaradas de la generación Qwen3.8.
- Ejecución agéntica: planificación autónoma y manejo de retroalimentación del entorno para completar tareas de extremo a extremo.
- Compatibilidad con harnesses y herramientas de desarrollo populares (la model card menciona "downstream compatibility" sin detallar).
- Soporte de tool calling / function calling: no se detalla explícitamente en la información disponible, aunque la orientación agéntica y la mención de herramientas integradas en la versión alojada sugieren que el modelo base lo soporta.
- Multilingüismo: no disponible en la información proporcionada.
- Comportamiento sin rechazos: la ablación elimina las respuestas de negativa del modelo base (0/100 frente a 99/100).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la ablación de direcciones comparando directamente sus respuestas con las del Qwen3.8-27B original, gracias a los parámetros de ablación documentados y a la métrica de divergencia KL publicada.
- Generación de contenido creativo sin restricciones de filtrado: útil para ficción, guiones o narrativa adulta donde el modelo base rechazaría peticiones; el contexto de 262.144 tokens permite mantener coherencia en obras largas.
- Análisis de documentos e imágenes técnicas: con su codificador de visión y contexto largo, puede procesar diagramas STEM, informes escaneados y vídeos de hasta una hora en un solo pase, extrayendo y razonando sobre el contenido.
- Agentes autónomos de larga duración: la planificación mejorada y el manejo de retroalimentación del entorno del Qwen3.8 encajan en pipelines de automatización que requieren decenas de pasos y contexto acumulado, con la ventaja de que el modelo no se detendrá por negativas ante tareas sensibles legítimas.
- Evaluación de robustez de salvaguardas: equipos de seguridad pueden usar esta variante como modelo "rojo" para probar clasificadores y filtros de producción frente a un modelo sin rechazos.
- Despliegue en infraestructura propia con vLLM, SGLang o TokenSpeed: al ser un modelo denso de 27 B con pesos safetensors y licencia Apache 2.0, se integra en stacks estándar de inferencia sin dependencias propietarias.
- Asistencia en código en entornos controlados: generación y revisión de código en pipelines internos donde se prefiere un modelo que no aplique filtrado de contenido, siempre con revisión humana posterior.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de rendimiento del modelo base frente a Qwen3.6-27B, Qwen3.7-Plus y Muse Glimmer-30B, pero los datos de esa tabla no están completos en la información proporcionada. Los únicos resultados verificables son los de la ablación:

| Métrica | Este modelo | Qwen3.8-27B original |
|---|---|---|
| Divergencia KL | 0,0535 | 0 (por definición) |
| Rechazos | 0/100 | 99/100 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta variante abliderada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 55 GB solo para pesos, más overhead de KV cache; se recomienda un mínimo de 80 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 28-30 GB, viable en una RTX 5090 (32 GB) o A6000 (48 GB).
- VRAM estimada en cuantización de 4 bits: en torno a 15-18 GB, viable en RTX 4090 (24 GB) o RTX 4080 (16 GB, al límite).
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 para producción en BF16; A6000, L40S o RTX 5090 para 8 bits; RTX 4090 para 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización de 4 bits; en RTX 3090/4090 con 8 bits ajustando el contexto.
- Opciones de despliegue: transformers, vLLM, SGLang y TokenSpeed según la model card; llama.cpp y Ollama no se mencionan explícitamente, pero al ser safetensors estándar la conversión a GGUF es factible.
- Latencia y throughput: no disponibles en la información proporcionada. El contexto de 262.144 tokens y el diseño híbrido con Gated DeltaNet reducen el coste de atención en secuencias largas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-heretic-ara | 27,36 B (denso) | 262.144 (ext. 1 M) | Apache 2.0 | Variante abliderada, 0/100 rechazos, KL 0,0535 |
| Qwen3.8-27B (original) | 27 B (denso) | 262.144 (ext. 1 M) | Apache 2.0 | Modelo base con salvaguardas, 99/100 rechazos |
| Qwen3.6-27B | 27 B (denso) | No disponible | Apache 2.0 | Generación anterior de la familia Qwen; aparece en la tabla comparativa de la model card sin datos completos |
| Muse Glimmer-30B | 30 B | No disponible | No disponible | Modelo comparable citado en la tabla de la model card; sin datos completos en la información disponible |

No se dispone de datos de rendimiento comparativo (benchmarks estándar) para establecer una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- La ablación elimina los rechazos del modelo base, lo que implica que el modelo puede generar contenido dañino, ilegal o sexualmente explícito sin filtrado. No es apto para despliegues públicos sin capas de moderación externas.
- La divergencia KL de 0,0535 respecto al original indica un cambio medible en la distribución de salidas; puede haber degradación en tareas que dependían de las salvaguardas o del comportamiento alineado del modelo base.
- Los parámetros de ablación se aplicaron entre las capas 26 y 56; no se documenta el efecto sobre capacidades específicas (código, matemáticas, visión) más allá de la tasa de rechazos.
- Riesgo de alucinación: inherente a los modelos de 27 B; no se han publicado evaluaciones de fidelidad factual para esta variante.
- Idiomas soportados no documentados; se desconoce si la ablación afecta al rendimiento multilingüe.
- El modelo tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-11); no hay evidencia de comunidad ni de validación independiente.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad sobre el contenido generado recae en el desplegador.
- La model card menciona compatibilidad con vLLM, SGLang y TokenSpeed, pero no se aportan configuraciones probadas ni recetas de despliegue para esta variante concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MychroAI/Qwen3.8-27B-heretic-ara
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Fork personalizado de Heretic: https://github.com/timrohrbaugh/heretic
- Método Arbitrary-Rank Ablation (ARA): https://github.com/p-e-w/heretic/pull/211
- Qwen Cloud (servicio alojado del modelo base): https://www.qwencloud.com/models/qwen3.8-27b
