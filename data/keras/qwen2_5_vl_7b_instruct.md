# keras/qwen2_5_vl_7b_instruct

## Resumen

`keras/qwen2_5_vl_7b_instruct` es una implementación en KerasHub del modelo multimodal Qwen2.5-VL-7B-Instruct, publicado por el equipo de Keras. No se trata de un modelo entrenado desde cero por Keras, sino de una conversión de los pesos originales de Qwen2.5-VL (desarrollado por Alibaba Qwen) al formato de KerasHub, lo que permite ejecutar el mismo modelo sobre los backends JAX, TensorFlow y PyTorch con una única API.

El modelo combina un transformer causal de 28 capas y aproximadamente 7.600 millones de parámetros con un codificador visual ViT de 32 capas y patch size 14, lo que le permite procesar imágenes y vídeo junto con texto. Está orientado a tareas de generación de texto e instrucciones multimodales (pipeline `text-generation`), con una ventana de contexto de hasta 32.768 tokens según la configuración de atención.

Su relevancia radica en que facilita el uso de un modelo visión-lenguaje de referencia dentro del ecosistema Keras, con soporte multi-backend y pesos en bfloat16. La ficha se basa únicamente en la configuración publicada en el repositorio; no hay información sobre licencia, idiomas ni benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador visual ViT (Qwen2.5-VL) |
| Parametros totales | ~7.600 millones (7B, segun el nombre del repositorio; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (sliding_window_size; atención deslizante desactivada) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | KerasHub (pesos Keras, bfloat16); tamano del repo 17,9 GB |

## Arquitectura y entrenamiento

El backbone de lenguaje es un transformer causal con 28 capas, `hidden_dim` de 3584, 28 cabezas de consulta y 4 cabezas clave-valor (GQA), dimensión intermedia de 18944, vocabulario de 152.064 tokens y embeddings no atados. Usa RoPE multimodal (`mrope_section` [16, 24, 24]) con longitud de onda máxima de 1.000.000 y factor de escalado 1.0, y atención deslizante desactivada con ventana configurada en 32.768. El codificador visual es un ViT con patch size 14, tamaño temporal de patch 2, 3 canales de entrada, `embed_dim` 1280, `out_dim` 3584, 32 capas, 16 cabezas, `spatial_merge_size` 2 y atención completa en los bloques 7, 15, 23 y 31.

La model card no aporta información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO. Se trata de una conversión de pesos al formato KerasHub, no de un reentrenamiento: la configuración indica `trainable: True`, pero no se documenta ningún proceso de ajuste adicional. La innovación técnica destacable es la integración multi-backend de Keras 3 (JAX, TensorFlow, PyTorch) sobre una arquitectura multimodal con RoPE 3D para imagen, vídeo y texto.

## Capacidades

- Generación de texto e instrucciones en formato conversacional (sufijo `instruct`).
- Comprensión de imágenes: el codificador ViT procesa parches de 14x14 con fusión espacial 2x2.
- Procesamiento de vídeo: `temporal_patch_size` de 2 permite tratar secuencias de fotogramas.
- Razonamiento multimodal combinando texto e imagen en una misma ventana de contexto.
- Generación de código y matemáticas (capacidad heredada de la familia Qwen2.5; no verificada en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible.

## Casos de uso

- Descripción y etiquetado automático de imágenes: el codificador ViT con `spatial_merge_size` 2 permite generar descripciones detalladas y metadatos para catálogos de productos o archivos fotográficos.
- Extracción de información de documentos escaneados: al combinar visión y un contexto de 32.768 tokens, puede procesar facturas, formularios o contratos y devolver campos estructurados.
- Asistencia en accesibilidad: generar descripciones de imágenes y vídeo para lectores de pantalla, aprovechando el procesamiento temporal de fotogramas.
- Moderación de contenido visual: clasificar y describir imágenes o clips enviados por usuarios en plataformas, con salida textual auditable.
- Análisis de capturas de pantalla en soporte técnico: interpretar pantallazos de errores y proponer pasos de resolución en conversaciones multi-turno.
- Prototipado rápido en Keras: al ejecutarse sobre JAX, TensorFlow o PyTorch con la misma API, sirve para experimentar con modelos visión-lenguaje sin cambiar de framework.
- Análisis de vídeo divulgativo o educativo: resumir el contenido de secuencias cortas combinando el procesamiento temporal de parches con la generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 15-16 GB solo para pesos (17,9 GB de repositorio incluyen también el codificador visual y metadatos); con caché KV y procesamiento de imagen se recomienda al menos 24 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; RTX A6000 (48 GB) para mayor margen de contexto.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB) en bfloat16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, no documentada en el repositorio.
- Opciones de despliegue: KerasHub sobre JAX, TensorFlow o PyTorch; el repositorio no incluye pesos GGUF, por lo que llama.cpp u Ollama no están soportados directamente sin conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| keras/qwen2_5_vl_7b_instruct | ~7B | 32.768 | Si | no disponible | KerasHub |
| Qwen2.5-VL-7B-Instruct (original) | ~7B | 32.768 (hasta 128K segun variante) | Si | no disponible en esta ficha | safetensors |
| Qwen2-VL-7B-Instruct | ~7B | 32.768 | Si | no disponible en esta ficha | safetensors |
| Llama 3.2 11B Vision | ~11B | 128K | Si | no disponible en esta ficha | safetensors |

La comparativa se limita a parámetros y contexto; no hay datos de rendimiento disponibles para este repositorio.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta sesgos, datos de entrenamiento ni evaluación.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación específica publicada para esta conversión.
- Licencia no declarada: no se puede confirmar el uso comercial sin consultar la licencia del modelo Qwen2.5-VL original.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado por esta ficha.
- Al ser una conversión de pesos, la fidelidad respecto al modelo original no está verificada con benchmarks.
- El tamaño del repositorio (17,9 GB) y el uso de bfloat16 limitan el despliegue en GPUs con menos de 24 GB sin cuantización adicional.
- No se proporcionan pesos GGUF ni scripts de cuantización en el repositorio.
- El pipeline declarado es `text-generation`, aunque el modelo es multimodal; algunas herramientas de despliegue pueden no reconocer la entrada de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keras/qwen2_5_vl_7b_instruct
- Documentación KerasHub del modelo: https://keras.io/api/keras_hub/models/qwen2_5_vl
- Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
- Documentación de model cards: https://huggingface.co/docs/hub/model-cards
