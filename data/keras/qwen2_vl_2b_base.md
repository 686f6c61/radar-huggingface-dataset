# keras/qwen2_vl_2b_base

## Resumen

El modelo `keras/qwen2_vl_2b_base` es una implementación en KerasHub de la arquitectura Qwen2-VL, publicada en Hugging Face por el equipo de Keras. Se trata de una conversión del modelo base multimodal Qwen2-VL de 2 000 millones de parámetros al ecosistema Keras 3, lo que permite ejecutarlo indistintamente sobre los backends JAX, TensorFlow y PyTorch con el mismo código. El repositorio ocupa 5,8 GB y está etiquetado como tarea de `text-generation` con el pipeline `keras-hub`.

La relevancia de esta ficha radica en que ofrece una vía de integración de un modelo visión-lenguaje dentro de un stack de deep learning multipropósito (Keras), lo que simplifica el prototipado y el ajuste fino en entornos donde ya se utiliza Keras. No obstante, al tratarse de una conversión automática del modelo base, la model card está generada de forma automática y no incluye información sobre licencia, idiomas, datos de entrenamiento ni benchmarks.

La arquitectura subyacente combina un transformer causal de 28 capas con un codificador visual ViT de 32 capas, atención multi-query (12 cabezas de consulta, 2 de clave-valor) y RoPE multimodal con secciones `[16, 24, 24]`. El contexto máximo implícito en la configuración es de 32 768 tokens, aunque la atención de ventana deslizante está desactivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal multimodal (Qwen2-VL): decoder de 28 capas + vision encoder ViT de 32 capas |
| Parametros totales | 2 000 millones (aproximado, segun el identificador del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (sliding_window_size configurado, atencion deslizante desactivada) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | KerasHub (no safetensors ni GGUF; requiere Keras 3 con backend JAX, TensorFlow o PyTorch) |

Otros parametros de configuracion relevantes: `vocabulary_size` 151 936, `hidden_dim` 1 536, `intermediate_dim` 8 960, `num_query_heads` 12, `num_key_value_heads` 2, `mrope_section` [16, 24, 24], `rope_max_wavelength` 1 000 000, `layer_norm_epsilon` 1e-06, `tie_word_embeddings` verdadero. El codificador visual usa `patch_size` 14, `temporal_patch_size` 2, `embed_dim` 1 280, `out_dim` 1 536, `depth` 32, `num_heads` 16, `spatial_merge_size` 2.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2-VL: un decoder transformer causal con 28 capas, normalización RMSNorm (epsilon 1e-06), atención con 12 cabezas de consulta y 2 cabezas de clave-valor (GQA), y embeddings de tokens atados a la cabeza de salida (`tie_word_embeddings: true`). El módulo de atención usa RoPE multimodal con secciones `[16, 24, 24]` y longitud de onda máxima de 1 000 000, lo que permite codificar posiciones espaciales y temporales de las imágenes y vídeos de forma conjunta con el texto. La atención de ventana deslizante está configurada con tamaño 32 768 pero desactivada (`use_sliding_window_attention: false`), por lo que el contexto efectivo es la ventana completa.

El codificador visual es un ViT con parches de 14x14 píxeles, parche temporal de 2, 32 capas, 16 cabezas y dimensión de embedding 1 280 proyectada a 1 536 para alinearse con el decoder. El proceso de entrenamiento original del Qwen2-VL base no se detalla en la información proporcionada: no se especifican número de tokens, composición del dataset ni si hubo RLHF o DPO. La model card indica únicamente que es una conversión automática a KerasHub y que el modelo es entrenable (`trainable: True`).

## Capacidades

- Generación de texto autoregresiva en modo causal (tarea `CausalLM`).
- Procesamiento multimodal de imágenes y vídeo mediante el codificador visual ViT integrado (parches espaciales y temporales).
- Razonamiento sobre contenido visual combinado con instrucciones textuales.
- Ajuste fino posible: la configuración marca el backbone como entrenable, lo que permite fine-tuning sobre Keras 3.
- Ejecución multi-backend: el mismo modelo funciona sobre JAX, TensorFlow y PyTorch, lo que facilita la portabilidad.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Prototipado de asistentes visión-lenguaje en Keras: al ser una implementación nativa de KerasHub, permite construir un pipeline de captioning o VQA con código Keras estándar y cambiar de backend (JAX, TF, PyTorch) sin reescribir el modelo.
- Fine-tuning de un modelo multimodal pequeño: con 2 000 millones de parámetros y backbone entrenable, es viable ajustarlo en un dataset propio de pares imagen-texto para dominios específicos (por ejemplo, documentación técnica o imágenes médicas) en una sola GPU de gama alta.
- Extracción de información de documentos escaneados: el codificador visual con parches de 14x14 y fusión espacial 2x2 permite procesar imágenes de documentos y generar respuestas textuales estructuradas.
- Investigación en arquitecturas multimodales: sirve como referencia reproducible en Keras para estudiar el efecto del RoPE multimodal y la fusión de parches espaciales/temporales.
- Generación de descripciones de vídeo corto: el parche temporal de 2 y el RoPE multimodal permiten modelar secuencias de fotogramas para tareas de captioning temporal.
- Educación y demos interactivas: al ejecutarse sobre TensorFlow o PyTorch, se puede desplegar en notebooks y entornos docentes sin depender del stack de Hugging Face Transformers.
- Integración en pipelines de Keras Tuner o KerasCV: útil para experimentos de búsqueda de hiperparámetros sobre modelos multimodales dentro del ecosistema Keras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 4-5 GB solo para pesos (2 000 millones de parámetros x 2 bytes), más overhead de activaciones y del codificador visual; se recomienda al menos 8-10 GB para inferencia cómoda.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia y fine-tuning ligero.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) y potencialmente en RTX 4080 (16 GB) con batch pequeño; en GPUs de 8 GB requeriría cuantización o reducción de resolución de imagen.
- Opciones de despliegue: Keras 3 con backend JAX, TensorFlow o PyTorch. No se dispone de pesos GGUF ni de integración directa con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| keras/qwen2_vl_2b_base | ~2 000 M | 32 768 | Texto + imagen/vídeo | no disponible | Hugging Face (KerasHub) |
| Qwen2-VL-2B (original, Qwen) | ~2 000 M | 32 768 | Texto + imagen/vídeo | no disponible en esta ficha | Hugging Face (Transformers) |
| PaliGemma-3B (Google) | ~3 000 M | 8 192 (tipico) | Texto + imagen | Gemma license | Hugging Face |
| SmolVLM-2B (Hugging Face) | ~2 000 M | 8 192 | Texto + imagen | Apache 2.0 | Hugging Face |

La comparación con el Qwen2-VL-2B original es la más directa: comparten arquitectura y pesos, pero difieren en el formato (KerasHub frente a safetensors/Transformers). Los datos de licencia de las alternativas se indican a título orientativo y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta sesgos, datos de entrenamiento ni evaluación; no debe asumirse un comportamiento alineado.
- Riesgo de alucinación inherente a los modelos generativos: las respuestas sobre contenido visual pueden ser plausibles pero incorrectas, especialmente en imágenes de baja resolución o con texto pequeño.
- Licencia no disponible: no se puede confirmar el uso comercial; es imprescindible verificar la licencia del Qwen2-VL original antes de desplegar en producción.
- Idiomas soportados no documentados: no hay garantía de calidad fuera del inglés o el chino sin evaluación previa.
- Formato de pesos propietario de KerasHub: no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita las opciones de despliegue de alta concurrencia.
- Contexto efectivo limitado a 32 768 tokens con atención deslizante desactivada; secuencias más largas requerirán truncado o estrategias externas.
- El modelo es la versión base (no instruct), por lo que no está ajustado para seguir instrucciones conversacionales de forma fiable.
- El codificador visual usa `float32` mientras el decoder usa `bfloat16`, lo que puede complicar la cuantización uniforme y el despliegue en GPUs con soporte bf16 limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keras/qwen2_vl_2b_base
- Documentación de Qwen2VL en KerasHub: https://keras.io/api/keras_hub/models/qwen2_vl
- Keras (sitio oficial): https://keras.io/
- Keras 3 multi-backend: https://keras.io/keras_3/
- Keras en Wikipedia: https://en.wikipedia.org/wiki/Keras
- Keras en Wikipedia (francés): https://fr.wikipedia.org/wiki/Keras
- Keras (sitio alternativo): https://keras.app/
- Documentación de model cards de Hugging Face: https://huggingface.co/docs/hub/model-cards
