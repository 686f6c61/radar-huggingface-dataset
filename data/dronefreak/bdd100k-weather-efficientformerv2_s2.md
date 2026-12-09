# dronefreak/bdd100k-weather-efficientformerv2_s2

## Resumen

EfficientFormerV2-S2 fine-tuneado sobre BDD100K Weather Classification es un clasificador de imágenes especializado en reconocer las condiciones meteorológicas de escenas de conducción. Lo desarrolla el usuario dronefreak como parte de BDD100K-Toolkit, un conjunto de herramientas para preparar el dataset BDD100K, entrenar modelos sobre él y evaluarlos con métricas homogéneas. El modelo parte del checkpoint EfficientFormerV2-S2 de timm, preentrenado en ImageNet-1K con destilación (snap_dist_in1k), y se afina para una tarea de clasificación de 7 clases derivada del campo `attributes.weather` de BDD100K: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.

La relevancia práctica está en su tamaño: 12,26 millones de parámetros y un repositorio de 0,1 GB lo convierten en un candidato para inferencia en tiempo real sobre hardware modesto, incluidos dispositivos embebidos o GPUs de consumo. La tarea no es oficial de BDD100K, sino que sigue la formulación del dataset de Kaggle del mismo nombre. Con una top-1 del 82,9 % y una macro F1 del 65,5 % en el split de test de 10.000 imágenes, el modelo es sólido en clases mayoritarias (clear, rainy, snowy) y claramente débil en clases minoritarias, especialmente foggy, que no acierta en ninguna de las 13 imágenes de test.

La licencia Apache 2.0 y el formato safetensors, junto con la integración nativa en timm mediante `timm.create_model("hf-hub:...")`, facilitan su adopción en pipelines de visión por computador sin fricción de dependencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormerV2-S2 (transformer híbrido con bloques convolucionales y de atención, variante S2) |
| Parametros totales | 12.257.950 (12,26 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes; entrada de resolución fija según `pretrained_cfg`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | no aplica (visión; sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de entrenamiento `best.pt` también disponible) |

## Arquitectura y entrenamiento

EfficientFormerV2-S2 es una red híbrida que combina etapas convolucionales con bloques de atención tipo transformer, diseñada para equilibrar precisión y coste computacional en clasificación de imágenes. El checkpoint base `timm/efficientformerv2_s2.snap_dist_in1k` fue preentrenado en ImageNet-1K con destilación desde un modelo profesor (snap distillation), lo que aporta representaciones robustas antes del ajuste fino. Sobre esa base, el autor afina el modelo para la tarea de 7 clases de clima de BDD100K.

El entrenamiento se realizó dentro de BDD100K-Toolkit, con evaluación sobre el split de test de 10.000 imágenes y métricas macro para compensar el fuerte desbalance de clases. El checkpoint publicado incluye pesos EMA y metadatos de entrenamiento en `best.pt`. No se documentan en la información disponible el número de épocas, la composición exacta del dataset de entrenamiento, el uso de RLHF/DPO (no aplica a visión) ni técnicas adicionales como decodificación especulativa. La innovación destacable es la propia integración del modelo en un toolkit reproducible que fija splits y métricas, lo que permite comparar arquitecturas bajo las mismas condiciones.

## Capacidades

- Clasificación de imágenes de escenas de conducción en 7 clases meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.
- Salida de probabilidades por clase mediante softmax, apta para umbralización y análisis de confianza.
- Integración nativa en timm: carga con `timm.create_model("hf-hub:dronefreak/bdd100k-weather-efficientformerv2_s2", pretrained=True)` y configuración de preprocesado desde `pretrained_cfg`.
- Etiquetas y parámetros de normalización expuestos en `config.json`, lo que simplifica el despliegue.
- Inferencia rápida por su tamaño reducido (12,26 M de parámetros), adecuada para vídeo o flujos por frame.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador visual puro.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Etiquetado automático de condiciones meteorológicas en datasets de conducción: el modelo puede procesar los frames de BDD100K u otros datasets y asignar la clase de clima para enriquecer metadatos o filtrar escenas antes de entrenar otros modelos.
- Preprocesado en pipelines de percepción para vehículos autónomos: clasificar el clima por frame permite activar o desactivar módulos específicos (por ejemplo, ajustar umbrales de detección en rainy o snowy) con un coste de 12,26 M de parámetros.
- Monitorización de flotas y cámaras de tráfico: clasificar continuamente imágenes de cámaras en carretera para generar alertas meteorológicas o estadísticas de condiciones adversas.
- Selección de datos para entrenamiento: usar la clase predicha para equilibrar o curar subconjuntos de imágenes (por ejemplo, extraer escenas rainy o snowy) antes de entrenar modelos mayores.
- Sistemas de asistencia al conductor de bajo coste: al caber en GPUs de consumo y potencialmente en dispositivos embebidos, puede integrarse en unidades de a bordo para adaptar la interfaz o los avisos según el clima.
- Investigación en robustez visual: servir como baseline reproducible (splits y métricas fijados por BDD100K-Toolkit) para comparar arquitecturas ligeras en clasificación de clima.
- Filtrado previo en anotación humana: preclasificar imágenes para que los anotadores solo revisen casos ambiguos o de baja confianza, reduciendo el coste de etiquetado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (10.000 imágenes) del dataset BDD100K Weather Classification. No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 82,90 % |
| Top-5 accuracy | 99,74 % |
| Macro F1 | 65,50 % |
| Balanced accuracy | 64,68 % |
| Macro precision | 66,98 % |
| Macro recall | 64,68 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| clear | 91,12 % | 91,96 % | 91,54 % | 5346 |
| foggy | 0,00 % | 0,00 % | 0,00 % | 13 |
| overcast | 69,53 % | 68,68 % | 69,10 % | 1239 |
| partly cloudy | 66,26 % | 66,80 % | 66,53 % | 738 |
| rainy | 88,20 % | 67,89 % | 76,72 % | 738 |
| snowy | 85,52 % | 75,29 % | 80,08 % | 769 |
| unknown | 68,25 % | 82,11 % | 74,54 % | 1157 |

Comparativa del model zoo del autor (mismo split de test, ordenado por top-1):

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 83,90 % | 68,65 % | 67,15 % | 74,81 % |
| EfficientViT-B3 | 83,51 % | 68,17 % | 66,34 % | 81,75 % |
| EfficientViT-B2 | 83,46 % | 66,07 % | 65,04 % | 67,54 % |
| EfficientFormerV2-L | 83,27 % | 65,93 % | 65,03 % | 67,12 % |
| RepViT-M1.5 | 83,19 % | 67,78 % | 65,71 % | 81,56 % |
| EfficientViT-L1 | 83,13 % | 65,70 % | 65,11 % | 66,46 % |
| RepViT-M2.3 | 83,02 % | 65,46 % | 64,33 % | 67,02 % |
| ConvNeXt-Atto | 83,00 % | 67,44 % | 65,25 % | 81,38 % |
| EfficientFormerV2-S2 (este modelo) | 82,90 % | 65,50 % | 64,68 % | 66,98 % |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,26 M de parámetros en fp32 el modelo ocupa aproximadamente 49 MB de pesos, y en fp16 unos 25 MB. La memoria dominante será la de las activaciones, que depende de la resolución de entrada.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes o vídeo en tiempo real se recomiendan A100, H100 o RTX 4090; para despliegue ligero, RTX 3060/4060 o incluso GPUs integradas.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en muchas integradas; también es viable en CPU para inferencia por lotes moderados.
- Opciones de despliegue: timm + PyTorch (vía `timm.create_model`), exportación a ONNX o TorchScript para servir con ONNX Runtime o TensorRT, y uso en pipelines de visión con OpenCV o torchvision. No se documentan integraciones específicas con vLLM, llama.cpp u Ollama (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

Comparación con alternativas del mismo model zoo del autor, todas evaluadas en el mismo split de test:

| Modelo | Parametros | Top-1 | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientFormerV2-S2 (este) | 12,26 M | 82,90 % | 65,50 % | Apache 2.0 | Hugging Face (timm) |
| TinyViT-21M | no disponible en la información | 83,90 % | 68,65 % | no disponible | Hugging Face (model zoo del autor) |
| EfficientViT-B3 | no disponible en la información | 83,51 % | 68,17 % | no disponible | Hugging Face (model zoo del autor) |
| EfficientFormerV2-L | no disponible en la información | 83,27 % | 65,93 % | no disponible | Hugging Face (model zoo del autor) |
| ConvNeXt-Atto | no disponible en la información | 83,00 % | 67,44 % | no disponible | Hugging Face (model zoo del autor) |

TinyViT-21M y EfficientViT-B3 superan a este modelo tanto en top-1 como en macro F1, aunque a costa de un mayor coste computacional presumible. EfficientFormerV2-S2 destaca por ser el más ligero del grupo comparado y por su licencia Apache 2.0 clara, lo que facilita el uso comercial.

## Limitaciones y advertencias

- La clase foggy no se clasifica correctamente en ninguna de las 13 imágenes de test; debe considerarse no soportada en producción.
- El rendimiento es muy desigual por clase: clear alcanza F1 del 91,54 %, mientras partly cloudy y overcast se quedan en torno al 66-69 %.
- La macro F1 (65,5 %) es notablemente inferior a la top-1 (82,9 %), lo que refleja el fuerte desbalance de clases y el riesgo de sesgo hacia las clases mayoritarias.
- Riesgo de alucinación en sentido de clasificación errónea con alta confianza, especialmente en condiciones visualmente ambiguas o con imágenes fuera de la distribución de BDD100K.
- La tarea de clima no es oficial de BDD100K; sigue la formulación del dataset de Kaggle del mismo nombre, por lo que los resultados no son directamente comparables con benchmarks oficiales de BDD100K.
- Los resultados son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- No se documentan sesgos geográficos o demográficos del dataset de entrenamiento; BDD100K está sesgado hacia escenas de conducción de determinadas regiones, lo que puede limitar la generalización.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al de entrenamiento.
- No hay información sobre cuantización, latencia ni throughput, lo que dificulta planificar despliegues con requisitos estrictos de tiempo real.
- El repositorio es pequeño (0,1 GB) y tiene pocas descargas (41) y ningún like, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-efficientformerv2_s2
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación de clima: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Modelo base en timm: https://huggingface.co/timm/efficientformerv2_s2.snap_dist_in1k
- Paper de EfficientFormerV2: https://arxiv.org/abs/2212.08059
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
