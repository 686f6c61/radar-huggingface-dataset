# agentscope-ai/Piccolo-2B-VL

## Resumen

Piccolo-2B-VL es un modelo de visión y lenguaje (VL) publicado por el equipo agentscope-ai bajo licencia Apache 2.0. Se distribuye como checkpoint de safetensors con la arquitectura `Qwen3_5ForConditionalGeneration` y una configuración de visión asociada, lo que indica que parte de la familia Qwen3.5 y añade una torre visual para procesar imágenes junto a texto. El modelo tiene 2.213.241.664 parámetros totales (aproximadamente 2,2 mil millones) según los pesos de safetensors, y ocupa 4,6 GB en el repositorio, lo que lo sitúa en la gama de modelos pequeños aptos para GPU de consumo.

Su rasgo diferenciador no es la generación de texto libre, sino una interfaz de extracción de características y respuesta a preguntas estructuradas sobre imágenes. La model card muestra un flujo en el que el procesador construye una petición con una imagen codificada en base64 y una lista de preguntas tipadas, y el modelo devuelve probabilidades por opción en lugar de texto generado. Esto lo orienta a tareas de verificación visual, clasificación y extracción documental con OCR integrado (detector y reconocedor PP-OCRv5).

Es relevante ahora por su tamaño reducido, su licencia permisiva y su diseño para integrarse en pipelines de agentes (el prefijo `agentscope-ai` sugiere el ecosistema AgentScope), donde se necesita un modelo visual ligero que responda de forma determinista y verificable en lugar de generar prosa larga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` con configuración de visión (tag `piccolo_qwen3_5_loop`) |
| Parametros totales | 2.213.241.664 (≈2,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard principal + `model-frozen-mtp.safetensors`, indexados por `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer decoder-only de la familia Qwen3.5 al que se acopla un encoder visual para tareas image-text-to-text. El tag `piccolo_qwen3_5_loop` y la presencia de un fichero `model-frozen-mtp.safetensors` sugieren el uso de multi-token prediction (MTP) con esa cabeza congelada, un mecanismo habitual para acelerar la decodificación o mejorar el entrenamiento. Las dependencias declaradas (`causal-conv1d==1.7.0`, `flash-linear-attention>=0.6.0`) apuntan a capas convolucionales causales y atención lineal en la torre visual o en partes del modelo, lo que encaja con arquitecturas híbridas que reducen el coste de atención en contexto largo o en imágenes de alta resolución.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La model card no documenta el proceso de entrenamiento más allá de la configuración incluida. El modelo incorpora un procesador con soporte OCR mediante PP-OCRv5 (detector `PP-OCRv5_mobile_det` y reconocedor `en_PP-OCRv5_mobile_rec`), lo que indica que el pipeline de inferencia puede combinar detección y reconocimiento de texto en imagen antes de la respuesta del modelo.

## Capacidades

- Respuesta a preguntas visuales estructuradas: recibe una imagen y una lista de preguntas tipadas (`type: noul` en el ejemplo) y devuelve probabilidades por opción en lugar de texto libre.
- Verificación de contenido en imagen: el ejemplo de la model card comprueba si una factura contiene la palabra "Invoice".
- Extracción de características (`feature-extraction`) además de image-text-to-text.
- Procesamiento de documentos con OCR integrado mediante PP-OCRv5, cargado a través del procesador.
- Conversación multimodal (`conversational` en los tags), con plantilla de chat incluida.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el diseño de peticiones estructuradas sugiere integración en pipelines de agentes.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, audio): no disponible.

## Casos de uso

- Verificación documental automatizada: el modelo responde preguntas booleanas o de opción múltiple sobre facturas, albaranes o formularios, devolviendo probabilidades que permiten fijar umbrales de confianza en lugar de depender de texto generado.
- Clasificación visual con confianza calibrada: al exponer `result.probabilities`, se puede integrar en sistemas de triaje donde cada decisión lleva una puntuación asociada, útil para moderación de imágenes o control de calidad.
- Extracción de campos en documentos con OCR: combinando el detector y reconocedor PP-OCRv5 con las preguntas tipadas, se pueden localizar y validar campos como importes, fechas o nombres en imágenes de recibos.
- Enrutamiento en agentes multimodales: un modelo de 2,2 B puede actuar como primer filtro que decide si una imagen requiere un modelo mayor o si basta con una respuesta local, reduciendo coste y latencia en pipelines multiagente.
- Automatización de back office: procesamiento por lotes de imágenes escaneadas para comprobar presencia de sellos, firmas o palabras clave, con despliegue en GPU de consumo por su tamaño reducido.
- Preprocesamiento en sistemas RAG multimodales: generar características o verificaciones sobre imágenes antes de indexarlas en una base vectorial, usando la salida de `feature-extraction`.
- Control de calidad en líneas de producción: inspección visual de etiquetas o embalajes donde se pregunta al modelo por la presencia de un texto o marca concreto y se actúa según la probabilidad devuelta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,2 B de parámetros, en bf16/fp16 se requieren aproximadamente 4,4 GB solo para pesos, más overhead de activaciones y del encoder visual; en la práctica, entre 6 y 10 GB según resolución de imagen y longitud de contexto.
- Cuantización: no se publican versiones GGUF ni cuantizadas; al ser safetensors, la cuantización requeriría conversión manual.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) sobran para el modelo en precisión completa; una RTX 4060 Ti de 16 GB o incluso 8 GB podría ser suficiente con cuidado en el tamaño de lote.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en bf16, y en 6 GB con cuantización.
- Opciones de despliegue: la model card usa `transformers==5.19.0` con `trust_remote_code=True` y `attn_implementation="sdpa"`; requiere `causal-conv1d` y `flash-linear-attention`, lo que limita la compatibilidad con llama.cpp u Ollama en su estado actual. vLLM o TGI no están documentados para esta arquitectura.
- Latencia y throughput: no disponible.
- Requisitos de software: Python 3.12 o superior, CUDA, torch>=2.11, torchvision, safetensors>=0.8, pydantic>=2.0, Pillow>=11.3.0, httpx>=0.27.0, jinja2>=3.1.0, opencv-python-headless, pyclipper.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Piccolo-2B-VL | 2,2 B | no disponible | Apache 2.0 | Interfaz de preguntas estructuradas con probabilidades; OCR PP-OCRv5 integrado |
| Qwen2.5-VL-3B | 3 B aprox. | 32k (según versión) | Apache 2.0 | Generación de texto libre multimodal, ampliamente soportado en vLLM |
| SmolVLM-2B | 2 B aprox. | 8k aprox. | Apache 2.0 | Modelo VL pequeño de Hugging Face, orientado a generación |
| PaliGemma-3B | 3 B aprox. | 8k aprox. | Gemma license | Modelo VL de Google con licencia no Apache |

Los datos de contexto de los modelos comparables son aproximados y deben verificarse en sus respectivas model cards; para Piccolo-2B-VL no se dispone de la longitud de contexto publicada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al no haber información sobre el dataset de entrenamiento, no es posible evaluar sesgos de género, raza o idioma.
- Riesgo de alucinación: el diseño de respuesta por probabilidades reduce la generación libre, pero las probabilidades pueden estar mal calibradas y no se han publicado métricas de fiabilidad.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles, lo que impide garantizar su comportamiento en documentos largos o en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo depende de `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar el código antes de desplegarlo en producción.
- Dependencias frágiles: requiere `transformers==5.19.0` (versión muy específica), `causal-conv1d==1.7.0` y `flash-linear-attention>=0.6.0`, lo que puede complicar la integración con stacks existentes y con herramientas de despliegue estándar.
- El ejemplo de la model card referencia `models/Piccolo-9B-VL`, un nombre distinto al del repositorio (2B), lo que sugiere que la documentación puede contener erratas o que existe una variante de 9 B no publicada en este repositorio.
- El OCR del ejemplo usa el reconocedor en inglés (`en_PP-OCRv5_mobile_rec`), por lo que la extracción de texto en castellano puede degradarse si no se sustituye por el modelo de reconocimiento adecuado.
- Repositorio con muy pocas descargas (176) y sin likes, lo que indica escasa validación por parte de la comunidad; no hay evidencia de terceros sobre su rendimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agentscope-ai/Piccolo-2B-VL
- Detector OCR PP-OCRv5 mobile: https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_safetensors
- Reconocedor OCR PP-OCRv5 mobile (inglés): https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec_safetensors
- Repositorio flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Repositorio causal-conv1d: https://github.com/Dao-AILab/causal-conv1d
- Paper y blog de la familia Qwen3.5: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
