# finetunes/resnet18_scratch-seed_8-cifar10

## Resumen

`finetunes/resnet18_scratch-seed_8-cifar10` es una red neuronal convolucional ResNet-18 entrenada desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto de datos CIFAR-10 de 10 clases. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones idénticas en arquitectura, datos e hiperparámetros que solo difieren en la semilla de entrenamiento (semillas 0 a 19), concebida para estudiar multiplicidad predictiva: cuánto varía la predicción de un mismo modelo según la inicialización y el orden de los datos.

El modelo clasifica imágenes de 32x32 píxeles (redimensionadas a 128 px durante el entrenamiento y la evaluación) en las diez categorías de CIFAR-10 (avión, coche, pájaro, gato, ciervo, perro, rana, caballo, barco y camión). Alcanza una precisión de 0,925 y un F1 macro de 0,9248 en el split de test, con una arquitectura de 11,19 millones de parámetros.

Su relevancia es metodológica más que de producto: es un punto de referencia reproducible (semilla 8, código y entorno versionados) para medir incertidumbre y desacuerdo entre modelos, y además incluye las logits y los embeddings de la última capa para todo el conjunto de test, lo que facilita análisis de calibración, ensembles y estudios de multiplicidad sin necesidad de reejecutar la inferencia. No es un modelo de propósito general: está especializado exclusivamente en clasificación de imágenes de CIFAR-10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (configuración de `microsoft/resnet-18`, inicialización aleatoria) |
| Parametros totales | 11.191.242 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen de 128 px en entrenamiento/evaluación) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (modelo de clasificación de imágenes, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`); artefactos adicionales `eval_logits.npy` y `eval_embeddings.npy` (float16) |

## Arquitectura y entrenamiento

ResNet-18 estándar: red convolucional con bloques residuales de identidad y proyección, normalización por lotes y una capa lineal final de 10 salidas (una por clase de CIFAR-10). Se toma únicamente la configuración de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), sin cargar pesos preentrenados. La entrada se procesa a 128 px; en entrenamiento se aplica `RandomResizedCrop` con escala [0,35, 1,0] y volteo horizontal, y en evaluación se redimensiona a 146 px y se recorta al centro.

El entrenamiento usa el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) durante 30 épocas, con tamaño de lote 128, optimizador AdamW con tasa de aprendizaje 0,001 y decaimiento de peso 0,05 (sin aplicar a sesgos ni capas de normalización), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No hay selección de modelo: se publica el modelo de la última época. La ejecución completa tardó 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con semilla de entrenamiento 8 (inicialización de pesos, aumento de datos, dropout y orden de los datos). El código, la configuración y el `uv.lock` están en la carpeta `training/` del repositorio, con algoritmos deterministas activados (la igualdad bit a bit solo se garantiza en la misma GPU y pila de software).

## Capacidades

- Clasificación de imágenes en las 10 clases de CIFAR-10 (avión, coche, pájaro, gato, ciervo, perro, rana, caballo, barco, camión) mediante `pipeline("image-classification")`.
- Inferencia rápida en CPU o GPU por el tamaño reducido (11,19 M de parámetros) y la entrada de baja resolución.
- Reproducibilidad exacta en el mismo hardware y pila de software gracias a semilla fijada y algoritmos deterministas.
- Producción de logits por ejemplo (`eval_logits.npy`) y de la activación de la última capa lineal (`eval_embeddings.npy`, float16) para el conjunto de test completo, en el orden del dataset.
- Estudios de multiplicidad predictiva al poder compararse con las otras 19 semillas de la misma serie.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües: es un clasificador de un único conjunto de datos.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar las predicciones de las 20 semillas sobre el mismo conjunto de test permite cuantificar cuántas muestras cambian de clase entre ejecuciones idénticas salvo por la semilla, un experimento clásico para medir la inestabilidad de una arquitectura pequeña.
- Análisis de calibración y ensembles: las logits precalculadas (`eval_logits.npy`) permiten aplicar temperatura, calcular ECE o promediar probabilidades entre semillas sin volver a pasar las imágenes por la red.
- Extracción de características para aprendizaje de transferencia de baja dimensión: `eval_embeddings.npy` ofrece los vectores de la penúltima capa listos para entrenar clasificadores lineales, clustering o detección de valores atípicos.
- Docencia y demostraciones de entrenamiento desde cero: con 4,2 minutos de entrenamiento en una GPU de consumo, es una práctica reproducible para enseñar ciclos de entrenamiento, aumento de datos, AdamW y decaimiento coseno.
- Batería de pruebas de infraestructura de MLOps: sirve como modelo de humo para validar pipelines de serialización en safetensors, carga con `transformers`, registro de versiones y trazabilidad de semillas.
- Prototipado de clasificación de imágenes de baja resolución: como referencia de precisión (~92,5 % en CIFAR-10) frente a la que medir soluciones más grandes o preentrenadas en tareas de 32x32 px (por ejemplo, miniaturas, iconos o parches de sensores).
- Investigación sobre descriptores y espacio latente: los embeddings permiten estudiar trayectorias de decisión, separabilidad de clases y correlaciones entre errores de distintas semillas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por un tercero), split `test` de `uoft-cs/cifar10`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9250 |
| F1 macro | 0,9248 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: menos de 100 MB en fp32 para los 11,19 M de parámetros, más la memoria intermedia de activaciones para un lote pequeño; el entrenamiento completo con lote 128 a 128 px cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no hay requisito mínimo documentado; el entrenamiento se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en cualquier GPU de consumo, incluidas integradas y CPU: la inferencia es de una sola pasada convolucional.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`), el Hub con endpoints compatibles (`endpoints_compatible` en los tags), ONNX o TorchScript si se exporta, y ejecución directa en CPU con PyTorch.
- Latencia y throughput: no disponibles en la información proporcionada; el único dato temporal es el entrenamiento de 30 épocas en 4,2 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finetunes/resnet18_scratch-seed_8-cifar10 | 11,19 M | Imagen 128 px | Accuracy 0,925, F1 macro 0,9248 (CIFAR-10 test) | Apache 2.0 | Hugging Face, 0 descargas |
| Otras semillas de la misma serie (0–19) | 11,19 M | Imagen 128 px | No disponible | Apache 2.0 | Hugging Face |
| microsoft/resnet-18 | 11,69 M (configuración de referencia) | Imagen | No disponible | Apache 2.0 | Hugging Face |
| Modelos clásicos de CIFAR-10 (no disponibles en la información) | No disponible | Imagen 32 px | No disponible | No disponible | No disponible |

No hay datos comparativos publicados en la información disponible para modelos de otras familias en este mismo conjunto de datos.

## Limitaciones y advertencias

- Especialización estrecha: el modelo solo devuelve una de las 10 clases de CIFAR-10 y no es válido para clasificación genérica; aplicar a otro dominio produce etiquetas sin sentido.
- Sesgo heredado del conjunto de datos: CIFAR-10 es de baja resolución y presenta desequilibrios y sesgos de representación de sus fuentes originales; no se documenta análisis específico de sesgo.
- Riesgo de alucinación trasladado a la clasificación: siempre asigna una etiqueta con cierta confianza, incluso sobre entradas fuera de distribución; no se documentan umbrales de rechazo ni calibración.
- Sin selección de modelo: se publica el estado de la última época, por lo que el rendimiento no está optimizado por una validación intermedia.
- Reproducibilidad condicionada: la igualdad bit a bit solo se garantiza con la misma GPU (RTX 5070 Ti) y la misma pila de versiones (PyTorch 2.16.0, transformers 5.27.1, CUDA 13.2).
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar los avisos de licencia y de atribución; no hay condiciones adicionales documentadas.
- No hay datos sobre idiomas, cuantización ni latencia; no se debe asumir soporte para variantes ligeras o despliegues en dispositivos embebidos sin validarlos.
- Uso en producción: el repositorio tiene 0 descargas y 0 likes, y los resultados no están verificados, por lo que conviene tratarlo como artefacto de investigación, no como clasificador validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_8-cifar10
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
