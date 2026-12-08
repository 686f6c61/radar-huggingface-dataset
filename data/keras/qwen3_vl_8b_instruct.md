# keras/qwen3_vl_8b_instruct

## Resumen

Qwen3-VL 8B Instruct es un modelo denso de visión-lenguaje de la familia Qwen3-VL, desarrollada por el equipo Qwen de Alibaba Cloud. Empareja un codificador visual de resolución nativa con un decodificador de texto Qwen3, de modo que un único modelo procesa texto, imágenes de cualquier resolución y vídeo. La versión 8B cuenta con 8,77 mil millones de parámetros, un decodificador de 36 capas y un codificador visual de 27 capas. Existe como variante Instruct (respuesta directa) y Thinking (razonamiento paso a paso antes de responder).

El checkpoint publicado bajo el identificador `keras/qwen3_vl_8b_instruct` es una conversión del modelo original a KerasHub, mantenida por el equipo de Keras. Permite cargar los pesos en bfloat16 mediante `keras_hub.models.Qwen3VLCausalLM.from_preset()` y ejecutarlos sobre cualquiera de los backends de Keras 3 (JAX, PyTorch o TensorFlow), además de admitir ajuste fino con LoRA. Es relevante para quienes trabajan en el ecosistema Keras y quieren integrar un modelo multimodal sin salir de esa API.

La licencia de los pesos originales es Apache 2.0 según la model card del autor, aunque el campo de licencia del repositorio en Hugging Face figura como no disponible. El repositorio ocupa 17,5 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (codificador visual de resolución nativa + decodificador de texto Qwen3) |
| Parametros totales | 8,77B |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los presets se cargan en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos originales según model card); campo del repo: no disponible |
| Formato de pesos | no disponible (carga vía KerasHub; repo de 17,5 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa con dos componentes: un codificador visual que procesa imágenes a resolución nativa (sin reescalado fijo) y un decodificador de texto Qwen3 de 36 capas. El codificador visual tiene 27 capas en la variante de 8B. La familia completa incluye tamaños de 2B (2,13B parámetros, decodificador de 28 capas), 4B (4,44B, 36 capas), 8B (8,77B, 36 capas) y 32B (33,36B, 64 capas), todas con codificador visual de 24 o 27 capas según el tamaño.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones específicas como decodificación especulativa o atención lineal. El modelo emplea tokens especiales para delimitar turnos (`im_start`/`im_end`) y para insertar contenido visual (`vision_start`, `image_token`, `video_token`, `vision_end`), lo que permite intercalar imágenes y vídeo en la conversación. Los presets se distribuyen en bfloat16 y el código Keras está bajo Apache 2.0.

## Capacidades

- Generación de texto conversacional multi-turno con formato de chat basado en tokens especiales.
- Comprensión de imágenes a resolución nativa, incluyendo descripción, respuesta a preguntas visuales y lectura de texto en imagen.
- Comprensión de vídeo: acepta secuencias de fotogramas decodificados junto con una tasa de fotogramas (`video_fps`).
- Procesamiento conjunto de texto, imagen y vídeo en un mismo prompt.
- Generación por lotes (batched prompts) para múltiples consultas simultáneas.
- Ajuste fino con LoRA sobre el backbone mediante `enable_lora(rank=...)`.
- Ejecución sobre backends JAX, PyTorch y TensorFlow a través de Keras 3.
- Variante Thinking separada (`qwen3_vl_8b_thinking`) para razonamiento paso a paso; esta ficha corresponde a la variante Instruct.
- Soporte de tool calling, agentes o modo thinking dentro de la variante Instruct: no disponible en la información proporcionada.

## Casos de uso

- Descripción y etiquetado automático de imágenes: el modelo recibe una imagen a resolución nativa y genera descripciones o metadatos, útil para enriquecer catálogos y bases de datos multimedia.
- Respuesta a preguntas sobre documentos escaneados: al leer texto en imagen sin reescalado fijo, puede extraer y responder sobre contenido de facturas, formularios o capturas.
- Análisis de vídeo para moderación o resumen: con secuencias de fotogramas y `video_fps`, permite resumir escenas o detectar contenido relevante en clips.
- Asistentes conversacionales multimodales: el formato de chat con tokens `im_start`/`im_end` facilita conversaciones multi-turno donde el usuario adjunta imágenes.
- Prototipado e investigación en Keras: al cargarse con `from_preset()` sobre JAX, PyTorch o TensorFlow, sirve para experimentar con modelos multimodales sin cambiar de framework.
- Ajuste fino con LoRA para dominios específicos: `enable_lora(rank=4)` permite adaptar el modelo a tareas verticales (por ejemplo, inspección visual industrial) con requisitos de memoria reducidos.
- Generación por lotes en pipelines de evaluación: el soporte de listas de prompts permite procesar conjuntos de consultas de forma eficiente en experimentos comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17,5 GB solo para pesos (8,77B parámetros × 2 bytes), más memoria para activaciones y caché KV; el repo completo ocupa 17,5 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para inferencia cómoda en bfloat16; una RTX 4090 (24 GB) puede alojar los pesos pero deja poco margen para contexto largo y activaciones.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) para secuencias cortas; en 16 GB requeriría cuantización, cuyos formatos no se documentan en la información disponible.
- Opciones de despliegue: KerasHub con backend JAX, PyTorch o TensorFlow. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL 8B Instruct (este) | 8,77B | no disponible | Apache 2.0 (pesos originales) | KerasHub / Hugging Face |
| Qwen3-VL 4B Instruct | 4,44B | no disponible | Apache 2.0 (pesos originales) | KerasHub / Hugging Face |
| Qwen3-VL 32B Instruct | 33,36B | no disponible | Apache 2.0 (pesos originales) | KerasHub / Hugging Face |

Las tres variantes comparten arquitectura y licencia; difieren en tamaño, número de capas del decodificador (36, 36 y 64) y requisitos de hardware. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de alucinación; conviene validar las salidas en producción.
- No se especifican los idiomas soportados; el rendimiento multilingüe es incierto sin datos del autor.
- La longitud de contexto no está publicada, lo que impide planificar cargas con documentos o vídeos largos.
- El campo de licencia del repositorio figura como no disponible; la model card cita Apache 2.0 para los pesos originales, pero debe verificarse antes de uso comercial.
- No se documentan formatos de cuantización (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama media.
- El repositorio no registra descargas ni likes; es una conversión reciente y poco validada por la comunidad.
- El ejemplo de vídeo de la model card usa fotogramas aleatorios como plantilla, no como caso real; requiere decodificación propia del vídeo.
- La variante Instruct responde directamente; para tareas de razonamiento complejo puede ser preferible la variante Thinking.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/qwen3_vl_8b_instruct
- Model card original de Qwen3-VL: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio Qwen3-VL en GitHub: https://github.com/QwenLM/Qwen3-VL
- Licencia de Qwen3-VL: https://github.com/QwenLM/Qwen3-VL/blob/main/LICENSE
- Licencia de KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
- Documentación de inicio de Keras: https://keras.io/getting_started/
