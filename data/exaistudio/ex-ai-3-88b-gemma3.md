# EXAiStudio/EX-AI-3.88B-Gemma3

## Resumen

EX-AI-3.88B-Gemma3 es un ajuste fino mediante LoRA del modelo google/gemma-3-4b-it, desarrollado por EXAiStudio con datos anotados por NT Ai. El objetivo declarado es mejorar la fluidez en persa (farsi), reforzar el seguimiento de instrucciones, introducir conciencia cultural iraní de nivel intermedio y reducir la tasa de alucinaciones. Se distribuye únicamente en formato GGUF con cuantización Q4_K_M, lo que lo orienta a despliegue local con llama.cpp u Ollama.

El modelo conserva la arquitectura del base: un transformer decoder-only con atención multi-cabeza agrupada (GQA) y RoPE, con 3.880.263.168 parámetros reales (Google lo comercializa como "4B", pero el conteo efectivo es de 3,88B, de ahí el nombre). Hereda la ventana de contexto de 128.000 tokens del modelo original y la cobertura multilingüe de más de 140 idiomas del pretraining de Gemma 3.

Su relevancia práctica está en que ofrece un ajuste específico para persa sobre un modelo pequeño y desplegable en hardware de consumo, algo poco frecuente en el ecosistema open source. No obstante, el volumen de datos de ajuste es reducido (unas 2.700 muestras) y no se han publicado benchmarks, por lo que la mejora debe validarse empíricamente en cada caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con GQA y RoPE |
| Parametros totales | 3.880.263.168 (3,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (única publicada) |
| Idiomas soportados | Más de 140 heredados de Gemma 3; foco de ajuste en persa (fa), inglés (en) y chino (zh) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

La base es el transformer decoder-only de Gemma 3 4B, con atención multi-cabeza agrupada (GQA) y embeddings posicionales rotatorios (RoPE). Sobre esta arquitectura se aplicó un ajuste fino con LoRA, sin cambios estructurales en el modelo, empleando un dataset propietario curado de aproximadamente 2.700 muestras elaborado por NT Ai por encargo de EXAiStudio. La model card no especifica el rango del adaptador LoRA, la tasa de aprendizaje, el número de épocas ni la composición exacta del dataset más allá de los objetivos declarados.

Los objetivos de entrenamiento declarados son cuatro: fluidez en persa, seguimiento de instrucciones en tareas estructuradas, conciencia cultural iraní (costumbres, expresiones y referencias) y reducción de alucinaciones. No se documenta el uso de RLHF ni DPO, ni se detalla si se aplicó alguna técnica de decodificación especulativa o atención lineal adicional. El autor advierte que la reducción de alucinaciones es un objetivo de entrenamiento y un efecto observado, no una garantía de ausencia total de errores.

## Capacidades

- Generación de texto conversacional en persa, inglés y otros idiomas heredados del base.
- Seguimiento de instrucciones estructuradas (listas, tablas, formatos definidos).
- Generación y reescritura de contenido en persa con registro cultural adecuado.
- Conocimiento cultural iraní de nivel intermedio: costumbres, expresiones y referencias locales.
- Capacidades multilingües amplias heredadas de Gemma 3 (más de 140 idiomas en el pretraining).
- Traducción y comprensión entre idiomas del ecosistema Gemma 3.
- Reducción de alucinaciones como objetivo de ajuste (no garantizada).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en persa: el modelo puede mantener diálogos multi-turno con contexto de hasta 128.000 tokens, adecuado para atención al cliente en farsi donde se requiere recordar el historial completo de la conversación.
- Generación de contenido culturalmente adaptado: redacción de textos, guiones o material divulgativo para audiencias iraníes, aprovechando el ajuste específico en costumbres y expresiones locales.
- Reescritura y corrección de textos en persa: mejora de fluidez y registro en documentos traducidos automáticamente, usando el modelo como paso de post-edición.
- Traducción asistida persa-inglés y persa-chino: el modelo hereda la cobertura multilingüe de Gemma 3 y añade el ajuste en persa, útil en pipelines de localización.
- Despliegue en hardware de consumo: con GGUF Q4_K_M cabe en GPUs de gama media y Apple Silicon, lo que permite prototipado local sin infraestructura cloud.
- Chatbot de dominio limitado con instrucciones estructuradas: tareas de extracción o formateo de información en persa donde el seguimiento de instrucciones es crítico.
- Educación y divulgación en farsi: generación de explicaciones y materiales didácticos con contexto cultural, siempre con revisión humana por el riesgo de alucinación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con Q4_K_M (única cuantización publicada), el modelo ocupa aproximadamente 2,5 GB en disco, por lo que la VRAM necesaria ronda los 3-4 GB incluyendo overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en el ámbito profesional, A100 o H100 quedan sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más de VRAM; también en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp y Ollama son las vías naturales dado el formato GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| EX-AI-3.88B-Gemma3 | 3,88B | 128.000 | GGUF Q4_K_M | Gemma Terms of Use | Ajuste LoRA en persa y cultura iraní |
| google/gemma-3-4b-it | 3,88B | 128.000 | safetensors, GGUF | Gemma Terms of Use | Base sin ajuste; cobertura multilingüe general |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | safetensors, GGUF | Apache 2.0 | Alternativa permisiva con buen multilingüe, sin foco en persa |
| Llama-3.2-3B-Instruct | 3,21B | 128.000 | safetensors, GGUF | Llama 3.2 Community License | Contexto largo y licencia restrictiva para grandes despliegues |

## Limitaciones y advertencias

- Dataset de ajuste reducido (unas 2.700 muestras): el efecto del LoRA puede ser limitado y sobreajustado a dominios concretos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al base en persa ni en otras tareas.
- Riesgo de alucinación persistente: el autor lo reconoce explícitamente; la reducción es un objetivo, no una garantía.
- Cobertura multilingüe desigual: la calidad varía por idioma, dialecto y sistema de escritura; el foco real es el persa.
- Única cuantización publicada (Q4_K_M): no hay versiones de mayor precisión (Q8, FP16) para evaluar el techo de calidad.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribución; revisar antes de producción.
- Formato GGUF exclusivo: requiere llama.cpp u Ollama; no es directamente compatible con vLLM o TGI sin conversión.
- Sin soporte documentado de tool calling, visión ni audio: no apto para pipelines de agentes complejos sin validación previa.
- Fecha de creación posterior a la fecha actual del sistema: verificar la vigencia y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EXAiStudio/EX-AI-3.88B-Gemma3
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
