# matoaka/siglip2-so400m-vision-int8-ov

## Resumen

`matoaka/siglip2-so400m-vision-int8-ov` es la torre de visión del modelo SigLIP2 SO400M de Google, convertida a OpenVINO con pesos cuantizados a INT8. SigLIP2 es una familia de modelos de visión-lenguaje desarrollados por Google que aprenden representaciones conjuntas de imagen y texto mediante una función de pérdida sigmoidea, lo que evita la normalización softmax del contraste clásico y permite entrenar con mayor eficiencia y calidad. Este repositorio contiene únicamente el codificador de imágenes, que transforma una fotografía RGB de 384 x 384 píxeles en un vector de características de 1152 dimensiones.

La relevancia de esta conversión reside en que permite ejecutar la torre visual en hardware Intel (CPU o GPU Arc) mediante OpenVINO, con una fidelidad numérica muy alta respecto al modelo original en PyTorch f32: el coseno mínimo medido sobre ocho fotografías es de 0,99953 en GPU Arc y 0,99954 en CPU. Está pensada para integrarse en pipelines de búsqueda multimodal, clasificación zero-shot, recuperación de imágenes o sistemas de embedding visual donde el despliegue en dispositivos Intel sea un requisito.

El modelo se publica bajo licencia Apache 2.0 y el repositorio ocupa aproximadamente 0,4 GB. La torre de texto correspondiente está en otro repositorio del mismo autor (`matoaka/siglip2-so400m-text-int8-ov`), de modo que ambas piezas deben combinarse para construir un sistema completo de alineamiento imagen-texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) de SigLIP2, patch 16, resolución 384 |
| Parametros totales | No disponible en la model card (corresponde a la torre de visión de SigLIP2 SO400M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen fija 384 x 384) |
| Tipos de cuantizacion | INT8 asimétrica sin datos (NNCF 3.4.0 `compress_weights`, INT8_ASYM, data-free) |
| Idiomas soportados | No aplica (codificador de imágenes; los idiomas dependen de la torre de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (INT8) |

## Arquitectura y entrenamiento

La torre de visión sigue la arquitectura de SigLIP2 SO400M con parches de 16 x 16 píxeles y resolución de entrada de 384 x 384. SigLIP2, presentado por Google, sustituye la pérdida de contraste con softmax por una pérdida sigmoidea independiente por par imagen-texto, lo que mejora el entrenamiento a gran escala y la transferencia a tareas de recuperación y clasificación. El modelo base fue entrenado con datos de imagen y texto a gran escala, aunque la model card de esta conversión no detalla el número de tokens, la composición del dataset ni si hubo etapas de ajuste con RLHF o DPO.

La conversión a OpenVINO se realizó con NNCF 3.4.0 aplicando `compress_weights` en modo INT8 asimétrico y sin calibración con datos (`data-free`). La entrada esperada es un tensor `[batch, 3, 384, 384]` en f32 RGB: la imagen debe redimensionarse a 384 x 384 con el filtro bicúbico de Pillow sin mantener la relación de aspecto, y después escalarse al rango -1 a 1. La salida es un vector `[batch, 1152]` sin normalizar. Un detalle técnico importante es que debe fijarse `DYNAMIC_QUANTIZATION_GROUP_SIZE` a 0; con el valor por defecto de OpenVINO en CPU, el coseno mínimo cae a 0,9979.

## Capacidades

- Extracción de características visuales: genera embeddings de 1152 dimensiones a partir de imágenes RGB de 384 x 384.
- Búsqueda y recuperación multimodal: al combinarse con la torre de texto de SigLIP2, permite alinear imágenes y descripciones textuales en un espacio común.
- Clasificación zero-shot de imágenes: comparando el embedding de la imagen con embeddings de etiquetas textuales.
- Detección y segmentación guiada por texto: el modelo base SigLIP2 se ha utilizado como componente en pipelines de grounding y segmentación abierta.
- Ejecución en hardware Intel: optimizado para CPU y GPU Arc mediante OpenVINO.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso por sí solo; esas capacidades dependen de la torre de texto y de un modelo de lenguaje adicional.
- Capacidades multilingües: no disponibles en esta torre; dependen del codificador de texto emparejado.

## Casos de uso

- Búsqueda de imágenes por texto en catálogos internos: indexar los embeddings de 1152 dimensiones de todas las imágenes de un catálogo y consultar con el embedding de una descripción textual generada por la torre de texto, usando similitud coseno para recuperar las más relevantes.
- Clasificación zero-shot en producción: etiquetar imágenes sin entrenamiento específico comparando el embedding visual con los embeddings de las etiquetas candidatas, útil cuando el catálogo de clases cambia con frecuencia.
- Moderación de contenido visual: calcular embeddings de imágenes subidas por usuarios y compararlos con prototipos de contenido no permitido para filtrar antes de la revisión humana.
- Deduplicación y agrupación de imágenes: detectar imágenes duplicadas o casi idénticas en grandes repositorios mediante la distancia entre embeddings, con umbrales ajustables según el coseno.
- Sistemas de recomendación visual: representar productos o contenidos en un espacio vectorial y recomendar elementos similares a partir de la imagen consultada, sin necesidad de metadatos estructurados.
- Despliegue en dispositivos Intel sin GPU dedicada: ejecutar la extracción de características en CPU con OpenVINO INT8, con una fidelidad respecto al modelo original superior a 0,9995 de coseno, adecuado para entornos edge o servidores sin aceleradores NVIDIA.
- Integración en pipelines de visión abierta: usar los embeddings como entrada para cabezales de detección o segmentación guiados por texto en aplicaciones de análisis de documentos o inspección industrial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de fidelidad de la cuantización: coseno mínimo de 0,99953 en GPU Intel Arc y 0,99954 en CPU frente a PyTorch f32, medido sobre ocho fotografías CC0.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,4 GB en INT8; la huella en memoria durante la inferencia es del orden de unos cientos de megabytes, aunque no se proporciona una cifra exacta.
- GPU recomendadas: GPU Intel Arc (se reporta coseno de 0,99953) y CPU Intel como alternativa principal; no se documenta soporte para GPU NVIDIA en esta conversión.
- Cabe en GPU consumer: sí, en cualquier GPU Intel Arc; en GPUs NVIDIA requeriría reconvertir el modelo a otro runtime, ya que los pesos están en formato OpenVINO IR.
- Opciones de despliegue: OpenVINO Runtime (Python, C++), con la librería `openvino` y el modelo en formato IR; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a este tipo de codificador visual.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| matoaka/siglip2-so400m-vision-int8-ov | Torre de visión de SigLIP2 SO400M (cifra exacta no disponible) | Imagen 384 x 384, salida 1152 dims | Coseno 0,99953-0,99954 frente a f32 | Apache 2.0 | Hugging Face, formato OpenVINO IR |
| google/siglip2-so400m-patch16-384 | Torre de visión de SigLIP2 SO400M | Imagen 384 x 384 | Modelo de referencia en PyTorch f32 | Apache 2.0 | Hugging Face, safetensors |
| matoaka/siglip2-so400m-text-int8-ov | Torre de texto de SigLIP2 SO400M | Texto | No disponible | Apache 2.0 | Hugging Face, OpenVINO IR |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de benchmarks frente a otros codificadores visuales como CLIP o SigLIP original. La diferencia clave entre esta conversión y el modelo de Google es el formato y la cuantización: OpenVINO INT8 para hardware Intel frente a PyTorch f32 para uso general.

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de SigLIP2 entrenado con datos web a gran escala, puede heredar sesgos de representación demográficos y culturales; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinación: no aplica directamente a un codificador visual, pero los sistemas que lo combinen con modelos generativos deben validar las salidas textuales.
- Limitaciones de contexto o idioma: la entrada es una imagen fija de 384 x 384; no se soportan resoluciones variables ni imágenes de mayor tamaño sin redimensionado previo. El soporte multilingüe depende de la torre de texto emparejada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; debe conservarse el aviso de licencia.
- Caveat importante para producción: es obligatorio fijar `DYNAMIC_QUANTIZATION_GROUP_SIZE` a 0; con el valor por defecto en CPU el coseno mínimo baja a 0,9979, lo que degrada la calidad de los embeddings.
- La salida no está normalizada; cualquier comparación por similitud coseno debe normalizar los vectores antes de calcular distancias.
- El preprocesado debe seguir exactamente el especificado (redimensionado bicúbico a 384 x 384 sin mantener aspecto y escalado a -1..1); desviarse de este procedimiento degrada la fidelidad.
- El repositorio contiene solo la torre de visión; para tareas imagen-texto es necesario descargar también la torre de texto correspondiente.
- No se documenta soporte para GPU NVIDIA ni para runtimes distintos de OpenVINO.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/matoaka/siglip2-so400m-vision-int8-ov
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-384
- Torre de texto emparejada: https://huggingface.co/matoaka/siglip2-so400m-text-int8-ov
- OpenVINO: https://docs.openvino.ai
- NNCF: https://github.com/openvinotoolkit/nncf
