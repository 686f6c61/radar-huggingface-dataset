# finetunes/resnet18_scratch-seed_13-waterbirds

## Resumen

`resnet18_scratch-seed_13-waterbirds` es una red neuronal convolucional ResNet-18 entrenada desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos Waterbirds para una tarea de clasificación de imágenes binaria (dos clases: ave terrestre y ave acuática). Lo publica el usuario `finetunes` del Hub de Hugging Face como parte de una familia de 20 ejecuciones con la misma arquitectura, datos e hiperparámetros que solo difieren en la semilla de entrenamiento (semillas 0 a 19), con el objetivo de estudiar la multiplicidad predictiva en modelos de clasificación de imágenes.

El modelo resuelve el problema de clasificación de aves en imágenes bajo un escenario con correlaciones espurias entre atributos y etiquetas, que es precisamente lo que evalúa Waterbirds. Su relevancia actual no está en el rendimiento absoluto, sino en su carácter reproducible y trazable: incluye la semilla exacta, los commits de los repositorios de arquitectura y de datos, las versiones de las librerías y los artefactos auxiliares `eval_logits.npy` y `eval_embeddings.npy` para cada ejemplo del conjunto de test. La arquitectura es una ResNet-18 convolucional con 11.187.138 parámetros de pesos completos como metadato del Hub y entrada de imagen a 128 px.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (convolucional, configuración de `microsoft/resnet-18` sin pesos preentrenados) |
| Parametros totales | 11.187.138 (metadato de pesos completos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imágenes; entrada de 128 x 128 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`); artefactos adicionales `eval_logits.npy` y `eval_embeddings.npy` |

## Arquitectura y entrenamiento

Se trata de una ResNet-18 estándar de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) inicializada aleatoriamente y entrenada desde cero con `RandomResizedCrop` (escala 0,35 a 1,0) más flip horizontal durante entrenamiento y un preprocesado de evaluación con resize a 146 y center crop a 128. El entrenamiento se realizó sobre el split `train` de `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`) y se evaluó en el split `test`. La configuración contempla 40 épocas, batch de 64, AdamW con lr 0,001 y weight decay 0,05 (sin aplicar a sesgos ni norm layers), 10% de warmup seguido de decaimiento cosine, gradient clipping de 1,0 y autocast bf16.

El modelo forma parte de una serie de 20 ejecuciones con semillas 0 a 19 que comparten arquitectura, dataset e hiperparámetros; esta variante corresponde a la semilla 13. Se publica el estado tras la última época, sin selección de modelo. El entrenamiento duró 1,8 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, y la reproducibilidad se garantiza mediante el registro del commit del repositorio, las versiones de las librerías y `uv.lock`; la igualdad bit a bit solo es esperable en la misma GPU y stack de software. No se documenta uso de RLHF, DPO ni entrenamiento adversarial de grupos.

## Capacidades

- Clasificación de imágenes en dos clases (ave terrestre frente a ave acuática) sobre entradas de 128 x 128 px.
- Inferencia en pipeline de clasificación de imágenes de `transformers` con `pipeline("image-classification")`.
- Exposición de logits por ejemplo (`eval_logits.npy`) y embeddings de la capa lineal final (`eval_embeddings.npy`) en el conjunto de test, en el orden del dataset.
- Reproducibilidad determinista bajo condiciones de hardware y software idénticas.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modo thinking.

## Casos de uso

- Análisis de multiplicidad predictiva: al existir 20 ejecuciones con la misma arquitectura y dataset y solo la semilla distinta, el modelo se emplea para comparar predicciones, logits y embeddings entre semillas y cuantificar la dispersión de las decisiones del clasificador.
- Estudio de sesgo por atributo espurio: las métricas por grupo publicadas (por ejemplo, precisión de 0,1324 en waterbird/land frente a 0,9761 en landbird/land) permiten analizar la dependencia del modelo respecto al fondo en lugar de a la forma del ave.
- Nodo de referencia en experimentos de reproducibilidad: la semilla, commits, versiones y hardware documentados hacen del modelo una línea base verificable en estudios de reproducibilidad de aprendizaje profundo.
- Clasificación binaria rápida de imágenes de aves en pipelines académicos: con 11 millones de parámetros y 128 px de entrada, la inferencia cabe en entornos de muy baja VRAM para tareas docentes o de prototipado.
- Extracción de embeddings para análisis exploratorio: el archivo `eval_embeddings.npy` con los vectores de la última capa lineal permite visualizar la separación de clases en el conjunto de test o estudiar la geometría del espacio de representación.
- Generación de datos de entrenamiento de depuración: la comparación de logits entre semillas puede servir para seleccionar ejemplos ambiguos o mal clasificados que alimenten técnicas de depuración de datos y de robustez por grupo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,6595 |
| Macro F1 | 0,5745 |
| Worst-group accuracy | 0,1324 |
| Accuracy (landbird/land) | 0,9761 |
| Accuracy (landbird/water) | 0,4452 |
| Accuracy (waterbird/land) | 0,1324 |
| Accuracy (waterbird/water) | 0,8271 |

No se han publicado otros resultados de benchmarks en la información disponible ni comparativas con modelos similares por parte del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 con 11,2 millones de parámetros y entradas de 128 x 128 px; aún menor en fp16 o bf16.
- GPU recomendadas: el modelo entrenó en una NVIDIA GeForce RTX 5070 Ti; para inferencia basta cualquier GPU consumer reciente e incluso CPU.
- Cabe en cualquier GPU consumer (por ejemplo, GTX 1660, RTX 2060, RTX 3060, RTX 4090) y en entornos sin GPU mediante CPU.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; al exportarse a otros formatos (ONNX, TorchScript) mediante la API estándar de `transformers`; no se documenta conversión a GGUF ni despliegue con vLLM, TGI u Ollama, y no sería el modo de uso natural para un modelo de visión de este tamaño.
- Latencia y throughput: no disponibles de forma explícita; el único dato relacionado es el tiempo de entrenamiento de 1,8 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy (waterbirds test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_13-waterbirds (este) | 11,2 M | 128 x 128 px | 0,6595 | Apache 2.0 | Hugging Face Hub |
| ResNet-18 (microsoft/resnet-18) | 11,7 M | 224 x 224 px (preentrenado ImageNet) | no disponible en waterbirds | Apache 2.0 | Hugging Face Hub |
| Otras semillas de la serie `finetunes` (seeds 0–19) | 11,2 M | 128 x 128 px | no disponible individualmente | Apache 2.0 | Hugging Face Hub |

No se dispone de resultados comparables de otras arquitecturas sobre `grodino/waterbirds` en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en el grupo más difficile es muy bajo: la peor precisión por grupo (waterbird/land) es 0,1324, lo que indica una fuerte dependencia del fondo y no de la forma del ave; no debe usarse como clasificador fiable en producción sin mitigación de sesgo.
- La `worst-group accuracy` de 0,1324 frente a una `accuracy` global de 0,6595 señala un desequilibrio severo entre grupos.
- Al entrenarse desde cero con solo 40 épocas y sin selección de modelo, no se cuenta con un modelo calibrado ni validado fuera del split `test` de Waterbirds.
- El modelo solo está entrenado para 128 px de entrada y para dos clases definidas por el dataset; no es un clasificador de aves general.
- Riesgo de alucinación en el sentido de falsos positivos y negativos: las salidas son logits de dos clases y pueden ser sobreconfiadas, especialmente en fondo y grupos minoritarios.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan las condiciones de atribución requeridas por el dataset de origen en la información disponible.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y stack de software; no se asegura equivalencia exacta en otros equipos.
- El repositorio figura con tamaño de 0,0 GB en el Hub, por lo que conviene verificar el contenido descargado antes de integrarlo en pipelines automatizados.
- Al ser una ejecución única de una serie de 20 semillas, un uso responsable debe acompañarse de las demás ejecuciones para no tomar decisiones basadas en una sola trayectoria de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_13-waterbirds
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset Waterbirds: https://huggingface.co/datasets/grodino/waterbirds
- Repositorio de código de entrenamiento: subcarpeta `training/` del repositorio del modelo (commit `a7a435d982a734732e9a7c268fb509f26012785d`)
