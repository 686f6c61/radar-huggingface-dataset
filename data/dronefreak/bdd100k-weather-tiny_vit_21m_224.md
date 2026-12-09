# dronefreak/bdd100k-weather-tiny_vit_21m_224

## Resumen

El modelo `dronefreak/bdd100k-weather-tiny_vit_21m_224` es un clasificador de imágenes especializado en la detección de condiciones meteorológicas en escenas de conducción, desarrollado por el usuario dronefreak como parte del proyecto BDD100K-Toolkit. Se trata de un fine-tuning del backbone TinyViT-21M (preentrenado en ImageNet-22k vía destilación, `timm/tiny_vit_21m_224.dist_in22k`) sobre el dataset BDD100K, concretamente sobre una tarea derivada del campo `attributes.weather` de cada imagen.

El modelo resuelve un problema concreto y recurrente en el dominio de la conducción autónoma: clasificar la escena en siete categorías meteorológicas (clear, partly cloudy, overcast, rainy, snowy, foggy y unknown). Con solo 20,6 millones de parámetros y un tamaño de repositorio de 0,2 GB, está pensado para despliegues con restricciones de cómputo, como sistemas embebidos en vehículo o pipelines de preprocesado a gran escala.

Su relevancia radica en que ofrece una línea base reproducible y ligera para una tarea auxiliar del ecosistema BDD100K, con métricas declaradas por el autor sobre un split de test de 10 000 imágenes y una licencia Apache 2.0 que facilita su uso comercial. No obstante, conviene tener en cuenta que la tarea es no oficial y que el rendimiento en clases minoritarias como foggy es muy limitado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TinyViT (vision transformer jerárquico con ventanas de atención y convoluciones) |
| Parámetros totales | 20.643.943 (≈20,6 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224×224) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original; cuantización no documentada) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (principal); `best.pt` disponible vía `hf_hub_download` |
| Tarea | image-classification (7 clases meteorológicas) |
| Framework | timm / PyTorch |
| Dataset de entrenamiento | dronefreak/BDD100K-Weather-Classification |
| Modelo base | timm/tiny_vit_21m_224.dist_in22k |
| Tamaño del repositorio | 0,2 GB |
| Descargas | 29 |
| Likes | 0 |

## Arquitectura y entrenamiento

TinyViT es una familia de vision transformers jerárquicos diseñada para equilibrar eficiencia y precisión. Combina bloques de atención con ventanas locales, operaciones convolucionales y una reducción progresiva de la resolución espacial a lo largo de las etapas, lo que reduce el coste computacional frente a un ViT estándar. El checkpoint base `tiny_vit_21m_224.dist_in22k` fue preentrenado en ImageNet-22k mediante destilación, y este modelo lo reutiliza como inicialización para el fine-tuning sobre la tarea meteorológica.

El entrenamiento se realizó sobre el dataset `dronefreak/BDD100K-Weather-Classification`, derivado de las anotaciones de atributos meteorológicos de BDD100K. La model card no detalla el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o regularización concretas; tampoco menciona RLHF/DPO (no aplicable en clasificación de imágenes). El checkpoint original `best.pt` conserva pesos EMA y metadatos de entrenamiento. La entrada es de 224×224 píxeles con la normalización estándar definida en `config.json`.

## Capacidades

- Clasificación de imágenes en 7 clases meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.
- Inferencia rápida y ligera: 20,6 M de parámetros, apta para CPU y GPU de gama baja.
- Integración nativa con `timm` mediante `timm.create_model("hf-hub:dronefreak/bdd100k-weather-tiny_vit_21m_224", pretrained=True)`.
- Etiquetas y parámetros de preprocesado expuestos en `config.json` (`label_names`, `input_size`, `mean`, `std`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- Capacidades multilingües: no aplica.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación visual.

## Casos de uso

- Preprocesado en pipelines de conducción autónoma: clasificar cada fotograma o imagen de BDD100K por condición meteorológica antes de alimentar modelos de detección o segmentación, de modo que se puedan aplicar umbrales o estrategias específicas según el clima.
- Filtrado y curación de datasets: etiquetar automáticamente grandes volúmenes de imágenes de tráfico para seleccionar subconjuntos por clima (por ejemplo, extraer todas las escenas lluviosas o nevadas) con un coste computacional mínimo.
- Validación de robustez de modelos perception: usar el clasificador para estratificar el conjunto de evaluación de un detector y medir su degradación en condiciones adversas.
- Sistemas de alerta en vehículo o infraestructura: detectar condiciones de lluvia, nieve o niebla a partir de la cámara frontal para activar avisos o ajustar parámetros de asistencia a la conducción.
- Análisis de flotas y telemetría visual: procesar imágenes de cámaras de vehículos comerciales para generar estadísticas de exposición a condiciones meteorológicas por ruta o región.
- Prototipado rápido en entornos con recursos limitados: al caber en CPU y en GPUs de gama baja, sirve para demos, pruebas de concepto y despliegues en dispositivos embebidos sin infraestructura dedicada.
- Investigación reproducible: línea base ligera para comparar contra otros backbones (EfficientViT, RepViT, EfficientFormerV2) sobre el mismo split y métricas del toolkit.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` (10 000 imágenes) del dataset BDD100K-Weather-Classification. No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 83,90 % |
| Top-5 accuracy | 99,85 % |
| Macro F1 | 68,65 % |
| Balanced accuracy | 67,15 % |
| Macro precision | 74,81 % |
| Macro recall | 67,15 % |

Desglose por clase:

| Clase | Precision | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| clear | 91,15 % | 92,89 % | 92,01 % | 5346 |
| foggy | 50,00 % | 7,69 % | 13,33 % | 13 |
| overcast | 69,69 % | 68,12 % | 68,90 % | 1239 |
| partly cloudy | 68,44 % | 68,16 % | 68,30 % | 738 |
| rainy | 85,95 % | 71,27 % | 77,93 % | 738 |
| snowy | 85,01 % | 83,36 % | 84,18 % | 769 |
| unknown | 73,42 % | 78,57 % | 75,91 % | 1157 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (20,6 M de parámetros ≈ 83 MB de pesos, más activaciones para lotes pequeños a 224×224).
- GPU recomendadas: cualquier GPU moderna es suficiente; RTX 4090, A100 o H100 quedan sobredimensionadas para este modelo. Una GTX 1650, T4 o incluso una iGPU reciente pueden ejecutarlo con holgura.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM; también funciona en CPU con latencias aceptables para clasificación individual.
- Opciones de despliegue: `timm` con PyTorch (vía `hf-hub`), exportación a ONNX o TorchScript, y ejecución en CPU con PyTorch. No se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI, que no están orientados a clasificación de imágenes.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU y decenas de imágenes por segundo en CPU moderna, pero son estimaciones no confirmadas por el autor.

## Comparativa con modelos similares

El autor publica un model zoo con todos los backbones evaluados sobre el mismo split y métricas. Se recogen los más relevantes:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M (este modelo) | 83,90 % | 68,65 % | 67,15 % | 74,81 % |
| EfficientViT-B3 | 83,51 % | 68,17 % | 66,34 % | 81,75 % |
| EfficientViT-B2 | 83,46 % | 66,07 % | 65,04 % | 67,54 % |
| EfficientFormerV2-L | 83,27 % | 65,93 % | 65,03 % | 67,12 % |
| RepViT-M1.5 | 83,19 % | 67,78 % | 65,71 % | 81,56 % |
| EfficientViT-L1 | 83,13 % | 65,70 % | 65,11 % | 66,46 % |
| ConvNeXt-Atto | 83,00 % | 67,44 % | 65,25 % | 81,38 % |

En cuanto a parámetros, contexto y licencia de las alternativas, la información proporcionada no detalla esos datos para los modelos del model zoo, por lo que se indica "no disponible". TinyViT-21M lidera ligeramente en Top-1 y Macro F1 dentro de este conjunto, aunque EfficientViT-B3 y RepViT-M1.5 presentan mayor macro precision.

## Limitaciones y advertencias

- Clase foggy prácticamente no aprendida: recall del 7,69 % con solo 13 imágenes de test; el modelo falla sistemáticamente en niebla, una condición crítica para la conducción.
- Brecha notable entre Top-1 accuracy (83,90 %) y Macro F1 (68,65 %): el rendimiento está dominado por la clase mayoritaria clear (5346 de 10 000 imágenes), lo que indica desequilibrio de clases.
- Tarea no oficial: la clasificación meteorológica se deriva del campo `attributes.weather` de BDD100K y sigue un dataset de Kaggle del mismo nombre; no es una tarea oficial del benchmark original.
- Métricas no verificadas: todos los resultados proceden del autor y están marcados como `verified: false` en el model-index.
- Riesgo de alucinación de clase: al ser un clasificador cerrado de 7 clases, siempre asignará una etiqueta aunque la imagen no corresponda claramente a ninguna; la clase unknown mitiga parcialmente esto, pero no lo elimina.
- Dominio restringido: entrenado con imágenes de escenas de conducción de BDD100K; puede degradarse en otros dominios (cámaras aéreas, interiores, condiciones de iluminación distintas).
- Sin información sobre sesgos geográficos o demográficos del dataset subyacente; BDD100K tiene una distribución geográfica concreta que puede no representar otras regiones.
- Licencia Apache 2.0 permite uso comercial, pero el dataset BDD100K original tiene sus propios términos que conviene revisar si se redistribuyen datos o derivados.
- Sin datos publicados sobre cuantización, latencia o throughput en producción; habría que medirlos en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-tiny_vit_21m_224
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de entrenamiento: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Modelo base: https://huggingface.co/timm/tiny_vit_21m_224.dist_in22k
- Paper de TinyViT (arXiv:2207.10666): https://arxiv.org/abs/2207.10666
- Paper de BDD100K (arXiv:1805.04687): https://arxiv.org/abs/1805.04687
