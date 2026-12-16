# AFZALS/MobileViT

## Resumen

AFZALS/MobileViT es un modelo de clasificacion de imagenes publicado en Hugging Face por el usuario AFZALS. A pesar del nombre, el modelo no implementa la arquitectura MobileViT (vision transformer hibrida de Apple), sino que es un fine-tuning de `google/mobilenet_v2_1.0_224`, una red convolucional MobileNetV2 con factor de anchura 1.0 y resolucion de entrada de 224x224. El modelo se ha entrenado sobre un dataset de tipo `imagefolder` no especificado, con 10 epocas y un total de 12.670 pasos de entrenamiento.

El modelo tiene 2.268.232 parametros y se distribuye en formato safetensors compatible con la libreria `transformers` y con la pipeline `image-classification`. Su relevancia es limitada: se trata de un experimento de fine-tuning sin documentacion sobre el dataset, las clases objetivo ni el dominio de aplicacion, con cero descargas y cero likes en el momento de la consulta. Es util como ejemplo de pipeline de entrenamiento con `Trainer` de Hugging Face, pero no como modelo listo para produccion.

La ficha se basa unicamente en los metadatos del Hub y en la model card autogenerada, que contiene secciones sin completar ("More information needed").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN con bloques residuales invertidos y convoluciones separables en profundidad); no es MobileViT |
| Parametros totales | 2.268.232 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |
| Pipeline | image-classification |
| Modelo base | google/mobilenet_v2_1.0_224 |
| Dataset de entrenamiento | imagefolder (no especificado) |
| Tamano del repo | 0.0 GB (redondeado) |
| Libreria | transformers 5.24.1 |

## Arquitectura y entrenamiento

La arquitectura subyacente es MobileNetV2, una red neuronal convolucional disenada para inferencia eficiente en dispositivos moviles. Emplea bloques residuales invertidos con expansiones de 1x1, convoluciones separables en profundidad de 3x3 y proyecciones lineales de 1x1, con conexiones residuales entre bloques de igual dimension. El modelo base `google/mobilenet_v2_1.0_224` opera sobre imagenes de 224x224 píxeles con factor de anchura 1.0 (aproximadamente 3,5 millones de parametros en su version original de ImageNet; el fine-tuning aqui reporta 2.268.232 parametros en los pesos del Hub, lo que sugiere que la cabeza de clasificacion se ha reemplazado por una de menor dimension).

El entrenamiento se realizo con el `Trainer` de Hugging Face sobre un dataset `imagefolder` no documentado. Hiperparametros: learning rate 5e-5, batch size 16 (entrenamiento y evaluacion), semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-8, scheduler lineal, 10 epocas y 12.670 pasos totales. La perdida de validacion evoluciono de 0,9262 en la epoca 1 a 0,8168 en la epoca 10, con un pico de 1,0233 en la epoca 8, lo que indica un entrenamiento inestable en la fase final. No se documenta uso de RLHF, DPO ni tecnicas de aumento de datos.

## Capacidades

- Clasificacion de imagenes en clases definidas por el dataset `imagefolder` empleado en el fine-tuning (numero y nombres de clases no disponibles).
- Extraccion de caracteristicas visuales mediante el backbone convolucional MobileNetV2.
- Inferencia compatible con la pipeline `image-classification` de `transformers`.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (modelo de vision).
- No dispone de modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Prototipado rapido de clasificadores de imagen: el modelo sirve como punto de partida para fine-tuning adicional sobre un dataset propio, ya que su tamano reducido (2,27 M de parametros) permite iterar en minutos sobre una unica GPU consumer.
- Clasificacion en dispositivos con recursos limitados: MobileNetV2 esta disenado para inferencia en movil y edge, por lo que el modelo puede exportarse a ONNX o TFLite para su despliegue en Raspberry Pi, moviles o microcontroladores con NPU.
- Filtrado previo en pipelines de vision: como primera etapa de un sistema de vision mas complejo, el modelo puede descartar imagenes que no pertenecen a las clases de interes antes de pasar a un modelo mayor, reduciendo coste computacional.
- Educacion y formacion: el modelo sirve como ejemplo didactico de fine-tuning con `Trainer` de Hugging Face, mostrando el flujo completo desde `imagefolder` hasta la publicacion en el Hub.
- Experimentos de comparacion de arquitecturas: util como baseline CNN ligera frente a vision transformers (ViT, MobileViT real) en tareas de clasificacion con presupuesto computacional reducido.
- Validacion de pipelines de despliegue: por su tamano minimo, es adecuado para probar integraciones con servidores de inferencia (TorchServe, Triton, BentoML) antes de escalar a modelos mayores.
- No se recomienda su uso en produccion sin antes documentar el dataset, las clases y las metricas de evaluacion, actualmente ausentes.

## Benchmarks y rendimiento

El model-index declarado por el autor contiene una entrada `MobileViT` con la lista de resultados vacia (`results: []`). La unica metrica reportada en la model card es la perdida de validacion final:

| Metrica | Valor |
|---|---|
| Validation loss (epoca 10) | 0,8168 |
| Validation loss minima (epoca 9) | 0,7728 |
| Training loss (epoca 10) | 0,7584 |

No se han publicado resultados de benchmarks estandar (ImageNet top-1/top-5, precision, recall, F1) en la informacion disponible. No se dispone de datos comparativos con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 (2,27 M de parametros x 4 bytes ≈ 9 MB de pesos, mas activaciones y buffers de inferencia para lotes pequenos). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona en CPU sin problema. GPU dedicada no necesaria.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1050, RTX 3050, RTX 4090, etc.) y tambien en CPU y dispositivos edge.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), exportacion a ONNX, TorchScript o TFLite para edge; servidores de inferencia como TorchServe, Triton o BentoML.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por la arquitectura MobileNetV2 y el tamano reducido, se espera inferencia en milisegundos en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AFZALS/MobileViT (este modelo) | 2,27 M | Imagen 224x224 | Validation loss 0,8168 (dataset no especificado) | other | Hugging Face, 0 descargas |
| google/mobilenet_v2_1.0_224 | ~3,5 M | Imagen 224x224 | Preentrenado en ImageNet (metricas no incluidas aqui) | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| apple/mobilevit-xx-small | ~1,3 M | Imagen 224x224 | Preentrenado en ImageNet-1k | Apple Sample Code License | Hugging Face |
| google/vit-base-patch16-224 | ~86 M | Imagen 224x224 | Preentrenado en ImageNet-21k | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de clasificacion de imagen ligeros. El modelo aqui descrito no es directamente comparable con MobileViT de Apple porque, pese al nombre, usa MobileNetV2 como backbone. No hay datos de rendimiento del fine-tuning que permitan una comparacion cuantitativa justa.

## Limitaciones y advertencias

- El nombre del modelo induce a confusion: se llama MobileViT pero la arquitectura es MobileNetV2, no la vision transformer hibrida de Apple.
- La model card esta autogenerada e incompleta: las secciones "Model description", "Intended uses & limitations" y "Training and evaluation data" dicen "More information needed".
- Se desconoce el dataset de entrenamiento, el numero de clases, la distribucion de las mismas y el dominio de las imagenes. El modelo no es reutilizable fuera de ese dominio sin reentrenamiento.
- No se reportan metricas de evaluacion (precision, recall, F1, matriz de confusion), solo la perdida de validacion, insuficiente para valorar calidad.
- La perdida de validacion muestra un pico en la epoca 8 (1,0233) y luego baja, lo que sugiere inestabilidad en el entrenamiento y posible sobreajuste en las ultimas epocas.
- Licencia "other": no se especifican los terminos. Antes de cualquier uso comercial debe consultarse la licencia del modelo base (`google/mobilenet_v2_1.0_224`, Apache 2.0) y aclararse la del fine-tuning.
- Riesgo de sesgo: al desconocerse el dataset, no puede evaluarse el sesgo demografico ni de dominio.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir clasificaciones erroneas con alta confianza fuera de la distribucion de entrenamiento.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- No apto para produccion sin una evaluacion exhaustiva previa y sin documentar el dataset y las clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AFZALS/MobileViT
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
- Paper de MobileNetV2 (Sandler et al., 2018): https://arxiv.org/abs/1801.04381
- Paper de MobileViT (Mehta y Rastegari, 2021), por contexto del nombre: https://arxiv.org/abs/2110.02178
- Documentacion de la pipeline image-classification de transformers: https://huggingface.co/docs/transformers/tasks/image_classification
