# dronefreak/bdd100k-scenario-tiny_vit_21m_224

## Resumen

TinyViT-21M finetuneado sobre BDD100K Scenario Classification es un clasificador de imágenes de escenas de conducción desarrollado por el usuario dronefreak dentro del proyecto BDD100K-Toolkit. Resuelve una tarea de clasificación de 7 clases (calle urbana, autopista, zona residencial, aparcamiento, gasolinera, túnel y desconocido) derivada del campo `attributes.scene` de BDD100K, un conjunto de datos de referencia para conducción autónoma. El modelo parte del checkpoint preentrenado `timm/tiny_vit_21m_224.dist_in22k` y se ajusta de forma supervisada sobre el dataset `dronefreak/BDD100K-Scenario-Classification`.

La relevancia práctica del modelo reside en su relación entre coste computacional y rendimiento: con solo 20,6 millones de parámetros y pesos en safetensors de 0,2 GB, alcanza un 77,99 % de top-1 accuracy y un macro F1 de 62,52 % en el split de test de 10 000 imágenes. Es especialmente útil como componente ligero de percepción contextual en pipelines de conducción autónoma, donde la clasificación de escena alimenta decisiones de planificación o selección de políticas de conducción.

La arquitectura subyacente, TinyViT, es un transformer jerárquico con atención ventaneada y destilación de un modelo mayor, diseñado para entornos con recursos limitados. La licencia Apache 2.0 y su integración nativa con `timm` facilitan su adopción tanto en investigación como en prototipos de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyViT (transformer jerárquico con atención ventaneada) |
| Parametros totales | 20.643.943 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clasificador de imagen, entrada 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal), best.pt (checkpoint de entrenamiento con pesos EMA) |

## Arquitectura y entrenamiento

TinyViT es un transformer de visión jerárquico que combina atención local ventaneada con atención global en etapas profundas, junto con un esquema de destilación desde un modelo profesor de mayor tamaño durante el preentrenamiento. El checkpoint base `tiny_vit_21m_224.dist_in22k` fue preentrenado con destilación sobre ImageNet-22k. Sobre esa base, el autor realiza un finetune supervisado para clasificación de escenas de conducción con 7 clases, usando el dataset derivado de BDD100K.

El entrenamiento se enmarca en BDD100K-Toolkit, una herramienta que estandariza la preparación de datos, el entrenamiento y la evaluación con las mismas métricas y splits. El checkpoint `best.pt` incluye pesos EMA y metadatos de entrenamiento. No se dispone en la información proporcionada de detalles sobre el número de épocas, composición exacta del dataset, técnicas de aumento de datos ni hiperparámetros de entrenamiento.

## Capacidades

- Clasificación de imágenes en 7 categorías de escena de conducción: calle urbana, autopista, zona residencial, aparcamiento, gasolinera, túnel y desconocido.
- Inferencia sobre imágenes RGB de 224x224 píxeles con normalización estándar definida en `config.json`.
- Integración nativa con `timm` mediante `timm.create_model("hf-hub:...", pretrained=True)`, incluyendo `label_names` y parámetros de preprocesado en la configuración.
- Exportación de probabilidades por clase mediante softmax para umbrales de confianza personalizados.
- No soporta tool calling, generación de texto, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un clasificador de visión.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Clasificación de escena en tiempo real para vehículos autónomos: el modelo etiqueta cada fotograma como autopista, urbano, residencial, etc., permitiendo conmutar políticas de conducción (por ejemplo, límites de velocidad o comportamiento en intersecciones) según el contexto detectado. Su tamaño de 20,6 M de parámetros permite ejecución en GPUs de borde.
- Enrutamiento contextual en sistemas ADAS: usar la predicción de escena para activar o desactivar funciones de asistencia (por ejemplo, asistencia de aparcamiento solo en clase "parking lot").
- Etiquetado automático y curado de datasets de conducción: predecir la escena de imágenes nuevas para preanotar grandes volúmenes antes de revisión humana, reduciendo el coste de anotación.
- Filtrado y segmentación de datasets por escena: clasificar corpus de imágenes de BDD100K o de cámaras de flota para construir subconjuntos equilibrados por tipo de vía.
- Componente de percepción en pipelines de investigación: integrarse como módulo ligero en arquitecturas de conducción autónoma que necesiten contexto de escena a bajo coste computacional.
- Monitorización de flotas y análisis de rutas: clasificar imágenes de dashcam para generar estadísticas de distribución de escenas por ruta o conductor.
- Prototipado rápido con `timm`: servir como baseline reproducible en experimentos de clasificación de escenas gracias a su API estándar y a la disponibilidad del checkpoint de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (10 000 imágenes) del dataset BDD100K Scenario Classification. No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 77,99 % |
| Top-5 accuracy | 99,96 % |
| Macro F1 | 62,52 % |
| Balanced accuracy | 66,21 % |
| Macro precision | 59,66 % |
| Macro recall | 66,21 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imagenes test |
|---|---|---|---|---|
| city street | 85,59 % | 80,30 % | 82,86 % | 6112 |
| gas stations | 57,14 % | 57,14 % | 57,14 % | 7 |
| highway | 73,91 % | 76,19 % | 75,03 % | 2499 |
| parking lot | 48,48 % | 65,31 % | 55,65 % | 49 |
| residential | 60,29 % | 72,94 % | 66,02 % | 1253 |
| tunnel | 71,88 % | 85,19 % | 77,97 % | 27 |
| unknown | 20,29 % | 26,42 % | 22,95 % | 53 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (20,6 M de parámetros, ~83 MB de pesos más activaciones para lotes pequeños); en FP16 alrededor de 50-100 MB.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1650, RTX 3050, RTX 4090, A100 o H100; también es viable en CPU para inferencia por lotes.
- Cabe holgadamente en cualquier GPU de consumo e incluso en dispositivos de borde (Jetson Nano, Raspberry Pi con aceleración).
- Opciones de despliegue: `timm` con PyTorch, exportación a ONNX, TorchScript o TensorRT para producción; también compatible con frameworks de serving como TorchServe.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU moderna, pero no se aportan cifras concretas.

## Comparativa con modelos similares

Comparativa con alternativas del mismo model zoo, todas evaluadas sobre el mismo split de test según el autor:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| EfficientViT-B3 | 79,32 % | 57,70 % | 53,59 % | 71,54 % |
| YOLO11n | 78,58 % | 49,47 % | 46,05 % | 60,98 % |
| MobileNetV4-Conv-Small | 78,20 % | 52,89 % | 48,69 % | 61,41 % |
| TinyViT-21M (este modelo) | 77,99 % | 62,52 % | 66,21 % | 59,66 % |
| ConvNeXt-Atto | 77,44 % | 61,06 % | 60,34 % | 67,92 % |
| ResNet-18 | 77,14 % | 47,29 % | no disponible | no disponible |

TinyViT-21M destaca por el mejor macro F1 (62,52 %) y el mejor balanced accuracy (66,21 %) del conjunto comparado, lo que indica un mejor comportamiento en clases minoritarias pese a no liderar el top-1. EfficientViT-B3 obtiene el mejor top-1 (79,32 %) pero con un macro F1 notablemente inferior (57,70 %). En parámetros, TinyViT-21M (20,6 M) es comparable a MobileNetV4-Conv-Small y ConvNeXt-Atto, y muy inferior a EfficientViT-B3.

## Limitaciones y advertencias

- El dataset presenta un fuerte desequilibrio de clases: "city street" concentra 6112 de las 10 000 imágenes de test, mientras que "gas stations" tiene 7, "tunnel" 27 y "parking lot" 49. Las métricas por clase en estas categorías minoritarias son poco fiables estadísticamente.
- La clase "unknown" obtiene un F1 de solo 22,95 %, lo que indica dificultad para identificar escenas ambiguas o fuera de distribución.
- El modelo es un clasificador cerrado de 7 clases; no detecta objetos, no segmenta y no genera descripciones. No debe usarse como sustituto de un sistema de percepción completo.
- Riesgo de alucinación en sentido figurado: al ser un clasificador, siempre asigna una de las 7 etiquetas con una probabilidad, incluso ante entradas fuera de distribución; es necesario aplicar umbrales de confianza o detección de OOD.
- La tarea es no oficial y derivada del campo `attributes.scene` de BDD100K; la definición de clases puede no coincidir con estándares industriales.
- Sesgos potenciales derivados de la distribución geográfica y de condiciones meteorológicas del dataset BDD100K (principalmente escenas diurnas y nocturnas de ciudades estadounidenses), lo que puede limitar la generalización a otras regiones.
- Licencia Apache 2.0 permite uso comercial, pero el dataset subyacente BDD100K tiene sus propias condiciones de uso que deben respetarse.
- No se han publicado resultados de benchmarks independientes; todas las cifras proceden del autor y están marcadas como no verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-scenario-tiny_vit_21m_224
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset BDD100K Scenario Classification: https://huggingface.co/datasets/dronefreak/BDD100K-Scenario-Classification
- Modelo base TinyViT-21M: https://huggingface.co/timm/tiny_vit_21m_224.dist_in22k
- Paper TinyViT (arXiv:2207.10666): https://arxiv.org/abs/2207.10666
- Paper BDD100K (arXiv:1805.04687): https://arxiv.org/abs/1805.04687
