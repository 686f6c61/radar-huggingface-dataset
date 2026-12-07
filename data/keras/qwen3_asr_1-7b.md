# keras/qwen3_asr_1.7b

## Resumen

Qwen3-ASR 1.7B es una implementación en KerasHub del modelo Qwen3-ASR, publicada por el equipo de Keras. Se trata de un modelo multimodal que combina un backbone de lenguaje causal (CausalLM) con un encoder de audio, lo que le permite procesar entradas de audio y generar texto. El repositorio tiene un tamaño de 4,1 GB y está etiquetado con el pipeline de generación de texto, aunque su arquitectura incluye componentes específicos para el procesamiento de audio (128 bins mel, 24 capas de audio, token de audio dedicado).

El modelo emplea una arquitectura transformer con 28 capas, dimensión oculta de 2048 y 16 cabezas de consulta con 8 cabezas de clave/valor (GQA), lo que da un total aproximado de 1.700 millones de parámetros. La inclusión de un encoder de audio con 24 capas y dimensión 1024 lo posiciona como una alternativa para tareas de reconocimiento automático del habla (ASR) y comprensión de audio, aunque la model card no especifica explícitamente el propósito exacto ni los datos de entrenamiento.

La relevancia de esta ficha radica en que se trata de una implementación multi-backend (JAX, TensorFlow y PyTorch) a través de KerasHub, lo que facilita su integración en pipelines existentes de Keras. No obstante, la información pública disponible es muy limitada: la model card fue generada automáticamente y no incluye detalles sobre licencia, idiomas, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (CausalLM) con encoder de audio |
| Parametros totales | ~1.700 millones (estimado a partir de la configuración) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio KerasHub, 4,1 GB) |

## Arquitectura y entrenamiento

El backbone de lenguaje sigue una arquitectura transformer causal con 28 capas, dimensión oculta de 2048, 16 cabezas de consulta y 8 cabezas de clave/valor (atención con queries agrupadas, GQA), dimensión de cabeza de 128 y dimensión intermedia de 6144. Utiliza RoPE con una longitud de onda máxima de 1.000.000 y un factor de escalado de 1,0, sin ventana deslizante (sliding_window_size: None). El vocabulario es de 151.936 tokens y los embeddings de palabras están atados (tie_word_embeddings: True). La normalización emplea layer norm con epsilon 1e-6 y no hay dropout.

El componente de audio consta de 24 capas, 16 cabezas de atención, dimensión de modelo de 1024, dimensión intermedia de 4096 y 128 bins mel. Incluye parámetros específicos como audio_n_window (50), audio_n_window_infer (800), audio_downsample_hidden_size (480) y audio_max_position_embeddings (13), además de un token de audio dedicado (audio_token_id: 151676). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card no documenta innovaciones técnicas adicionales más allá de la integración multimodal audio-texto.

## Capacidades

- Generación de texto autoregresiva mediante un backbone CausalLM.
- Procesamiento de audio: el encoder de audio (128 bins mel, 24 capas) sugiere capacidad para tareas de reconocimiento automático del habla y comprensión de audio.
- Integración multimodal audio-texto: el token de audio dedicado permite intercalar representaciones de audio en la secuencia de texto.
- Soporte multi-backend: ejecutable con JAX, TensorFlow y PyTorch a través de KerasHub.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documenta modo thinking, visión ni otras capacidades especiales.

## Casos de uso

- Transcripción de audio a texto: el encoder de audio (128 bins mel, 24 capas) y el token de audio dedicado permiten alimentar representaciones de audio al modelo para generar transcripciones, aprovechando el backbone CausalLM para la decodificación del texto.
- Subtitulado automático de vídeo: integrado en un pipeline de KerasHub, el modelo puede procesar la pista de audio de un vídeo y generar subtítulos, con la ventaja de ejecutarse en JAX, TensorFlow o PyTorch según la infraestructura existente.
- Asistentes de voz: el modelo puede emplearse como componente de reconocimiento de voz en asistentes conversacionales, transcribiendo la entrada del usuario antes de pasarla a un LLM de diálogo.
- Análisis de reuniones y notas de voz: con la ventana de inferencia de audio (audio_n_window_infer: 800), el modelo puede procesar segmentos de audio para generar actas o resúmenes textuales.
- Investigación en modelos multimodales: al ser una implementación KerasHub multi-backend, resulta útil para experimentar con arquitecturas audio-texto en entornos de investigación que requieran portabilidad entre frameworks.
- Prototipado rápido en Keras: desarrolladores que ya trabajan con Keras pueden integrar el modelo en sus pipelines sin cambiar de ecosistema, gracias a la API de KerasHub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,1 GB, lo que sugiere que en precisión bfloat16 (dtype declarado en la configuración) la inferencia requiere al menos ~4 GB de VRAM, más el overhead del runtime y del encoder de audio.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar que funcione en GPUs consumer con 8 GB o más de VRAM, pero no se confirma.
- Cabe en GPU consumer: probablemente sí en GPUs con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070), aunque no está confirmado por el autor.
- Opciones de despliegue: KerasHub con backends JAX, TensorFlow y PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (audio-texto o ASR de ~1,7B parámetros) con datos verificables de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La model card fue generada automáticamente y no ha sido completada por el autor; carece de información esencial sobre entrenamiento, datos y evaluación.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas soportados no disponibles: se desconoce la cobertura lingüística del modelo.
- Longitud de contexto no disponible: no se puede planificar el uso con entradas largas.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación publicada que lo cuantifique.
- Sesgos conocidos: no documentados.
- No se documentan restricciones de uso ni caveats para producción.
- El pipeline declarado es text-generation, pero la arquitectura incluye audio; la documentación no aclara el flujo de entrada exacto ni el formato de audio esperado.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/keras/qwen3_asr_1.7b
- Documentación de KerasHub para Qwen3ASR: https://keras.io/api/keras_hub/models/qwen3_asr
- Keras (sitio oficial): https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
- Keras en Wikipedia: https://en.wikipedia.org/wiki/Keras
