# finetunes/resnet18_scratch-seed_10-pets

## Resumen

`resnet18_scratch-seed_10-pets` es un modelo de clasificación de imágenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el dataset `timm/oxford-iiit-pet`, que contiene 37 razas de mascotas (perros y gatos). Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones idénticas en arquitectura, datos e hiperparámetros que solo difieren en la semilla de entrenamiento (seeds 0 a 19), concebidas para estudiar la multiplicidad predictiva: cuánto varían las predicciones de modelos igualmente válidos según la semilla.

El modelo tiene 11.205.093 parámetros y un tamaño de entrada de 128 px. En el split de test alcanza una accuracy de 0,6220 y un macro F1 de 0,6202 según los datos declarados por el autor. Es relevante no por su rendimiento absoluto, sino por su carácter reproducible y controlado: constituye una pieza de un experimento metodológico sobre variabilidad inter-semilla, con logits y embeddings de evaluación publicados junto a los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales), configuración `microsoft/resnet-18` @ `65a5785d9156231087c481e0c7dd33a5ff6f7e3e` |
| Parametros totales | 11.205.093 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada de 128 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

ResNet-18 es una red convolucional residual de 18 capas (17 convolucionales más una capa lineal de clasificación) con bloques residuales de dos capas y conexiones skip. En este caso se usa únicamente la configuración de la arquitectura de Microsoft, sin pesos preentrenados: la inicialización es aleatoria y el modelo se entrena desde cero sobre las 37 clases de `timm/oxford-iiit-pet` (dataset en el commit `089695c834a7deb60505b7cc506672db1c31a6aa`).

El pipeline de entrenamiento usa entradas de 128 px con `RandomResizedCrop` de escala [0,35, 1,0] y flip horizontal durante el entrenamiento, y resize a 146 px más center crop en evaluación. Se entrenan 60 épocas con batch de 64, AdamW con learning rate 0,001 y weight decay 0,05 (sin aplicar a sesgos ni capas de normalización), warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No hay selección de modelo: se publica el modelo tras la última época. El entrenamiento completo tarda 2,4 minutos en una NVIDIA GeForce RTX 5070 Ti. La semilla de entrenamiento es 10 y se habilitaron algoritmos deterministas, de modo que la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y stack de software. Junto a los pesos se publican `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la última capa lineal para esos mismos ejemplos).

## Capacidades

- Clasificación de imágenes en 37 clases de razas de mascotas (perros y gatos) del dataset Oxford-IIIT Pet.
- Extracción de características: los embeddings de la penúltima capa están disponibles y pueden usarse para tareas downstream (similitud, clustering, transferencia).
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un clasificador de visión puro.
- Capacidad metodológica: forma parte de una serie de 20 semillas para analizar multiplicidad predictiva e incertidumbre epistémica en modelos de clasificación.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de este seed 10 con los de los seeds 0-19 sobre el mismo split de test para medir cuántos ejemplos cambian de predicción entre modelos equivalentes y cuantificar la incertidumbre asociada a la semilla.
- Baseline de referencia en experimentos de reproducibilidad: al incluir código de entrenamiento, `uv.lock` y versiones exactas de paquetes, sirve como punto de partida verificable para replicar resultados en otras GPUs y medir desviaciones numéricas.
- Clasificación de razas de mascotas en una aplicación de demostración: el pipeline de `transformers` permite clasificar una imagen en las 37 clases con una línea de código, adecuado para prototipos o entornos educativos.
- Extracción de embeddings para búsqueda visual: los embeddings de la última capa lineal publicados (y los generados en inferencia) permiten indexar imágenes de mascotas y recuperar las más similares por distancia coseno.
- Análisis de calibración y confianza: los logits por ejemplo de test permiten estudiar la relación entre confianza del modelo y acierto, útil para investigar técnicas de calibración en clasificadores entrenados desde cero.
- Enseñanza de visión por computador: por su tamaño reducido (11,2 M de parámetros), su entrenamiento de 2,4 minutos y su licencia permisiva, es un ejemplo práctico para ilustrar entrenamiento desde cero, aumento de datos y evaluación en un dataset estándar.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| timm/oxford-iiit-pet (37 clases) | test | Accuracy | 0,6220 |
| timm/oxford-iiit-pet (37 clases) | test | Macro F1 | 0,6202 |

No se han publicado en la información disponible resultados de benchmarks adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 11,2 M de parámetros; en float32 ocupa aproximadamente 45 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (incluso en CPU).
- GPU recomendadas: cualquiera con al menos 1 GB de VRAM; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti (2,4 minutos para 60 épocas), pero el entrenamiento es viable en GPUs consumer de gama media.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente; también en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, endpoints de Hugging Face (etiqueta `endpoints_compatible`), exportación a ONNX o TorchScript no documentada en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrenamiento | Accuracy en pets (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_10-pets | 11,2 M | Desde cero, 60 épocas, 128 px | 0,6220 | Apache-2.0 | Hugging Face |
| microsoft/resnet-18 | 11,7 M (arquitectura de referencia) | Preentrenado en ImageNet-1k | no disponible en la información | Apache-2.0 | Hugging Face |
| Otros seeds de la serie finetunes (0-19) | 11,2 M | Idéntico salvo semilla | no disponible (solo seed 10 declarado) | Apache-2.0 | Hugging Face |

El modelo de referencia `microsoft/resnet-18` preentrenado en ImageNet suele superar con claridad a un ResNet-18 entrenado desde cero en datasets pequeños como Oxford-IIIT Pet; no obstante, no se dispone de la métrica concreta en la información proporcionada, por lo que no se incluye comparación numérica.

## Limitaciones y advertencias

- Rendimiento moderado: 0,622 de accuracy en 37 clases indica un clasificador básico; un ResNet preentrenado y ajustado fino probablemente lo supere ampliamente.
- Riesgo de alucinación en sentido laxo: como clasificador, siempre asigna una de las 37 clases con una probabilidad, incluso ante imágenes que no son mascotas o de razas fuera del catálogo.
- Sesgos: el dataset Oxford-IIIT Pet tiene una distribución concreta de razas, ángulos e iluminación; el modelo puede degradarse fuera de esa distribución.
- Sin selección de modelo: se publica el estado tras la última época, sin validación cruzada ni early stopping, lo que puede no ser el mejor checkpoint de la ejecución.
- Reproducibilidad bit a bit limitada: solo se garantiza en el mismo modelo de GPU (RTX 5070 Ti) y el mismo stack de software (CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1).
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales conocidas.
- Entrada fija a 128 px: no se documenta soporte para resoluciones mayores ni aumento de resolución en inferencia.
- No es un modelo multimodal ni de texto: no debe usarse para tareas fuera de clasificación y extracción de características visuales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_10-pets
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Código de entrenamiento: carpeta `training/` dentro del repositorio del modelo en Hugging Face.
