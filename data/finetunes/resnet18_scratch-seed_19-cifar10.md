# finetunes/resnet18_scratch-seed_19-cifar10

## Resumen

`finetunes/resnet18_scratch-seed_19-cifar10` es una red neuronal convolucional de arquitectura ResNet-18 entrenada desde inicialización aleatoria (sin pesos preentrenados) sobre el conjunto de datos CIFAR-10, con 10 clases de imágenes de 32x32 píxeles reescaladas a 128 píxeles. Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones idénticas en arquitectura, datos e hiperparámetros que solo difieren en la semilla de entrenamiento (semillas 0 a 19), concebida para estudiar multiplicidad predictiva.

El modelo cuenta con 11.191.242 parámetros y se distribuye en formato safetensors para la librería `transformers`, con licencia Apache 2.0. Su relevancia no radica en el rendimiento bruto, sino en su valor metodológico: al publicar logits (`eval_logits.npy`) y embeddings de la última capa (`eval_embeddings.npy`) para cada ejemplo del split de test, permite analizar la variabilidad entre semillas y cuantificar la incertidumbre epistémica de un clasificador de imágenes.

En el split de test de CIFAR-10 alcanza una precisión del 92,64 % y un macro F1 de 92,61 %, métricas declaradas por el autor y no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales, config de `microsoft/resnet-18` sin pesos preentrenados) |
| Parametros totales | 11.191.242 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes; entrada de 128x128 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo replica la arquitectura ResNet-18 de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), tomando únicamente la configuración y sin cargar pesos preentrenados: la inicialización es aleatoria. Se entrena sobre `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) usando el split `train` y evaluando en `test`.

El preprocesado emplea entradas de 128 píxeles: durante el entrenamiento se aplica `RandomResizedCrop` con escala [0.35, 1.0] y volteo horizontal; en evaluación, redimensionado a 146 píxeles y recorte central. El entrenamiento dura 30 épocas con tamaño de lote 128, optimizador AdamW con tasa de aprendizaje 0,001 y decaimiento de pesos 0,05 (sin aplicar a sesgos ni capas de normalización), 10 % de calentamiento seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No se realiza selección de modelo: se publica el estado tras la última época. El tiempo total de entrenamiento fue de 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad está documentada con la semilla de entrenamiento 19 (inicialización de pesos, aumento de datos, dropout y orden de los datos), el commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, las versiones exactas de las dependencias (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, numpy 2.5.5, scikit-learn 1.10.0, huggingface-hub 2.8.0) y el fichero `uv.lock` en el directorio `training/`. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo es esperable en la misma GPU y pila de software.

## Capacidades

- Clasificación de imágenes en 10 clases del conjunto CIFAR-10 (avión, automóvil, ave, gato, ciervo, perro, rana, caballo, barco, camión).
- Inferencia mediante la librería `transformers` con el pipeline `image-classification`.
- Publicación de logits por ejemplo de test (`eval_logits.npy`) y de activaciones de la entrada de la última capa lineal (`eval_embeddings.npy`, float16), en el orden del conjunto de datos.
- No dispone de soporte de tool calling, agentes, generación de texto, visión general más allá de la clasificación ni capacidades multilingües.

## Casos de uso

- Estudio de multiplicidad predictiva: al disponer de 20 modelos entrenados con la misma receta y distinta semilla, más sus logits y embeddings, se pueden medir discrepancias de predicción entre semillas y cuantificar la incertidumbre del clasificador sobre cada imagen de test.
- Análisis de calibración y confianza: los logits publicados permiten ajustar temperatura, calcular entropía predictiva y comparar métodos de detección de ejemplos ambiguos sin necesidad de reentrenar.
- Línea base reproducible para experimentos: la documentación completa de semillas, versiones y hardware convierte al modelo en referencia de control frente a variantes (otras arquitecturas, otros aumentos de datos o preentrenamiento) sobre CIFAR-10.
- Extracción de características para clasificación downstream: los embeddings de la última capa sirven para entrenar clasificadores lineales o medir distancias entre clases en un espacio aprendido desde cero.
- Docencia y formación: su entrenamiento de 4,2 minutos en una GPU de consumo y su código completo en `training/` lo hacen apto para prácticas de aprendizaje profundo con resultados reproducibles.
- Validación de pipelines de despliegue: al ser compatible con el pipeline de `transformers` y con endpoints, sirve para probar infraestructura de inferencia de clasificación de imágenes antes de pasar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Split | Verificado |
|---|---|---|---|
| Accuracy | 0,9264 | test (CIFAR-10) | No |
| Macro F1 | 0,9261 | test (CIFAR-10) | No |

Datos declarados por el autor en el model-index de la model card; no consta verificación independiente. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 45 MB en fp32 solo para los pesos (11,19 M de parámetros); con activaciones y pila de ejecución, el consumo queda muy por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el entrenamiento documentado se realizó en una NVIDIA GeForce RTX 5070 Ti.
- Cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1060, RTX 2060, RTX 3060 o superiores, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: pipeline de `transformers`, integración con endpoints (etiqueta `endpoints_compatible`), exportación a ONNX o TorchScript no documentada por el autor; no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; el único dato de tiempo es el entrenamiento completo (4,2 minutos, 30 épocas) en la RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_19-cifar10` | 11,19 M | 128x128 px | Accuracy 0,9264; macro F1 0,9261 (test) | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` | ~11,7 M | 224x224 px | Entrenado en ImageNet-1k; sin métricas en CIFAR-10 | Apache 2.0 | Hugging Face |
| Otras ejecuciones de la serie (semillas 0-18) | 11,19 M | 128x128 px | Métricas no disponibles en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de resultados de modelos comparables entrenados desde cero en CIFAR-10 en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en las 10 clases de CIFAR-10 con imágenes de baja resolución; no generaliza a otras tareas de visión ni a imágenes fuera de esa distribución.
- Las métricas son declaradas por el autor y figuran como no verificadas; conviene reproducirlas antes de citarlas.
- No se aplicó selección de modelo ni validación independiente: se publica el estado tras la última época, lo que puede implicar sobreajuste no medido.
- Los sesgos de CIFAR-10 (clases desbalanceadas en calidad y representación, ausencia de contextos diversos) se heredan en las predicciones.
- El determinismo bit a bit solo está garantizado en la misma GPU (RTX 5070 Ti) y pila de software documentada; otras configuraciones pueden producir diferencias numéricas.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero la idoneidad del modelo para producción fuera del ámbito de investigación en CIFAR-10 es muy limitada.
- Los ficheros auxiliares de logits y embeddings ocupan espacio adicional en el repositorio; el tamaño del repo figura como 0.0 GB en los metadatos, lo que puede reflejar un redondeo o una carga incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_19-cifar10
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Conjunto de datos: https://huggingface.co/datasets/uoft-cs/cifar10
