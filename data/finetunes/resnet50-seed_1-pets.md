# finetunes/resnet50-seed_1-pets

## Resumen

`resnet50-seed_1-pets` es un modelo de clasificación de imágenes basado en ResNet-50, desarrollado por el usuario `finetunes` como parte de un conjunto de cinco ejecuciones (semillas 0 a 4) destinadas a estudiar la multiplicidad predictiva. Se trata de un ajuste fino completo de `microsoft/resnet-50` sobre el conjunto de datos Oxford-IIIT Pet (37 clases de razas de perros y gatos), con una cabeza de clasificación nueva.

El modelo tiene 23,6 millones de parámetros y una entrada de 224 píxeles. Su relevancia es metodológica más que de rendimiento bruto: al mantener fijos el backbone, los datos y los hiperparámetros y variar únicamente la semilla de ajuste fino, permite analizar la variabilidad de las predicciones entre modelos equivalentes. Se publica con licencia Apache 2.0 y en formato safetensors compatible con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional residual) |
| Parametros totales | 23.636.965 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 224x224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-50 estándar, una red convolucional residual con bloques de cuello de botella, tomada de `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`. Se realizó un ajuste fino completo con una cabeza de clasificación nueva para las 37 clases del conjunto `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenando sobre el split `train` y evaluando sobre `test`.

El entrenamiento usó entradas de 224 píxeles con `RandomResizedCrop` de escala [0.5, 1.0] y volteo horizontal durante el entrenamiento, y redimensionado a 256 con recorte central en evaluación. Se entrenó durante 10 épocas con tamaño de lote 32, optimizador AdamW con tasa de aprendizaje 0,0003, decaimiento de peso 0,05 (sin aplicarlo a sesgos ni normas), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hubo selección de modelo: se publica el modelo de la última época. El tiempo de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de ajuste fino empleada es 1.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos del conjunto Oxford-IIIT Pet.
- Generación de logits por clase (el repositorio incluye `eval_logits.npy` con los logits de cada ejemplo del split `test`, en orden del conjunto de datos).
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de procesamiento de audio o vídeo.

## Casos de uso

- Clasificación de razas de mascotas en aplicaciones de consumo: el modelo identifica la raza de un perro o gato a partir de una foto, con una precisión del 92,67 % en el conjunto de prueba, suficiente para funciones de etiquetado automático en galerías o apps de adopción.
- Estudio de multiplicidad predictiva: al existir cinco ejecuciones con la misma configuración y distinta semilla, se pueden comparar los logits de cada una para medir el desacuerdo entre modelos equivalentes en ejemplos concretos.
- Análisis de incertidumbre y calibración: los logits publicados en `eval_logits.npy` permiten calcular métricas de confianza, curvas de calibración o matrices de confusión sin necesidad de volver a ejecutar la inferencia.
- Línea base reproducible para experimentos de ajuste fino: el repositorio incluye código de entrenamiento, configuración y `uv.lock`, por lo que sirve como referencia para validar pipelines de entrenamiento deterministas.
- Filtrado y organización de conjuntos de imágenes: en un pipeline de gestión de datos, el modelo puede etiquetar automáticamente lotes de imágenes de mascotas para su posterior revisión o agrupación.
- Educación y demostraciones de visión por computador: por su tamaño reducido (23,6 M de parámetros) y su entrenamiento rápido (1,2 minutos), es adecuado para talleres y tutoriales sobre ajuste fino de CNN con `transformers`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Split |
|---|---|---|
| Accuracy | 0,9267 | test |
| Macro F1 | 0,9260 | test |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (23,6 M de parámetros, unos 95 MB de pesos en fp32); el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, exportación a ONNX o TorchScript (no documentada en la model card), y despliegue mediante endpoints compatibles con `transformers`.
- Latencia y throughput estimados: no disponibles. El único dato temporal es el tiempo de entrenamiento de 1,2 minutos para 10 épocas en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en pets | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_1-pets` | 23,6 M | Imagen 224x224 | Accuracy 0,9267; macro F1 0,9260 (test) | Apache 2.0 | Hugging Face |
| `microsoft/resnet-50` (modelo base) | 25,6 M | Imagen 224x224 | No disponible (clasificación ImageNet-1k, no ajustado a pets) | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie `finetunes/resnet50-seed_*-pets` | 23,6 M | Imagen 224x224 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en el conjunto Oxford-IIIT Pet dentro de la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en las 37 clases del conjunto Oxford-IIIT Pet; no es un clasificador genérico de imágenes.
- Las métricas declaradas (accuracy 0,9267 y macro F1 0,9260) no están verificadas por un tercero.
- No hubo selección de modelo: se publica el estado tras la última época, lo que puede no ser el punto óptimo de generalización.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU y pila de software (NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801, PyTorch 2.16.0, transformers 5.27.1).
- No se han documentado sesgos específicos, pero al entrenarse sobre un conjunto de razas de mascotas, el rendimiento puede degradarse en imágenes con condiciones de iluminación, ángulos o especies distintas a las del conjunto.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- El modelo no procesa texto ni otros idiomas; las etiquetas de idioma no aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_1-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Conjunto de datos: https://huggingface.co/datasets/timm/oxford-iiit-pet
