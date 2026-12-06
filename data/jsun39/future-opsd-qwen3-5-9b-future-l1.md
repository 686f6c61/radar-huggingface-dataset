# jsun39/Future-OPSD-Qwen3.5-9B-Future-L1

## Resumen

Future-OPSD-Qwen3.5-9B-Future-L1 es un ajuste fino del modelo multimodal Qwen/Qwen3.5-9B realizado por Jingchen Sun (usuario jsun39) mediante la técnica Future-OPSD, presentada en el artículo *Learning Video Foresight Reasoning from Unlabeled Videos via On-Policy Self-Distillation* (arXiv:2611.26954). El modelo está especializado en predicción de futuro sobre vídeo: dado un clip observado, razona paso a paso y anticipa lo que ocurrirá a continuación. Resuelve el problema del entrenamiento de modelos de vídeo sin etiquetas de respuesta, usando pares pasado-futuro no anotados.

La innovación central es la destilación on-policy con contexto privilegiado: el estudiante ve solo el vídeo observado, mientras que una copia congelada del mismo modelo (profesor) ve además los fotogramas futuros reales y, por separado, los de un vídeo no relacionado. La ventaja por token combina el contraste entre futuro real e irrelevante con el término de destilación profesor-estudiante, sin etiquetas, trazas de razonamiento ni modelos de recompensa externos.

El modelo tiene 9.409.813.744 parámetros, se distribuye en safetensors bajo licencia Apache-2.0 y se entrenó sobre el dataset Future-L1-50K con 100 pasos × 256 consultas (25.6K consultas) en 8 GPU B200. Es relevante para investigación en razonamiento temporal y comprensión de vídeo, y para aplicaciones que requieran anticipación de eventos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B), pipeline image-text-to-text con soporte de vídeo |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal que procesa imagen, vídeo y texto. El ajuste fino aplica el objetivo Future-OPSD con contexto privilegiado z = fotogramas futuros y λ = 0.75, usando una línea base de media por lote. El estudiante genera su propio razonamiento y respuesta a partir del vídeo observado (rollout on-policy, uno por consulta); el profesor, una copia congelada del mismo modelo, ve los fotogramas futuros reales y, en una rama separada, los de un vídeo no relacionado. La ventaja mezcla el contraste entre ambos futuros con la destilación profesor-estudiante.

El entrenamiento usó el dataset Future-L1-50K (futuros como contexto privilegiado, sin etiquetas de respuesta), con 100 pasos × 256 consultas, learning rate 1e-6 y 8 GPU B200. La semilla de datos/rollout (31) se eligió entre 30, 31 y 32 por minimizar el número de puntuaciones por debajo del modelo base en los benchmarks evaluados. El modelo se entrenó para razonar dentro de etiquetas reason y responder dentro de etiquetas answer, con un presupuesto de razonamiento de 512 tokens en evaluación.

## Capacidades

- Predicción de futuro en vídeo: anticipa el siguiente evento o acción a partir de un clip observado.
- Razonamiento temporal multi-paso antes de responder, estructurado en etiquetas reason y answer.
- Comprensión de vídeo de nivel L1/L2/L3 (evaluado en SEED-Bench-R1).
- Procesamiento conjunto de vídeo, imagen y texto (pipeline image-text-to-text).
- Respuesta conversacional multi-turno mediante plantilla de chat.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking desactivable mediante el parámetro enable_thinking de la plantilla de chat.

## Casos de uso

- Anticipación de acciones en robótica e interacción humano-máquina: dado un clip de una persona manipulando objetos, el modelo predice la siguiente acción para planificar respuestas del sistema.
- Análisis de seguridad en vídeo vigilancia: a partir de un clip observado, anticipar eventos potencialmente peligrosos y activar alertas antes de que ocurran.
- Asistencia a la edición y montaje de vídeo: predecir la evolución de una escena para sugerir cortes o transiciones coherentes.
- Investigación en razonamiento temporal: servir como modelo de referencia para estudiar destilación on-policy y predicción de futuro sin etiquetas.
- Evaluación de modelos de vídeo: usar el modelo como sujeto o juez en benchmarks de comprensión temporal (TwiFF-Bench, TempCompass, TemporalBench).
- Descripción predictiva para accesibilidad: generar narraciones que anticipen lo que va a suceder en un vídeo para usuarios con discapacidad visual.
- Análisis deportivo: predecir la siguiente jugada o movimiento a partir de secuencias de vídeo de partidos.

## Benchmarks y rendimiento

El autor indica que el modelo se evalúa en TwiFF-Bench, SEED-Bench-R1 (L1/L2/L3), TempCompass, TemporalBench, Video-MME y MVBench con protocolo vLLM, decodificación greedy, 32 fotogramas, el system prompt indicado y presupuesto de razonamiento de 512 tokens; las respuestas de TwiFF-Bench se puntúan con un juez Qwen3.6-27B. Sin embargo, no se han publicado los valores numéricos de esos resultados en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.409.813.744 parámetros en safetensors, en fp16 se requieren aproximadamente 18,8 GB solo para pesos; en bf16 similar. La cuantización a 8 bits reduciría a unos 9,4 GB y a 4 bits a unos 4,7 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: el entrenamiento usó 8 × B200; para inferencia se recomienda A100 40/80 GB, H100 o GPUs con al menos 24 GB para fp16 con margen para el procesador de vídeo.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en fp16 ajustado o en cuantización de 8 bits; en RTX 3090 (24 GB) de forma similar. No confirmado por el autor.
- Opciones de despliegue: vLLM 0.30.0 con transformers 5.17 (versiones usadas por el autor) y transformers con AutoModelForImageTextToText. No se documenta soporte de llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La evaluación usa decodificación greedy y 32 fotogramas por clip.

## Comparativa con modelos similares

No se dispone de datos numéricos de benchmarks del modelo ni de alternativas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| Future-OPSD-Qwen3.5-9B-Future-L1 | 9,4B | no disponible | Apache-2.0 | Predicción de futuro en vídeo |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Apache-2.0 | Multimodal general |
| Alternativas de predicción de futuro en vídeo | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 25.6K consultas y 100 pasos: el ajuste es ligero y puede no generalizar bien fuera del dominio de Future-L1-50K.
- Riesgo de alucinación en la predicción de futuro: al no usar etiquetas de respuesta, el modelo puede generar razonamientos plausibles pero incorrectos.
- Requiere el system prompt específico y el formato de etiquetas reason/answer para funcionar como se entrenó; usarlo con otro prompt puede degradar el rendimiento.
- Presupuesto de razonamiento de 512 tokens en evaluación; respuestas más largas no están validadas.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no especificada; clips largos o muchos fotogramas pueden exceder la ventana.
- Licencia Apache-2.0 para el modelo, pero los datos de entrenamiento (Future-L1-50K) mantienen sus propios términos; revisar la ficha del dataset antes de uso comercial.
- Solo 70 descargas y 0 likes en el momento de la consulta: ecosistema limitado y poca validación externa.
- Dependencia de versiones concretas (transformers 5.17, vLLM 0.30.0); incompatibilidades con versiones anteriores son probables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jsun39/Future-OPSD-Qwen3.5-9B-Future-L1
- Paper: https://arxiv.org/abs/2611.26954
- Código: https://github.com/Jingchensun/future-opsd
- Página del proyecto: https://jingchensun.github.io/future-opsd/
- Dataset: https://huggingface.co/datasets/Eurayka/Future-L1-50K
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
