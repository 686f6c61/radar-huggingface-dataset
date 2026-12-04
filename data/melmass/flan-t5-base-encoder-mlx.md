# melmass/flan-t5-base-encoder-mlx

## Resumen

`melmass/flan-t5-base-encoder-mlx` es una extracción del codificador (encoder) del modelo `google/flan-t5-base` de Google, convertida al formato MLX para su uso en Apple Silicon. No es un modelo generativo: es un codificador de texto que produce un vector de 768 dimensiones por cada entrada, calculado como la media del último estado oculto sobre todos los tokens, incluyendo el token `</s>`. El autor lo publica como componente de un port a MLX de UniMate, un sistema que utiliza este codificador para procesar prompts y nombres de articulaciones de rigs de animación.

La relevancia de esta ficha es acotada: se trata de un artefacto de infraestructura para un proyecto concreto, no de un modelo de propósito general. Su valor está en ofrecer los pesos del encoder en float32 con paridad verificada frente al modelo PyTorch original (diferencia inferior a 1e-09 en los tests incluidos), lo que permite reutilizarlo en pipelines de extracción de características sobre macOS con el framework MLX.

El modelo conserva la licencia Apache 2.0 del original y omite deliberadamente el decodificador y la cabeza de lenguaje (`lm_head.weight`), ya que ninguna tarea de codificación de texto los requiere. El repositorio ocupa 0,4 GB e incluye 111 tensores con 109.628.544 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (T5), 12 bloques, extraído de google/flan-t5-base |
| Parametros totales | 109.628.544 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base flan-t5-base soporta hasta 512 tokens, dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), float32; incluye tokenizer.json, tokenizer_config.json y special_tokens_map.json |

## Arquitectura y entrenamiento

La arquitectura corresponde al codificador de T5 (Text-to-Text Transfer Transformer), un transformer encoder estándar de 12 bloques con dimensión oculta de 768 y vocabulario de 32.128 tokens. El tensor `shared.weight` almacena la embedding de tokens con forma `[32128, 768]` y está atado (tied) a la embedding del encoder, por lo que se guarda una sola vez. Los pesos se presentan con los nombres y disposiciones de transformers (Linear `[out, in]`), de modo que `T5EncoderModel` puede cargarlos directamente.

No se ha realizado ningún entrenamiento adicional en esta publicación: es una conversión de pesos del checkpoint `google/flan-t5-base` (hash `7bcac57`), que a su vez fue afinado con instrucciones sobre T5. La model card no documenta el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card del modelo base. La innovación técnica de esta versión es la conversión a MLX con verificación de paridad: el directorio `parity/text.safetensors` contiene los ids de tokens y vectores agrupados de seis prompts calculados en CPU y float32 con el modelo PyTorch completo, y el port los reproduce con un error inferior a 1e-09.

## Capacidades

- Extracción de características de texto: genera un vector de 768 dimensiones por entrada mediante pooling de media sobre el último estado oculto, incluyendo el token `</s>`.
- Codificación de prompts y etiquetas textuales dentro de pipelines multimodales (caso de uso original: el port a MLX de UniMate, que lee prompts y nombres de articulaciones de rigs).
- Compatibilidad con `T5EncoderModel` de transformers para carga y validación.
- No incluye decodificador ni cabeza de lenguaje: no genera texto.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingües: no documentadas en la información disponible.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Extracción de embeddings de texto en macOS con Apple Silicon: el modelo está en formato MLX y float32, por lo que se ejecuta de forma nativa en el framework MLX sin necesidad de CUDA, adecuado para pipelines locales de recuperación o similitud semántica.
- Componente de sistemas de animación por texto: tal como lo usa UniMate, el encoder convierte prompts en lenguaje natural y nombres de articulaciones de rigs en vectores de 768 dimensiones que alimentan un módulo posterior de correspondencia o búsqueda.
- Búsqueda semántica ligera: al producir un vector por texto con pooling de media, puede indexarse un corpus pequeño y compararse por similitud coseno; el tamaño de 109 millones de parámetros lo hace viable en portátiles.
- Clasificación de texto por características congeladas: los embeddings pueden alimentar un clasificador lineal entrenado aparte, sin necesidad de ajustar el encoder.
- Validación de ports y conversiones de pesos: el directorio de paridad permite comprobar que una implementación propia reproduce el comportamiento del modelo PyTorch original con tolerancia de 1e-09, útil en ingeniería de infraestructura de modelos.
- Prototipado de pipelines de feature extraction en MLX: sirve como bloque de codificación en experimentos que después se escalan a encoders mayores, manteniendo la misma interfaz de pooling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la paridad numérica con el modelo PyTorch original: error inferior a 1e-09 en los seis prompts de `parity/text.safetensors`.

## Requisitos de hardware

- VRAM estimada: los pesos en float32 ocupan aproximadamente 0,44 GB (109,6 millones de parámetros × 4 bytes), más el espacio de activaciones, que depende de la longitud de secuencia.
- GPU recomendadas: no aplica en el sentido habitual; el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4). No se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en cualquier Mac con Apple Silicon: el tamaño del repositorio es de 0,4 GB, por lo que la memoria unificada no es un cuello de botella.
- Opciones de despliegue: MLX (librería `mlx`); también puede cargarse con `T5EncoderModel` de transformers en PyTorch, ya que los pesos conservan los nombres y disposiciones originales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| melmass/flan-t5-base-encoder-mlx | 109,6 M (solo encoder) | no disponible | Feature extraction | Apache 2.0 | safetensors MLX |
| google/flan-t5-base | 247,6 M (encoder + decoder) | 512 tokens (modelo base) | Generación texto a texto | Apache 2.0 | safetensors PyTorch |
| google/t5-base | 222,9 M (encoder + decoder) | 512 tokens (modelo base) | Generación texto a texto | Apache 2.0 | safetensors PyTorch |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | Embeddings de frases | Apache 2.0 | safetensors PyTorch |

La comparación con `google/flan-t5-base` y `google/t5-base` es directa porque comparten arquitectura; la diferencia es que esta versión elimina el decodificador y la cabeza de lenguaje, reduciendo el tamaño y especializando el artefacto en codificación. Frente a `all-MiniLM-L6-v2`, este modelo no está entrenado específicamente para similitud de frases, por lo que sus embeddings no son directamente comparables en tareas de retrieval sin validación previa. Los datos de contexto de los modelos base se indican como referencia general y no están confirmados en la información de esta ficha.

## Limitaciones y advertencias

- No es un modelo generativo: carece de decodificador y de cabeza de lenguaje, por lo que no puede producir texto.
- El pooling de media sobre el último estado oculto no está optimizado para similitud semántica; los embeddings pueden rendir por debajo de modelos dedicados como Sentence-BERT en tareas de retrieval.
- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base flan-t5-base, entrenado sobre corpus web con sesgos no caracterizados en esta ficha.
- Riesgo de alucinación: no aplica directamente al no generar texto, pero los embeddings pueden reflejar asociaciones espurias del corpus original.
- Limitaciones de contexto e idioma: no documentadas; el modelo base flan-t5-base tiene una ventana de 512 tokens, pero este dato no se confirma en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, sin restricciones adicionales documentadas.
- Advertencia para producción: la model card no documenta evaluación de calidad de los embeddings ni pruebas más allá de la paridad numérica; el uso en producción requeriría validación propia sobre la tarea objetivo.
- El modelo está pensado para MLX en Apple Silicon; su uso fuera de ese entorno requiere cargarlo con transformers en PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/melmass/flan-t5-base-encoder-mlx
- Modelo base: https://huggingface.co/google/flan-t5-base
- Referencia del framework MLX: no disponible en la información proporcionada
- Proyecto UniMate: no disponible en la información proporcionada
- Paper de FLAN-T5 (Scalable Instructable Multi-Task Language Modeling): no disponible en la información proporcionada
