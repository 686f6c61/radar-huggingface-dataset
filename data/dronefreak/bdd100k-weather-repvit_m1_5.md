# dronefreak/bdd100k-weather-repvit_m1_5

## Resumen

RepViT-M1.5 finetuneado para clasificación meteorológica sobre BDD100K es un modelo de visión por computador desarrollado por el usuario dronefreak como parte del proyecto BDD100K-Toolkit. Se trata de un clasificador de imágenes que asigna a cada fotograma de escena de conducción una de siete categorías meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy o unknown. Parte del backbone RepViT-M1.5, un transformer híbrido ligero preentrenado en ImageNet-1k mediante destilación (dist_300e_in1k) y disponible en la librería timm.

El modelo resuelve una tarea auxiliar relevante para pipelines de conducción autónoma: etiquetar automáticamente las condiciones meteorológicas de las imágenes del dataset BDD100K a partir del campo de atributos weather. Con 13,7 millones de parámetros y un tamaño de repositorio de 0,1 GB, está pensado para inferencia en entornos con recursos limitados, incluidos dispositivos embebidos en vehículo. La licencia Apache 2.0 facilita su integración comercial.

La relevancia actual radica en su naturaleza de componente práctico dentro de un toolkit reproducible: el autor publica el mismo conjunto de métricas y splits para una docena de backbones ligeros, lo que permite comparar arquitecturas bajo condiciones idénticas. No obstante, el rendimiento en clases minoritarias como foggy es muy bajo, lo que limita su uso directo en producción sin mitigaciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RepViT-M1.5 (híbrido CNN-transformer ligero), backbone de timm |
| Parámetros totales | 13.729.998 (13,6 M según model card) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen según pretrained_cfg) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización INT8/FP16 posible vía PyTorch pero no documentada) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB); checkpoint de entrenamiento best.pt disponible |
| Tarea | Clasificación de imágenes (7 clases meteorológicas) |
| Framework | timm / PyTorch |
| Modelo base | timm/repvit_m1_5.dist_300e_in1k |
| Dataset de entrenamiento | dronefreak/BDD100K-Weather-Classification |

## Arquitectura y entrenamiento

El modelo se construye sobre RepViT-M1.5, una arquitectura que combina bloques convolucionales con mecanismos de atención inspirados en transformers, diseñada para ofrecer una relación calidad-coste favorable en visión móvil. El backbone original fue preentrenado en ImageNet-1k con destilación de conocimiento durante 300 épocas (dist_300e_in1k), y posteriormente finetuneado por el autor sobre el dataset BDD100K-Weather-Classification.

El finetune se realizó dentro del BDD100K-Toolkit, un conjunto de herramientas que estandariza la preparación de datos, el entrenamiento y la evaluación con las mismas métricas y splits. El dataset deriva del campo attributes.weather de BDD100K y se organiza en siete clases. La model card indica que el checkpoint original de entrenamiento (best.pt) incluye pesos EMA y metadatos de entrenamiento, lo que sugiere el uso de media exponencial de pesos para estabilizar el ajuste fino. No se detalla el número de épocas, la composición exacta del split de entrenamiento ni si se aplicaron técnicas de aumento de datos específicas.

## Capacidades

- Clasificación de imágenes de escenas de conducción en siete categorías meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.
- Inferencia sobre imágenes RGB individuales mediante la API de timm, con preprocesado derivado de pretrained_cfg (tamaño de entrada, media y desviación típica).
- Etiquetado automático de fotogramas para anotación de datasets de conducción autónoma.
- Integración en pipelines de PyTorch y timm, con carga directa desde el Hub de Hugging Face.
- Capacidad de servir como extractor de características visuales para tareas posteriores, aunque no está documentado explícitamente.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.
- No dispone de modo thinking, visión adicional ni capacidades de audio.

## Casos de uso

- Etiquetado automático de datasets de conducción: el modelo puede clasificar lotes de imágenes de BDD100K u otros datasets de escenas de tráfico para generar etiquetas meteorológicas preliminares, reduciendo el coste de anotación manual antes de una revisión humana.
- Filtrado previo en pipelines de percepción: en un sistema de conducción autónoma, el clasificador puede activar o desactivar módulos específicos (por ejemplo, detección de niebla o ajuste de parámetros de cámara) según la condición meteorológica detectada, con un coste computacional de 13,6 M de parámetros.
- Monitorización de flotas y vehículos conectados: clasificación de imágenes capturadas por cámaras de vehículos para generar estadísticas de condiciones meteorológicas por ruta, región o franja horaria, útil en logística y seguros.
- Preprocesado en sistemas de vigilancia de tráfico: etiquetado de secuencias de cámaras de carretera para alertar de condiciones adversas (lluvia, nieve, niebla) y activar protocolos de seguridad vial.
- Componente de un pipeline de evaluación de robustez: dado que el autor publica una comparativa de doce backbones con las mismas métricas, el modelo sirve como referencia para estudiar el impacto de la arquitectura en la clasificación meteorológica bajo condiciones controladas.
- Prototipado en dispositivos embebidos: su tamaño reducido y su licencia Apache 2.0 permiten desplegarlo en GPUs de consumo o aceleradores de borde para pruebas de concepto de clasificación meteorológica en tiempo real.
- Investigación en visión por computador: como baseline reproducible para experimentos de ajuste fino con datasets derivados de BDD100K, gracias a la disponibilidad del checkpoint y del toolkit de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split de test, 10.000 imágenes). No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 83,19 % |
| Top-5 accuracy | 99,71 % |
| Macro F1 | 67,78 % |
| Balanced accuracy | 65,71 % |
| Macro precision | 81,56 % |
| Macro recall | 65,71 % |

Rendimiento por clase (split de test):

| Clase | Precision | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| clear | 90,59 % | 93,08 % | 91,82 % | 5.346 |
| foggy | 100,00 % | 7,69 % | 14,29 % | 13 |
| overcast | 68,26 % | 66,67 % | 67,46 % | 1.239 |
| partly cloudy | 68,90 % | 65,45 % | 67,13 % | 738 |
| rainy | 85,91 % | 69,38 % | 76,76 % | 738 |
| snowy | 86,87 % | 78,28 % | 82,35 % | 769 |
| unknown | 70,37 % | 79,43 % | 74,62 % | 1.157 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo (13,6 M de parámetros, aproximadamente 55 MB de pesos) más el espacio de activaciones, que depende del tamaño de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo está pensado para entornos de borde. Funciona en NVIDIA T4, RTX 3060, RTX 4090, A100 y H100 sin problemas de memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: timm con PyTorch, exportación a ONNX o TorchScript, TensorRT para optimización en borde. No se documenta soporte nativo en vLLM, llama.cpp u Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un backbone ligero, se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

Comparativa con otros backbones evaluados por el mismo autor en el mismo split de test del dataset BDD100K-Weather-Classification:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 83,90 % | 68,65 % | 67,15 % | 74,81 % |
| EfficientViT-B3 | 83,51 % | 68,17 % | 66,34 % | 81,75 % |
| EfficientViT-B2 | 83,46 % | 66,07 % | 65,04 % | 67,54 % |
| EfficientFormerV2-L | 83,27 % | 65,93 % | 65,03 % | 67,12 % |
| RepViT-M1.5 (este modelo) | 83,19 % | 67,78 % | 65,71 % | 81,56 % |
| EfficientViT-L1 | 83,13 % | 65,70 % | 65,11 % | 66,46 % |
| RepViT-M2.3 | 83,02 % | 65,46 % | 64,33 % | 67,02 % |
| ConvNeXt-Atto | 83,00 % | 67,44 % | 65,25 % | 81,38 % |

Todos los modelos comparten licencia y disponibilidad a través del repositorio del autor, salvo que se indique lo contrario. RepViT-M1.5 destaca por una macro precision alta (81,56 %) y un macro F1 competitivo (67,78 %), aunque queda por debajo de TinyViT-21M y EfficientViT-B3 en top-1. La comparativa completa con parámetros, contexto y disponibilidad de cada alternativa no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy deficiente en la clase foggy: recall del 7,69 % con solo 13 imágenes de test, lo que hace que las predicciones de niebla sean poco fiables en producción.
- Desequilibrio de clases severo: la clase clear concentra 5.346 de las 10.000 imágenes de test, lo que sesga el entrenamiento y la evaluación hacia condiciones despejadas.
- Macro F1 de 67,78 % y balanced accuracy de 65,71 % indican un rendimiento moderado en clases minoritarias, a pesar del alto top-1 accuracy (83,19 %).
- Riesgo de confusión entre clases visualmente similares: overcast y partly cloudy presentan F1 en torno al 67 %, lo que sugiere dificultad para separar condiciones nubosas.
- El modelo está entrenado exclusivamente sobre BDD100K, por lo que su generalización a otras cámaras, resoluciones, países o condiciones de iluminación no está validada.
- No se documentan sesgos geográficos ni demográficos, pero al derivar de BDD100K (dataset de conducción mayoritariamente estadounidense) puede heredar sesgos de ese dominio.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza, especialmente en clases poco representadas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; los resultados de benchmarks no están verificados de forma independiente.
- No apto para tareas de texto, razonamiento, código o agentes; su uso está limitado a clasificación de imágenes.
- La fecha de creación del repositorio (2026) y la falta de descargas (33) y likes (0) sugieren un modelo reciente y con poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-repvit_m1_5
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset BDD100K-Weather-Classification: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Modelo base en timm: https://huggingface.co/timm/repvit_m1_5.dist_300e_in1k
- Paper de RepViT: https://arxiv.org/abs/2307.09283
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
