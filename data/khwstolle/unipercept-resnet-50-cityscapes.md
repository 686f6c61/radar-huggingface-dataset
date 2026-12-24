# khwstolle/unipercept-resnet-50-cityscapes

## Resumen

Unipercept es un modelo de segmentacion panoptica basado en una backbone ResNet-50, publicado por el usuario khwstolle en Hugging Face y entrenado sobre el dataset Cityscapes. Resuelve la tarea de segmentacion panoptica de escenas urbanas, es decir, asigna simultaneamente etiquetas de clase a nivel de pixel (cosas como carretera, edificio o cielo) e instancias individuales de objetos contables (vehiculos, peatones, semaforos). Su relevancia practica radica en que la segmentacion panoptica de Cityscapes es un componente habitual en pipelines de conduccion autonoma, analisis de trafico urbano y sistemas de percepcion.

El modelo cuenta con 38.510.124 parametros y un tamano de repositorio de unos 0,2 GB, lo que lo situa en el rango de modelos de vision compactos y desplegables en GPUs de gama media o incluso consumer. Se distribuye en formato safetensors con libreria PyTorch y licencia MIT. La model card publicada es minima: unicamente describe el modelo como un segmentador panoptico entrenado en Cityscapes, sin detallar hiperparametros, receta de entrenamiento ni metricas.

Al tratarse de una publicacion reciente (creada en diciembre de 2026) con cero descargas y cero likes, no existe informacion adicional verificable sobre calidad, configuracion exacta de la cabeza de segmentacion ni resultados de evaluacion. Esta ficha se limita estrictamente a los datos disponibles en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone ResNet-50 (según el identificador del modelo); cabeza de segmentacion panoptica no disponible |
| Parametros totales | 38.510.124 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, pipeline image-segmentation) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible (modelo de imagen, sin texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

El identificador del modelo indica una backbone ResNet-50, una red convolucional residual clasica de 50 capas. El framework declarado es PyTorch y el pipeline es image-segmentation, con la etiqueta panoptic-segmentation. La arquitectura exacta de la cabeza de prediccion (por ejemplo, la rama semantica y la rama de instancias o un mecanismo tipo Panoptic FPN) no se especifica en la model card ni en los metadatos del Hub, por lo que no puede confirmarse.

El entrenamiento se realizo sobre Cityscapes, un dataset de imagen urbana con 5.000 imagenes anotadas finamente (2.975 de entrenamiento, 500 de validacion y 1.525 de test) y 20.000 imagenes con anotaciones gruesas, etiquetadas con clases de "cosas" e instancias de "objetos". No se dispone de informacion sobre numero de tokens, epocas, augmentacion, funciones de perdida, receta de RLHF/DPO (no aplica en vision) ni ninguna otra innovacion tecnica. Tampoco se indica si el modelo ha sido afinado desde un checkpoint previo de UniPercept o desde otra base.

## Capacidades

- Segmentacion panoptica de escenas urbanas: prediccion conjunta de mapas semanticos y de instancias sobre imagenes de Cityscapes.
- Salida a nivel de pixel con etiquetas por clase e instancia, adecuada para percepcion de entorno viario.
- Inferencia con PyTorch sobre imágenes en formato estándar (no se documenta el preprocesado exacto).
- Soporte de tool calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Capacidades especiales (thinking mode, vision de texto, audio): no documentadas.

## Casos de uso

- Percepcion para conduccion autonoma en prototipos: el modelo puede segmentar imagenes de camara frontal en clases como carretera, vehiculos, peatones y senalizacion, generando mapas panopticos utiles para modulos de planificacion. Su tamano (38,5 M de parametros) permite ejecucion en tiempo casi real en GPUs modestas.
- Analisis de trafico urbano a partir de camaras fijas: permite contar instancias de vehiculos y peatones y medir ocupacion de carriles por region, aprovechando la segmentacion de instancias de Cityscapes.
- Etiquetado semiautomatico de datasets: sirve como preanotador para generar mascaras semanticas e instancias que luego se revisan manualmente, reduciendo el coste de anotacion en proyectos de vision.
- Investigacion en segmentacion panoptica: punto de partida o baseline para comparar variantes de backbone, cabezas de prediccion o tecnicas de augmentacion sobre Cityscapes.
- Robotica movil en entornos urbanos simulados: segmentacion de obstaculos y superficies transitables en bancos de pruebas con estetica similar a Cityscapes.
- Moderacion o analisis de imagenes de via publica: deteccion de elementos sensibles (personas, vehiculos) para anonimizacion previa o estudios de movilidad, con la cautela de que el modelo solo esta entrenado en escenas Cityscapes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye PQ (panoptic quality), mIoU, AP de instancias ni ninguna otra metrica sobre el conjunto de validacion o test de Cityscapes.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: alrededor de 150-200 MB para pesos, mas overhead de activaciones; en FP16 aproximadamente la mitad de los pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia por lotes pequenos; GPUs de datacenter como A100 o H100 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU consumer: si, previsiblemente en GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090 y similares; no se documenta un requisito minimo oficial.
- Opciones de despliegue: PyTorch nativo (unica libreria declarada). No se documenta soporte para ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplica a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Backbone | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unipercept ResNet-50 Cityscapes (este modelo) | 38.510.124 | ResNet-50 | Imagen (resolucion no disponible) | MIT | Hugging Face, 0 descargas |
| Mask2Former (Swin-T Cityscapes) | No disponible en la informacion | Swin Transformer | Imagen | No disponible en la informacion | No disponible |
| Panoptic FPN (ResNet-50) | No disponible en la informacion | ResNet-50 | Imagen | No disponible en la informacion | No disponible |

No se dispone de datos de rendimiento ni de configuracion detallada de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la categoria y al backbone.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado exclusivamente en Cityscapes, con imagenes de ciudades alemanas y de paises vecinos en condiciones de iluminacion y meteorologia acotadas; su generalizacion a otras geografias, camaras o dominios es incierta.
- Riesgo de alucinacion: en segmentacion se traduce en falsos positivos de clases o instancias; al no haber metricas publicadas, no puede acotarse el nivel de error.
- Limitaciones de contexto o idioma: al ser un modelo de vision no aplica el contexto textual, pero la model card no documenta resolucion de entrada, normalizacion ni preprocesado, lo que complica la reproducibilidad.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con las obligaciones habituales de inclusion del aviso de copyright.
- Caveats para produccion: la publicacion tiene cero descargas, cero likes y una model card minima, sin evaluacion ni versionado de pesos documentado; no se recomienda su uso en produccion sin una validacion propia sobre datos del dominio objetivo.
- No se documenta la cabeza de segmentacion ni el checkpoint base, por lo que cargar los pesos puede requerir inferir la arquitectura desde el propio estado del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/khwstolle/unipercept-resnet-50-cityscapes
- Dataset Cityscapes (referencia): https://www.cityscapes-dataset.com/
