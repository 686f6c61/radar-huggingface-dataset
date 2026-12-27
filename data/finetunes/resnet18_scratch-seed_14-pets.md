# finetunes/resnet18_scratch-seed_14-pets

## Resumen

`resnet18_scratch-seed_14-pets` es un modelo de clasificación de imágenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos Oxford-IIIT Pet en su variante de 37 clases. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones (semillas 0 a 19) con idéntica arquitectura, datos e hiperparámetros, diseñadas específicamente para estudiar la multiplicidad predictiva: la variabilidad de las predicciones de modelos entrenados de forma casi idéntica salvo por la semilla.

El modelo tiene 11.205.093 parámetros, procesa entradas de 128 píxeles e incluye artefactos auxiliares (`eval_logits.npy` y `eval_embeddings.npy`, este último en float16) con las salidas del modelo sobre el split de test completo, lo que facilita análisis de calibración, incertidumbre y representaciones latentes sin reejecutar la inferencia. Es relevante como pieza de referencia reproducible (commit de código, versiones de librerías y hardware documentados) más que como clasificador de uso general, ya que su precisión es deliberadamente modesta al partir de pesos aleatorios y entrenarse solo 60 épocas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN convolucional con conexiones residuales) |
| Parametros totales | 11.205.093 |
| Parametros activos | No aplicable (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; entrada de 128 px) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones no documentadas) |
| Idiomas soportados | No disponibles (tarea de clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería evaluada: transformers) |

## Arquitectura y entrenamiento

ResNet-18 clásica: red convolucional residual de 18 capas con bloques BasicBlock, configurada desde `microsoft/resnet-18` en el commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`, pero sin cargar pesos preentrenados: la inicialización es aleatoria. La cabeza de clasificación produce 37 clases correspondientes a las razas del dataset `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), entrenado sobre `train` y evaluado sobre `test`.

Preprocesamiento a 128 píxeles: en entrenamiento, RandomResizedCrop con escala [0.35, 1.0] y flip horizontal; en evaluación, resize a 146 y center crop. Se entrenó 60 épocas con batch 64, AdamW con learning rate 0.001, weight decay 0.05 (sin aplicar a sesgos ni capas de normalización), warmup del 10 % seguido de decaimiento coseno, clipping de gradiente 1.0 y autocast en bf16. No hubo selección de modelo: se publica el modelo de la última época. El entrenamiento completo tardó 2,4 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801) con Python 3.13.18. La semilla de entrenamiento (init de pesos, aumentos, dropout y orden de datos) es 14; se activaron algoritmos deterministas y el autor advierte que la igualdad bit a bit solo cabe esperar en el mismo hardware y stack de software (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, scikit-learn 1.10.0, numpy 2.5.5, huggingface-hub 2.8.0).

## Capacidades

- Clasificación de imágenes en 37 clases de mascotas (razas de perros y gatos de Oxford-IIIT Pet).
- Inferencia directa con el pipeline `image-classification` de transformers.
- Artefactos de evaluación: logits por ejemplo del split de test (`eval_logits.npy`) en orden de dataset, y embeddings de la entrada a la capa lineal final (`eval_embeddings.npy`, float16).
- Estudio de multiplicidad predictiva: comparación entre las 20 semillas de la serie.
- No soporta tool calling, agentes, generación de texto, visión generativa, audio ni capacidades multilingües: es un clasificador de visión discriminativo.

## Casos de uso

- Estudio experimental de multiplicidad predictiva: entrenar o reutilizar las 20 semillas para medir cuánto varían las predicciones entre modelos casi idénticos, útil en investigación sobre incertidumbre y equidad.
- Análisis de calibración e incertidumbre: los `eval_logits.npy` permiten calcular softmax, calibración y curvas de confianza sin reejecutar inferencia.
- Extracción de características de imágenes de mascotas: los `eval_embeddings.npy` (entrada de la última capa lineal) sirven como representaciones para clustering, búsqueda por similitud o prototipado.
- Baseline reproducible para experimentos de entrenamiento desde cero: el repositorio incluye el código de entrenamiento completo y `uv.lock`, con lo que se puede replicar o contrastar con modelos preentrenados en igualdad de condiciones.
- Docencia y demostración de entrenamiento de CNNs: un pipeline completo de timm/datasets/transformers en menos de tres minutos de GPU, útil como ejemplo de buenas prácticas de reproducibilidad.
- Evaluación de una alternativa ligera a modelos con backbone preentrenado: comparar la precisión (0,6231) con ResNet-18 preentrenado o con cache de ImageNet informa cuánta señal aporta la inicialización.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Split | Conjunto de datos | Tarea |
|---|---|---|---|---|
| Accuracy | 0.6231 | test | timm/oxford-iiit-pet (37 clases) | image-classification |
| Macro F1 | 0.6213 | test | timm/oxford-iiit-pet (37 clases) | image-classification |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos; los únicos datos son los dos anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de 50-100 MB en fp32 (11,2 M de parámetros ≈ 45 MB en fp32), más overhead de runtime de PyTorch y el pipeline; no supera 1 GB en la práctica.
- GPU recomendadas: cualquier GPU moderna (T4, L4, A10, RTX 3060 o superior); el modelo original se entrenó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer y en CPU: es un modelo lo bastante pequeño para ejecutarse en un portátil sin GPU dedicada.
- Opciones de despliegue: pipeline de transformers, Hugging Face Inference Endpoints (tag `endpoints_compatible`), TorchScript/ONNX tras exportación; no se documentan recetas de vLLM, llama.cpp u Ollama (no aplicables a este clasificador).
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica 2,4 minutos para el entrenamiento de 60 épocas en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en Oxford-IIIT Pet (37 clases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_14-pets (este) | 11,2 M | 128 px | Accuracy 0,6231 / macro F1 0,6213 | Apache 2.0 | Hugging Face Hub |
| microsoft/resnet-18 (preentrenado en ImageNet) | 11,7 M | Resolución variable | No disponible en la información proporcionada | Apache 2.0 | Hugging Face Hub |
| Otras semillas de la serie `finetunes` (0-19) | 11,2 M | 128 px | Solo semilla 14 documentada (0,6231) | Apache 2.0 | Hugging Face Hub |

No se dispone de más comparativas fiables para esta categoría y dataset en la información proporcionada.

## Limitaciones y advertencias

- Precisión moderada: entrenado desde cero con 60 épocas, su accuracy de 0,6231 queda lejos de lo que se obtiene normalmente con backbones preentrenados en ImageNet.
- Dominio y idioma limitados: solo clasifica las 37 razas de Oxford-IIIT Pet; no generaliza a otras tareas de visión ni a texto.
- Riesgo de sesgo: el dataset Oxford-IIIT Pet tiene una distribución de razas y fotografías concreta; el modelo puede fallar en imágenes de otro dominio o con condiciones distintas.
- Calibración: los logits pueden estar mal calibrados al no haber selección de modelo ni ajuste posterior; conviene calibrar si se usa en producción.
- Sin garantías de reproducibilidad bit a bit fuera del hardware y stack de software del autor (el determinismo solo se garantiza en la misma GPU y versiones).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni mantenimiento; el modelo se publica como artefacto de investigación.
- Artefactos auxiliares: la model card no define el formato exacto de `eval_logits.npy` (por ejemplo, dtype) ni el orden de clases; habría que verificarlo antes de usar los logits o embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_14-pets
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
