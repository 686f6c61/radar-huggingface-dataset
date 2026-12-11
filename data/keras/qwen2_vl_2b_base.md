# keras/qwen2_vl_2b_base

## Resumen

Qwen2-VL 2B base es la variante de 2.210 millones de parámetros del modelo vision-lenguaje Qwen2-VL, desarrollado por el equipo Qwen de Alibaba Cloud y empaquetado para KerasHub por el equipo de Keras. Combina un codificador Vision Transformer con un decodificador de lenguaje Qwen2 de tipo decoder-only, y está diseñado para responder preguntas sobre imágenes y vídeos, leer texto, gráficos y documentos presentes en imágenes, y mantener conversaciones multiturno y multilingües ancladas en entrada visual. Esta ficha corresponde al checkpoint base, es decir, sin ajuste por instrucciones.

La relevancia de esta publicación no reside en el modelo original, sino en su integración nativa en KerasHub bajo la clase `Qwen2VLCausalLM`, que permite cargar los pesos con `from_preset("qwen2_vl_2b_base")` o mediante URI de Hugging Face (`hf://keras/qwen2_vl_2b_base`) y ejecutarlos sobre los backends JAX, TensorFlow o PyTorch. El repositorio ocupa 5,8 GB y se distribuye bajo licencia Apache 2.0 según la model card.

La familia Qwen2-VL incluye presets de 2B y 7B, cada uno en versión base e instruct, todos con soporte de imagen y vídeo mediante embeddings rotatorios multimodales. El modelo base resulta útil como punto de partida para fine-tuning supervisado y para tareas de continuación de texto o captioning, no para diálogo directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (codificador) + Qwen2 decoder-only (LLM), con Naive Dynamic Resolution y M-RoPE |
| Parametros totales | 2,21 mil millones (preset `qwen2_vl_2b_base`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio publica pesos en formato nativo Keras) |
| Idiomas soportados | no disponible (la model card menciona conversaciones multilingües sin enumerar idiomas) |
| Licencia | Apache 2.0 (pesos y código Keras) |
| Formato de pesos | nativo KerasHub (carga vía `from_preset` o URI `hf://`) |

## Arquitectura y entrenamiento

El modelo sigue un diseño modular típico de VLM: un codificador Vision Transformer procesa las imágenes y vídeos, y un decodificador Qwen2 de tipo decoder-only genera el texto condicionado por los tokens visuales. Dos innovaciones destacan en la arquitectura. La primera es Naive Dynamic Resolution, que procesa cada imagen a su resolución nativa y la mapea a un número variable de tokens visuales en lugar de una rejilla fija, de modo que imágenes grandes consumen más tokens. La segunda es Multimodal Rotary Position Embedding (M-RoPE), que descompone el embedding rotatorio en componentes temporal, de altura y de anchura, permitiendo un único esquema posicional para texto, imágenes y fotogramas de vídeo.

El preprocesador de KerasHub tokeniza el texto, convierte imágenes y vídeos en parches y expande los marcadores `<|image_pad|>` y `<|video_pad|>` al número correcto de tokens visuales. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO para esta variante base. El checkpoint aquí descrito es el preentrenado, sin ajuste por instrucciones; la familia incluye una variante instruct equivalente (`qwen2_vl_2b_instruct`) para uso conversacional.

## Capacidades

- Generación de texto autoregresiva con decodificación greedy por defecto y samplers configurables (top-k, top-p con temperatura).
- Comprensión de imágenes a resolución nativa mediante Naive Dynamic Resolution.
- Comprensión de vídeo: acepta un array de fotogramas con forma `(num_frames, height, width, 3)`.
- Lectura de texto, gráficos y documentos presentes en imágenes (OCR y comprensión de documentos, según la descripción de la familia).
- Conversaciones multiturno y multilingües ancladas en entrada visual (capacidad de la familia; el preset base no está ajustado para diálogo).
- Soporte de entrenamiento y fine-tuning dentro de KerasHub mediante `fit()` sobre lotes de texto.
- Compatibilidad con los backends JAX, TensorFlow y PyTorch a través de Keras 3.
- No se documenta soporte de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Fine-tuning supervisado para dominios verticales: al ser un checkpoint base, es un punto de partida adecuado para ajustar con `fit()` sobre pares prompt-respuesta específicos (por ejemplo, informes médicos con imágenes asociadas) sin partir de un modelo instruct.
- Captioning automático de imágenes en pipelines de accesibilidad: se marca la posición de la imagen con los tokens de visión y se pide una descripción; el procesamiento a resolución nativa permite conservar detalles en imágenes grandes ajustando `max_pixels`.
- Extracción de texto de documentos escaneados: la capacidad de leer texto y gráficos en imágenes permite construir un OCR semántico que devuelva campos estructurados en lugar de texto plano.
- Análisis de fotogramas de vídeo para monitorización: pasando secuencias de fotogramas como array se pueden generar descripciones de eventos en clips cortos, útil en vigilancia o análisis de contenido.
- Generación de descripciones para catálogos de producto: integrado en un pipeline de ingesta, el modelo base puede preentrenarse o ajustarse para producir descripciones consistentes a partir de fotos de producto.
- Prototipado e investigación en entornos Keras: al cargarse con una sola línea sobre JAX, TensorFlow o PyTorch, sirve para experimentar con arquitecturas VLM, M-RoPE y resolución dinámica sin salir del ecosistema Keras.
- Evaluación comparativa de VLM en tamaño pequeño: sus 2,21 mil millones de parámetros permiten ejecutar experimentos de ablación en hardware modesto frente a la variante de 7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, 2,21 mil millones de parámetros en precisión completa (fp32) requerirían del orden de 8,8 GB solo para pesos, más activaciones y caché KV; en bf16/fp16 bajaría a unos 4,4 GB, y en cuantización de 8 bits a unos 2,2 GB (estimaciones no confirmadas por el autor).
- GPU recomendadas: no disponible en la documentación. Por tamaño, una GPU consumer con 8-16 GB (RTX 3060, 4060 Ti, 4070) podría alojar el modelo en bf16, y una A100 o H100 resultaría sobredimensionada para inferencia individual.
- Cabe en GPU consumer: probablemente sí en bf16 con 8 GB o más, aunque la memoria real depende de la resolución de imagen y del número de fotogramas de vídeo procesados, que incrementan el número de tokens visuales.
- Opciones de despliegue: KerasHub con backend JAX, TensorFlow o PyTorch. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2-VL 2B base (este) | 2,21B | no disponible | Imagen y vídeo | Apache 2.0 | KerasHub / Hugging Face |
| Qwen2-VL 2B instruct | 2,21B | no disponible | Imagen y vídeo | Apache 2.0 | KerasHub / Hugging Face |
| Qwen2-VL 7B base | 8,29B | no disponible | Imagen y vídeo | Apache 2.0 | KerasHub / Hugging Face |
| Qwen2-VL 7B instruct | 8,29B | no disponible | Imagen y vídeo | Apache 2.0 | KerasHub / Hugging Face |

Las alternativas de otros fabricantes (por ejemplo, modelos VLM de tamaño similar de otros laboratorios) no se detallan en la información proporcionada; no disponible.

## Limitaciones y advertencias

- Es un checkpoint base sin ajuste por instrucciones: no debe usarse directamente como asistente conversacional; para diálogo hay que emplear la variante instruct o realizar fine-tuning.
- Riesgo de alucinación inherente a los modelos generativos, especialmente al describir imágenes ambiguas o documentos con texto poco legible.
- El coste en tokens crece con la resolución de la imagen: imágenes grandes o vídeos con muchos fotogramas pueden agotar `max_length` y truncar la generación si no se ajusta `max_pixels` o se aumenta la longitud máxima.
- La model card no enumera los idiomas soportados ni el contexto máximo; conviene validar ambos extremos antes de desplegar en producción.
- No se documentan sesgos específicos del modelo; al ser un modelo entrenado con datos web, es esperable que herede sesgos presentes en dichos datos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que los pesos y el código Keras se distribuyan bajo esa misma licencia en todos los artefactos derivados.
- Sin datos de benchmarks publicados en la información disponible, no es posible comparar su rendimiento con alternativas de forma cuantitativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/qwen2_vl_2b_base
- Repositorio oficial de Qwen2-VL: https://github.com/QwenLM/Qwen2-VL
- Documentación de la API en KerasHub: https://keras.io/keras_hub/api/models/qwen2_vl/
- Model card de referencia Qwen2-VL 7B Instruct: https://huggingface.co/Qwen/Qwen2-VL-7B-Instruct
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del código KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
