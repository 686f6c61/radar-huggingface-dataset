# arnalytics/Phase2-Self-Distillation

## Resumen

Phase2-Self-Distillation es un checkpoint multimodal de tipo image-text-to-text publicado por el usuario arnalytics, derivado mediante fine-tuning de Qwen/Qwen3.5-2B. El modelo se obtiene por un proceso de auto-destilación en dos fases: primero una destilación de logits desde el profesor Qwen/Qwen3.5-9B sobre datos multimodales de STEM y cadena de pensamiento, y después un ajuste con GRPO (Group Relative Policy Optimization) regularizado por KL. El resultado es un VLM de 2,21B de parámetros (1,88B en el modelo de lenguaje y 331,42M en el codificador visual) con un presupuesto de cómputo muy contenido.

La relevancia de este checkpoint radica en su enfoque: demuestra que un modelo de 2,2B puede alcanzar métricas competitivas en razonamiento visual (55,78% en MMMU-Pro y 77,33% en MMVP según los resultados verificados del autor) mediante destilación de un profesor 9B y RL, sin necesidad de entrenar desde cero ni de escalar el número de parámetros. La arquitectura base emplea atención lineal híbrida GatedDeltaNet combinada con atención completa, y el modelo está orientado a tareas de razonamiento multimodal con modo de pensamiento activable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion lineal hibrida GatedDeltaNet + atencion completa (base Qwen3.5-2B) |
| Parametros totales | 2.213.241.664 (2,21B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de 24 capas con hidden_size de 2048 e intermediate_size de 6144. La arquitectura combina capas de atención lineal GatedDeltaNet con capas de atención completa, un patrón híbrido que reduce el coste computacional en secuencias largas manteniendo la capacidad de recuperación de contexto. El modelo se compone de un language model de 1,88B parámetros y un vision encoder de 331,42M parámetros, sin cabezas MTP (Multi-Token Prediction).

El entrenamiento se estructuró en dos fases. La primera consistió en destilación de logits (Logit Knowledge Distillation) desde el profesor Qwen/Qwen3.5-9B sobre datos multimodales de STEM y cadena de pensamiento (CoT). La segunda aplicó GRPO (Group Relative Policy Optimization) con regularización KL sobre datos multimodales, una técnica de RL que optimiza la política del modelo frente a recompensas de grupo sin necesidad de un modelo crítico separado. No se especifican el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Razonamiento visual y respuesta a preguntas sobre imágenes (evaluado en MMMU-Pro y MMVP).
- Modo de pensamiento (thinking) activable o desactivable mediante el parámetro `enable_thinking`; por defecto está activado.
- Razonamiento de cadena de pensamiento (CoT) entrenado explícitamente en la fase de destilación.
- Capacidad conversacional (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, audio ni otros idiomas distintos del inglés (idiomas no disponibles).

## Casos de uso

- Evaluación de razonamiento visual en investigación: el modelo permite reproducir las métricas publicadas (MMMU-Pro 55,78%, MMVP 77,33%) con `lmms-eval` y una configuración de inferencia exacta (bf16, sdpa, greedy decoding), lo que lo hace útil como baseline reproducible en estudios de destilación.
- Destilación y compresión de modelos: sirve como caso de estudio de cómo un profesor de 9B puede transferir capacidad a un alumno de 2,2B mediante logit KD más GRPO, útil para equipos que diseñan pipelines de compresión.
- Asistente de resolución de problemas STEM con imágenes: el entrenamiento sobre datos STEM/CoT lo hace adecuado para tareas de matemáticas y ciencias donde el usuario aporta diagramas, gráficos o figuras.
- Preguntas y respuestas sobre imágenes en entornos con restricciones de cómputo: con 2,21B parámetros y cuantización en bf16 (repo de 4,4 GB), puede desplegarse en GPUs de gama media para tareas de VQA.
- Prototipado de aplicaciones multimodales conversacionales: su etiqueta `conversational` y el modo thinking permiten construir chatbots que razonan sobre imágenes antes de responder.
- Integración en pipelines de evaluación con `lmms-eval`: la configuración de inferencia documentada facilita su uso como modelo de referencia en benchmarks de visión-lenguaje.
- Fine-tuning posterior como punto de partida: al ser un checkpoint derivado de Qwen3.5-2B con receta de RL, puede servir de base para ajustes específicos de dominio en tareas visuales.

## Benchmarks y rendimiento

| Benchmark | Metrica | Objetivo | Resultado verificado | Estado |
|---|---|---|---|---|
| MMMU-Pro | `mmmu_acc,none` | >= 55,00% | 55,78% | PASS |
| MMVP | `mmvp_accuracy,none` | >= 28,00% | 77,33% | PASS |

Configuración de inferencia para reproducir los resultados: `model=qwen3_vl`, `attn_implementation=sdpa`, `dtype=bf16`, `batch_size=16`, decodificación greedy (`do_sample=False`, `temperature=0.0`, `top_p=1.0`, `top_k=0`, `presence_penalty=0.0`, `repetition_penalty=1.0`). Para MMMU-Pro: `max_new_tokens=4096` y `enable_thinking=None` (thinking activado por defecto). Para MMVP: `max_new_tokens=512` y `enable_thinking=False`.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,4 GB solo para pesos (tamaño del repo), más overhead de activaciones y KV cache; en la práctica se recomienda al menos 8-12 GB de VRAM para batch pequeño.
- GPU recomendadas: no se documentan GPU específicas. Por tamaño, el modelo cabe en GPUs consumer como RTX 3090/4090 (24 GB) y en GPUs de datacenter como A100/H100 sin problema.
- Cabe en consumer GPU: sí, en GPUs con 8 GB o más en bf16; con cuantización a 8 bits o 4 bits cabría en GPUs de 4-6 GB (aunque no se publican cuantizaciones oficiales).
- Opciones de despliegue: transformers (librería declarada), `lmms-eval` para evaluación. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phase2-Self-Distillation (este) | 2,21B | No disponible | MMMU-Pro 55,78%; MMVP 77,33% | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | No disponible | No disponible | No disponible | Hugging Face |
| Qwen/Qwen3.5-9B (profesor) | ~9B | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni del profesor en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa directa. Tampoco se identifican otros modelos comparables de la misma categoría (VLM de ~2B con receta de destilación) en la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue en producción.
- Idiomas no disponibles: no se documenta el soporte multilingüe; se asume inglés por defecto, pero no está confirmado.
- Longitud de contexto no disponible: no se puede planificar el uso en conversaciones o documentos largos sin verificar la configuración del modelo base.
- Sesgos conocidos: no se documentan; al derivar de Qwen3.5-2B y entrenarse sobre datos STEM/CoT, es probable que herede sesgos del modelo base y del dataset de destilación.
- Riesgo de alucinación: no evaluado en la información disponible; los benchmarks publicados (MMMU-Pro, MMVP) miden precisión visual, no fidelidad factual en texto libre.
- Reproducibilidad: los resultados verificados dependen de una configuración de inferencia muy específica (greedy, bf16, sdpa, batch 16); desviaciones pueden alterar las métricas.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (18 de diciembre de 2026), lo que sugiere un checkpoint recién publicado sin validación externa.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajo consumo sin trabajo adicional de conversión.
- El resultado de MMVP (77,33%) supera ampliamente el objetivo (28,00%), lo que puede indicar un umbral poco exigente o una posible discrepancia en la definición de la métrica; conviene verificar la metodología en el repositorio GitHub.

## Enlaces

- Hugging Face: https://huggingface.co/arnalytics/Phase2-Self-Distillation
- Repositorio GitHub del proyecto: https://github.com/arnalytics/self-distillation
- Guía de reproducción y evaluación (phase2): https://github.com/arnalytics/self-distillation/blob/main/phase2/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
