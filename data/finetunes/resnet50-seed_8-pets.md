# finetunes/resnet50-seed_8-pets

## Resumen

`resnet50-seed_8-pets` es un modelo de clasificación de imágenes basado en una red neuronal convolucional ResNet-50, desarrollado por el usuario `finetunes` a partir del checkpoint base `microsoft/resnet-50`. Ha sido ajustado (fine-tuning completo) sobre el conjunto de datos Oxford-IIIT Pet (`timm/oxford-iiit-pet`), que contiene 37 clases de razas de perros y gatos, y resuelve específicamente la tarea de clasificar imágenes en dichas categorías.

El modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparámetros, y difieren únicamente en la semilla de ajuste. Su propósito es el estudio de la multiplicidad predictiva (predictive multiplicity) en modelos de visión por ordenador. Cuenta con aproximadamente 23,6 millones de parámetros, formato de pesos safetensors y licencia Apache 2.0.

Su relevancia radica en su utilidad como elemento reproducible para investigación sobre variabilidad de resultados: incluye `eval_logits.npy` y `eval_embeddings.npy` para analizar las predicciones de cada semilla sobre el conjunto de test.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional) |
| Parámetros totales | 23.636.965 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de 224 px) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una ResNet-50 convolucional con una nueva cabeza de clasificación lineal ajustada a las 37 clases del conjunto `timm/oxford-iiit-pet`. El backbone parte del checkpoint `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`). El ajuste es completo (full fine-tune), no congelando capas del backbone.

El entrenamiento utilizó imágenes de 224 px con `RandomResizedCrop` con escala [0,5, 1,0] y volteo horizontal; en evaluación, redimensionado a 256 y recorte central. Se ejecutaron 10 épocas con batch 32, optimizador AdamW con learning rate 0,0003, weight decay 0,05 (no aplicado a sesgos ni capas norm), warmup del 10 % seguido de decaimiento coseno, recorte de gradientes de 1,0 y autocast bf16. No hubo selección de modelo: se publica el modelo tras la última época. El tiempo de entrenamiento fue de 1,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2). La semilla de ajuste empleada fue 8; los algoritmos deterministas se activaron, esperándose igualdad bit a bit solo en el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificación de imágenes en 37 clases de razas de perros y gatos (conjunto Oxford-IIIT Pet).
- Inferencia directa mediante `pipeline("image-classification", ...)` de `transformers`.
- Utilidad para investigación de multiplicidad predictiva: proporciona logits y embeddings en `eval_logits.npy` y `eval_embeddings.npy`, en orden del conjunto de test.
- No dispone de capacidades de generación de texto, tool calling, razonamiento multi-paso, multilingüismo ni visión multimodal generativa; es un clasificador puramente discriminativo.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Investigación sobre multiplicidad predictiva: el modelo es una de las 20 semillas diseñadas para medir cuán variable es la predicción entre inicializaciones de la cabeza y orden de datos, permitiendo analizar discrepancias en `eval_logits.npy` y `eval_embeddings.npy`.
- Clasificación de razas de mascotas en aplicaciones de consumo: con 0,9272 de accuracy en test, puede integrarse en apps de identificación de razas de perros y gatos a partir de una imagen.
- Sistemas de filtrado y etiquetado automático de imágenes de mascotas en plataformas de fotos: etiquetar automáticamente una base de datos con las 37 clases del dataset.
- Baseline reproducible para nuevos experimentos: al incluir código, configuración y `uv.lock`, sirve como punto de partida reproducible para comparar nuevas técnicas de ajuste con semilla fija 8.
- Componente de enrutamiento en pipelines de visión: clasificar imágenes de mascotas para dirigir la foto a un procesador posterior específico (p. ej., modelo de mayor resolución para la raza detectada).
- Docencia y pruebas de reproducibilidad: demostrar la propiedad de determinismo y la variación entre semillas en un entorno controlado con un modelo de bajo coste (0,1 GB) y entrenamiento de 1,2 minutos.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Métrica (split test) | Valor |
|---|---|
| Accuracy | 0,9272 |
| Macro F1 | 0,9262 |

No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,1 GB, por lo que la inferencia en precisión completa puede caber en cualquier GPU consumer con 4 GB o menos de VRAM; en práctica, se entrenó en una NVIDIA GeForce RTX 5070 Ti en solo 1,2 minutos.
- GPU recomendadas: la RTX 5070 Ti es la GPU documentada por el autor; cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente para inferencia y para reproducir el ajuste.
- Cabe en GPU de consumo: sí, ampliamente.
- Opciones de despliegue: pipeline de `transformers` (como se documenta en la model card); no se mencionan opciones como vLLM o llama.cpp para este modelo de visión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de comparación con metodologías idénticas. Como referencia estructural:

| Modelo | Parámetros | Contexto/secuencia | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_8-pets | 23,6 M | imagen 224 px | Oxford-IIIT Pet (37 clases) | Apache 2.0 | Hugging Face |
| microsoft/resnet-50 (base) | ~25,6 M | imagen 224 px | ImageNet-1k (1000 clases) | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (0–19) | 23,6 M | imagen 224 px | Oxford-IIIT Pet | Apache 2.0 | Hugging Face |

No hay modelos comparables con resultados de benchmark publicados dentro de la información disponible.

## Limitaciones y advertencias

- Solo clasifica 37 clases de razas de perros y gatos; no generaliza a otras categorías fuera del conjunto Oxford-IIIT Pet.
- Riesgo de alucinación en sentido de falsos positivos: cualquier imagen de entrada se asigna a una de las 37 clases, sin mecanismo de rechazo ni clase "desconocido".
- No hay datos de sesgos documentados; al entrenarse solo con razas de perro y gato, el modelo no está caracterizado para dominios distintos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso; no se especifican restricciones adicionales.
- La accuracy (0,9272) y el macro F1 (0,9262) no están verificados por un evaluador independiente.
- La reproducibilidad bit a bit solo está garantizada en el mismo modelo de GPU (RTX 5070 Ti) y stack de software; en otros entornos se espera variación numérica.
- No se han documentado cuantizaciones; la model card no describe versiones GGUF ni int8.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/finetunes/resnet50-seed_8-pets
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Repositorio de código de entrenamiento: incluido en el directorio `training/` del repositorio (commit `a7a435d982a734732e9a7c268fb509f26012785d`), accesible desde la página del modelo.
