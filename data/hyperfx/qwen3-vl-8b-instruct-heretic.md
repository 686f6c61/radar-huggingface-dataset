# HyperFX/Qwen3-VL-8B-Instruct-heretic

## Resumen

HyperFX/Qwen3-VL-8B-Instruct-heretic es una variante "decensored" (abliterated) del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, desarrollada por el usuario HyperFX mediante la herramienta Heretic v2.1.0. El objetivo es eliminar los mecanismos de rechazo del modelo original aplicando una ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 1 a 31, sin reentrenar los pesos. El resultado es un modelo de 8.767.123.696 parámetros que conserva la arquitectura y capacidades del original, pero con una tasa de rechazos drásticamente reducida (4/100 frente a 100/100 del modelo base).

El modelo base, Qwen3-VL-8B-Instruct, es un vision-language model de la familia Qwen3-VL con arquitectura densa (no MoE), contexto nativo de 256K tokens expandible a 1M, y capacidades avanzadas de comprensión visual, OCR en 32 idiomas, razonamiento multimodal y uso como agente visual sobre interfaces gráficas. Esta variante hereda todas esas capacidades y añade la reproducibilidad del proceso de ablación, documentado en el directorio `reproduce` del repositorio.

Es relevante ahora porque permite evaluar y desplegar un VLM de 8B sin las restricciones de contenido del modelo original, con una divergencia KL de solo 0.0319 respecto al base, lo que sugiere que la pérdida de calidad general es limitada. La licencia Apache 2.0 se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer denso (Qwen3-VL), con Interleaved-MRoPE, DeepStack y Text-Timestamp Alignment |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativo, expandible a 1M |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas en la ficha) |
| Idiomas soportados | no disponible (el modelo base soporta OCR en 32 idiomas y multilingue general) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct emplea una arquitectura transformer densa con mejoras específicas para video y visión: Interleaved-MRoPE (asignación de frecuencias completas sobre tiempo, ancho y altura para razonamiento de video de largo horizonte), DeepStack (fusión de características ViT multinivel para alinear imagen y texto con detalle fino) y Text-Timestamp Alignment (localización precisa de eventos en video con marcas temporales, más allá de T-RoPE). El adaptador multimodal procesa imágenes y video junto con texto en un pipeline image-text-to-text.

Esta variante concreta no ha sido reentrenada: se ha obtenido aplicando Arbitrary-Rank Ablation (ARA) con Heretic v2.1.0 sobre el modelo base. Los parámetros de ablación documentados son: start_layer_index=1, end_layer_index=31, preserve_good_behavior_weight=0.5823, steer_bad_behavior_weight=0.0001, overcorrect_relative_weight=0.9671 y neighbor_count=14. El proceso es reproducible y los detalles están en el directorio `reproduce` del repositorio. No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multimodal (texto + imagen + video).
- Comprensión visual avanzada: percepción espacial 2D y 3D, juicio de posiciones, puntos de vista y oclusiones.
- OCR robusto en 32 idiomas, con soporte para baja luz, desenfoque, inclinación, caracteres raros/antiguos y jerga técnica.
- Comprensión de video de larga duración con indexación a nivel de segundo y recuperación completa de eventos.
- Agente visual: reconocimiento de elementos en GUIs de PC y móvil, comprensión de funciones e invocación de herramientas.
- Generación de código visual: Draw.io, HTML, CSS y JavaScript a partir de imágenes o videos.
- Razonamiento STEM y matemáticas con análisis causal y respuestas basadas en evidencia.
- Reconocimiento visual amplio (celebridades, anime, productos, monumentos, flora y fauna).
- Comprensión de texto a la par de LLMs puros, con fusión texto-visión sin pérdida.
- Capacidad de agente y razonamiento multi-paso (heredada del modelo base).
- Modo "thinking" disponible en la edición Thinking del modelo base (no confirmado en esta variante Instruct).

## Casos de uso

- **Automatización de atención al cliente con soporte visual**: el modelo puede procesar capturas de pantalla o fotos enviadas por el usuario (por ejemplo, errores de una app o productos dañados) y responder en conversaciones multi-turno gracias a su ventana de 256K tokens, manteniendo el historial completo de la interacción.
- **Agente de automatización de GUIs**: reconocimiento de elementos de interfaz en escritorio y móvil, comprensión de la función de cada control e invocación de herramientas para completar tareas de automatización de flujos de trabajo.
- **Generación de código a partir de mockups**: conversión de imágenes o videos de diseños en código Draw.io, HTML, CSS o JavaScript, útil en pipelines de prototipado rápido.
- **Procesamiento de documentos con OCR multilingüe**: extracción de texto de documentos escaneados en 32 idiomas, incluyendo manuscritos o caracteres raros, con análisis de estructura de documentos largos.
- **Análisis de video de vigilancia o deportes**: localización de eventos con marcas temporales a nivel de segundo y razonamiento sobre dinámicas espaciales y temporales en videos de horas de duración.
- **Asistencia en robótica y IA encarnada**: grounding 3D y percepción espacial para razonamiento sobre posiciones, oclusiones y puntos de vista en entornos físicos.
- **Evaluación de contenido sin restricciones**: al eliminar los rechazos, es adecuado para investigación sobre seguridad, red-teaming y análisis de contenido sensible donde el modelo base bloquearía las respuestas.
- **Razonamiento STEM asistido por imagen**: resolución de problemas de matemáticas y ciencias a partir de diagramas, gráficos o ecuaciones manuscritas.

## Benchmarks y rendimiento

La información proporcionada incluye únicamente métricas del proceso de ablación, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Este modelo | Modelo original (Qwen3-VL-8B-Instruct) |
|---|---|---|
| Rechazos (Refusals) | 4/100 | 100/100 |
| Divergencia KL | 0.0319 | 0 (por definición) |

El modelo base publica gráficas de rendimiento multimodal y de texto puro en su model card, pero los valores numéricos no están disponibles en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en bf16, los 8.767M de parámetros requieren aproximadamente 17.5 GB solo para pesos, más overhead de activaciones y KV cache (que crece con el contexto; a 256K tokens el KV cache puede ser muy grande). En cuantización de 8 bits, alrededor de 9 GB; en 4 bits, alrededor de 5 GB.
- **GPU recomendadas**: A100 40GB/80GB, H100, L40S para despliegue en producción con contexto largo. Para contexto corto, RTX 4090 (24 GB) permite bf16 con margen ajustado.
- **Consumer GPU**: cabe en RTX 4090 en bf16 para contextos moderados; en RTX 3090/4080 con cuantización 8 bits o 4 bits. En GPUs de 12-16 GB requiere cuantización agresiva.
- **Opciones de despliegue**: transformers (recomendado con flash_attention_2 para ahorro de memoria en escenarios multi-imagen y video), vLLM, TGI y llama.cpp/Ollama (si se generan cuantizaciones GGUF, no documentadas en la ficha). El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperFX/Qwen3-VL-8B-Instruct-heretic | 8.77B | 256K (1M expandible) | 4/100 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8.77B | 256K (1M expandible) | 100/100 | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct | ~4B | 256K (1M expandible) | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-VL MoE (variantes) | no disponible | 256K (1M expandible) | no disponible | Apache 2.0 | Hugging Face |

La comparativa directa más relevante es con el modelo base: misma arquitectura, mismo tamaño y misma licencia, pero con la tasa de rechazos reducida de 100/100 a 4/100 y una divergencia KL de 0.0319. No se dispone de datos de benchmarks comparativos con otros VLMs de la misma categoría (como Llama 3.2 Vision o InternVL) en la información proporcionada.

## Limitaciones y advertencias

- **Sesgos y contenido**: al ser una versión "uncensored/abliterated", el modelo puede generar contenido que el original rechazaría; no se han documentado evaluaciones de seguridad posteriores a la ablación.
- **Riesgo de alucinación**: la ablación puede degradar ligeramente la fidelidad en tareas sensibles; la divergencia KL de 0.0319 indica cambios moderados en la distribución de salida respecto al base.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo tras la ablación.
- **Idiomas**: no se especifican los idiomas soportados en esta variante; se hereda el soporte multilingüe y OCR en 32 idiomas del modelo base, pero sin confirmación explícita.
- **Contexto largo**: aunque el contexto nativo es de 256K tokens, el coste de KV cache en bf16 puede ser prohibitivo en GPUs consumer para contextos cercanos al máximo.
- **Reproducibilidad**: el proceso de ablación es reproducible según el autor, pero los parámetros ARA documentados son específicos de esta versión de Heretic (v2.1.0).
- **Caveat de producción**: el modelo no ha sido validado en producción por el autor; se recomienda evaluar en el caso de uso concreto antes de desplegarlo.

## Enlaces

- Hugging Face: https://huggingface.co/HyperFX/Qwen3-VL-8B-Instruct-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Heretic: https://heretic-project.org
- Chat Qwen: https://chat.qwenlm.ai/
- Paper Qwen3-VL (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL (arXiv:2502.13923): https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL (arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arXiv:2308.12966): https://arxiv.org/abs/2308.12966
