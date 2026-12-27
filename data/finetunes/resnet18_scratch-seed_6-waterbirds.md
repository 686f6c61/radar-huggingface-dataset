# finetunes/resnet18_scratch-seed_6-waterbirds

## Resumen

`finetunes/resnet18_scratch-seed_6-waterbirds` es una red neuronal convolucional ResNet-18 entrenada desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos Waterbirds, una tarea de clasificación de imágenes binaria que distingue entre aves terrestres y aves acuáticas. Lo publica el usuario `finetunes` como parte de una familia de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparámetros y difieren únicamente en la semilla de entrenamiento.

El objetivo del artefacto no es ofrecer un clasificador de propósito general, sino servir como material reproducible para estudiar multiplicidad predictiva: cómo modelos con el mismo diseño y los mismos datos discrepan entre sí en sus predicciones. Por eso el repositorio incluye, además de los pesos, los logits (`eval_logits.npy`) y las embeddings de la penúltima capa (`eval_embeddings.npy`) para cada ejemplo del split de test.

Su relevancia radica en el sesgo de correlación espuria característico de Waterbirds: el modelo logra un 0,9761 de precisión en el grupo landbird/land pero solo un 0,1838 en waterbird/land, lo que lo convierte en un caso de estudio útil sobre atajos aprendidos y sobre cómo cuantificarlos de forma sistemática.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, convolucional) |
| Parametros totales | 11.187.138 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de 128x128 píxeles) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponibles (tarea de clasificación de imágenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Se utiliza la configuración de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) sin cargar pesos preentrenados: la inicialización es aleatoria. El pipeline de entrenamiento y evaluación opera con imágenes de 128 píxeles. En entrenamiento se aplica `RandomResizedCrop` con rango de escala [0,35, 1,0] y flip horizontal; en evaluación, redimensionado a 146 píxeles seguido de center crop.

El conjunto es `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), con dos clases, entrenado sobre el split `train` y evaluado sobre `test`. El entrenamiento dura 40 épocas con batch de 64, optimizador AdamW con learning rate 0,001, weight decay 0,05 sin aplicar a sesgos ni normas, warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No hay selección de modelo: se publica el estado tras la última época. El tiempo de entrenamiento fue de 1,8 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2.

La reproducibilidad está documentada a nivel de paquetes (`accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0, `transformers` 5.27.1), commit del repositorio (`a7a435d982a734732e9a7c268fb509f26012785d`) y semilla de entrenamiento (6), que controla inicialización de pesos, aumento de datos, dropout y orden de los datos. Se activaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y con la misma pila de software.

## Capacidades

- Clasificación de imágenes binaria (aves terrestres frente a aves acuáticas) a 128x128 píxeles, mediante `pipeline("image-classification")` de transformers.
- Exposición de logits y de embeddings de la entrada de la última capa lineal para cada ejemplo del split de test, útiles para análisis de incertidumbre y multiplicidad predictiva.
- Integración estándar con el ecosistema transformers (compatible con endpoints del Hub).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Estudio de multiplicidad predictiva: el repositorio es una de las 20 ejecuciones con distinta semilla y el mismo resto de condiciones, de modo que permite medir la discrepancia entre modelos equivalentes sobre el mismo split de test usando los logits almacenados.
- Análisis de sesgos y atajos aprendidos: las métricas por grupo (0,9761 en landbird/land frente a 0,1838 en waterbird/land) permiten cuantificar cuánto depende el modelo del fondo del ave en lugar de la propia ave.
- Línea base para técnicas de debiasing: sirve como referencia de un ResNet-18 entrenado desde cero contra la que comparar métodos de reentrenamiento, reweighting o regularización de grupos.
- Docencia y experimentación en visión por computador: el entrenamiento completo cuesta 1,8 minutos en una RTX 5070 Ti, lo que facilita reproducir el flujo de principio a fin en un curso o taller.
- Validación de pipelines de reproducibilidad: al documentar semillas, commits y versiones, es un caso de prueba realista para verificar que un entorno de entrenamiento reproduce resultados dentro de la tolerancia esperada.
- Extracción de características de dominio específico: las embeddings de 512 dimensiones de la penúltima capa pueden reutilizarse como representación fija para tareas auxiliares sobre imágenes de aves, aunque su calidad está limitada por el entrenamiento desde cero y por el sesgo del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `grodino/waterbirds` (métricas no verificadas por terceros):

| Metrica | Valor |
|---|---|
| Accuracy | 0,6771 |
| Macro F1 | 0,5930 |
| Worst-group accuracy | 0,1838 |
| Accuracy, landbird/land | 0,9761 |
| Accuracy, landbird/water | 0,4776 |
| Accuracy, waterbird/land | 0,1838 |
| Accuracy, waterbird/water | 0,8209 |

No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en fp32: los 11,2 millones de parámetros ocupan aproximadamente 45 MB de pesos, con un pico de VRAM muy bajo (del orden de cientos de MB incluyendo activaciones y overhead del runtime para un batch pequeño).
- Cabe en cualquier GPU consumer: RTX 4090, RTX 5070 Ti, RTX 3060, así como en CPU sin problemas, dado el tamaño del modelo y la resolución de 128x128.
- GPU recomendadas para entrenamiento: el autor documenta 1,8 minutos de entrenamiento en una RTX 5070 Ti con bf16, por lo que cualquier GPU moderna con soporte de bf16 (A100, H100, L40S, RTX 40xx o 50xx) es más que suficiente.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, servidores de inferencia compatibles con endpoints del Hub, exportación a TorchScript/ONNX no documentada por el autor pero viable dada la arquitectura CNN estándar.
- Latencia y throughput: no disponible en la información proporcionada; por el tamaño del modelo se espera inferencia en el orden de milisegundos por imagen en GPU, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy en Waterbirds (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_6-waterbirds` | 11,19 M | 128x128 px | 0,6771 (worst-group 0,1838) | Apache 2.0 | Hugging Face |
| Otras ejecuciones `finetunes/resnet18_scratch-seed_*-waterbirds` | 11,19 M | 128x128 px | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` (preentrenado en ImageNet-1k) | 11,69 M | 224x224 px | no disponible para Waterbirds | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgo de correlación espuria muy pronunciado: la precisión en el grupo waterbird/land (0,1838) es prácticamente la de una clasificación degenerada, mientras que landbird/land alcanza 0,9761; el modelo probablemente se apoya en el fondo en lugar de en el ave.
- La precisión global (0,6771) y el macro F1 (0,5930) son modestos, coherentes con un entrenamiento desde cero en un conjunto de tamaño limitado.
- Entrenado únicamente sobre dos clases de Waterbirds; no es un clasificador de propósito general y no debe extrapolarse a otros dominios de imagen.
- Publica el estado de la última época sin selección de modelo ni validación intermedia, lo que puede no ser el punto óptimo de la curva de entrenamiento.
- Reproducción bit a bit solo garantizada en el mismo modelo de GPU y con la misma pila de software; en otra GPU pueden aparecer diferencias numéricas.
- Al ser una de 20 ejecuciones destinadas a estudiar multiplicidad predictiva, no debe tratarse como un modelo de producción consolidado.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las condiciones del conjunto `grodino/waterbirds` y de los datos originales de Waterbirds antes de un despliegue comercial.
- La model card no documenta distribución de sesgos demográficos ni evaluación fuera del split de test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_6-waterbirds
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Conjunto de datos: https://huggingface.co/datasets/grodino/waterbirds
- Código de entrenamiento y `uv.lock`: carpeta `training/` del repositorio del modelo (https://huggingface.co/finetunes/resnet18_scratch-seed_6-waterbirds/tree/main/training)
