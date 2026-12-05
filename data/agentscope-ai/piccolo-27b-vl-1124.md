# agentscope-ai/Piccolo-27B-VL-1124

## Resumen

Piccolo-27B-VL-1124 es un modelo de lenguaje y visión (image-text-to-text) desarrollado por agentscope-ai. Se distribuye como un checkpoint de 27.781.427.952 parámetros (unos 27,8 mil millones) con arquitectura `Qwen3_5ForConditionalGeneration`, es decir, un transformer multimodal con configuración de visión declarada en la model card. El modelo se publica bajo licencia Apache 2.0 y formato safetensors, con 11 shards principales más un fichero `model-frozen-mtp.safetensors`, todos ellos referenciados por el índice de pesos.

La relevancia del modelo radica en su enfoque de inferencia por consultas estructuradas: el ejemplo de uso de la model card no plantea una generación de texto libre clásica, sino un `payload` con preguntas tipadas (`"type": "noul"`) y activos (imágenes en base64) que el procesador convierte en entradas del modelo, devolviendo probabilidades por opción. Esto lo orienta a tareas de extracción, clasificación visual y verificación de documentos más que a chat generativo convencional.

El modelo integra además un pipeline OCR opcional basado en PaddleOCR (detector `PP-OCRv5_mobile_det` y reconocedor `en_PP-OCRv5_mobile_rec`), que se carga a través del procesador con `load_ocr`. Es un detalle poco habitual y sugiere un diseño pensado para documentos escaneados, facturas y formularios. No se han publicado datos de idiomas soportados ni resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (transformer multimodal con configuración de visión), tag `piccolo_qwen3_5_loop` |
| Parametros totales | 27.781.427.952 (≈27,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo usa bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards principales + `model-frozen-mtp.safetensors`) |
| Tamano del repositorio | 55,6 GB |
| Pipeline declarado | image-text-to-text |
| Tareas declaradas | feature-extraction, image-text-to-text, conversational |
| Dependencias clave | torch>=2.11, transformers==5.19.0, causal-conv1d==1.7.0, flash-linear-attention>=0.6.0, opencv-python-headless, pyclipper |
| Código remoto | sí (`trust_remote_code=True` requerido) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `Qwen3_5ForConditionalGeneration` con una configuración de visión, lo que sitúa al modelo en la familia de transformers multimodales de Qwen, adaptada por agentscope-ai bajo el identificador interno `piccolo_qwen3_5_loop`. El sufijo "loop" del tag y la presencia de un fichero `model-frozen-mtp.safetensors` (MTP, probablemente multi-token prediction con pesos congelados) apuntan a una variante con módulos adicionales de predicción o decodificación sobre el backbone base. Las dependencias `causal-conv1d` y `flash-linear-attention` indican el uso de capas convolucionales causales y atención lineal en alguna parte de la red, lo que es coherente con arquitecturas híbridas que combinan atención estándar con mecanismos de estado o atención lineal para reducir el coste en contextos largos.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado. Tampoco se documenta el proceso de alineación ni la estrategia de entrenamiento multimodal (congelación de torre visual, resolución de imagen soportada, etc.). La integración de OCR en el procesador sugiere que parte del pipeline de datos o del preprocesamiento en inferencia incorpora texto extraído de imágenes, pero es una inferencia a partir del código de ejemplo y no un dato confirmado por el autor.

## Capacidades

- Procesamiento conjunto de imagen y texto: el pipeline declarado es image-text-to-text, con soporte de activos de imagen en base64 a través del procesador.
- Respuesta a preguntas estructuradas sobre imágenes: el payload de ejemplo define preguntas con tipo (`"noul"`) e instrucciones en lenguaje natural, y el modelo devuelve un diccionario de probabilidades por opción.
- Extracción y verificación de contenido documental: el ejemplo pregunta si una imagen contiene la palabra "Invoice", lo que encaja en tareas de comprobación y clasificación de documentos.
- Integración con OCR: el procesador puede cargar un detector y un reconocedor de PaddleOCR (`PP-OCRv5_mobile_det`, `en_PP-OCRv5_mobile_rec`) y pasarlos al modelo mediante `ocr=`.
- Salida probabilística por opciones: la inferencia devuelve `result.probabilities`, lo que permite umbralizar y usar el modelo como clasificador o verificador, no solo como generador.
- Soporte de conversación: la tarea `conversational` está declarada en los tags del repositorio.
- Capacidades de tool calling, agentes, matemáticas, código o modo de razonamiento explícito: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles; el reconocedor OCR de ejemplo es específicamente en inglés (`en_PP-OCRv5_mobile_rec`).

## Casos de uso

- Verificación de documentos financieros: comprobar automáticamente si una factura, albarán o recibo contiene campos o palabras clave concretas, usando el modelo como clasificador probabilístico sobre la imagen y el OCR cargado en el procesador.
- Extracción de campos en formularios escaneados: combinar el detector y reconocedor de PaddleOCR con las preguntas estructuradas del payload para responder consultas del tipo "¿aparece el número de pedido?" o "¿cuál es la fecha de emisión?", aprovechando la salida por opciones.
- Moderación o filtrado de imágenes con criterios textuales: plantear preguntas binarias o de opción múltiple sobre el contenido visual y usar las probabilidades devueltas para decidir si una imagen pasa un filtro.
- Automatización de back office con documentos: procesar lotes de imágenes en un pipeline por GPU, ya que el modelo se ejecuta en bfloat16 sobre CUDA y admite `torch.inference_mode()` para inferencia por lotes sin gradientes.
- Asistencia a personas con discapacidad visual: responder preguntas concretas sobre el contenido de una fotografía (presencia de texto, objetos o etiquetas) con una respuesta probabilística calibrable.
- Enriquecimiento de bases de datos documentales: clasificar imágenes de archivo según criterios definidos en lenguaje natural y almacenar las probabilidades como señal de confianza para revisión humana posterior.
- Prototipado de sistemas de inspección visual: usar el modelo como componente de verificación en flujos donde se necesita una respuesta Sí/No con score, en lugar de una generación de texto libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 55-56 GB solo para pesos (27,78 mil millones de parámetros × 2 bytes), más memoria para activaciones, caché y el pipeline OCR. Se requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) para operar con holgura en bfloat16.
- Cuantización: no se publican pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio; habría que generarlos a partir de los safetensors. En 8 bits los pesos ocuparían unos 28 GB y en 4 bits unos 14 GB, pero son estimaciones teóricas, no cifras oficiales.
- GPU de consumo: no cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090) en bfloat16 sin cuantización agresiva ni offloading; con cuantización a 4 bits podría ser viable en una RTX 4090 de 24 GB, aunque no está validado por el autor.
- Despliegue: el ejemplo oficial usa `transformers==5.19.0` con `AutoModel` y `AutoProcessor`, `trust_remote_code=True`, `dtype=torch.bfloat16` y `attn_implementation="sdpa"`. Requiere `causal-conv1d==1.7.0` y `flash-linear-attention>=0.6.0`, lo que condiciona el soporte en motores alternativos como vLLM, llama.cpp, Ollama o TGI, para los que no hay instrucciones ni confirmación de compatibilidad.
- OCR: el pipeline de ejemplo descarga los modelos de PaddleOCR desde Hugging Face y los carga en el mismo dispositivo (`device="cuda:0"`), por lo que hay que sumar su huella de memoria (modelos "mobile", relativamente pequeños).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparación cuantitativa fiable con alternativas de la misma categoría. A continuación se indican únicamente los datos conocidos de este modelo frente a referencias genéricas de la familia Qwen-VL, marcando como no disponible lo que no se puede contrastar.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Piccolo-27B-VL-1124 | 27,78 B | no disponible | Apache 2.0 | safetensors | Arquitectura Qwen3_5ForConditionalGeneration, OCR integrado, código remoto |
| Alternativas Qwen-VL de tamano similar | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos verificables en la información disponible |
| Otros modelos image-text-to-text de ~27B | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos verificables en la información disponible |

## Limitaciones y advertencias

- Requiere `trust_remote_code=True`: la carga del modelo ejecuta código del repositorio, lo que implica un riesgo de seguridad y obliga a auditar el código antes de usarlo en producción.
- Dependencias muy específicas y recientes: `transformers==5.19.0`, `torch>=2.11`, `causal-conv1d==1.7.0` y `flash-linear-attention>=0.6.0` pueden entrar en conflicto con otros entornos y limitan la portabilidad.
- Idiomas no documentados: no se especifica qué lenguas soporta el modelo; el OCR de ejemplo es solo en inglés, lo que sugiere un sesgo hacia contenidos en esa lengua.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de calibración de las probabilidades devueltas, por lo que no se puede asumir que los scores estén bien calibrados.
- Formato de uso poco convencional: el modelo se presenta con un esquema de preguntas tipadas y salida probabilística; no hay evidencia publicada de su comportamiento en generación libre o en conversaciones multi-turno largas.
- Sin benchmarks ni model card detallada: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones multimodales (MMMU, DocVQA, etc.), lo que impide validar su calidad frente a alternativas.
- Repositorio con muy poca tracción: 192 descargas y 0 likes en el momento de la consulta, sin documentación de mantenimiento ni versiones previas.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un modelo derivado de la familia Qwen conviene revisar las obligaciones de atribución y las condiciones de los pesos base si se redistribuye.
- Longitud de contexto desconocida: no se puede garantizar el manejo de documentos o conversaciones largas.
- El ejemplo de la model card referencia una ruta local `models/Piccolo-9B-VL` en lugar del checkpoint de 27B, lo que puede inducir a error al reproducir el código.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentscope-ai/Piccolo-27B-VL-1124
- Detector OCR de ejemplo: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_safetensors
- Reconocedor OCR de ejemplo: https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec_safetensors
- Paper, blog, repositorio o demo oficiales: no disponibles en la información proporcionada.
