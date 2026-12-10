# dronefreak/bdd100k-weather-efficientvit_b3

## Resumen

EfficientViT-B3 finetuneado para clasificación meteorológica de escenas de conducción es un modelo de visión por computador desarrollado por el usuario dronefreak, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un clasificador de imágenes que distingue entre siete categorías meteorológicas (clear, partly cloudy, overcast, rainy, snowy, foggy y unknown) a partir de imágenes de escenas de tráfico del dataset BDD100K. El modelo parte del checkpoint preentrenado `timm/efficientvit_b3.r224_in1k` y se ha ajustado fino sobre el dataset derivado `dronefreak/BDD100K-Weather-Classification`.

El modelo resuelve un problema concreto en el ámbito de la conducción autónoma: la clasificación automática de las condiciones meteorológicas a partir de una única imagen RGB. Esta capacidad es relevante para sistemas ADAS y pipelines de percepción, donde las condiciones atmosféricas condicionan la fiabilidad de sensores como LiDAR, radar o cámaras, y permiten activar estrategias de degradación controlada o de fusión de sensores adaptativa.

Con 46,15 millones de parámetros totales y un tamaño de repositorio de 0,4 GB, se trata de un modelo compacto orientado a inferencia eficiente. La arquitectura EfficientViT-B3 combina atención lineal con operaciones convolucionales, lo que permite un despliegue en hardware modesto. El modelo se publica con pesos en safetensors y es compatible con la librería timm, lo que facilita su integración en pipelines de PyTorch existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT-B3 (vision transformer híbrido con atención lineal) |
| Parametros totales | 46.150.791 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes; entrada 224x224 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos principales) y best.pt (checkpoint de entrenamiento original con pesos EMA) |

## Arquitectura y entrenamiento

El modelo se basa en EfficientViT-B3, una arquitectura de visión que combina bloques de atención lineal con operaciones convolucionales para reducir el coste computacional del self-attention tradicional. El checkpoint base `timm/efficientvit_b3.r224_in1k` fue preentrenado en ImageNet-1k con resolución de 224x224 píxeles, y posteriormente ajustado fino sobre el dataset de clasificación meteorológica derivado de BDD100K. La resolución de entrada, la media y la desviación típica de normalización, así como los nombres de las etiquetas, se obtienen desde el `config.json` del modelo a través de `pretrained_cfg` en timm.

El ajuste fino se realizó en el marco del proyecto BDD100K-Toolkit, una herramienta para preparar, entrenar y evaluar modelos sobre BDD100K con métricas y particiones consistentes. El dataset de entrenamiento es `dronefreak/BDD100K-Weather-Classification`, una tarea no oficial que sigue el dataset de Kaggle del mismo nombre y que deriva las etiquetas del campo `attributes.weather` de cada imagen de BDD100K. No se especifican en la información disponible el número de tokens de entrenamiento (no aplica), la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de aumento de datos, destilación o ajuste con EMA más allá de la mención de pesos EMA en el checkpoint `best.pt`. El modelo se distribuye con pesos en safetensors y un checkpoint de entrenamiento en formato PyTorch.

## Capacidades

- Clasificación de imágenes en siete clases meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.
- Inferencia sobre imágenes RGB individuales de escenas de conducción a resolución 224x224 píxeles.
- Integración nativa con timm mediante `timm.create_model("hf-hub:dronefreak/bdd100k-weather-efficientvit_b3", pretrained=True)`.
- Obtención de probabilidades por clase mediante softmax sobre los logits de salida.
- Acceso a la configuración de preprocesamiento (tamaño de entrada, media, desviación típica y nombres de etiquetas) desde `model.pretrained_cfg`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades multilingües ni de procesamiento de audio o vídeo de forma nativa (aunque puede aplicarse fotograma a fotograma sobre secuencias de vídeo).
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Clasificación meteorológica en pipelines de percepción para conducción autónoma: el modelo recibe cada fotograma de una cámara frontal o lateral y devuelve la clase meteorológica, permitiendo que el sistema de percepción active modos de operación específicos (por ejemplo, mayor peso a radar en condiciones de lluvia o niebla).
- Filtrado y enriquecimiento de datasets de conducción: se puede aplicar sobre grandes colecciones de imágenes de tráfico para etiquetar automáticamente las condiciones meteorológicas y construir subconjuntos estratificados para entrenamiento o validación de otros modelos.
- Monitorización de flotas y vehículos conectados: integrado en un servicio de inferencia por lotes, permite clasificar las condiciones meteorológicas encontradas por una flota a lo largo del tiempo y generar informes operativos o alertas.
- Sistemas ADAS de bajo coste: al tratarse de un modelo de 46,1 millones de parámetros y 0,4 GB, puede desplegarse en unidades de cómputo embarcadas con GPU integrada o aceleradores de borde, aportando contexto meteorológico a funciones de asistencia a la conducción.
- Preprocesamiento para modelos de detección y segmentación: la etiqueta meteorológica puede usarse como señal de entrada para seleccionar variantes de modelos, umbrales de confianza o estrategias de aumento de datos en tiempo de inferencia.
- Investigación en robustez de percepción: el modelo permite estudiar cómo varía el rendimiento de detectores y segmentadores bajo distintas condiciones meteorológicas, al proporcionar una etiqueta automática y consistente sobre BDD100K.
- Validación de sistemas de grabación y sensores: en entornos de pruebas con vehículos instrumentados, el clasificador puede verificar que las secuencias capturadas cubren las condiciones meteorológicas esperadas antes de su uso en entrenamiento o validación.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el split `test` (10.000 imágenes) del dataset BDD100K Weather Classification. No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 83,51% |
| Top-5 accuracy | 99,85% |
| Macro F1 | 68,17% |
| Balanced accuracy | 66,34% |
| Macro precision | 81,75% |
| Macro recall | 66,34% |

Rendimiento por clase en el split `test`:

| Clase | Precision | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| clear | 91,21% | 92,57% | 91,89% | 5346 |
| foggy | 100,00% | 7,69% | 14,29% | 13 (pocas) |
| overcast | 68,27% | 68,60% | 68,44% | 1239 |
| partly cloudy | 69,24% | 61,92% | 65,38% | 738 |
| rainy | 87,50% | 71,14% | 78,48% | 738 |
| snowy | 85,18% | 79,97% | 82,49% | 769 |
| unknown | 70,88% | 82,45% | 76,23% | 1157 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,2 GB para los pesos (46,1 M de parámetros) más el espacio de activaciones para una imagen de 224x224, lo que en la práctica supone menos de 1 GB en la mayoría de configuraciones.
- VRAM estimada en FP16: aproximadamente 0,1 GB para los pesos, con un consumo total inferior a 1 GB incluyendo activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha validado conceptualmente en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100 para despliegues por lotes de alto rendimiento.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 o superior) e incluso en aceleradores de borde con soporte PyTorch.
- Opciones de despliegue: timm con PyTorch (vía `timm.create_model`), exportación a TorchScript u ONNX para inferencia optimizada, y ejecución en CPU para escenarios de bajo volumen. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el reducido tamaño del modelo y la resolución de entrada de 224x224, se espera un throughput alto en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

La model card incluye un model zoo con resultados sobre el mismo split `test` del dataset BDD100K Weather Classification, lo que permite una comparación directa entre arquitecturas de la misma categoría.

| Modelo | Top-1 | Macro F1 | Balanced accuracy | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 83,90% | 68,65% | 67,15% | 74,81% |
| EfficientViT-B3 (este modelo) | 83,51% | 68,17% | 66,34% | 81,75% |
| EfficientViT-B2 | 83,46% | 66,07% | 65,04% | 67,54% |
| EfficientFormerV2-L | 83,27% | 65,93% | 65,03% | 67,12% |
| RepViT-M1.5 | 83,19% | 67,78% | 65,71% | 81,56% |
| EfficientViT-L1 | 83,13% | 65,70% | 65,11% | 66,46% |
| RepViT-M2.3 | 83,02% | 65,46% | 64,33% | 67,02% |
| ConvNeXt-Atto | 83,00% | 67,44% | 65,25% | 81,38% |
| EfficientFormerV2-S2 | 82,90% | 65,50% | 64,68% | 66,98% |
| EfficientViT-B0 | 82,79% | 65,10% | 63,62% | 67,11% |
| EfficientViT-B1 | 82,67% | 64,95% | 63,59% | 66,83% |

En términos de Top-1 accuracy, EfficientViT-B3 se sitúa en segunda posición, solo por detrás de TinyViT-21M (83,90%), con una diferencia de 0,39 puntos porcentuales. Destaca su macro precision de 81,75%, la más alta del model zoo junto con RepViT-M1.5 (81,56%) y ConvNeXt-Atto (81,38%), lo que indica una baja tasa de falsos positivos por clase. En macro F1 queda ligeramente por debajo de TinyViT-21M (68,65%) y por encima de la mayoría de alternativas. No se dispone de datos de parámetros, longitud de contexto (no aplica) ni licencia de los modelos comparados en la información proporcionada, salvo que todos ellos se evaluaron bajo el mismo protocolo del BDD100K-Toolkit.

## Limitaciones y advertencias

- El modelo se ha entrenado sobre un dataset derivado de BDD100K, con posibles sesgos geográficos y de composición del dataset original (predominantemente escenas de conducción en determinadas regiones y condiciones de captura).
- La clase `foggy` presenta un rendimiento muy bajo en recall (7,69%) debido a que solo cuenta con 13 imágenes en el split de test; las predicciones para esta clase no son fiables y deben tratarse con cautela.
- La clase `partly cloudy` muestra un F1 de 65,38%, con recall de 61,92%, lo que indica confusión con clases visualmente próximas como `overcast` o `clear`.
- El modelo puede alucinar en el sentido de asignar una clase meteorológica con alta confianza a imágenes que no corresponden a escenas de conducción o que presentan condiciones atípicas no representadas en el entrenamiento.
- No se especifican los idiomas soportados porque el modelo no procesa texto; la etiqueta de idioma no aplica.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de BDD100K; se recomienda validar sobre datos propios antes de desplegar en producción.
- El modelo es un clasificador de imagen única; no modela información temporal, por lo que en secuencias de vídeo puede producir predicciones inconsistentes entre fotogramas consecutivos.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El checkpoint `best.pt` contiene pesos EMA y metadatos de entrenamiento; su uso requiere descargarlo explícitamente mediante `hf_hub_download`, y no está pensado como formato de despliegue principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-efficientvit_b3
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset BDD100K Weather Classification: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Modelo base en timm: https://huggingface.co/timm/efficientvit_b3.r224_in1k
- Paper de EfficientViT (arXiv:2205.14756): https://arxiv.org/abs/2205.14756
- Paper de BDD100K (arXiv:1805.04687): https://arxiv.org/abs/1805.04687
