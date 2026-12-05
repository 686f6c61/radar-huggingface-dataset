# MagmaStudios/VERO-Lkonshu-V2

## Resumen

VERO-Lkonshu-V2 es un modelo de lenguaje de tipo decoder-only basado en la arquitectura Qwen2, desarrollado por Magma Studios (atribuido a Angelo Fontela) y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino orientado a generación de texto y conversación, con soporte declarado para castellano e inglés. El checkpoint actual cuenta con 1.120.352.896 parámetros distribuidos en 66 capas Transformer, según los datos reales de los pesos en safetensors.

La particularidad de esta versión es que parte de un checkpoint previo de 58 capas al que se han añadido 8 capas residuales inicialmente neutras, lo que eleva el recuento de parámetros hasta los 1,12 mil millones. El propio autor advierte en la model card que esas capas nuevas necesitan una ronda adicional de entrenamiento para aportar capacidad real, por lo que la versión actual debe considerarse un paso intermedio de escalado más que un modelo final consolidado. La versión anterior queda preservada en el historial del repositorio.

Por su tamaño, el modelo se sitúa en la franja de los modelos pequeños (aproximadamente 1B), lo que lo hace desplegable en hardware de consumo y adecuado para experimentación, prototipado rápido y tareas de generación conversacional de baja latencia. No obstante, la información pública disponible es muy escasa: no se detallan datos de entrenamiento, benchmarks ni configuración de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2), 66 capas |
| Parametros totales | 1.120.352.896 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 11,0 GB |
| Modelo base | MagmaStudios/VERO-Lkonshu-V2 (checkpoint previo de 58 capas) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer de tipo decoder-only compatible con Qwen2, con 66 capas. Según la model card, la versión actual amplía el checkpoint mejor entrenado de la iteración anterior (58 capas) añadiendo 8 capas residuales que se inicializan de forma neutra; el resultado es un modelo de 1.120.352.896 parámetros. Esta técnica de expansión de profundidad permite reutilizar los pesos ya entrenados y añadir capacidad, pero requiere un reentrenamiento posterior para que las capas nuevas aprendan representaciones útiles. El autor indica explícitamente que esa ronda de entrenamiento aún está pendiente.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni otras innovaciones técnicas (atención lineal, decodificación especulativa, etc.). Tampoco se documenta la longitud de contexto nativa ni la configuración de atención. Todo ello debe considerarse no disponible a partir de la información pública.

## Capacidades

- Generación de texto en castellano e inglés, según los idiomas declarados en la model card.
- Conversación multi-turno (etiqueta `conversational` en los metadatos del repositorio).
- Ajuste fino sobre un modelo base de la familia Qwen2, lo que hereda potencialmente las capacidades lingüísticas de dicha familia, aunque no se documentan explícitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es únicamente `text-generation`.
- Modo de razonamiento explícito (thinking mode): no disponible.
- Capacidades multilingües adicionales más allá de es/en: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en castellano: el modelo puede gestionar diálogos multi-turno y servir como base para experimentar con prompts y plantillas de chat antes de escalar a modelos mayores.
- Generación de texto de baja latencia en local: con ~1,12B parámetros, es viable ejecutarlo en GPU de consumo para tareas de redacción asistida, resúmenes o reescritura donde la latencia importa más que la calidad máxima.
- Experimentación académica con expansión de profundidad: el checkpoint es útil para estudiar cómo se comporta un modelo al que se añaden capas neutras y cómo afecta el reentrenamiento posterior a las métricas.
- Generación de datos sintéticos en inglés y castellano: puede emplearse para producir corpus de entrenamiento o aumentación de datos en pipelines internos, con revisión humana posterior.
- Chatbots de dominio acotado con ajuste fino adicional: al ser Apache 2.0 y de tamaño reducido, es una base razonable para fine-tuning específico de nicho (soporte interno, FAQ) en entornos con recursos limitados.
- Evaluación comparativa de checkpoints intermedios: útil como referencia en estudios sobre el impacto del escalado de capas en modelos pequeños, comparando esta versión con el checkpoint de 58 capas preservado en el historial.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integración en productos comerciales sin obligaciones de copyleft, siempre que se cumplan las condiciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,2-2,5 GB solo para pesos, más overhead de activaciones y KV cache (estimación orientativa a partir de 1,12B parámetros).
- VRAM estimada en cuantización de 8 bits: en torno a 1,2-1,5 GB; en 4 bits, en torno a 0,7-1,0 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en muchos casos sobredimensionadas.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores; también en iGPU con suficiente memoria compartida si se usa cuantización agresiva.
- Opciones de despliegue: al ser un modelo Qwen2 en safetensors, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y Transformers. No se han publicado conversiones oficiales a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VERO-Lkonshu-V2 | 1,12B | no disponible | Apache 2.0 | Hugging Face | Checkpoint experimental con capas añadidas sin reentrenar |
| Qwen2-1.5B | 1,54B | 32.768 tokens (version base) | Apache 2.0 | Hugging Face, ampliamente distribuido | Modelo base de referencia de la familia Qwen2 |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | Hugging Face | Entrenado con 3T tokens, benchmarks publicados |
| SmolLM2-1.7B | 1,7B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa moderna de tamano similar con datos publicados |

La comparación directa con estos modelos es limitada porque VERO-Lkonshu-V2 no publica benchmarks ni detalles de entrenamiento; los datos de los competidores proceden de sus respectivas model cards públicas.

## Limitaciones y advertencias

- Las 8 capas añadidas están inicialmente neutras y no han recibido entrenamiento posterior, por lo que la capacidad efectiva del modelo puede no corresponderse con su recuento de parámetros.
- No se documentan datos de entrenamiento, composición del dataset ni proceso de alineación (RLHF/DPO), lo que impide evaluar sesgos y riesgos de alucinación con rigor.
- Riesgo de alucinación inherente a modelos pequeños de ~1B parámetros; no apto para tareas de alta precisión sin verificación humana.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia sin verificar la configuración de atención.
- Idiomas limitados a es y en según la model card; el rendimiento en otros idiomas no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de atribución y las posibles obligaciones derivadas del modelo base Qwen2.
- El repositorio tiene un volumen de descargas muy bajo (163) y solo 1 like, lo que sugiere escasa validación por parte de la comunidad; conviene tratar el checkpoint como experimental.
- El campo `base_model` apunta al propio repositorio, lo que dificulta trazar la ascendencia exacta del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/MagmaStudios/VERO-Lkonshu-V2
- Model card del autor: incluida en el repositorio de Hugging Face
- Paper, blog o demo oficial: no disponible
