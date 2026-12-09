# dronefreak/bdd100k-weather-efficientvit_b2

## Resumen

EfficientViT-B2 finetuneado para clasificación meteorológica sobre BDD100K es un modelo de visión por computador desarrollado por el usuario dronefreak, orientado a la clasificación de condiciones atmosféricas en escenas de conducción. Se trata de un ajuste fino del checkpoint `timm/efficientvit_b2.r224_in1k`, un backbone EfficientViT de 21,8 millones de parámetros, sobre el dataset BDD100K Weather Classification, que deriva siete clases (clear, partly cloudy, overcast, rainy, snowy, foggy y unknown) a partir del campo `attributes.weather` de BDD100K.

El modelo resuelve una tarea concreta y acotada: dada una imagen de una escena de tráfico, predecir la condición meteorológica dominante. Es relevante para pipelines de conducción autónoma y análisis de vídeo de tráfico, donde la meteorología condiciona la fiabilidad de la percepción y la planificación. Su tamaño reducido (21,8 M de parámetros, repo de 0,2 GB) lo hace desplegable en hardware modesto.

Forma parte del ecosistema BDD100K-Toolkit, un conjunto de herramientas para preparar BDD100K, entrenar modelos y evaluarlos con las mismas métricas y particiones. La tarea es no oficial y sigue el dataset de Kaggle del mismo nombre. El modelo se publica bajo licencia Apache 2.0 y se distribuye en formato safetensors para timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (backbone EfficientViT-B2, variante de atención lineal) |
| Parametros totales | 21.814.183 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; admite cuantización estándar de PyTorch/timm no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint de entrenamiento `best.pt` también disponible) |

## Arquitectura y entrenamiento

El modelo parte de EfficientViT-B2, una arquitectura de visión que sustituye la atención softmax cuadrática por una atención lineal con un mecanismo de agregación local y global, lo que reduce el coste computacional manteniendo capacidad representacional. El backbone base fue preentrenado en ImageNet-1k a resolución 224 (`timm/efficientvit_b2.r224_in1k`) y posteriormente ajustado para clasificación de 7 clases meteorológicas.

El ajuste fino se realizó sobre el dataset BDD100K Weather Classification, derivado de las anotaciones de atributos de BDD100K. La model card menciona que el checkpoint de entrenamiento (`best.pt`) conserva pesos EMA y metadatos de entrenamiento, lo que sugiere el uso de media móvil exponencial de pesos durante el entrenamiento. No se detallan en la información disponible el número de épocas, la composición exacta del split de entrenamiento, la resolución de entrada usada en el finetune ni si hubo aumento de datos específico. Tampoco se documenta el uso de RLHF/DPO, algo no aplicable a un clasificador de imágenes.

## Capacidades

- Clasificación de imágenes en 7 clases meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.
- Predicción de probabilidades por clase mediante softmax sobre los logits del modelo.
- Integración nativa con timm: carga vía `timm.create_model("hf-hub:...")` con `pretrained_cfg` que incluye tamaño de entrada, media/desviación y nombres de etiquetas.
- Inferencia sobre imágenes RGB individuales a resolución 224x224 (según configuración del backbone).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador de visión puro.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Moderación y enrutado en pipelines de percepción para conducción autónoma: el modelo puede etiquetar cada frame con la condición meteorológica y activar o desactivar módulos de detección específicos (por ejemplo, reforzar la detección en lluvia o nieve) antes de pasarlo al detector de objetos.
- Análisis de vídeo de tráfico a gran escala: procesar grabaciones de cámaras de carretera para segmentar automáticamente periodos de lluvia, nieve o niebla y correlacionarlos con incidencias o cambios en el flujo vehicular.
- Filtrado y curación de datasets de conducción: etiquetar automáticamente imágenes de BDD100K u otros datasets de tráfico para balancear clases meteorológicas antes de entrenar modelos downstream.
- Monitorización de flotas y telemetría visual: clasificar frames enviados por vehículos para generar alertas meteorológicas por zona y hora, con bajo coste computacional gracias a sus 21,8 M de parámetros.
- Preprocesado en sistemas ADAS embebidos: al ser un modelo pequeño (repo de 0,2 GB), puede ejecutarse en GPUs de consumo o incluso en plataformas edge para adaptar la lógica de asistencia a la conducción según la meteorología.
- Investigación en robustez de percepción: usar el clasificador como etiquetador de condiciones para estudiar cómo degrada cada condición atmosférica el rendimiento de detectores y segmentadores.
- Clasificación de imágenes de escenas de tráfico en aplicaciones de mapas y navegación: enriquecer imágenes de Street View o similares con metadatos meteorológicos para análisis geoespacial.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` (10.000 imágenes) del dataset BDD100K Weather Classification. No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 83,46% |
| Top-5 accuracy | 99,84% |
| Macro F1 | 66,07% |
| Balanced accuracy | 65,04% |
| Macro precision | 67,54% |
| Macro recall | 65,04% |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imagenes test |
|---|---|---|---|---|
| clear | 90,98% | 92,82% | 91,89% | 5346 |
| foggy | 0,00% | 0,00% | 0,00% | 13 |
| overcast | 68,12% | 69,49% | 68,80% | 1239 |
| partly cloudy | 68,74% | 64,36% | 66,48% | 738 |
| rainy | 88,47% | 69,65% | 77,94% | 738 |
| snowy | 84,85% | 78,67% | 81,65% | 769 |
| unknown | 71,63% | 80,29% | 75,71% | 1157 |

Comparativa dentro del model zoo del autor (mismo split de test, ordenado por top-1):

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 83,90% | 68,65% | 67,15% | 74,81% |
| EfficientViT-B3 | 83,51% | 68,17% | 66,34% | 81,75% |
| EfficientViT-B2 (este) | 83,46% | 66,07% | 65,04% | 67,54% |
| EfficientFormerV2-L | 83,27% | 65,93% | 65,03% | 67,12% |
| RepViT-M1.5 | 83,19% | 67,78% | 65,71% | 81,56% |
| EfficientViT-L1 | 83,13% | 65,70% | 65,11% | 66,46% |
| RepViT-M2.3 | 83,02% | 65,46% | 64,33% | 67,02% |
| ConvNeXt-Atto | 83,00% | 67,44% | 65,25% | 81,38% |
| EfficientFormerV2-S2 | 82,90% | 65,50% | 64,68% | 66,98% |

## Requisitos de hardware

- VRAM para inferencia: muy baja. Con 21,8 M de parámetros en FP32, los pesos ocupan aproximadamente 87 MB; en FP16 unos 44 MB. La activación para un lote pequeño a 224x224 añade poco, por lo que menos de 1 GB de VRAM es suficiente en la práctica.
- GPU recomendadas: cualquier GPU moderna sirve. Para alto throughput, A100, H100, L40S o RTX 4090. Para despliegue en edge, RTX 3050, Jetson Orin o incluso CPU.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU y CPU para inferencia por lotes moderados.
- Opciones de despliegue: timm + PyTorch directamente, exportación a ONNX o TensorRT para producción, TorchScript. No se documentan integraciones específicas con vLLM, TGI o llama.cpp (no aplicables a un clasificador de visión).
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una latencia de milisegundos por imagen en GPU moderna, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Top-1 (BDD100K Weather) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientViT-B2 (este) | 21,8 M | Clasificación meteorológica | 83,46% | Apache 2.0 | Hugging Face (timm) |
| TinyViT-21M (finetune del autor) | ~21 M | Clasificación meteorológica | 83,90% | no disponible | Hugging Face (repo del autor) |
| EfficientViT-B3 (finetune del autor) | no disponible | Clasificación meteorológica | 83,51% | no disponible | Hugging Face (repo del autor) |
| EfficientFormerV2-L (finetune del autor) | no disponible | Clasificación meteorológica | 83,27% | no disponible | Hugging Face (repo del autor) |

Las alternativas comparadas pertenecen al mismo model zoo del autor y comparten split de evaluación, por lo que la comparación es directa. TinyViT-21M supera ligeramente en top-1 y macro F1, mientras que EfficientViT-B3 obtiene mejor macro precisión (81,75% frente a 67,54%). No se dispone de comparación con clasificadores meteorológicos externos en la información proporcionada.

## Limitaciones y advertencias

- La clase `foggy` no se clasifica correctamente en ningún caso del test (13 imágenes, F1 = 0,00%). El autor recomienda tratarla como no soportada.
- El macro F1 (66,07%) es notablemente inferior al top-1 (83,46%) debido al fuerte desbalance de clases: `clear` concentra 5346 de las 10.000 imágenes de test y alcanza F1 de 91,89%, mientras que clases minoritarias como `partly cloudy` u `overcast` rondan el 66-69%.
- Riesgo de confusión entre condiciones visualmente próximas (overcast frente a partly cloudy, o rainy frente a unknown), como reflejan las precisiones y recalls por clase.
- El modelo está entrenado específicamente en escenas de conducción de BDD100K; su generalización a otras cámaras, dominios o condiciones de iluminación no está documentada.
- Las métricas son declaradas por el autor y no han sido verificadas de forma independiente (`verified: false` en el model-index).
- No se documentan sesgos demográficos o geográficos, pero al derivar de BDD100K hereda la distribución de dicho dataset (principalmente escenas urbanas y de carretera de determinadas regiones).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de uso del dataset BDD100K original, cuyos términos pueden imponer restricciones adicionales sobre los datos de entrenamiento.
- El modelo es un clasificador de imágenes: no genera texto, no razona y no debe emplearse para tareas fuera de la clasificación meteorológica de escenas de tráfico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-efficientvit_b2
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación meteorológica: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Modelo base en timm: https://huggingface.co/timm/efficientvit_b2.r224_in1k
- Paper de EfficientViT (arXiv:2205.14756): https://arxiv.org/abs/2205.14756
- Paper de BDD100K (arXiv:1805.04687): https://arxiv.org/abs/1805.04687
