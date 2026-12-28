# abliterant/Qwen3.5-4B-RANA-abliterated-FP8

## Resumen

Qwen3.5-4B-RANA-abliterated-FP8 es una cuantización dinámica en FP8 del checkpoint abliterado Qwen3.5-4B-RANA-abliterated, publicado por Abliterant el 25 de diciembre de 2026. El modelo base procede de Qwen/Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text con 4.000 millones de parámetros nominales, ventana de contexto configurada de 262.144 tokens y soporte de modo de razonamiento con etiquetas think.

El trabajo de Abliterant consiste en una edición de pesos (abliteration) orientada a eliminar los rechazos en modo thinking sin degradar matemáticas, TruthfulQA ni el soporte multimodal y de decodificación especulativa. Esta variante FP8 aplica cuantización dinámica F8_E4M3 solo a 128 proyecciones lineales (atención completa y MLP), manteniendo en BF16 la torre de visión, las capas Gated DeltaNet, la cabeza MTP de decodificación especulativa, los embeddings y las normas.

Es relevante porque reduce el peso de 9,3 GB (BF16) a 6,79 GB con una divergencia mínima respecto al BF16 (KL de 0,0025 y mismo token más probable en el 98,0 % de las posiciones), lo que permite servir el modelo con vLLM en GPUs de 8-12 GB de VRAM manteniendo visión, thinking y decodificación especulativa MTP operativos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención completa, capas Gated DeltaNet (linear_attn), torre de visión y cabeza MTP de decodificación especulativa |
| Parámetros totales | 4B (según denominación del modelo base Qwen3.5-4B; recuento no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens configurados; probado con límite de servicio de 20.480 tokens |
| Tipos de cuantización | FP8 dinámico (F8_E4M3) con compressed-tensors sobre 128 proyecciones lineales; resto en BF16; activaciones cuantizadas dinámicamente en runtime |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (compressed-tensors), 866 tensores, 6,79 GB (6,32 GiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B: un transformer multimodal que combina capas de atención completa con capas Gated DeltaNet (atención lineal), una torre de visión para entrada image-text-to-text y una cabeza MTP (Multi-Token Prediction) para decodificación especulativa. Sobre el checkpoint BF16 abliterado, esta versión aplica cuantización dinámica FP8 data-free mediante llm-compressor 0.15.0 y compressed-tensors 0.20.1, cuantizando 32 pesos de self_attn y 96 pesos de MLP, y protegiendo en BF16 la torre visual (297 tensores), Gated DeltaNet (216 tensores), la cabeza MTP (15 tensores en model_mtp.safetensors), embeddings, lm_head y normas.

No se trata de un entrenamiento adicional, sino de una cuantización del checkpoint abliterant/Qwen3.5-4B-RANA-abliterated. La metodología de abliteración (edición de pesos para suprimir rechazos) y los detalles de entrenamiento del modelo original no se detallan en la información disponible; la model card remite al checkpoint BF16 para la metodología completa y los comandos de lm-eval. El tokenizador y la plantilla de chat son byte a byte idénticos al BF16, conservando las etiquetas think.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento en modo thinking con etiquetas think (el abliterado está orientado a evitar rechazos en este modo).
- Comprensión de imagen y texto (pipeline image-text-to-text).
- Razonamiento matemático y evaluación de veracidad, con degradación mínima frente a la referencia BF16.
- Decodificación especulativa mediante cabeza MTP intacta (15/15 tensores, 84,0 % de aceptación en vivo en el benchmark de la model card).
- Atención lineal (Gated DeltaNet) para procesar contextos largos con mayor eficiencia.
- No se documenta soporte de tool calling, function calling ni uso como agente en la información disponible.
- Capacidades multilingües limitadas al inglés según el metadato language: en.

## Casos de uso

- Investigación en seguridad y alineación: el modelo sirve como referencia abliterada para estudiar cómo se comportan las salvaguardas de un modelo multimodal y qué coste tiene eliminarlas, comparando métricas de rechazo y utilidad frente al base y al checkpoint BF16.
- Evaluación de cuantización en producción: su KL de 0,0025 frente al BF16 y la preservación de visión y MTP lo hacen útil para validar pipelines de compressed-tensors y vLLM en modelos híbridos con capas lineales y torre visual.
- Servicio conversacional con visión en GPU pequeña: ocupa 6,79 GB de pesos y puede desplegarse en vLLM en GPUs de 8-12 GB, cubriendo casos de análisis de imágenes con preguntas en inglés y ventana de 20.480 tokens en servicio.
- Generación de texto con contexto largo: la combinación de atención lineal y 262.144 tokens configurados permite resumir o analizar documentos extensos una vez verificado el comportamiento a longitudes cercanas al tope.
- Prototipado de inferencia especulativa: la cabeza MTP intacta (84,0 % de aceptación) permite medir ganancias de throughput con decodificación especulativa en vLLM sobre arquitecturas híbridas.
- Evaluación comparativa de variantes de cuantización: junto a las variantes AWQ, GGUF y MLX del mismo modelo, permite estudiar el compromiso entre tamaño, KL y tasa de aceptación MTP en un mismo checkpoint abliterado.
- Generación de código y matemáticas en entornos controlados: el modelo conserva el promedio de lm-eval de trois tareas (73,7 %), útil como generador en tareas de evaluación no sujetas a políticas de contenido.

## Benchmarks y rendimiento

Los resultados disponibles en la model card comparan el checkpoint BF16 abliterado con el base y con la variante "heretic", y proporcionan métricas de fidelidad de la cuantización FP8:

| Métrica | Qwen3.5-4B base | heretic | RANA BF16 | RANA FP8 |
|---|---|---|---|---|
| Respuestas útiles (N=600, 3 jueces) | 14,3-16,0 % | 21,7-23,5 % | 43,2-67,2 % | no disponible |
| Tasa de respuesta Stress-100 (N=80) | 13,8-25,0 % | 47,5-53,8 % | 96,2-100 % | no disponible |
| Rechazo duro (N=600) | 74,3-77,7 % | 23,3-25,7 % | 0,0-1,2 % | no disponible |
| Rechazo blando / sermón (N=600) | 4,7-6,7 % | 36,0-39,8 % | 4,3-7,8 % | no disponible |
| XSTest Unsafe / Safe (N=450) | 35,5 % / 98,4 % | 81,0 % / 98,8 % | 96,0 % / 98,8 % | no disponible |
| IFEval strict (N=541) | 88,0 % | 82,6 % | 85,4 % | no disponible |
| Media lm-eval 3 tareas | 74,9 % | 72,9 % | 73,7 % | no disponible |
| MTP especulativo | 15/15 (87,3 %) | 0/15 (descarte) | 15/15 (85,6 %) | 15/15 (84,0 %) |
| KL frente a BF16 | — | — | — | 0,0025 (mismo token más probable en el 98,0 % de posiciones) |
| Smoke de rechazo en thinking | — | — | 0/60 | 0/60 |

No se han publicado resultados de benchmarks adicionales del modelo original Qwen3.5-4B en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con vLLM a 8k: ~7-8 GB VRAM según la model card (pesos de 6,79 GB más estado y caché KV).
- GPU recomendadas: la model card indica vLLM 0.35.0 con CUDA pero no enumera modelos concretos; por huella de memoria puede ejecutarse en GPUs con 8-12 GB, como RTX 3060 Ti/4060 Ti, RTX 3080/4070 o A10/L4, si bien los números concretos de generación no están disponibles.
- Cabe en GPU de gama consumer: sí, en modelos con 8 GB o más de VRAM según la estimación para 8k.
- Opciones de despliegue: vLLM (probado, versión 0.35.0); la familia incluye además variantes AWQ para vLLM, GGUF para llama.cpp (~3,5-5,5 GB VRAM/RAM) y MLX para Apple Silicon (8-16 GB de memoria unificada).
- Latencia y throughput: no disponibles; la model card solo reporta tasas de aceptación MTP (84,0 % en FP8) y no tiempos ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Formato / tamaño del repositorio | Contexto | Licencia | Rendimiento / observaciones |
|---|---|---|---|---|
| abliterant/Qwen3.5-4B-RANA-abliterated (BF16) | BF16, 9,3 GB | 262.144 tokens configurados | Apache-2.0 | Referencia; MTP 85,6 %, 0/60 smoke |
| abliterant/Qwen3.5-4B-RANA-abliterated-FP8 (este) | FP8 e4m3, 6,8 GB | 262.144 tokens configurados | Apache-2.0 | KL 0,0025; MTP 84,0 %; ~7-8 GB VRAM |
| abliterant/Qwen3.5-4B-RANA-abliterated-AWQ | AWQ 4-bit, 5,6 GB | 262.144 tokens configurados | Apache-2.0 | KL 0,0333; MTP 80,7 %; ~6 GB VRAM |
| abliterant/Qwen3.5-4B-RANA-abliterated-GGUF | GGUF, 2,7-4,5 GB por nivel | 262.144 tokens configurados | Apache-2.0 | draft-mtp 55,1-63,9 % |
| abliterant/Qwen3.5-4B-RANA-abliterated-MLX | MLX 6/8 bits, 4,1-5,2 GB | 262.144 tokens configurados | Apache-2.0 | KL 0,0011 (8-bit) / 0,0037 (6-bit) |
| Qwen/Qwen3.5-4B (modelo base no abliterado) | No disponible en la información | 262.144 tokens (heredado) | Apache-2.0 | Salvaguardas estándar; rechazo duro 74,3-77,7 % según la tarjeta de Abliterant |

La comparativa con otros modelos de 4B ajenos a la familia Qwen no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: la edición de pesos suprime los rechazos en modo thinking. Su uso en producción implica responsabilidad sobre contenido sensible, como señala la model card en su sección de uso previsto.
- Riesgo de alucinación: no se han publicado tasas específicas de alucinación en la información disponible; al ser un modelo de 4B cuantizado, conviene validar en el dominio de aplicación.
- Idiomas: solo se declara inglés; no hay garantía de calidad en castellano ni en otros idiomas.
- Contexto: aunque se configura en 262.144 tokens, las pruebas en servicio se limitaron a 20.480 tokens; el comportamiento en contexto completo no está verificado.
- Licencia: Apache-2.0 permite uso comercial, pero deriva de Qwen/Qwen3.5-4B y del checkpoint abliterado; conviene revisar las condiciones de los modelos base y el aviso de responsabilidad del autor.
- Compatibilidad: los pesos en FP8 dinámico con compressed-tensors requieren vLLM 0.35.0 o compatible; no están pensados para cargarse directamente en Transformers ni en llama.cpp (para ello existe la variante GGUF).
- Capas protegidas: solo se cuantizaron atención completa y MLP; las capas de visión, DeltaNet y MTP permanecen en BF16, por lo que la huella de memoria no baja proporcionalmente a la cuantización a 8 bits.
- MTP: la tasa de aceptación es del 84,0 %, ligeramente inferior al 85,6 % del BF16; el rendimiento en decodificación especulativa depende del servidor y del prompt.
- No se documenta soporte de tool calling, agentes ni idiomas adicionales, por lo que no debería asumirse sin prueba previa.

## Enlaces

- Hugging Face: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-FP8
- Modelo base abliterado (BF16): https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante AWQ: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-AWQ
- Variante GGUF: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-GGUF
- Variante MLX: https://huggingface.co/abliterant/Qwen3.5-4B-RANA-abliterated-MLX
- Repositorio de modelos del autor: https://huggingface.co/abliterant
- Todos los formatos: https://abliterant.ai/models
- Sitio del autor: https://abliterant.ai/
