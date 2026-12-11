# fastforks/efficientvit-sam-l0-fp16

## Resumen

`fastforks/efficientvit-sam-l0-fp16` es una conversión de precisión reducida del modelo de segmentación promptable EfficientViT-SAM-L0, desarrollado originalmente por el MIT HAN Lab (Song Han). No se trata de un modelo nuevo ni reentrenado: es el checkpoint `efficientvit_sam_l0.pt` original al que se le han plegado las 36 capas BatchNorm en las capas precedentes y se ha convertido parcialmente a float16, sin ningún tipo de reentrenamiento ni ajuste fino. El autor de la conversión es el proyecto fastforks, no afiliado a los autores originales.

El modelo resuelve segmentación de imágenes guiada por prompts (puntos, cajas o máscaras), una tarea de visión por computador donde el usuario indica qué quiere segmentar y el modelo devuelve la máscara correspondiente. EfficientViT-SAM es conocido por ofrecer una alternativa mucho más eficiente computacionalmente que el SAM original de Meta, manteniendo una calidad razonable en tareas de segmentación interactiva.

La relevancia de esta ficha concreta es doble: por un lado documenta el modelo base de segmentación; por otro, ilustra una técnica de optimización práctica (plegado de BatchNorm más cuantización selectiva a fp16) que reduce el tamaño del checkpoint de 139,4 MB a 95,9 MB manteniendo la equivalencia numérica en los tensores que el runner calcula en float32. Es un artefacto pensado para el ecosistema de ejecución de fastforks, no para uso genérico con transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (vision transformer eficiente) con prompt encoder y mask decoder tipo SAM |
| Parametros totales | no disponible (checkpoint de 95,9 MB en fp16 parcial) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | float16 parcial (16 de 265 tensores en fp16, resto float32), BatchNorm plegado |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base EfficientViT-SAM-L0 emplea un backbone EfficientViT (una familia de vision transformers diseñada para eficiencia computacional, con atención lineal y bloques ligeros) como image encoder, combinado con un prompt encoder y un mask decoder de inspiración SAM. La variante L0 es la más pequeña de la familia. No se dispone en la información proporcionada de detalles sobre el número de parámetros totales, el volumen de datos de entrenamiento ni si se aplicaron técnicas de alineación como RLHF (no aplicables a segmentación).

La conversión de fastforks aplica dos transformaciones. Primero, el plegado de 36 capas BatchNorm en la convolución o capa lineal precedente, en float32, con la fórmula `w' = w * gamma / sqrt(var + eps)`, `b' = (b - mean) * gamma / sqrt(var + eps) + beta`, eliminando los tensores de BatchNorm del fichero final. Segundo, la conversión selectiva a float16: solo 16 de los 265 tensores en coma flotante pasan a fp16, mientras que se mantienen en float32 las estadísticas de normalización, embeddings de posición y token, tensores 0-d y 1-d, matrices que fp16 alteraría de forma notable (valores absolutos superiores a 65504 o error relativo mayor que 1e-3) y todos los tensores de las etapas del backbone, neck, mask decoder y prompt encoder que el runner de fastforks calcula en float32. La herramienta `fp16_autokeep.py` verifica que cada plegado deja los tensores bit-idénticos respecto al original antes de conservarlo.

## Capacidades

- Segmentación promptable de imágenes: genera máscaras a partir de puntos, cajas delimitadoras o máscaras de entrada.
- Segmentación interactiva multi-turno: permite refinar la máscara con prompts sucesivos.
- Segmentación automática de objetos (modo "everything") cuando el runner lo soporta.
- No dispone de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de modelos de lenguaje.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo thinking, visión general, audio ni otras modalidades.
- Capacidad especial: checkpoint optimizado para inferencia en fp16 parcial con equivalencia numérica verificada en los tensores críticos.

## Casos de uso

- Segmentación interactiva en herramientas de edición de imagen: el usuario hace clic sobre un objeto y el modelo devuelve la máscara; el tamaño reducido del checkpoint (95,9 MB) permite cargarlo en entornos con memoria limitada.
- Anotación semiautomática de datasets de visión: un anotador dibuja una caja y el modelo pregenera la máscara, acelerando el etiquetado de imágenes para entrenar otros modelos.
- Segmentación en aplicaciones móviles o de borde: al ser la variante L0 y estar en fp16 parcial, es viable en dispositivos con recursos moderados, siempre que se use el runner de fastforks.
- Preprocesado en pipelines de visión industrial: separar objetos de interés (piezas, defectos) en imágenes de inspección antes de un clasificador posterior.
- Investigación en eficiencia de modelos: sirve como referencia para estudiar el impacto del plegado de BatchNorm y la cuantización selectiva en la calidad de segmentación.
- Integración en flujos de segmentación médica o de teledetección donde se requiera un modelo ligero y de licencia permisiva (Apache-2.0) para uso comercial.
- Prototipado rápido de aplicaciones de recorte y edición: el formato safetensors y el tamaño contenido facilitan el despliegue en servidores modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 95,9 MB; con activaciones y overhead del runner, se estima un uso de memoria en el rango de cientos de MB a 1-2 GB, aunque no se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM; el modelo base está pensado para eficiencia, por lo que GPUs de gama media son suficientes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.), dado el tamaño reducido del checkpoint.
- Opciones de despliegue: el modelo está empaquetado para el runner de fastforks (`library_name: fastforks`); no se indica compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| efficientvit-sam-l0-fp16 (este) | no disponible (95,9 MB) | no aplica | Segmentación promptable | Apache-2.0 | Hugging Face (fastforks) |
| mit-han-lab/efficientvit-sam (L0 original) | no disponible (139,4 MB) | no aplica | Segmentación promptable | Apache-2.0 | Hugging Face (MIT HAN Lab) |
| SAM (Meta, variante ViT-B) | ~91 M (encoder) | no aplica | Segmentación promptable | Apache-2.0 | Repositorio oficial de Meta |
| MobileSAM | ~10 M (encoder) | no aplica | Segmentación promptable | Apache-2.0 | Hugging Face / GitHub |

La comparativa con SAM y MobileSAM se ofrece a título orientativo de categoría; no se dispone de datos de rendimiento comparativo en la información proporcionada. La ventaja de esta variante frente al L0 original es el menor tamaño del checkpoint (95,9 MB frente a 139,4 MB) con equivalencia numérica verificada en los tensores críticos.

## Limitaciones y advertencias

- Es una conversión, no un modelo reentrenado: hereda todas las limitaciones del EfficientViT-SAM-L0 original.
- La cuantización es parcial y selectiva; no debe asumirse que todo el modelo está en fp16. Los tensores en float32 deben procesarse como tales en el runner.
- El modelo está empaquetado para el runner de fastforks; no es directamente cargable con transformers ni con otras librerías estándar sin adaptación.
- No procesa lenguaje: no puede usarse para tareas de texto, razonamiento o agentes.
- Riesgo de máscaras imprecisas en objetos muy pequeños, oclusiones severas o imágenes de baja resolución, como es habitual en segmentación promptable.
- No se dispone de información sobre sesgos del dataset de entrenamiento original.
- Licencia Apache-2.0 permite uso comercial, pero el autor de la conversión no está afiliado a los autores originales; conviene citar ambos.
- El modelo se creó y actualizó en diciembre de 2026 según los metadatos; verificar la vigencia del runner de fastforks antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/efficientvit-sam-l0-fp16
- Modelo base original: https://huggingface.co/mit-han-lab/efficientvit-sam/tree/a2f0c5929196a13ef1ffc9338d3f9e482e1e0e68
- Repositorio fastforks: https://github.com/kleinicke/fastforks
- Herramienta de conversión fp16: https://github.com/kleinicke/fastforks/blob/2d336cac46fc4adf2f242c197ff615e1a09e6a71/tools/fp16_autokeep.py
