# mobilint/LeViT_128S

## Resumen

LeViT_128S es un modelo de clasificación de imágenes publicado por Mobilint en Hugging Face, derivado del modelo timm/levit_128s.fb_dist_in1k mediante cuantización. No es un modelo de lenguaje: es una red neuronal convolucional y de atención híbrida diseñada por Facebook AI (Meta) para clasificación de imágenes de alta eficiencia, y Mobilint distribuye aquí una versión compilada y cuantizada en su formato propietario MXQv7 para su plataforma de aceleración Aries-RB.

El modelo original LeViT (Vision Transformer in Convolutional Neural Network) combina capas convolucionales para extracción temprana de características con bloques de atención tipo transformer, consiguiendo un rendimiento competitivo en ImageNet con un coste computacional muy reducido. La variante 128S corresponde a la configuración más pequeña de la familia, con aproximadamente 9,2 millones de parámetros en su versión original.

La relevancia de esta ficha radica en que Mobilint proporciona una versión cuantizada y verificada (release check 1.5.1) con una precisión top-1 del 75,926 % en ImageNet (50.000 muestras), lo que representa una retención del 99,2 % respecto al modelo original. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB, lo que sugiere que los pesos pueden no estar completamente disponibles o que el repo está vacío o pendiente de publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LeViT (híbrida convolucional + atención, Vision Transformer) |
| Parametros totales | No disponible en la información proporcionada (aprox. 9,2 M en el modelo base timm/levit_128s) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | MXQv7 (formato propietario de Mobilint); el modelo base es de precisión completa |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint); el modelo base en timm usa safetensors/PyTorch |

## Arquitectura y entrenamiento

LeViT_128S es una red híbrida que combina convoluciones y mecanismos de atención. Las primeras capas emplean convoluciones para reducir la resolución espacial de la imagen de entrada de forma eficiente, y las etapas posteriores aplican bloques de atención multi-cabeza con proyecciones lineales para capturar dependencias globales. Esta combinación permite obtener una precisión cercana a la de Vision Transformers más grandes con una fracción del coste computacional.

El modelo base timm/levit_128s.fb_dist_in1k fue entrenado por Facebook AI (Meta) con destilación de un modelo profesor (dist_in1k indica destilación en ImageNet-1k) y posteriormente publicado en la librería timm. La versión de Mobilint es una cuantización y compilación de ese modelo al formato MXQv7 para su plataforma Aries-RB, con modos de ejecución soportados: single, multi, global4 y global8. No se dispone de detalles sobre el proceso de cuantización, el número de tokens de entrenamiento ni la composición del dataset más allá de ImageNet-1k.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet.
- Inferencia eficiente en hardware de borde gracias a la cuantización MXQv7.
- Soporte de múltiples modos de ejecución (single, multi, global4, global8) en la plataforma Aries-RB.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión generativa, tool calling, agentes ni multilingüismo.
- No es un modelo de lenguaje ni un modelo multimodal generativo; su única función es la clasificación de imágenes.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde: el modelo cuantizado en MXQv7 está pensado para ejecutarse en la plataforma Aries-RB de Mobilint, lo que permite desplegar clasificación de imágenes en hardware de bajo consumo.
- Filtrado y moderación de contenido visual: con una precisión top-1 del 75,9 % en ImageNet, puede utilizarse como clasificador rápido para etiquetar imágenes en pipelines de moderación o catalogación.
- Indexación y búsqueda visual: como extractor de características o clasificador previo en sistemas de búsqueda de imágenes por categoría.
- Automatización de inventario y control de calidad: clasificación de productos o defectos en líneas de producción con latencia baja gracias al reducido tamaño del modelo.
- Prototipado rápido en investigación de visión: al ser un modelo pequeño y con licencia Apache-2.0, es adecuado para experimentos de destilación, cuantización o comparación de arquitecturas híbridas.
- Integración en pipelines de visión con timm: el modelo base timm/levit_128s.fb_dist_in1k puede usarse directamente en PyTorch/timm para tareas de clasificación y como backbone para fine-tuning en datasets propios.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ImageNet top-1 accuracy | 0,75926 (75,926 %) | 50.000 muestras, release check 1.5.1, run 20261205T101936Z-1f24ed3c |
| Retención top-1 respecto al modelo base | 99,1978 % | Calculado por Mobilint |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El archivo MXQv7 ocupa 12.192.778 bytes (aproximadamente 11,6 MiB), lo que sugiere un modelo muy ligero.
- GPU recomendadas: no disponible. El modelo está compilado para la plataforma Aries-RB de Mobilint, no para GPU convencionales.
- Cabe en GPU consumer: no disponible; el formato MXQv7 es propietario y no se ejecuta en GPU estándar sin herramientas de conversión.
- Opciones de despliegue: plataforma Aries-RB de Mobilint (modos single, multi, global4, global8). El modelo base timm/levit_128s.fb_dist_in1k puede ejecutarse en PyTorch/timm en CPU o GPU.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ImageNet top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LeViT_128S (Mobilint, MXQv7) | No disponible (base aprox. 9,2 M) | No aplica | 75,926 % | Apache-2.0 | Hugging Face (mobilint/LeViT_128S) |
| timm/levit_128s.fb_dist_in1k | Aprox. 9,2 M | No aplica | No disponible en la información | Apache-2.0 | timm / Hugging Face |
| Otras variantes LeViT (128, 256, 384) | Mayores | No aplica | No disponible en la información | Apache-2.0 | timm |

No se dispone de datos suficientes para comparar con alternativas como DeiT-Tiny o MobileViT en la información proporcionada.

## Limitaciones y advertencias

- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo es de 0,0 GB, lo que indica que los pesos pueden no estar disponibles o que el repositorio está incompleto.
- El formato MXQv7 es propietario de Mobilint y solo es ejecutable en su plataforma Aries-RB; no es portable a GPU convencionales sin herramientas de conversión.
- La precisión top-1 del 75,926 % es inferior a la de modelos de visión más grandes; no es adecuado para tareas que requieran precisión de estado del arte.
- Riesgo de sesgos heredados del dataset ImageNet-1k (sesgos de clase, geográficos y demográficos).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento ni multilingüismo.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia del formato propietario MXQv7 y de la plataforma Aries-RB puede limitar la portabilidad en producción.
- No se dispone de información sobre el proceso de cuantización ni sobre posibles degradaciones en dominios fuera de ImageNet.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/LeViT_128S
- Repositorio de archivo de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/image_classification/LeViT_128S
- Modelo base en timm: https://github.com/huggingface/pytorch-image-models
- Modelo base en Hugging Face: https://huggingface.co/timm/levit_128s.fb_dist_in1k
