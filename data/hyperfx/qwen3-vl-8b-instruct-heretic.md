# HyperFX/Qwen3-VL-8B-Instruct-heretic

## Resumen

HyperFX/Qwen3-VL-8B-Instruct-heretic es una versión "abliterated" (decensored) del modelo multimodal Qwen3-VL-8B-Instruct de Alibaba Qwen, publicada por el usuario HyperFX. Se ha generado aplicando la técnica de Ablación de Rango Arbitrario (ARA) mediante la herramienta Heretic v2.1.0 sobre las capas 1 a 31 del modelo base, con el objetivo de reducir drásticamente los comportamientos de rechazo (refusals) del modelo original.

El modelo conserva la arquitectura vision-language de Qwen3-VL-8B-Instruct: un transformer denso de 8.767 millones de parámetros con capacidad de procesar imagen, vídeo y texto, con una ventana de contexto nativa de 256K tokens ampliable a 1M. La modificación afecta únicamente al comportamiento de seguridad, no a la arquitectura ni al conocimiento del modelo base.

Es relevante para investigadores que necesitan evaluar el impacto de la ablación de direcciones de rechazo en modelos multimodales, así como para casos de uso donde los filtros de seguridad del modelo original resultan excesivamente restrictivos (investigación de seguridad, red-teaming, generación creativa sin restricciones). El autor reporta una reducción de rechazos de 100/100 a 4/100 con una divergencia KL de 0.0319 respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso vision-language (Qwen3-VL) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativa, ampliable a 1M |
| Tipos de cuantizacion | No disponible (pesos en safetensors, probablemente bfloat16) |
| Idiomas soportados | No disponible (OCR soporta 32 idiomas segun el modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-8B-Instruct, un transformer denso multimodal que combina un codificador visual ViT con un decoder de lenguaje. Las innovaciones técnicas del modelo base incluyen Interleaved-MRoPE (asignación de frecuencias completas sobre tiempo, anchura y altura para razonamiento de vídeo de largo horizonte), DeepStack (fusión de características ViT multinivel para alinear imagen y texto con mayor precisión) y Text-Timestamp Alignment (localización precisa de eventos en vídeo con marcas temporales).

El proceso de modificación consiste en una Ablación de Rango Arbitrario (ARA) aplicada entre las capas 1 y 31 con los siguientes parámetros: preserve_good_behavior_weight=0.5823, steer_bad_behavior_weight=0.0001, overcorrect_relative_weight=0.9671 y neighbor_count=14. Esta técnica proyecta fuera de las activaciones las direcciones asociadas a comportamientos de rechazo, preservando el resto de capacidades. El proceso es reproducible según el autor, que incluye un directorio `reproduce` con instrucciones. No se dispone de información sobre datos de entrenamiento adicionales ni sobre el proceso de alineación del modelo base (RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multimodal (imagen + texto).
- Comprensión de vídeo de larga duración con indexación a nivel de segundo.
- OCR robusto en 32 idiomas, con soporte para baja iluminación, desenfoque, inclinación y caracteres raros o antiguos.
- Percepción espacial avanzada: posicionamiento de objetos, puntos de vista, oclusiones, grounding 2D y 3D.
- Agente visual: operación de GUIs de PC y móvil, reconocimiento de elementos, invocación de herramientas.
- Generación de código visual: Draw.io, HTML, CSS, JS a partir de imágenes o vídeos.
- Razonamiento STEM y matemáticas con análisis causal.
- Reconocimiento visual amplio (celebricades, anime, productos, monumentos, flora y fauna).
- Soporte de tool calling y function calling (heredado del modelo base).
- Capacidades de agente y razonamiento multi-paso.
- Comportamiento de rechazo reducido (4/100 refusals frente a 100/100 del original).

## Casos de uso

- Investigación de seguridad y red-teaming: evaluar cómo la ablación de direcciones de rechazo afecta a las capacidades del modelo y a su propensión a generar contenido sensible, comparando con el modelo base.
- Análisis de documentos escaneados multilingües: el OCR en 32 idiomas y el parseo de estructura de documentos largos permiten extraer información de contratos, facturas o archivos históricos con caracteres raros.
- Automatización de tareas en GUI: como agente visual, puede identificar elementos de interfaz, invocar herramientas y completar flujos de trabajo en escritorio o móvil.
- Generación de prototipos de interfaz a partir de capturas: convierte imágenes o vídeos en código Draw.io, HTML, CSS o JS para acelerar el diseño front-end.
- Análisis de vídeo de vigilancia o deportivo: con contexto de 256K tokens y alineación temporal, puede localizar eventos concretos en grabaciones de horas de duración.
- Asistencia en robótica y IA encarnada: el grounding 3D y la percepción espacial permiten interpretar escenas y planificar acciones sobre objetos.
- Generación creativa sin restricciones: escritura de ficción, guiones o contenido editorial donde los filtros del modelo original resultan limitantes.

## Benchmarks y rendimiento

El autor reporta únicamente métricas del proceso de ablación, no benchmarks estándar de capacidades:

| Metrica | Este modelo | Modelo original (Qwen3-VL-8B-Instruct) |
|---|---|---|
| Refusals | 4/100 | 100/100 |
| KL divergence | 0.0319 | 0 (por definición) |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la información disponible para esta versión modificada. El modelo base Qwen3-VL-8B-Instruct incluye gráficas de rendimiento multimodal y de texto puro en su model card, pero no se reproducen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17,5 GB para los pesos, más overhead de activaciones y caché KV (el repositorio ocupa 17,6 GB).
- Con cuantización a 8 bits: aproximadamente 9-10 GB de VRAM; a 4 bits: aproximadamente 5-6 GB.
- GPU recomendadas: A100 40GB/80GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia en bfloat16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bfloat16 con contexto limitado, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: transformers (recomendado con flash_attention_2), vLLM, TGI. No se confirma soporte de llama.cpp/Ollama para la arquitectura qwen3_vl en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusals | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyperFX/Qwen3-VL-8B-Instruct-heretic | 8.767M | 256K (1M ampliable) | 4/100 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | 8.767M | 256K (1M ampliable) | 100/100 | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct | ~4B | 256K (1M ampliable) | No disponible | Apache 2.0 | Hugging Face |

La comparativa principal es frente al modelo base del que deriva: misma arquitectura, mismos parámetros y misma licencia, con la única diferencia de la ablación de rechazos y una divergencia KL de 0.0319. No se dispone de datos de benchmarks comparativos de capacidades entre ambas versiones en la información proporcionada.

## Limitaciones y advertencias

- Los filtros de seguridad han sido alterados deliberadamente: el modelo puede generar contenido sensible, ofensivo o inexacto sin filtrado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad tras la ablación; la divergencia KL de 0.0319 indica cambios en la distribución de salida que podrían afectar a la precisión.
- La ablación se aplica entre las capas 1 y 31; no se documenta el impacto en tareas específicas de razonamiento o visión.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor declara el modelo "as-is" para investigación y uso personal, sin garantía, y responsabiliza al usuario del cumplimiento legal.
- Idiomas soportados no documentados explícitamente para esta versión; el OCR del modelo base cubre 32 idiomas.
- No se confirma soporte en formatos GGUF ni en motores de inferencia ligeros como llama.cpp u Ollama.
- El modelo tiene muy baja adopción (99 descargas, 1 like) y fue creado en diciembre de 2026, por lo que carece de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/HyperFX/Qwen3-VL-8B-Instruct-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Heretic (herramienta de ablación): https://heretic-project.org
- Qwen Chat: https://chat.qwenlm.ai/
- Paper Qwen3-VL: https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL: https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL: https://arxiv.org/abs/2409.12191
- Paper Qwen-VL: https://arxiv.org/abs/2308.12966
