# dronefreak/bdd100k-weather-convnext_atto

## Resumen

ConvNeXt-Atto finetuneado para clasificación meteorológica sobre BDD100K es un modelo de visión por computador desarrollado por el usuario dronefreak como parte de BDD100K-Toolkit, una herramienta para preparar, entrenar y evaluar modelos sobre el conjunto de datos de conducción autónoma BDD100K. El modelo parte del checkpoint preentrenado `timm/convnext_atto.d2_in1k` y se ajusta para una tarea de clasificación de siete clases meteorológicas (clear, partly cloudy, overcast, rainy, snowy, foggy, unknown) derivadas del campo `attributes.weather` de BDD100K.

Se trata de un clasificador de imágenes extremadamente compacto, con solo 3.376.767 parámetros, lo que lo sitúa en la categoría de modelos ultraligeros aptos para inferencia en tiempo real y despliegue en dispositivos con recursos limitados. La tarea es no oficial y sigue la convención del dataset de Kaggle del mismo nombre.

Su relevancia radica en que demuestra que arquitecturas ConvNeXt de escala "atto" pueden alcanzar un 83,00% de top-1 en una tarea de clasificación meteorológica de escenas de conducción, compitiendo con modelos significativamente más grandes como TinyViT-21M o EfficientViT-B3 dentro del mismo model zoo. La licencia Apache 2.0 y su integración con la librería timm facilitan su adopción en pipelines de percepción automotriz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (variante Atto, `convnext_atto.d2_in1k`) |
| Parametros totales | 3.376.767 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen única) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint adicional `best.pt` con pesos EMA) |

## Arquitectura y entrenamiento

El modelo se basa en ConvNeXt en su variante Atto, una red convolucional pura moderna inspirada en diseños tipo transformer, con bloques ConvNeXt y normalización LayerNorm. El checkpoint de partida es `timm/convnext_atto.d2_in1k`, preentrenado en ImageNet-1k. Sobre él se realiza un finetune supervisado para clasificación de siete clases meteorológicas derivadas de BDD100K.

El entrenamiento se llevó a cabo dentro del ecosistema BDD100K-Toolkit, que garantiza que el modelo se entrene y evalúe con las mismas métricas y splits que el resto de modelos del model zoo. El autor conserva el checkpoint original `best.pt` con pesos EMA (exponential moving average) y metadatos de entrenamiento, lo que aporta trazabilidad. No se especifican en la información disponible el número de épocas, la composición exacta del dataset de entrenamiento ni si se aplicaron técnicas de aumento de datos más allá del preprocesado estándar de timm (resize, normalización con media y desviación típica de ImageNet).

La innovación principal no es arquitectónica sino metodológica: la estandarización de la tarea y de las métricas dentro de un toolkit reproducible, lo que permite comparar directamente modelos de distinto tamaño bajo las mismas condiciones.

## Capacidades

- Clasificación de imágenes de escenas de conducción en siete categorías meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.
- Inferencia sobre imágenes RGB individuales con preprocesado estándar de timm (resize y normalización).
- Integración nativa con la librería timm mediante `timm.create_model("hf-hub:...", pretrained=True)`.
- Exposición de la configuración de preprocesado (tamaño de entrada, media, desviación típica y nombres de etiquetas) a través de `model.pretrained_cfg` y `config.json`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador de visión, no un modelo generativo).
- No soporta capacidades multilingües ni procesamiento de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Preprocesado de datasets de conducción autónoma: etiquetar automáticamente imágenes de BDD100K u otros datasets de escenas de tráfico con su condición meteorológica para filtrar, estratificar o aumentar subconjuntos de entrenamiento. Su reducido tamaño permite procesar lotes grandes con bajo coste computacional.
- Enrutamiento condicional en pipelines de percepción: usar la predicción meteorológica como señal para activar módulos específicos (por ejemplo, detección de carril con parámetros ajustados para lluvia o nieve) en un sistema de asistencia a la conducción.
- Monitorización de flotas y vehículos conectados: clasificar en tiempo real el clima a partir de la cámara frontal del vehículo para generar alertas o telemetría contextual, aprovechando que el modelo cabe en hardware embebido.
- Control de calidad de datasets: detectar imágenes mal etiquetadas o con condiciones meteorológicas mal representadas comparando la etiqueta original con la predicción del modelo, especialmente útil para la clase unknown.
- Prototipado rápido en investigación: servir como baseline ligero en experimentos de clasificación de escenas de conducción, dado que el toolkit estandariza splits y métricas y permite comparaciones justas con otros modelos del model zoo.
- Despliegue en dispositivos de borde: al tener 3,4 millones de parámetros, puede ejecutarse en GPUs de consumo, CPUs modernas o aceleradores embebidos para tareas de clasificación meteorológica en cámaras de tráfico o drones.
- Filtrado previo en anotación humana: priorizar imágenes para revisión manual según la confianza de la predicción, reduciendo el coste de anotación en proyectos de visión automotriz.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` (10.000 imágenes) del dataset BDD100K Weather Classification. No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 83,00% |
| Top-5 accuracy | 99,85% |
| Macro F1 | 67,44% |
| Balanced accuracy | 65,25% |
| Macro precision | 81,38% |
| Macro recall | 65,25% |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imagenes test |
|---|---|---|---|---|
| clear | 90,28% | 93,12% | 91,68% | 5346 |
| foggy | 100,00% | 7,69% | 14,29% | 13 |
| overcast | 67,64% | 69,17% | 68,40% | 1239 |
| partly cloudy | 67,75% | 65,18% | 66,44% | 738 |
| rainy | 87,06% | 67,48% | 76,03% | 738 |
| snowy | 84,79% | 76,85% | 80,63% | 769 |
| unknown | 72,15% | 77,27% | 74,62% | 1157 |

Comparativa dentro del model zoo del autor (mismo split de test, ordenado por top-1):

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 83,90% | 68,65% | 67,15% | 74,81% |
| EfficientViT-B3 | 83,51% | 68,17% | 66,34% | 81,75% |
| EfficientViT-B2 | 83,46% | 66,07% | 65,04% | 67,54% |
| EfficientFormerV2-L | 83,27% | 65,93% | 65,03% | 67,12% |
| RepViT-M1.5 | 83,19% | 67,78% | 65,71% | 81,56% |
| EfficientViT-L1 | 83,13% | 65,70% | 65,11% | 66,46% |
| RepViT-M2.3 | 83,02% | 65,46% | 64,33% | 67,02% |
| ConvNeXt-Atto (este modelo) | 83,00% | 67,44% | 65,25% | 81,38% |
| EfficientFormerV2-S2 | 82,90% | 65,50% | 64,68% | 66,98% |
| EfficientViT-B0 | 82,79% | 65,10% | 63,62% | 67,11% |
| EfficientViT-B1 | 82,67% | 64,95% | 63,59% | 66,83% |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 para los pesos (3,4 M de parámetros), más el espacio de activaciones, que depende del tamaño de entrada. En la práctica cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluidas NVIDIA RTX 4090, RTX 3060, A100, H100, T4 o incluso iGPUs. Para lotes grandes se recomienda una GPU de datacenter.
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales e incluso en muchas integradas. También es viable en CPU para inferencia por lotes moderados.
- Opciones de despliegue: timm + PyTorch (nativo), exportación a ONNX Runtime, TorchScript, TensorRT o ejecución en CPU con PyTorch. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño del modelo, se espera latencia de milisegundos por imagen en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Top-1 (BDD100K Weather) | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt-Atto (este) | 3,4 M | 83,00% | 67,44% | Apache 2.0 | Hugging Face (timm) |
| TinyViT-21M | ~21 M | 83,90% | 68,65% | no disponible en la informacion | model zoo del autor |
| EfficientViT-B3 | no disponible en la informacion | 83,51% | 68,17% | no disponible en la informacion | model zoo del autor |
| RepViT-M1.5 | no disponible en la informacion | 83,19% | 67,78% | no disponible en la informacion | model zoo del autor |

El modelo destaca por ofrecer un rendimiento cercano a alternativas con muchos más parámetros (TinyViT-21M) manteniendo un tamaño mucho menor, lo que lo hace especialmente atractivo cuando el presupuesto computacional o de memoria es restrictivo.

## Limitaciones y advertencias

- La clase foggy tiene solo 13 imágenes en test y un recall del 7,69%, por lo que el modelo es prácticamente incapaz de detectar niebla de forma fiable. No debe usarse en producción para esa condición sin reentrenamiento o umbrales específicos.
- El macro F1 (67,44%) es notablemente inferior al top-1 (83,00%), lo que indica un fuerte desequilibrio de clases y un rendimiento desigual entre categorías.
- Riesgo de sesgo hacia la clase mayoritaria (clear, con 5346 imágenes de test): el modelo podría infrarepresentar condiciones meteorológicas poco frecuentes.
- Alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas con alta confianza en condiciones ambiguas o imágenes nocturnas.
- El dataset de entrenamiento deriva de BDD100K, con sesgo geográfico y de condiciones de captura (principalmente escenas diurnas de conducción en determinadas regiones), lo que limita su generalización a otros dominios.
- La licencia Apache 2.0 permite uso comercial, pero el dataset subyacente BDD100K tiene sus propias condiciones de uso que deben respetarse.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false`).
- La tarea es no oficial y sigue la convención de un dataset de Kaggle, por lo que la comparabilidad con otros trabajos publicados es limitada.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-convnext_atto
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset BDD100K Weather Classification: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Modelo base en timm: https://huggingface.co/timm/convnext_atto.d2_in1k
- Paper de ConvNeXt (arXiv:2201.03545): https://arxiv.org/abs/2201.03545
- Paper de BDD100K (arXiv:1805.04687): https://arxiv.org/abs/1805.04687
