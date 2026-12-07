# keras/qwen2_vl_2b_instruct

## Resumen

`keras/qwen2_vl_2b_instruct` es una implementación en KerasHub del modelo multimodal Qwen2-VL en su variante de 2.000 millones de parámetros, publicada por el equipo de Keras. No se trata de un modelo entrenado desde cero por Keras, sino de una conversión de los pesos de Qwen2-VL-2B-Instruct de Alibaba al formato nativo de KerasHub, lo que permite ejecutar el mismo modelo sobre los backends JAX, TensorFlow y PyTorch con una única API. Resuelve el problema de portabilidad: equipos que ya trabajan en el ecosistema Keras pueden desplegar un modelo visión-lenguaje sin salir de su stack.

El modelo combina un transformer causal de 28 capas con 1.536 dimensiones ocultas y 12 cabezas de atención (2 cabezas KV, GQA) con un codificador visual ViT de 32 bloques, parches de 14x14 y dimensión de embedding 1.280 proyectada a 1.536. El vocabulario es de 151.936 tokens y el contexto declarado en la configuración es de 32.768 tokens (ventana deslizante desactivada). Es relevante para quienes necesitan un VLM pequeño, ejecutable en hardware modesto, con soporte multimodal imagen-texto y compatible con el ecosistema Keras 3.

La ficha se basa exclusivamente en la model card y la configuración publicadas; no hay información sobre datos de entrenamiento, benchmarks ni licencia en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con codificador visual ViT; atención con GQA y RoPE multimodal (mrope_section [16, 24, 24]) |
| Parámetros totales | 2B (según nombre del modelo; desglose no disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (sliding_window_size; atención deslizante desactivada) |
| Tipos de cuantización | no disponible (pesos en bfloat16 en la configuración; el repo ocupa 5,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | KerasHub (no safetensors ni GGUF en el repo) |

Otros parámetros de configuración: `vocabulary_size` 151.936, `num_layers` 28, `num_query_heads` 12, `num_key_value_heads` 2, `hidden_dim` 1.536, `intermediate_dim` 8.960, `rope_max_wavelength` 1.000.000, `layer_norm_epsilon` 1e-06, `dropout` 0, `tie_word_embeddings` True. Codificador visual: `patch_size` 14, `temporal_patch_size` 2, `in_channels` 3, `embed_dim` 1.280, `out_dim` 1.536, `depth` 32, `num_heads` 16, `mlp_ratio` 4, `spatial_merge_size` 2, `theta` 10.000.

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2-VL: un decoder transformer causal con normalización RMSNorm, atención con query-key-value agrupada (12 cabezas de consulta, 2 de clave-valor) y RoPE multimodal con secciones [16, 24, 24], que permite codificar posición espacial en dos ejes más tiempo para las imágenes. El codificador visual es un ViT con parches de 14x14, tamaño temporal 2, 32 bloques y 16 cabezas, que fusiona parches 2x2 (`spatial_merge_size` 2) antes de proyectar a la dimensión del lenguaje. Los embeddings de tokens están atados a la cabeza de salida (`tie_word_embeddings`).

No hay información en la model card sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones de decodificación. La model card indica explícitamente que ha sido generada automáticamente y que debe completarla el autor. La configuración está en bfloat16 para el backbone y float32 para el codificador visual.

## Capacidades

- Generación de texto autoregresiva (tarea `CausalLM`).
- Comprensión de imágenes: el codificador visual procesa imágenes y las integra como tokens en la secuencia, permitiendo preguntas sobre el contenido visual.
- Procesamiento de vídeo: `temporal_patch_size` 2 y RoPE multimodal sugieren soporte de secuencias temporales, aunque no se detalla en la card.
- Conversación multi-turno (variante `instruct`).
- Multilingüismo: no confirmado en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible.
- Ejecución multi-backend: JAX, TensorFlow y PyTorch mediante KerasHub.

## Casos de uso

- Descripción automática de imágenes en pipelines de accesibilidad: el codificador ViT de 32 bloques y la proyección a 1.536 dimensiones permiten generar alt-text y descripciones detalladas para catálogos o repositorios de imágenes.
- Extracción de datos de documentos escaneados: facturas, formularios y tickets pueden procesarse como imagen y consultarse en lenguaje natural, aprovechando el contexto de 32.768 tokens para documentos largos.
- Moderación de contenido visual: clasificación y descripción de imágenes en flujos de revisión, con la ventaja de un modelo de 2B ejecutable en hardware modesto.
- Asistente de soporte con capturas de pantalla: el usuario adjunta una captura de error y el modelo la interpreta junto con el historial de conversación multi-turno.
- Prototipado en Keras: investigadores que ya usan Keras 3 pueden integrar el modelo en sus pipelines sin cambiar de framework, ejecutándolo sobre JAX para entrenamiento o PyTorch para inferencia.
- Análisis de vídeo corto: con `temporal_patch_size` 2 se pueden procesar clips breves para resumir acciones o detectar eventos, siempre que el total de tokens quede dentro de la ventana de 32.768.
- Despliegue en entornos con backend único: al ser multi-backend, permite elegir TensorFlow Serving, JAX o PyTorch según la infraestructura existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 5,8 GB en bfloat16, lo que implica aproximadamente 6 GB de VRAM solo para pesos; con overhead de activaciones y caché KV, se recomienda al menos 10-12 GB para inferencia cómoda.
- GPU recomendadas: A100 o H100 para producción con lotes grandes; RTX 4090 (24 GB) para desarrollo e inferencia con margen.
- GPU de consumo: cabe en RTX 3090, RTX 4090 y, ajustando lote y longitud de contexto, en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080). No se confirma compatibilidad con GPUs de 8 GB.
- Opciones de despliegue: KerasHub sobre JAX, TensorFlow o PyTorch. No hay confirmación de soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible, dado que el formato de pesos es KerasHub y no safetensors/GGUF estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| keras/qwen2_vl_2b_instruct | 2B | 32.768 | no disponible | KerasHub | Hugging Face (keras) |
| Qwen2-VL-2B-Instruct (original) | 2B | 32.768 | no disponible en esta búsqueda | safetensors | Hugging Face (Qwen) |
| Otros VLM de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el original de Qwen no puede completarse con los datos proporcionados: no se dispone de benchmarks ni de la licencia original en esta búsqueda. La diferencia principal es el formato de pesos (KerasHub frente a safetensors) y la integración multi-backend.

## Limitaciones y advertencias

- La model card está generada automáticamente y sin completar; faltan datos de entrenamiento, licencia e idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar la licencia del modelo Qwen2-VL original.
- Riesgo de alucinación inherente a los modelos generativos; en tareas visuales puede describir objetos no presentes en la imagen.
- Contexto máximo de 32.768 tokens; imágenes de alta resolución y vídeos consumen muchos tokens, reduciendo el espacio disponible para texto.
- Idiomas soportados no confirmados; el rendimiento en castellano no está verificado.
- El formato KerasHub limita la compatibilidad con herramientas de inferencia estándar (vLLM, llama.cpp, Ollama); requiere el stack Keras.
- Sin benchmarks publicados, no hay evidencia de rendimiento frente a alternativas.
- El codificador visual está en float32 mientras el backbone está en bfloat16; verificar la precisión en hardware sin soporte bfloat16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/qwen2_vl_2b_instruct
- Documentación de Qwen2VL en Keras: https://keras.io/api/keras_hub/models/qwen2_vl
- Keras: https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
- Keras (Wikipedia): https://en.wikipedia.org/wiki/Keras
- Keras (Wikipedia en francés): https://fr.wikipedia.org/wiki/Keras
- Keras sitio oficial: https://keras.app/
- Documentación de model cards: https://huggingface.co/docs/hub/model-cards
