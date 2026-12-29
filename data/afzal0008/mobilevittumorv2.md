# AFZAL0008/MobileViTTumorV2

## Resumen

MobileViTTumorV2 es un modelo de clasificacion de imagenes publicado por el usuario AFZAL0008 en el Hub de Hugging Face. Se trata de un fine-tuning de AFZAL0008/MobileViTLesion, que a su vez parte de la arquitectura MobileNet V2 (segun el tag `mobilenet_v2`), orientado a una tarea de clasificacion binaria o multiclase de imagenes tipo tumor, a partir de un dataset en formato `imagefolder`.

El modelo tiene 2.260.546 parametros (aproximadamente 2,26 M), una cifra muy reducida que lo situa en la categoria de modelos de vision ligeros pensados para inferencia en entornos con recursos limitados, como dispositivos moviles o CPU. El entrenamiento se realizo con el `Trainer` de Transformers durante 10 epocas, con un learning rate de 5e-5, batch size de 16 y optimizador AdamW fused, alcanzando una loss de evaluacion de 0,0444.

Su relevancia es limitada pero concreta: se trata de un checkpoint experimental de bajo coste computacional para clasificacion de imagenes medicas o histopatologicas, si bien la documentacion del autor es practicamente inexistente (la model card contiene multiples secciones marcadas como "More information needed") y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNet V2 (tag `mobilenet_v2`; el nombre sugiere MobileViT, pero no hay confirmacion en la model card) |
| Parametros totales | 2.260.546 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por clasificacion de imagen) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en safetensors, por lo que admite cuantizacion post-entrenamiento a FP16/BF16/INT8 con herramientas estandar |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se distingue como una red convolucional ligera orientada a clasificacion de imagenes. El tag del Hub indica `mobilenet_v2`, mientras que el nombre del modelo base (`MobileViTLesion`) sugiere un posible uso de MobileViT, una variante hibrida que combina convoluciones con bloques de atencion. No obstante, la informacion disponible no permite confirmar cual de las dos arquitecturas se emplea realmente en los pesos. Con 2,26 M de parametros, la red es muy pequena incluso dentro de la familia MobileNet, lo que refuerza la hipotesis de una variante compacta para clasificacion de imagenes medicas.

El entrenamiento se llevo a cabo como fine-tuning del modelo AFZAL0008/MobileViTLesion sobre un dataset en formato `imagefolder`, del que no se proporciona tamano, composicion ni numero de clases. Se usaron 10 epocas, learning rate de 5e-5 con scheduler linear, batch size de 16 en entrenamiento y evaluacion, semilla 42 y optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8. La loss de validacion partio de 0,2691 en la epoca 1, alcanzo un minimo de 0,0328 en la epoca 8 y cerro en 0,0444 en la epoca 10, con oscilaciones notables entre epocas (por ejemplo, 0,1150 en la epoca 6 y 0,1438 en la epoca 7). No se menciona uso de RLHF, DPO ni tecnicas de aumento de datos.

## Capacidades

- Clasificacion de imagenes (pipeline `image-classification`).
- Inferencia compatible con la libreria Transformers mediante `AutoModelForImageClassification`.
- Uso como punto de partida para fine-tuning posterior sobre datasets en formato `imagefolder`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision-lenguaje.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica (modelo de vision).
- No se han documentado capacidades especiales adicionales como modo de pensamiento, audio o video.

## Casos de uso

- Clasificacion de imagenes histopatologicas en entornos de investigacion: el modelo puede integrarse en un pipeline de preprocesado para etiquetar parches de tejido en funcion de la presencia o ausencia de tumor, aprovechando su reducido tamano de 2,26 M de parametros.
- Prototipado rapido de sistemas de triaje visual: por su baja huella computacional, sirve para validar la viabilidad de un clasificador antes de invertir en modelos mayores o en datasets anotados de mayor calidad.
- Inferencia en dispositivos con recursos limitados: al tratarse de una arquitectura tipo MobileNet, puede ejecutarse en CPU o en GPU integradas sin requisitos de VRAM relevantes.
- Fine-tuning incremental sobre nuevos dominios: el checkpoint puede reentrenarse con el `Trainer` de Transformers en un dataset `imagefolder` propio, sirviendo como base ligera para clasificadores especificos.
- Educacion y demostraciones tecnicas: util como ejemplo reproducible de fine-tuning de un modelo de vision con hiperparametros documentados (learning rate, batch size, epocas, semilla).
- Baseline experimental en estudios comparativos: al estar publicado con su curva de loss de validacion, puede emplearse como referencia minima en comparaciones de tecnicas de regularizacion o aumento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado por el autor es la loss de evaluacion (0,0444) y la curva de perdida por epoca mostrada en la model card (minimo de 0,0328 en la epoca 8). No hay valores de accuracy, F1, AUC ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 para los 2,26 M de parametros, mas el coste de activaciones, que depende de la resolucion de entrada (no especificada).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, GPU integradas y cualquier GPU consumer (GTX 10xx, RTX 20xx/30xx/40xx) sin limitaciones de memoria.
- Cabe en cualquier GPU consumer y tambien en entornos sin GPU.
- Opciones de despliegue: Transformers (`pipeline("image-classification")`), exportacion a ONNX o TorchScript, y conversiones a TensorFlow Lite si se confirma la arquitectura MobileNet V2. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no estan disenados para modelos de vision de este tipo.
- Latencia y throughput: no disponibles; con 2,26 M de parametros seran muy bajos en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileViTTumorV2 (AFZAL0008) | 2.260.546 | imagen, resolucion no disponible | loss eval 0,0444; sin benchmarks | other | Hugging Face, 0 descargas |
| MobileNetV2 (Google, original) | ~3,5 M (alpha 1,0) | imagen, 224x224 tipico | ImageNet top-1 ~71-72 % | Apache 2.0 | Ampliamente disponible en timm, TF Hub |
| MobileViT (Apple, original) | 1,3 M - 5,6 M segun variante | imagen, 224-256 px | ImageNet top-1 73-78 % | MIT / licencias especificas | Disponible en repositorios oficiales y timm |
| AFZAL0008/MobileViTLesion (modelo base) | no disponible | imagen | no disponible | other | Hugging Face |

La comparativa debe tomarse con cautela: MobileViTTumorV2 es un fine-tuning especifico sobre un dataset privado o no documentado, por lo que no es directamente comparable con los modelos preentrenados en ImageNet. Los modelos originales MobileNetV2 y MobileViT cuentan con benchmarks publicos y licencias permisivas, mientras que MobileViTTumorV2 esta bajo licencia "other" sin condiciones detalladas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el dataset de entrenamiento no esta documentado, por lo que no puede evaluarse el equilibrio de clases ni la representatividad de las imagenes.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el riesgo de falsos positivos y falsos negativos en clasificacion medica es alto y no cuantificado.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); se desconoce la resolucion de entrada esperada y el numero de clases de salida.
- Restricciones de licencia: la licencia es "other" sin condiciones explicitas en la model card, lo que impide confirmar si se permite uso comercial o en entornos clinicos. Es necesario contactar con el autor antes de cualquier uso en produccion.
- Caveat critico para produccion: la model card esta generada automaticamente y contiene secciones sin completar ("More information needed"); no hay tarjeta de datos, ni descripcion del dataset, ni evaluacion por clase. El modelo no debe usarse en contextos clinicos reales sin validacion externa.
- La curva de validacion presenta oscilaciones importantes entre epocas (de 0,0328 a 0,1438), lo que sugiere inestabilidad en el entrenamiento y posible sobreajuste en el ultimo tramo.
- El modelo registra 0 descargas y 0 likes, sin evidencia de uso o revision por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AFZAL0008/MobileViTTumorV2
- Modelo base: https://huggingface.co/AFZAL0008/MobileViTLesion
- Repositorio oficial de MobileNetV2 (TensorFlow Models): https://github.com/tensorflow/models/tree/master/research/slim/nets/mobilenet
- Implementacion de referencia de MobileNetV2 en PyTorch (torchvision): https://github.com/pytorch/vision/blob/main/torchvision/models/mobilenetv2.py
- Paper MobileViT (Apple): https://arxiv.org/abs/2110.02178
- Repositorio oficial de MobileViT: https://github.com/apple/ml-cvnets
- Libreria timm, que incluye variantes MobileNet y MobileViT: https://github.com/huggingface/pytorch-image-models
